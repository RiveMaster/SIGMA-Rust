#!/usr/bin/env python3
"""Transporte MQTT SIGMA para Linux. TLS obligatorio fuera de la demo local.
El ACK de aplicación confirma SQLite, no solamente la recepción por el broker.
Los avisos de actualización se guardan; nunca se ejecutan ni instalan solos.
"""
import argparse
import hashlib
import json
import os
import re
import secrets
import ssl
import subprocess
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

IDS = [f"SIGMA-{i:02}" for i in range(1, 11)]
MAX_SAMPLE = 4096
MAX_NOTICE = 4096
API = "http://127.0.0.1:8080/api/v1"
HEX64 = re.compile(r"[0-9a-f]{64}")
HEX32 = re.compile(r"[0-9a-f]{32}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def prefix(sim, node):
    if node not in IDS:
        raise ValueError("Nodo desconocido")
    return f"sigma/{'demo' if sim else 'real'}/{node}"


def sample_identity(raw, node, sim):
    if len(raw) > MAX_SAMPLE:
        raise ValueError("Muestra demasiado grande")
    obj = json.loads(raw)
    if not isinstance(obj, dict) or obj.get("node") != node or obj.get("sim") is not sim:
        raise ValueError("Identidad o modo incorrectos")
    ts = obj.get("ts")
    if type(ts) is not int or not 1700000000 <= ts <= 2**63 - 1:
        raise ValueError("Fecha inválida")
    return ts, digest(raw)


def notice_valid(raw, node, at=None):
    if len(raw) > MAX_NOTICE:
        raise ValueError("Aviso demasiado grande")
    d = json.loads(raw)
    now = int(time.time()) if at is None else at
    if not isinstance(d, dict) or set(d) != {"id", "nodo", "tipo", "url", "sha256", "caduca"}:
        raise ValueError("Formato de aviso incorrecto")
    if d["nodo"] != node or d["tipo"] not in ("configuracion", "calibracion", "firmware"):
        raise ValueError("Destino o tipo incorrecto")
    if not isinstance(d["id"], str) or not HEX32.fullmatch(d["id"]):
        raise ValueError("ID incorrecto")
    if not isinstance(d["sha256"], str) or not HEX64.fullmatch(d["sha256"]):
        raise ValueError("SHA-256 incorrecto")
    if type(d["caduca"]) is not int or not now < d["caduca"] <= now + 7 * 86400:
        raise ValueError("Aviso caducado o vencimiento inválido")
    if not isinstance(d["url"], str) or any(ord(c) < 33 for c in d["url"]):
        raise ValueError("URL incorrecta")
    u = urlsplit(d["url"])
    if u.scheme != "https" or not u.hostname or u.username or u.password or u.fragment:
        raise ValueError("Solo URL HTTPS sin credenciales ni fragmentos")
    return d


def sync_dir(path):
    fd = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def store_notice(directory, raw, node):
    d = notice_valid(raw, node)
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    target = directory / (d["id"] + ".json")
    if target.exists():
        if target.read_bytes() != raw:
            raise ValueError("ID de aviso reutilizado")
        return d
    if sum(1 for _ in directory.glob("*.json")) >= 100:
        raise ValueError("Buzón lleno; revisar avisos manualmente")
    tmp = directory / (".tmp-" + secrets.token_hex(16))
    try:
        with tmp.open("xb") as f:
            os.chmod(tmp, 0o600)
            f.write(raw)
            f.flush()
            os.fsync(f.fileno())
        os.link(tmp, target)
        sync_dir(directory)
    finally:
        tmp.unlink(missing_ok=True)
    return d


def quarantine(path):
    directory = path.parent / "cuarentena"
    directory.mkdir(mode=0o700, exist_ok=True)
    target = directory / (path.stem + "-" + secrets.token_hex(8) + ".json")
    os.link(path, target)
    sync_dir(directory)
    path.unlink()
    sync_dir(path.parent)


def acl_text(sim):
    mode = "demo" if sim else "real"
    base = f"sigma/{mode}"
    out = []
    for node in IDS:
        p = prefix(sim, node)
        out += [f"user {node}", f"topic write {p}/mediciones",
                f"topic write {p}/estado", f"topic write {p}/recibido",
                f"topic read {p}/ack", f"topic read {p}/comandos", ""]
    out += ["user sigma-bridge", f"topic read {base}/+/mediciones",
            f"topic write {base}/+/ack", "",
            "user sigma-admin", f"topic write {base}/+/comandos",
            f"topic read {base}/+/estado", f"topic read {base}/+/recibido", ""]
    return "\n".join(out)


def setup(directory, sim, port, cert=None, key=None):
    """Genera credenciales nuevas; nunca sobreescribe una instalación."""
    if not sim and (not cert or not key or not Path(cert).is_file() or not Path(key).is_file()):
        raise ValueError("Producción requiere certificado y clave TLS existentes")
    directory = Path(directory).resolve()
    for path in (str(directory), cert or "", key or ""):
        if any(c.isspace() for c in path):
            raise ValueError("Utilizar rutas sin espacios")
    directory.mkdir(mode=0o700, parents=True, exist_ok=False)
    passwords = {u: secrets.token_hex(32) for u in IDS + ["sigma-bridge", "sigma-admin"]}
    (directory / "secretos.json").write_text(json.dumps(passwords, indent=2) + "\n")
    passwd = directory / "passwd"
    passwd.write_text("".join(f"{u}:{p}\n" for u, p in passwords.items()))
    os.chmod(passwd, 0o600)
    os.chmod(directory / "secretos.json", 0o600)
    subprocess.run(["mosquitto_passwd", "-U", str(passwd)], check=True)
    (directory / "acl").write_text(acl_text(sim))
    lines = [f"listener {port}" + (" 127.0.0.1" if sim else ""),
             "allow_anonymous false", "use_username_as_clientid true",
             f"password_file {passwd}", f"acl_file {directory / 'acl'}",
             "max_packet_size 16384", "message_size_limit 8192"]
    if sim:
        lines += ["persistence false"]
    else:
        lines += [f"certfile {Path(cert).resolve()}", f"keyfile {Path(key).resolve()}",
                  "tls_version tlsv1.2"]
    (directory / "mosquitto.conf").write_text("\n".join(lines) + "\n")
    return passwords


def new_client(user, sim):
    import paho.mqtt.client as mqtt
    host = os.environ.get("SIGMA_MQTT_HOST", "127.0.0.1" if sim else "")
    if not host or (sim and host != "127.0.0.1"):
        raise ValueError("Host MQTT obligatorio; demo solo 127.0.0.1")
    port = int(os.environ.get("SIGMA_MQTT_PORT", "18883" if sim else "8883"))
    password = os.environ["SIGMA_MQTT_PASSWORD"]
    if len(password) < 32:
        raise ValueError("Credencial MQTT insuficiente")
    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=user,
                         protocol=mqtt.MQTTv311, clean_session=True)
    client.username_pw_set(user, password)
    if not sim:
        context = ssl.create_default_context(cafile=os.environ.get("SIGMA_MQTT_CA") or None)
        context.minimum_version = ssl.TLSVersion.TLSv1_2
        client.tls_set_context(context)
    client.reconnect_delay_set(1, 60)
    client.max_queued_messages_set(8)
    client.max_inflight_messages_set(4)
    return client, host, port


