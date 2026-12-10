# Ejecutar desde la raíz tras cargo build --release y generar tokens.
import json,os,subprocess,time,signal,urllib.request
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1]);tokens=json.loads(Path('tokens.json').read_text());ps=[]
try:
    ps.append(subprocess.Popen(['target/release/servidor','--simular']))
    for _ in range(30):
        if ps[0].poll() is not None:raise RuntimeError('Servidor terminó')
        try:
            with urllib.request.urlopen('http://127.0.0.1:8080/api/v1/estado',timeout=1) as r:
                if json.load(r)['sim']:break
                raise RuntimeError('Servidor no simulado')
        except OSError:time.sleep(1)
    else:raise RuntimeError('Servidor no disponible')
    for node,token in tokens.items():ps.append(subprocess.Popen(['target/release/nodo','--simular'],env={**os.environ,'SIGMA_ID':node,'SIGMA_TOKEN':token,'SIGMA_COLA':'cola-demo','SIGMA_URL':'http://127.0.0.1:8080/api/v1/mediciones','INTERVALO':'5'}))
    print('Panel de 10 colegios simulados: http://127.0.0.1:8080 (Ctrl+C para salir)',flush=True)
    while all(p.poll() is None for p in ps):time.sleep(1)
except KeyboardInterrupt:pass
finally:
    for p in ps:
        if p.poll() is None:p.terminate()
    for p in ps:p.wait()
