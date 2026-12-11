use sigma::{Sample,now,ids,demo,valid};
use std::{env,fs,io::{self,Write},path::{Path,PathBuf},thread,time::{Duration,Instant}};
use reqwest::blocking::Client;
type R<T>=Result<T,Box<dyn std::error::Error>>;
fn setting(k:&str,d:&str)->String{env::var(k).unwrap_or_else(|_|d.into())}
fn fail(s:&str)->io::Error{io::Error::new(io::ErrorKind::InvalidInput,s)}
fn pending(dir:&Path)->io::Result<Vec<PathBuf>>{let mut p=Vec::new();for e in fs::read_dir(dir)?{let e=e?;if e.file_type()?.is_file()&&e.path().extension().and_then(|x|x.to_str())==Some("json"){p.push(e.path());}}p.sort();Ok(p)}
fn enqueue(dir:&Path,s:&Sample)->R<()>{
 if pending(dir)?.len()>=10080{return Err(fail("Cola llena (10080 muestras); revisar red y almacenamiento").into());}
 let p=dir.join(format!("{:012}.json",s.ts));if p.exists(){return Err(fail("Marca temporal duplicada; revisar reloj").into());}
 let tmp=p.with_extension("tmp");let mut f=fs::File::create(&tmp)?;f.write_all(&serde_json::to_vec(s)?)?;f.sync_all()?;fs::rename(tmp,p)?;fs::File::open(dir)?.sync_all()?;Ok(())
}
fn upload(dir:PathBuf,url:String,token:String){
 let client=match Client::builder().timeout(Duration::from_secs(12)).redirect(reqwest::redirect::Policy::none()).build(){Ok(c)=>c,Err(e)=>{eprintln!("Cliente HTTP: {e}");return;}};
 loop{match pending(&dir){Ok(files)=>{for p in files.into_iter().take(240){let b=match fs::read(&p){Ok(b)=>b,Err(e)=>{eprintln!("Cola: {e}");break;}};
 match client.post(&url).bearer_auth(&token).header("Content-Type","application/json").body(b).send(){
 Ok(r) if r.status()==reqwest::StatusCode::OK=>{if let Err(e)=fs::remove_file(&p){eprintln!("Borrado: {e}");break;}},
 Ok(r) if r.status()==reqwest::StatusCode::UNPROCESSABLE_ENTITY||r.status()==reqwest::StatusCode::CONFLICT=>{let q=dir.join("cuarentena");if let Err(e)=fs::create_dir_all(&q).and_then(|_|{let dest=q.join(p.file_name().ok_or_else(||fail("Nombre de muestra inválido"))?);if let Err(e)=fs::hard_link(&p,&dest){if e.kind()!=io::ErrorKind::AlreadyExists||fs::read(&p)?!=fs::read(&dest)?{return Err(e);}}fs::File::open(&q)?.sync_all()?;fs::remove_file(&p)}){eprintln!("Cuarentena: {e}");break;}eprintln!("Muestra rechazada {}: preservada en cuarentena para revisión",r.status());},
 Ok(r)=>{eprintln!("Servidor {}: conservando cola; comprobar credenciales/reloj",r.status());break;},Err(e)=>{eprintln!("Sin conexión: {e}");break;}
 } }},Err(e)=>eprintln!("Cola: {e}")};thread::sleep(Duration::from_secs(5));}
}
fn main()->R<()>{
 let sim=env::args().any(|a|a=="--simular");let node=setting("SIGMA_ID","SIGMA-01");if !ids().contains(&node){return Err(fail("SIGMA_ID debe ser SIGMA-01 a SIGMA-10").into());}
 let local_queue=env::args().any(|a|a=="--solo-cola");
 let url=setting("SIGMA_URL","http://127.0.0.1:8080/api/v1/mediciones");
 if !local_queue && !(url.starts_with("https://")||sim&&url.starts_with("http://127.0.0.1:")){return Err(fail("HTTPS obligatorio salvo simulación local").into());}
 let token=if local_queue{String::new()}else{env::var("SIGMA_TOKEN")?};if !local_queue && token.len()<32{return Err(fail("Token de al menos 32 caracteres").into());}
 let base=setting("SIGMA_COLA","cola");let dir=PathBuf::from(base).join(&node).join(if sim{"sim"}else{"real"});fs::create_dir_all(&dir)?;
 let secs=setting("INTERVALO","60").parse::<u64>()?;if secs<5||secs>3600||!sim&&secs!=60{return Err(fail("Intervalo real = 60 s; simulación 5–3600 s").into());}
 #[cfg(target_os="linux")] let mut sensors=sigma::sensors::Sensors::new(setting("I2C_BUS","/dev/i2c-0"),u16::from_str_radix(&setting("BME_ADDR","77"),16)?);
 #[cfg(not(target_os="linux"))] if !sim{return Err(fail("Sensores reales requieren Linux").into());}
 #[cfg(target_os="linux")] let calibration:Option<sigma::gas::Calibration>=if !sim&&node==sigma::PRO_NODE {
  match env::var("SIGMA_CALIBRATION") {Ok(path)=>Some(serde_json::from_str(&fs::read_to_string(path)?)?),Err(_)=>{eprintln!("PRO sin calibración: gases deshabilitados");None}}
 }else{None};
 #[cfg(target_os="linux")] let pro_adc=!sim&&node==sigma::PRO_NODE&&setting("SIGMA_PRO_ADC","0")=="1";
 let powered_at=Instant::now();let send_dir=dir.clone();if !local_queue{thread::spawn(move||upload(send_dir,url,token));}let mut n=0;
 loop{let start=Instant::now();let mut s=if sim{demo(node.clone(),n)}else{Sample{node:node.clone(),..Default::default()}};
 #[cfg(target_os="linux")] if !sim{sensors.read(&mut s);if pro_adc&&powered_at.elapsed()>=Duration::from_secs(86400){sigma::sensors::read_gases(&setting("I2C_BUS","/dev/i2c-0"),calibration.as_ref(),&mut s);}}
 s.ts=now();if valid(&s,s.ts){if let Err(e)=enqueue(&dir,&s){eprintln!("No se ha podido persistir muestra: {e}");}}else{eprintln!("Reloj o lectura no válida; muestra descartada");}n+=1;thread::sleep(Duration::from_secs(secs).saturating_sub(start.elapsed()));}
}
