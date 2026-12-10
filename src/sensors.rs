use crate::Sample;
use std::{fs::{File,OpenOptions},io::{self,Read,Write},os::fd::AsRawFd,os::raw::{c_int,c_ulong},thread,time::{Duration,Instant}};
type Result<T> = io::Result<T>;
fn error(s: &str) -> io::Error { io::Error::new(io::ErrorKind::InvalidData,s) }
fn ms(n:u64) { thread::sleep(Duration::from_millis(n)); }
extern "C" { fn ioctl(fd:c_int, request:c_ulong, ...) -> c_int; }
struct I2c(File);
impl I2c {
    fn open(path:&str, addr:u16) -> Result<Self> {
        let f=OpenOptions::new().read(true).write(true).open(path)?;
        // Linux I2C_SLAVE: dirección de 7 bits.
        if unsafe { ioctl(f.as_raw_fd(),0x0703,addr as c_ulong) } < 0 { return Err(io::Error::last_os_error()); }
        Ok(Self(f))
    }
    fn send(&mut self, data:&[u8]) -> Result<()> {
        if self.0.write(data)? != data.len() { return Err(error("escritura I2C incompleta")); } Ok(())
    }
    fn receive(&mut self, data:&mut [u8]) -> Result<()> {
        if self.0.read(data)? != data.len() { return Err(error("lectura I2C incompleta")); } Ok(())
    }
    fn reg(&mut self,r:u8,n:usize) -> Result<Vec<u8>> { self.send(&[r])?; let mut b=vec![0;n]; self.receive(&mut b)?; Ok(b) }
    fn cmd(&mut self,cmd:u16,arg:Option<u16>) -> Result<()> {
        let mut b=cmd.to_be_bytes().to_vec(); if let Some(a)=arg { let a=a.to_be_bytes(); b.extend_from_slice(&a); b.push(crc(&a)); } self.send(&b)
    }
    fn words(&mut self,cmd:u16,n:usize,delay:u64) -> Result<Vec<u16>> {
        self.cmd(cmd,None)?; ms(delay); let mut b=vec![0;n*3]; self.receive(&mut b)?; decode(&b)
    }
}
// CRC-8 Sensirion: polinomio 0x31, valor inicial 0xFF.
fn crc(data:&[u8]) -> u8 { let mut c=0xffu8; for &b in data { c^=b; for _ in 0..8 { c=if c&0x80!=0 {(c<<1)^0x31} else {c<<1}; } } c }
fn decode(b:&[u8]) -> Result<Vec<u16>> {
    if b.len()%3!=0 {return Err(error("longitud inválida"));}
    b.chunks_exact(3).map(|p| if crc(&p[..2])==p[2] {Ok(u16::from_be_bytes([p[0],p[1]]))} else {Err(error("CRC incorrecto"))}).collect()
}
fn finite(v:f64,lo:f64,hi:f64)->Option<f64>{ if v.is_finite() && v>=lo && v<=hi {Some(v)} else {None} }
fn pm(v:u16)->Option<f64>{ if v==0xffff {None} else {finite(v as f64/10.,0.,1000.)} }
fn gas(v:u16)->Option<f64>{ if v==0x7fff {None} else {finite(v as i16 as f64/10.,1.,500.)} }
// SCD41: NDIR fotoacústico. Comandos según interfaz SCD4x de Sensirion.
struct Scd(I2c);
impl Scd {
    fn new(path:&str,asc:bool)->Result<Self>{
        let mut d=I2c::open(path,0x62)?;
        d.cmd(0x3f86,None)?; ms(500); // detener medición periódica
        d.cmd(0x2416,Some(asc as u16))?; ms(5);
        d.cmd(0x21b1,None)?; ms(5); Ok(Self(d))
    }
    fn read(&mut self,pressure:Option<f64>)->Result<Option<f64>>{
        if let Some(p)=pressure.filter(|p|*p>=700.&&*p<=1200.) {
            d_pressure(&mut self.0,p)?;
        }
        if self.0.words(0xe4b8,1,5)?[0]&0x07ff==0{return Ok(None);}
        let w=self.0.words(0xec05,3,5)?;
        if w[0]==0{return Ok(None);}
        Ok(finite(w[0] as f64,1.,40000.))
    }
}
fn d_pressure(d:&mut I2c,p:f64)->Result<()>{d.cmd(0xe000,Some(p.round() as u16))?;ms(5);Ok(())}
struct Sen {dev:I2c,start:Instant}
impl Sen {
    fn new(path:&str)->Result<Self>{let mut d=I2c::open(path,0x69)?; d.cmd(0xD304,None)?; ms(200); d.cmd(0x0021,None)?; ms(50); Ok(Self{dev:d,start:Instant::now()})}
    fn read(&mut self,s:&mut Sample)->Result<()> {
        if self.dev.words(0x0202,1,20)?[0]&1==0 {return Ok(());}
        let w=self.dev.words(0x03c4,8,20)?;
        s.pm25=pm(w[1]); s.pm10=pm(w[3]);
        // Período conservador de estabilización de los índices de gas.
        if self.start.elapsed()>=Duration::from_secs(3600){s.voc=gas(w[6]);s.nox=gas(w[7]);}
        Ok(())
    }
}
// BME280: coeficientes individuales de fábrica; compensación en coma flotante.
struct Bme { dev:I2c, t:[f64;3], p:[f64;9], h:[f64;6] }
fn u16le(b:&[u8],i:usize)->f64 {u16::from_le_bytes([b[i],b[i+1]]) as f64}
fn i16le(b:&[u8],i:usize)->f64 {i16::from_le_bytes([b[i],b[i+1]]) as f64}
fn sign12(v:u16)->f64 { ((v<<4) as i16 >>4) as f64 }
fn adc20(b:&[u8])->f64 { (((b[0] as u32)<<12)|((b[1] as u32)<<4)|((b[2] as u32)>>4)) as f64 }
impl Bme {
    fn new(path:&str,addr:u16)->Result<Self>{
        let mut d=I2c::open(path,addr)?;
        if d.reg(0xd0,1)?[0]!=0x60 {return Err(error("no es un BME280"));}
        d.send(&[0xe0,0xb6])?; ms(20);
        if d.reg(0xf3,1)?[0]&1!=0 {return Err(error("BME280 aún inicializando"));}
        let a=d.reg(0x88,26)?; let b=d.reg(0xe1,7)?;
        let t=[u16le(&a,0),i16le(&a,2),i16le(&a,4)];
        let mut p=[0.;9];p[0]=u16le(&a,6);for i in 1..9 {p[i]=i16le(&a,6+i*2);}
        if p[0]==0. {return Err(error("calibración BME280 inválida"));}
        let h=[a[25] as f64,i16le(&b,0),b[2] as f64,sign12(((b[3] as u16)<<4)|(b[4] as u16&15)),sign12(((b[5] as u16)<<4)|((b[4] as u16)>>4)),b[6] as i8 as f64];
        d.send(&[0xf2,1])?;d.send(&[0xf4,0x24])?; // sobremuestreo x1, reposo
        Ok(Self{dev:d,t,p,h})
    }
    fn read(&mut self,s:&mut Sample)->Result<()> {
        self.dev.send(&[0xf4,0x25])?; ms(20); // modo forzado
        if self.dev.reg(0xf3,1)?[0]&8!=0 {return Err(error("BME280 ocupado"));}
        let b=self.dev.reg(0xf7,8)?;let ap=adc20(&b[..3]);let at=adc20(&b[3..6]);let ah=u16::from_be_bytes([b[6],b[7]]) as f64;
        if ap==524288.||at==524288.||ah==32768. {return Err(error("BME280 dato no disponible"));}
        let [t1,t2,t3]=self.t;let [p1,p2,p3,p4,p5,p6,p7,p8,p9]=self.p;let [h1,h2,h3,h4,h5,h6]=self.h;
        let x=at/16384.-t1/1024.;let y=at/131072.-t1/8192.;let tf=x*t2+y*y*t3;
        let mut v1=tf/2.-64000.;let mut v2=v1*v1*p6/32768.;v2+=v1*p5*2.;v2=v2/4.+p4*65536.;
        v1=(p3*v1*v1/524288.+p2*v1)/524288.;v1=(1.+v1/32768.)*p1;
        if v1.abs()<1e-12 {return Err(error("compensación presión inválida"));}
        let mut p=1048576.-ap;p=(p-v2/4096.)*6250./v1;p+=(p9*p*p/2147483648.+p*p8/32768.+p7)/16.;
        let mut h=tf-76800.;h=(ah-(h4*64.+h5/16384.*h))*(h2/65536.*(1.+h6/67108864.*h*(1.+h3/67108864.*h)));h*=1.-h1*h/524288.;
        s.temp=finite(tf/5120.,-40.,85.);s.press=finite(p/100.,300.,1100.);s.rh=finite(h.clamp(0.,100.),0.,100.);Ok(())
    }
}
fn get_sensor<T>(slot:&mut Option<T>,init:impl FnOnce()->Result<T>,read:impl FnOnce(&mut T)->Result<()>,name:&str){
    if slot.is_none(){match init(){Ok(x)=>*slot=Some(x),Err(e)=>{eprintln!("{name}: {e}");return;}}}
    if let Some(x)=slot.as_mut(){if let Err(e)=read(x){eprintln!("{name}: {e}; se reintentará");*slot=None;}}
}