def run_loop(client, host, port):
    client.connect_async(host, port, 30)
    client.loop_start()


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


HTTP = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())


def correct_mode(sim):
    try:
        with HTTP.open(API + "/estado", timeout=5) as r:
            return json.load(r)["sim"] is sim
    except (OSError, ValueError, KeyError):
        return False


def ingest(raw, token, sim):
    """No confirmar un error temporal, ni rechazar por modo de servidor incorrecto."""
    req = urllib.request.Request(API + "/mediciones", data=raw, method="POST",
                                 headers={"Authorization": "Bearer " + token,
                                          "Content-Type": "application/json"})
    try:
        with HTTP.open(req, timeout=5) as r:
            return "guardado" if r.status == 200 else None
    except urllib.error.HTTPError as e:
        if e.code in (400, 409, 413, 415, 422) and correct_mode(sim):
            return "rechazado"
        print(f"API HTTP {e.code}: sin ACK definitivo", flush=True)
    except OSError:
        print("API no disponible: se conserva la cola", flush=True)
    return None


def bridge(sim):
    tokens = json.loads(Path(os.environ.get("SIGMA_TOKENS", "tokens.json")).read_text())
    if set(tokens) != set(IDS) or len(set(tokens.values())) != 10 or any(len(t) < 32 for t in tokens.values()):
        raise ValueError("Configurar diez tokens HTTP distintos")
    c, host, port = new_client("sigma-bridge", sim)
    base = "sigma/demo" if sim else "sigma/real"

    def on_connect(client, userdata, flags, reason, properties):
        if not reason.is_failure:
            client.subscribe(base + "/+/mediciones", qos=1)
        else:
            print("Broker rechazó conexión bridge", flush=True)

    def on_message(client, userdata, msg):
        parts = msg.topic.split("/")
        if len(parts) != 4 or parts[:2] != base.split("/") or parts[2] not in IDS or parts[3] != "mediciones" or msg.retain:
            return
        node = parts[2]
        try:
            ts, sha = sample_identity(msg.payload, node, sim)
            result = ingest(msg.payload, tokens[node], sim)
            if result:
                client.publish(prefix(sim, node) + "/ack",
                               json.dumps({"ts": ts, "sha256": sha, "estado": result}),
                               qos=1, retain=False)
        except (ValueError, TypeError, UnicodeError) as e:
            print("Muestra MQTT inválida:", e, flush=True)

    c.on_connect, c.on_message = on_connect, on_message
    run_loop(c, host, port)
    try:
        while True:
            time.sleep(5)
    finally:
        c.disconnect()
        c.loop_stop()


