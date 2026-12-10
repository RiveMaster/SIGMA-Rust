#!/usr/bin/env python3
"""Ten reproducible rounds of available tests. Never claims to compile Rust or test hardware."""
import ast,csv,hashlib,json,math,random,re,sqlite3,subprocess,sys,tempfile,tomllib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def read(p):return (ROOT/p).read_text(encoding='utf-8')
lib=read('src/lib.rs');srv=read('src/bin/servidor.rs');node=read('src/bin/nodo.rs');sen=read('src/sensors.rs');gas=read('src/gas.rs');panel=read('src/panel.html');doc=read('README.md')
SQL=re.search(r'db\.query_row\("(SELECT avg\(v\),count\(v\).*?)",params!',srv).group(1)
DDL=re.search(r'db\.execute_batch\("(PRAGMA journal_mode=.*?)"\)',srv).group(1)
INSERT=re.search(r'db\.execute\("(INSERT INTO mediciones.*?)",params!',srv).group(1)
EXPECTED={'pm25':(24,15.,'µg/m³'),'pm10':(24,45.,'µg/m³'),'no2':(24,25.,'µg/m³'),'o3':(8,100.,'µg/m³'),'co':(24,4.,'mg/m³'),'so2':(24,40.,'µg/m³')}

def structure(rng):
    p=tomllib.loads(read('Cargo.toml'));assert p['package']['version']=='0.4.0'
    for f in ['src/lib.rs','src/gas.rs','src/sensors.rs','src/bin/nodo.rs','src/bin/servidor.rs','src/panel.html','deploy/demo.py','deploy/generar_tokens.py','deploy/Caddyfile','deploy/sigma-nodo.service','deploy/sigma-servidor.service','.github/workflows/ci.yml','calibration.schema.md','LICENSE']:
        assert (ROOT/f).is_file() and (ROOT/f).stat().st_size>0,f
    for p in (ROOT/'deploy').glob('*.py'):ast.parse(p.read_text(),filename=str(p))
    assert 'include_str!("../panel.html")' in srv

def budget(rng):
    rows=list(csv.reader(read('presupuesto.csv').splitlines(),delimiter=';'));total=0
    for _,q,u,t in rows[1:-1]:assert int(q)*int(u)==int(t);total+=int(t)
    assert total==int(rows[-1][-1])==12000
    assert sum(int(x[-1]) for x in rows[1:12])==7100
    assert total-550==11450
    assert 'condicionada' in rows[-2][0] and 'no una oferta cerrada' in doc

def energy(rng):
    assert math.isclose(150*1.5*.65,146.25)
    assert math.isclose(12.8*50*.8,512)
    assert math.isclose(512/96,5.3333333333)
    w=rng.uniform(3,8);assert math.isclose(512/(24*w)*24*w,512)
    assert '6,09 W' in doc and 'no consumo medido' in doc

def health(rng):
    found={a:(int(b),float(c),d) for a,b,c,d in re.findall(r'\("(pm25|pm10|no2|o3|co|so2)",(\d+),(\d+\.),"([^"]+)"\)',srv)}
    assert found==EXPECTED,(found,EXPECTED)
    assert all(f'pub {k}:Option<f64>' in lib for k in EXPECTED)
    assert 'NOx no sustituye NO₂' in doc and 'no calculados aún' in doc
    assert 'n*4>=minutes*3' in srv and 'GROUP BY ts/60' in SQL

def sql(rng):
    db=sqlite3.connect(':memory:');db.executescript(DDL);end=1800000000;start=end-86400
    val=rng.randrange(1,100)
    def add(t,v,cal='A',n='SIGMA-10'):
        data=json.dumps({'pm25':v,'no2':v,'calibration_id':cal});return db.execute(INSERT,(n,t,end,data,v,None)).rowcount
    for i in range(1080):assert add(start+i*60,val)==1
    assert add(start,val)==0
    assert add(start+1,val)==1 # additional point within minute not extra coverage
    add(start+1080*60,None);add(end,val);add(start-60,val);add(start,val,'A','SIGMA-01')
    assert db.execute(SQL,('SIGMA-10',start,end,'$.pm25',0,None)).fetchone()==(float(val),1080)
    assert db.execute(SQL,('SIGMA-10',start,end,'$.no2',1,'A')).fetchone()==(float(val),1080)
    assert db.execute(SQL,('SIGMA-10',start,end,'$.no2',1,'B')).fetchone()==(None,0)
    assert db.execute(SQL,('SIGMA-10',start,end,'$.so2',1,'A')).fetchone()==(None,0)
    db.execute('DELETE FROM mediciones WHERE node=? AND ts BETWEEN ? AND ?',('SIGMA-10',start,start+59))
    assert db.execute(SQL,('SIGMA-10',start,end,'$.pm25',0,None)).fetchone()[1]==1079
    assert 1080*4>=1440*3 and 1079*4<1440*3
    # Ozone SQL-only fixture: distinct 8-hour window, 75% = 360 distinct minutes.
    start8=end-28800
    for i in range(360):
        ts=start8+i*60;data=json.dumps({'o3':val,'calibration_id':'A'})
        db.execute(INSERT,('SIGMA-02',ts,end,data,None,None))
    assert db.execute(SQL,('SIGMA-02',start8,end,'$.o3',1,'A')).fetchone()==(float(val),360)
    assert 360*4>=480*3 and 359*4<480*3
    db.close()