// ADS1115: single-shot, AINx vs GND, ±4.096 V, 128 SPS. Inputs MUST stay within VDD.
fn adc_read(path:&str,addr:u16)->Result<[f64;4]>{
 let mut d=I2c::open(path,addr)?;let mut values=[0.;4];
 for (i,v) in values.iter_mut().enumerate(){
  let cfg=0x8000u16|((4+i as u16)<<12)|0x0200|0x0100|0x0080|0x0003;
  let b=cfg.to_be_bytes();d.send(&[1,b[0],b[1]])?;ms(12);
  let status=d.reg(1,2)?;if status[0]&0x80==0{return Err(error("ADS1115 conversion timeout"));}
  let raw=d.reg(0,2)?;*v=i16::from_be_bytes([raw[0],raw[1]]) as f64*4.096/32768.;
  if !(0.0..=3.2).contains(v){return Err(error("ADS1115 fuera de rango validado"));}
 }Ok(values)
}
pub fn read_gases(bus:&str,cal:Option<&crate::gas::Calibration>,s:&mut Sample){
 let result=(||->Result<[f64;8]>{let a=adc_read(bus,0x48)?;let b=adc_read(bus,0x49)?;Ok([a[0],a[1],a[2],a[3],b[0],b[1],b[2],b[3]])})();
 match result {Ok(raw)=>{s.gas_raw_v=Some(raw);if let Some(c)=cal{c.calculate(raw,s,crate::now());}},Err(e)=>eprintln!("ADS1115: {e}")}
}
pub struct Sensors { scd:Option<Scd>,sen:Option<Sen>,bme:Option<Bme>,bus:String,addr:u16 }
impl Sensors {
 pub fn new(bus:String,addr:u16)->Self{Self{scd:None,sen:None,bme:None,bus,addr}}
 pub fn read(&mut self,s:&mut Sample){
 let bus=&self.bus; let addr=self.addr;
 get_sensor(&mut self.bme,||Bme::new(bus,addr),|d|d.read(s),"BME280");
 let pressure=s.press;
 get_sensor(&mut self.scd,||Scd::new(bus,false),|d|{s.co2=d.read(pressure)?;Ok(())},"SCD41");
 get_sensor(&mut self.sen,||Sen::new(bus),|d|d.read(s),"SEN55");
 // Filtro conservador por meteorología externa: no sustituye la detección de condensación.
 if !s.temp.is_some_and(|t|(-10.0_f64..=60.0).contains(&t)) || !s.rh.is_some_and(|h|h<=90.) {s.co2=None;}
 if !s.temp.is_some_and(|t|(-10.0_f64..=50.0).contains(&t)) || !s.rh.is_some_and(|h|h<=90.){s.pm25=None;s.pm10=None;s.voc=None;s.nox=None;}

 }
}
#[cfg(test)] mod tests{use super::*; #[test]fn crc_known(){assert_eq!(crc(&[0xbe,0xef]),0x92);assert!(decode(&[0xbe,0xef,0]).is_err());} #[test]fn missing(){assert_eq!(pm(0xffff),None);assert_eq!(gas(0x7fff),None);assert_eq!(sign12(0xfff),-1.);}}
