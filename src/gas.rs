//! Modelo experimental: solo permite publicar gases tras calibración de campo documentada.
//! Los coeficientes NO son universales ni se proporcionan valores ficticios para producción.
use serde::Deserialize;
#[derive(Debug,Deserialize)]#[serde(deny_unknown_fields)]
pub struct Channel {pub intercept:f64,pub we:f64,pub ae:f64,pub temp:f64,pub rh:f64,pub min_ppb:f64,pub max_ppb:f64}
impl Channel {
 fn valid(&self)->bool { [self.intercept,self.we,self.ae,self.temp,self.rh,self.min_ppb,self.max_ppb].iter().all(|x|x.is_finite()) && self.we!=0. && self.min_ppb>=0. && self.max_ppb>self.min_ppb }
 fn predict(&self,we:f64,ae:f64,t:f64,rh:f64)->Option<f64>{let p=self.intercept+self.we*we+self.ae*ae+self.temp*t+self.rh*rh;(p.is_finite()&&p>=self.min_ppb&&p<=self.max_ppb).then_some(p)}
}
#[derive(Debug,Deserialize)]#[serde(deny_unknown_fields)]
pub struct Calibration {pub id:String,pub node:String,pub valid_from:u64,pub valid_until:u64,pub min_temp:f64,pub max_temp:f64,pub min_rh:f64,pub max_rh:f64,pub no2:Channel,pub ox:Channel,pub co:Channel,pub so2:Channel}
impl Calibration {
 pub fn valid(&self,at:u64)->bool {self.node==crate::PRO_NODE&&!self.id.trim().is_empty()&&self.id.len()<=100&&!self.id.starts_with("DEMO")&&self.valid_from<=at&&at<self.valid_until&&self.min_temp>=-10.&&self.max_temp<=50.&&self.min_temp<self.max_temp&&self.min_rh>=0.&&self.max_rh<=90.&&self.min_rh<self.max_rh&&[&self.no2,&self.ox,&self.co,&self.so2].iter().all(|c|c.valid())}
 pub fn calculate(&self,raw:[f64;8],s:&mut crate::Sample,at:u64){
  if !self.valid(at)||s.node!=self.node||s.sim||raw.iter().any(|v|!v.is_finite()||*v<0.||*v>3.2){return;}
  let (Some(t),Some(h))=(s.temp,s.rh) else{return;};if !(self.min_temp..=self.max_temp).contains(&t)||!(self.min_rh..=self.max_rh).contains(&h){return;}
  let n=self.no2.predict(raw[0],raw[1],t,h);let ox=self.ox.predict(raw[2],raw[3],t,h);
  s.no2=n.map(|p|mass(p,46.0055));
  s.o3=ox.zip(n).and_then(|(a,b)|{let p=a-b;(p>=0.&&p.is_finite()).then_some(mass(p,47.9982))});
  s.co=self.co.predict(raw[4],raw[5],t,h).map(|p|mass(p,28.0101)/1000.);
  s.so2=self.so2.predict(raw[6],raw[7],t,h).map(|p|mass(p,64.066));
  if [s.no2,s.o3,s.co,s.so2].iter().any(Option::is_some){s.calibration_id=Some(self.id.clone());}
 }
}
// ppb -> µg/m³, referencia explícita 293.15 K y 101325 Pa. CO se divide entre 1000 para mg/m³.
pub fn mass(ppb:f64,molar_mass:f64)->f64{ppb*molar_mass*101325./(8.314462618*293.15)*0.001}
#[cfg(test)] mod tests{use super::*;#[test]fn conversion(){assert!((mass(1000.,28.0101)/1000.-1.164).abs()<0.01);assert!((mass(10.,46.0055)-19.12).abs()<0.1);}#[test]fn outside_range(){let c=Channel{intercept:0.,we:10.,ae:0.,temp:0.,rh:0.,min_ppb:0.,max_ppb:20.};assert_eq!(c.predict(1.,0.,20.,50.),Some(10.));assert_eq!(c.predict(3.,0.,20.,50.),None);}}