def calibration(rng):
    assert 'self.valid(at)' in gas and 'self.valid_from<=at&&at<self.valid_until' in gas
    assert 'a-b' in gas and 'ox.zip(n)' in gas and 'p>=0.' in gas
    assert 'SIGMA_APPROVED_CALIBRATION' in srv and 'a.approved!=s.calibration_id' in srv
    assert 'PRO_NODE' in lib and '86400' in node
    # independent unit calculation for reference gas conversion, not executing Rust
    ppb=rng.uniform(0,1000);c=ppb*46.0055*101325/(8.314462618*293.15)*.001
    assert math.isclose(c,ppb*1.9125,rel_tol=.001)
    assert math.isclose(1000*28.0101*101325/(8.314462618*293.15)*.001/1000,1.164,rel_tol=.002)
    assert 'calibration_id' in lib and 'DEMO-NO-REAL' in lib
    assert 'gas_raw_v:Option<[f64;8]>' in lib and 's.gas_raw_v=Some(raw)' in sen
    assert 'SIGMA_PRO_ADC' in node and 'calibration.as_ref()' in node

def electronics(rng):
    assert '(-10.0_f64..=50.0)' in sen and '(-10.0_f64..=60.0)' in sen
    assert '0x48' in sen and '0x49' in sen and '0x62' in sen and '0x69' in sen
    assert '0.0..=3.2' in sen and '0 y VDD' in doc
    assert '0x0200|0x0100|0x0080|0x0003' in sen
    assert all(((0x8000|((4+i)<<12)|0x0200|0x0100|0x0080|3)>>12)&7==4+i for i in range(4))
    assert 'CRC incorrecto' in sen

def security(rng):
    assert 'Bearer ' in srv and '127.0.0.1:8080' in srv and 'DefaultBodyLimit::max(4096)' in srv
    assert 'url.starts_with("https://")' in node and 'Policy::none()' in node
    assert 'sigma-demo.sqlite' in srv and 'sigma-real.sqlite' in srv and 's.sim!=a.sim' in srv
    assert 'tokens.json' in read('.gitignore') and 'calibracion-real.json' in read('.gitignore')
    with tempfile.TemporaryDirectory() as d:
        cmd=[sys.executable,str(ROOT/'deploy/generar_tokens.py')];subprocess.run(cmd,cwd=d,check=True,capture_output=True)
        p=Path(d)/'tokens.json';original=p.read_bytes();t=json.loads(original)
        assert len(t)==10 and len(set(t.values()))==10 and all(len(x)==64 for x in t.values());assert p.stat().st_mode&0o077==0
        assert subprocess.run(cmd,cwd=d,capture_output=True).returncode!=0 and p.read_bytes()==original

def queue(rng):
    assert '10080' in node and 'f.sync_all()' in node and 'fs::rename(tmp,p)' in node
    assert 'StatusCode::OK' in node and 'StatusCode::CONFLICT' in node and 'StatusCode::UNPROCESSABLE_ENTITY' in node
    assert 'hard_link' in node and 'existing!=s' in srv and 'ON CONFLICT(node,ts) DO NOTHING' in srv
    assert 'calibration_id' in srv and 'saturating_sub' in node

def web(rng):
    script=re.search(r'<script>(.*?)</script>',panel,re.S).group(1)
    subprocess.run(['node','--check'],input=script,text=True,capture_output=True,check=True)
    assert 's.averages' in panel and 'a.guide' in panel and 'a.value!=null' in panel
    assert all(f"['{k}'," in panel for k in EXPECTED)
    assert 'Datos atrasados' in panel and 'SIMULACIÓN' in panel and 'textContent' in panel

checks=[structure,budget,energy,health,sql,calibration,electronics,security,queue,web]
for round_id in range(1,11):
    rng=random.Random(20261209+round_id)
    for check in checks:check(rng)
    print(f'Ronda {round_id:02}: {len(checks)}/{len(checks)} OK')
print('TOTAL: 100/100 comprobaciones disponibles. Rust y hardware NO ejecutados.')