def node_worker(sim):
    node = os.environ["SIGMA_ID"]
    p = prefix(sim, node)
    directory = Path(os.environ.get("SIGMA_COLA", "cola")) / node / ("sim" if sim else "real")
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    inbox = directory / "avisos"
    # Una sola instancia por cola. No ejecutar el antiguo uploader HTTPS a la vez.
    import fcntl
    lock = (directory / ".mqtt.lock").open("a")
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    c, host, port = new_client(node, sim)
    ready = threading.Event()
    ack_event = threading.Event()
    state_lock = threading.Lock()
    pending = {"identity": None, "result": None}
    c.will_set(p + "/estado", '{"conexion":"offline"}', qos=1, retain=True)

    def on_connect(client, userdata, flags, reason, properties):
        if not reason.is_failure:
            client.subscribe([(p + "/ack", 1), (p + "/comandos", 1)])
        else:
            print("Broker rechazó conexión nodo", flush=True)

    def on_subscribe(client, userdata, mid, reasons, properties):
        if reasons and not any(r.is_failure for r in reasons):
            ready.set()
            client.publish(p + "/estado", '{"conexion":"online"}', qos=1, retain=True)
        else:
            ready.clear()
            print("Suscripción MQTT rechazada", flush=True)

    def on_disconnect(client, userdata, flags, reason, properties):
        ready.clear()

    def on_message(client, userdata, msg):
        try:
            if msg.topic == p + "/ack" and not msg.retain and len(msg.payload) <= 1024:
                a = json.loads(msg.payload)
                if not isinstance(a, dict):
                    return
                with state_lock:
                    if (a.get("ts"), a.get("sha256")) == pending["identity"] and a.get("estado") in ("guardado", "rechazado"):
                        pending["result"] = a["estado"]
                        ack_event.set()
            elif msg.topic == p + "/comandos":
                d = store_notice(inbox, msg.payload, node)
                client.publish(p + "/recibido", json.dumps({"id": d["id"], "estado": "guardado_no_instalado"}), qos=1)
        except (OSError, ValueError, TypeError, UnicodeError) as e:
            print("Mensaje MQTT no procesado:", e, flush=True)

    c.on_connect, c.on_subscribe = on_connect, on_subscribe
    c.on_disconnect, c.on_message = on_disconnect, on_message
    run_loop(c, host, port)
    try:
        while True:
            if not ready.wait(5):
                continue
            for path in sorted(directory.glob("*.json"))[:240]:
                if not ready.is_set():
                    break
                try:
                    raw = path.read_bytes()
                    identity = sample_identity(raw, node, sim)
                    if path.stem != f"{identity[0]:012}":
                        raise ValueError("Nombre de muestra incorrecto")
                except (OSError, ValueError, TypeError, UnicodeError):
                    if path.exists():
                        quarantine(path)
                    continue
                with state_lock:
                    pending.update(identity=identity, result=None)
                    ack_event.clear()
                info = c.publish(p + "/mediciones", raw, qos=1, retain=False)
                if info.rc != 0 or not ack_event.wait(15):
                    break
                with state_lock:
                    result = pending["result"]
                    pending.update(identity=None, result=None)
                if result == "guardado":
                    path.unlink()
                    sync_dir(directory)
                elif result == "rechazado":
                    quarantine(path)
                else:
                    break
            time.sleep(2)
    finally:
        if c.is_connected():
            info = c.publish(p + "/estado", '{"conexion":"offline"}', qos=1, retain=True)
            try:
                info.wait_for_publish(timeout=2)
            except RuntimeError:
                pass
        c.disconnect()
        c.loop_stop()
        lock.close()


