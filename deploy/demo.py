#!/usr/bin/env python3
"""Demo de diez nodos Rust y broker MQTT aislado en localhost."""
import json
import os
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path
import mqtt

os.chdir(Path(__file__).resolve().parents[1])
tokens = json.loads(Path("tokens.json").read_text())
ps = []
with tempfile.TemporaryDirectory(prefix="sigma-mqtt-") as directory:
    try:
        # El instalador crea su propio directorio privado.
        conf = Path(directory) / "broker"
        passwords = mqtt.setup(conf, True, 18883)
        ps.append(subprocess.Popen(["mosquitto", "-c", str(conf / "mosquitto.conf")]))
        ps.append(subprocess.Popen(["target/release/servidor", "--simular"]))
        for _ in range(30):
            if any(p.poll() is not None for p in ps):
                raise RuntimeError("Broker o servidor terminó")
            try:
                with urllib.request.urlopen("http://127.0.0.1:8080/api/v1/estado", timeout=1) as r:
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
        for node in tokens:
            node_env = {**env, "SIGMA_ID": node, "SIGMA_MQTT_PASSWORD": passwords[node], "INTERVALO": "5"}
            ps.append(subprocess.Popen([sys.executable, "deploy/mqtt.py", "nodo", "--sim"], env=node_env))
            ps.append(subprocess.Popen(["target/release/nodo", "--simular", "--solo-cola"], env=node_env))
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
