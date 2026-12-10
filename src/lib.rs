use serde::{Deserialize,Serialize};
use std::time::{SystemTime,UNIX_EPOCH};
#[cfg(target_os="linux")] pub mod sensors;
pub mod gas;
#[derive(Debug,Clone,Default,PartialEq,Serialize,Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Sample {
 pub node:String, pub ts:u64, pub sim:bool,
 pub co2:Option<f64>,pub pm25:Option<f64>,pub pm10:Option<f64>,pub voc:Option<f64>,pub nox:Option<f64>,pub temp:Option<f64>,pub rh:Option<f64>,pub press:Option<f64>,
 pub no2:Option<f64>,pub o3:Option<f64>,pub co:Option<f64>,pub so2:Option<f64>,pub calibration_id:Option<String>,pub gas_raw_v:Option<[f64;8]>,
}
pub const PRO_NODE:&str="SIGMA-10";
pub fn now()->u64{SystemTime::now().duration_since(UNIX_EPOCH).unwrap_or_default().as_secs()}
pub fn ids()->Vec<String>{(1..=10).map(|i|format!("SIGMA-{i:02}")).collect()}
pub fn valid(s:&Sample,at:u64)->bool {
 let has_gas=[s.no2,s.o3,s.co,s.so2].iter().any(Option::is_some);
 ids().contains(&s.node) && s.ts>=1_700_000_000 && s.ts<=at.saturating_add(120) &&
 (s.gas_raw_v.as_ref().map_or(true,|v|s.node==PRO_NODE&&!s.sim&&v.iter().all(|x|x.is_finite()&&(0.0..=3.2).contains(x)))) &&
 (!has_gas || (s.node==PRO_NODE && s.calibration_id.as_ref().is_some_and(|id|!id.is_empty()&&id.len()<=100))) &&
 [(s.co2,0.,40000.),(s.pm25,0.,1000.),(s.pm10,0.,1000.),(s.voc,1.,500.),(s.nox,1.,500.),(s.temp,-40.,85.),(s.rh,0.,100.),(s.press,300.,1100.),(s.no2,0.,50000.),(s.o3,0.,50000.),(s.so2,0.,50000.),(s.co,0.,1200.)].iter().all(|(v,l,h)|v.map_or(true,|x|x.is_finite()&&x>=*l&&x<=*h))
}
pub fn demo(node:String,n:u64)->Sample{let k=node.get(6..).and_then(|v|v.parse::<f64>().ok()).unwrap_or(1.);let w=(n as f64/8.+k).sin();let pro=node==PRO_NODE;Sample{node,ts:now(),sim:true,co2:Some(430.+20.*w+k),pm25:Some(9.+4.*w+k),pm10:Some(21.+8.*w+k),voc:Some(100.+18.*w),nox:Some(5.+2.*w),temp:Some(16.+2.*w),rh:Some(60.-5.*w),press:Some(960.+w),no2:pro.then_some(20.+5.*w),o3:pro.then_some(65.+8.*w),so2:pro.then_some(8.+w),co:pro.then_some(0.5+0.1*w),calibration_id:pro.then(||"DEMO-NO-REAL".into()),gas_raw_v:None}}
#[cfg(test)]mod tests{use super::*;#[test]fn validity(){let mut s=demo("SIGMA-01".into(),0);assert!(valid(&s,now()));s.pm25=Some(-1.);assert!(!valid(&s,now()));s.pm25=None;assert!(valid(&s,now()));s.no2=Some(20.);assert!(!valid(&s,now()));s.node=PRO_NODE.into();s.calibration_id=Some("test".into());assert!(valid(&s,now()));s.co=Some(f64::NAN);assert!(!valid(&s,now()));}#[test]fn demo_pro_only(){assert!(demo(PRO_NODE.into(),0).no2.is_some());assert!(demo("SIGMA-01".into(),0).no2.is_none());}}