def send_notice(args):
    node = args.nodo
    notice = {"id": secrets.token_hex(16), "nodo": node, "tipo": args.tipo,
              "url": args.url, "sha256": args.sha256, "caduca": int(time.time()) + args.horas * 3600}
    raw = json.dumps(notice, separators=(",", ":")).encode()
    notice_valid(raw, node)
    c, host, port = new_client("sigma-admin", args.sim)
    ready = threading.Event()

    def on_connect(client, userdata, flags, reason, properties):
        if not reason.is_failure:
            ready.set()

    c.on_connect = on_connect
    run_loop(c, host, port)
    try:
        if not ready.wait(15):
            raise RuntimeError("No se pudo conectar al broker")
        info = c.publish(prefix(args.sim, node) + "/comandos", raw, qos=1, retain=True)
        info.wait_for_publish(timeout=10)
        if not info.is_published():
            raise RuntimeError("Publicación no confirmada")
        print(notice["id"], flush=True)
    finally:
        c.disconnect()
        c.loop_stop()


def main():
    os.umask(0o077)
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    for action in ("bridge", "nodo", "setup", "enviar"):
        p = sub.add_parser(action)
        p.add_argument("--sim", action="store_true", help="Demo aislada en loopback, sin TLS")
        if action == "setup":
            p.add_argument("--dir", required=True)
            p.add_argument("--port", type=int)
            p.add_argument("--cert")
            p.add_argument("--key")
        if action == "enviar":
            p.add_argument("--nodo", choices=IDS, required=True)
            p.add_argument("--tipo", choices=("configuracion", "calibracion", "firmware"), required=True)
            p.add_argument("--url", required=True)
            p.add_argument("--sha256", required=True)
            p.add_argument("--horas", type=int, default=24, choices=range(1, 169))
    a = parser.parse_args()
    if a.action == "setup":
        setup(a.dir, a.sim, a.port or (18883 if a.sim else 8883), a.cert, a.key)
        print("Credenciales generadas. Mantener secretos.json privado.")
    elif a.action == "bridge":
        bridge(a.sim)
    elif a.action == "nodo":
        node_worker(a.sim)
    else:
        send_notice(a)


if __name__ == "__main__":
    main()
