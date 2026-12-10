use axum::{extract::{State,Path,DefaultBodyLimit},http::{HeaderMap,StatusCode},response::{Html,IntoResponse},routing::{get,post},Json,Router};
use rusqlite::{Connection,params};use serde::Serialize;use sigma::{Sample,ids,now,valid};
use std::{collections::HashMap,env,fs,sync::{Arc,Mutex}};
#[derive(Clone)]struct App{db:Arc<Mutex<Connection>>,tokens:Arc<HashMap<String,String>>,sim:bool,approved:Option<String>}
type ApiError=(StatusCode,&'static str);
fn err()->ApiError{(StatusCode::INTERNAL_SERVER_ERROR,"Error de almacenamiento")}
async fn ingest(State(a):State<App>,h:HeaderMap,Json(s):Json<Sample>)->Result<StatusCode,ApiError>{
 let auth=h.get("authorization").and_then(|x|x.to_str().ok()).and_then(|x|x.strip_prefix("Bearer "));
 if auth.is_none()||a.tokens.get(&s.node).map(String::as_str)!=auth{return Err((StatusCode::UNAUTHORIZED,"Credencial incorrecta"));}
 let received=now();if s.sim!=a.sim||!valid(&s,received){return Err((StatusCode::UNPROCESSABLE_ENTITY,"Modo, nodo, fecha o lectura inválidos"));}
 if !a.sim && [s.no2,s.o3,s.co,s.so2].iter().any(Option::is_some) && (a.approved.is_none()||a.approved!=s.calibration_id){return Err((StatusCode::UNPROCESSABLE_ENTITY,"Calibración no autorizada"));}
 let db=a.db.lock().map_err(|_|err())?;
 let data=serde_json::to_string(&s).map_err(|_|err())?;
 let inserted=db.execute("INSERT INTO mediciones(node,ts,received,data,pm25,pm10) VALUES(?1,?2,?3,?4,?5,?6) ON CONFLICT(node,ts) DO NOTHING",params![s.node,s.ts,received,data,s.pm25,s.pm10]).map_err(|_|err())?;
 if inserted==0 {let old:String=db.query_row("SELECT data FROM mediciones WHERE node=?1 AND ts=?2",params![s.node,s.ts],|r|r.get(0)).map_err(|_|err())?;
 let existing:Sample=serde_json::from_str(&old).map_err(|_|err())?;if existing!=s{return Err((StatusCode::CONFLICT,"Clave duplicada con datos distintos"));}}
 Ok(StatusCode::OK)
}
#[derive(Serialize)]struct Average{field:&'static str,hours:u64,guide:f64,unit:&'static str,value:Option<f64>,coverage:f64}
#[derive(Serialize)]struct School{node:String,latest:Option<Sample>,age_s:Option<u64>,averages:Vec<Average>}
#[derive(Serialize)]struct Dashboard{sim:bool,server_ts:u64,schools:Vec<School>}
const GUIDES:[(&str,u64,f64,&str);6]=[("pm25",24,15.,"µg/m³"),("pm10",24,45.,"µg/m³"),("no2",24,25.,"µg/m³"),("o3",8,100.,"µg/m³"),("co",24,4.,"mg/m³"),("so2",24,40.,"µg/m³")];
fn average(db:&Connection,node:&str,at:u64,field:&'static str,hours:u64,guide:f64,unit:&'static str,cal:Option<&str>)->Result<Average,ApiError>{
 let minutes=hours*60;let end=(at/60)*60;let start=end.saturating_sub(minutes*60);
 let gas=!matches!(field,"pm25"|"pm10");
 let (mean,n):(Option<f64>,u64)=if gas&&cal.is_none(){(None,0)}else{db.query_row("SELECT avg(v),count(v) FROM (SELECT avg(json_extract(data,?4)) v FROM mediciones WHERE node=?1 AND ts>=?2 AND ts<?3 AND (?5=0 OR json_extract(data,'$.calibration_id')=?6) GROUP BY ts/60)",params![node,start,end,format!("$.{field}"),gas,cal],|r|Ok((r.get(0)?,r.get(1)?))).map_err(|_|err())?};
 Ok(Average{field,hours,guide,unit,value:if n*4>=minutes*3{mean}else{None},coverage:n as f64/minutes as f64})
}
async fn dashboard(State(a):State<App>)->Result<Json<Dashboard>,ApiError>{let db=a.db.lock().map_err(|_|err())?;let at=now();let mut schools=Vec::new();
 for node in ids(){let latest=db.query_row("SELECT data FROM mediciones WHERE node=?1 ORDER BY ts DESC LIMIT 1",[&node],|r|r.get::<_,String>(0));let mut latest=match latest{Ok(s)=>Some(serde_json::from_str::<Sample>(&s).map_err(|_|err())?),Err(rusqlite::Error::QueryReturnedNoRows)=>None,Err(_)=>return Err(err())};
 let cal=if a.sim{Some("DEMO-NO-REAL")}else{a.approved.as_deref()};if let Some(s)=latest.as_mut(){if cal.is_none()||s.calibration_id.as_deref()!=cal{s.no2=None;s.o3=None;s.co=None;s.so2=None;s.calibration_id=None;}}let mut averages=Vec::new();for (field,hours,guide,unit) in GUIDES {averages.push(average(&db,&node,at,field,hours,guide,unit,cal)?);}
 let age_s=latest.as_ref().map(|s|at.saturating_sub(s.ts));schools.push(School{node,latest,age_s,averages});}
 Ok(Json(Dashboard{sim:a.sim,server_ts:at,schools}))}
async fn history(State(a):State<App>,Path(node):Path<String>)->Result<Json<Vec<Sample>>,ApiError>{if !ids().contains(&node){return Err((StatusCode::NOT_FOUND,"Nodo desconocido"));}let db=a.db.lock().map_err(|_|err())?;let mut q=db.prepare("SELECT data FROM mediciones WHERE node=?1 AND ts>=?2 ORDER BY ts DESC LIMIT 10000").map_err(|_|err())?;let rows=q.query_map(params![node,now().saturating_sub(86400)],|r|r.get::<_,String>(0)).map_err(|_|err())?;let mut result=Vec::new();for row in rows{result.push(serde_json::from_str(&row.map_err(|_|err())?).map_err(|_|err())?);}Ok(Json(result))}
async fn home()->impl IntoResponse{Html(include_str!("../panel.html"))}
#[tokio::main]async fn main()->Result<(),Box<dyn std::error::Error>>{
 let sim=env::args().any(|a|a=="--simular");let config=env::var("SIGMA_TOKENS").unwrap_or("tokens.json".into());let tokens:HashMap<String,String>=serde_json::from_str(&fs::read_to_string(config)?)?;
 if tokens.len()!=10||!ids().iter().all(|id|tokens.get(id).is_some_and(|t|t.len()>=32))||tokens.values().collect::<std::collections::HashSet<_>>().len()!=10{return Err("Configurar 10 tokens distintos de al menos 32 caracteres".into());}
 let file=if sim{"sigma-demo.sqlite"}else{"sigma-real.sqlite"};let db=Connection::open(file)?;db.execute_batch("PRAGMA journal_mode=WAL; PRAGMA synchronous=FULL; CREATE TABLE IF NOT EXISTS mediciones(node TEXT NOT NULL,ts INTEGER NOT NULL,received INTEGER NOT NULL,data TEXT NOT NULL,pm25 REAL,pm10 REAL,PRIMARY KEY(node,ts));")?;
 let a=App{db:Arc::new(Mutex::new(db)),tokens:Arc::new(tokens),sim,approved:env::var("SIGMA_APPROVED_CALIBRATION").ok().filter(|x|!x.trim().is_empty()&&!x.starts_with("DEMO"))};let router=Router::new().route("/",get(home)).route("/api/v1/mediciones",post(ingest)).route("/api/v1/estado",get(dashboard)).route("/api/v1/historial/:node",get(history)).layer(DefaultBodyLimit::max(4096)).with_state(a);
 let listener=tokio::net::TcpListener::bind("127.0.0.1:8080").await?;println!("Servidor local, simulación={sim}");axum::serve(listener,router).await?;Ok(())}
