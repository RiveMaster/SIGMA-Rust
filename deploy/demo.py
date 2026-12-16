#!/usr/bin/env python3
"""Demo de diez nodos Rust y broker MQTT aislado en localhost."""
import json
import math
import os
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path
import mqtt

FIELDS = ("co2", "pm25", "pm10", "voc", "nox", "temp", "rh", "press",
          "no2", "o3", "co", "so2")
STATE_URL = "http://127.0.0.1:8080/api/v1/estado"


def incomplete_nodes(state, started):
    """Solo acepta muestras nuevas, simuladas y con las 12 variables numéricas."""
    if state.get("sim") is not True:
        raise RuntimeError("Servidor no simulado")
    schools = {s["node"]: s for s in state["schools"]}
    missing = {}
    for node in mqtt.IDS:
        sample = schools.get(node, {}).get("latest")
        if not sample or sample.get("ts", 0) < started:
            missing[node] = ["sin muestra nueva"]
            continue
        if sample.get("sim") is not True or sample.get("calibration_id") != "DEMO-NO-REAL":
            missing[node] = ["modo o calibración incorrectos"]
            continue
        absent = [key for key in FIELDS
                  if type(sample.get(key)) not in (int, float)
                  or not math.isfinite(sample[key])]
        if absent:
            missing[node] = absent
    return missing


def wait_for_complete(processes, started, timeout=120):
    deadline = time.monotonic() + timeout
    missing = {node: ["sin muestra nueva"] for node in mqtt.IDS}
    while time.monotonic() < deadline:
        if any(p.poll() is not None for p in processes):
            raise RuntimeError("Un proceso terminó durante la comprobación")
        try:
            with mqtt.HTTP.open(STATE_URL, timeout=5) as response:
                missing = incomplete_nodes(json.load(response), started)
        except (OSError, ValueError):
            time.sleep(2)
            continue
        if not missing:
            print("Comprobación OK: 10/10 nodos, 12/12 variables por nodo, guardadas en SQLite.", flush=True)
            return
        time.sleep(2)
    detail = "; ".join(f"{n}: {', '.join(v)}" for n, v in missing.items())
    raise RuntimeError(f"No se recibieron todas las mediciones nuevas: {detail}")


def wait_broker(process, port, timeout=10):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(
                f"Mosquitto terminó (código {process.returncode}). "
                "Consulta su mensaje anterior. Si indica 'Unable to open config file', "
                "revisa el bloqueo AppArmor y la solución de la sección 5 del README."
            )
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.5):
                pass
            if process.poll() is None:
                return
        except OSError:
            time.sleep(0.25)
    raise RuntimeError("Mosquitto no abrió el puerto local; consulta su registro.")


def main():
    if os.geteuid() == 0:
        raise RuntimeError("Ejecuta la demo con tu usuario habitual, sin sudo.")
    os.chdir(Path(__file__).resolve().parents[1])
    tokens = json.loads(Path("tokens.json").read_text())
    ps = []
    with tempfile.TemporaryDirectory(prefix="sigma-mqtt-", dir="/tmp") as directory:
        try:
            # El instalador crea su propio directorio privado.
            conf = Path(directory) / "broker"
            passwords = mqtt.setup(conf, True, 18883)
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
                probe.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                try:
                    probe.bind(("127.0.0.1", 18883))
                except OSError as exc:
                    raise RuntimeError("Puerto MQTT local 18883 ocupado o no disponible.") from exc
            broker = subprocess.Popen(["mosquitto", "-c", str(conf / "mosquitto.conf")])
            ps.append(broker)
            wait_broker(broker, 18883)
            ps.append(subprocess.Popen(["target/release/servidor", "--simular"],
                                       env={**os.environ, "SIGMA_TOKENS": "tokens.json"}))
            for _ in range(30):
                if any(p.poll() is not None for p in ps):
                    raise RuntimeError("Broker o servidor terminó")
                try:
                    with mqtt.HTTP.open(STATE_URL, timeout=1) as r:
                        if json.load(r)["sim"]:
                            break
                        raise RuntimeError("Servidor no simulado")
                except OSError:
                    time.sleep(1)
            else:
                raise RuntimeError("Servidor no disponible")
            env = {**os.environ, "SIGMA_MQTT_HOST": "127.0.0.1", "SIGMA_MQTT_PORT": "18883",
                   "SIGMA_TOKENS": "tokens.json", "SIGMA_COLA": "cola-demo"}
            ps.append(subprocess.Popen([sys.executable, "deploy/mqtt.py", "bridge", "--sim"],
                                       env={**env, "SIGMA_MQTT_PASSWORD": passwords["sigma-bridge"]}))
            started = int(time.time()) + 1
            for node in tokens:
                node_env = {**env, "SIGMA_ID": node, "SIGMA_MQTT_PASSWORD": passwords[node], "INTERVALO": "5"}
                ps.append(subprocess.Popen([sys.executable, "deploy/mqtt.py", "nodo", "--sim"], env=node_env))
                ps.append(subprocess.Popen(["target/release/nodo", "--simular", "--solo-cola"], env=node_env))
            wait_for_complete(ps, started)
            print("Demo MQTT: http://127.0.0.1:8080 (Ctrl+C para salir)", flush=True)
            while all(p.poll() is None for p in ps):
                time.sleep(1)
            raise RuntimeError("Un proceso terminó inesperadamente")
        except KeyboardInterrupt:
            pass
        finally:
            for p in reversed(ps):
                if p.poll() is None:
                    p.terminate()
            for p in reversed(ps):
                try:
                    p.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    p.kill()
                    p.wait()


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as exc:
        sys.exit(f"Error SIGMA: {exc}")
