# SIGMA · Calidad del aire en colegios

SIGMA es una propuesta para medir la calidad del aire exterior en **10 colegios de Logroño**. Cada estación tendrá sus propios sensores, energía solar y conexión Wi-Fi. Los datos se enviarán cada minuto a un servidor municipal.

| Objetivo | Valor |
|---|---|
| Estaciones | 10 Pro idénticas (SIGMA-01 a SIGMA-10) |
| Presupuesto máximo, IVA incluido | 12.000 € |
| Coste provisional | 11.260,51 € |
| Margen provisional | 739,49 € |
| Software | Rust · Ubuntu Server 26.04 LTS |

> **Estado del proyecto:** el diseño de compra propuesto usa ESP32-C6 y sensores SPEC. El código publicado es v0.4, para Linux/Olimex A64 y Alphasense; solo SIGMA-10 simula los gases adicionales. El nuevo firmware, las calibraciones individuales y el prototipo están pendientes. Los presupuestos antiguos del repositorio no corresponden a este nuevo diseño.

## 1. Qué mide cada estación

| Medición | Sensor propuesto | Unidad |
|---|---|---|
| CO₂ | Sensirion SCD41 | ppm |
| NO₂ | SPEC 110-507 | µg/m³ |
| O₃ (ozono) | SPEC 110-406 | µg/m³ |
| SO₂ | SPEC 110-601 | µg/m³ |
| CO | SPEC 110-102 | mg/m³ |
| PM2.5 y PM10 | Sensirion SEN55 | µg/m³ |
| COV y NOx | Sensirion SEN55 | Índices |
| Temperatura, humedad y presión | BME280 | °C, %, hPa |

Todas las estaciones tendrán las mismas variables, pero **cada una medirá sus propios valores**. Un dato ausente se representa como `null`, no como cero. Los índices NOx y COV no son concentraciones de NO₂ ni de gases individuales. OX era el sensor de oxidantes NO₂+O₃ del diseño anterior; la respuesta cruzada del SPEC de ozono debe comprobarse.

## 2. Componentes y enlaces de compra

Los precios son los de la consulta anterior (IVA español incluido o calculado al 21 %). No son cotizaciones cerradas ni se ha comprobado nuevamente el stock. Las tiendas muestran precios públicos sin exigir cuenta profesional para consultarlos; el pago no se ha verificado. Confirmar referencias, cantidades, IVA y portes antes de comprar.

### Sensores y electrónica

| Producto | Cantidad total | €/ud. | Total € | Tienda |
|---|---:|---:|---:|---|
| Sensirion SCD41, Adafruit 5190 | 10 | 53,65 | 536,50 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/5190/15194670) |
| SPEC NO₂ 110-507 | 10 | 21,48 | 214,80 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-507/7689225) |
| SPEC O₃ 110-406 | 10 | 21,25 | 212,50 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-406/7689223) |
| SPEC CO 110-102 | 10 | 21,25 | 212,50 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-102/6136363) |
| SPEC SO₂ 110-601 | 10 | 21,25 | 212,50 | [DigiKey, catálogo: buscar 110-601](https://www.digikey.es/es/products/filter/sensores-de-gas/530?s=N4IgjCBcoLQCxVAYygMwIYBsDOBTANCAG4B2aWehA9lANogCcArAEwsDMIAuoQA4AuUECAC+YoA) |
| Sensirion SEN55-SDN-T | 10 | 32,17 | 321,70 | [DigiKey](https://www.digikey.es/es/products/detail/sensirion-ag/SEN55-SDN-T/16342756) |
| BME280 Adafruit 2652 | 10 | 16,06 | 160,60 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/2652/5604372) |
| Olimex ESP32-C6-DevKit-Lipo | 10 | 10,83 | 108,30 | [Olimex](https://www.olimex.com/Products/IoT/ESP32-C6/ESP32-C6-DevKit-Lipo/) |
| Texas Instruments LMP91000 | 40 | 5,07 | 202,80 | [DigiKey](https://www.digikey.es/es/products/detail/texas-instruments/LMP91000SDX-NOPB/2514655) |
| ADS1115 Adafruit 1085 | 10 | 16,06 | 160,60 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/1085/5761229) |
| PCB, montaje y accesorios (estimación) | 10 | 70,00 | 700,00 | Pendiente de oferta |
| **Subtotal** | | | **3.042,80** | |

Cada nodo necesita un ejemplar de cada sensor y controlador, salvo el LMP91000 (cuatro por nodo). Los SPEC requieren electrónica de acondicionamiento: un LMP91000 por gas, selección MENB o multiplexor I²C y un ADS1115 para cuatro señales. La PCB debe diseñarse y validarse; los sensores no son módulos digitales calibrados. Fichas: [LMP91000](https://www.ti.com/product/LMP91000) y [ADS1115](https://www.ti.com/product/ADS1115).

### Alimentación, montaje y servidor

| Producto | Cantidad total | €/ud. | Total € | Tienda |
|---|---:|---:|---:|---|
| Panel solar monocristalino 100 W | 10 | 59,90 | 599,00 | [Baterías Online](https://bateriasonline.com/es/placas-solar/panel-solar-monocristalino-100w.html) |
| Batería ECO-WORTHY LiFePO4 12,8 V 30 Ah | 10 | 99,99 | 999,90 | [ECO-WORTHY](https://es.eco-worthy.com/products/bateria-litio-lifepo4-12v-30ah) — agotada en la consulta anterior |
| Victron SmartSolar MPPT 75/15 | 10 | 57,60 | 576,00 | [Electricieza](https://tienda.electricieza.es/tienda/smartsolar-mppt-75-15/) |
| Convertidor DC/DC 5 V 3 A | 10 | 9,61 | 96,10 | [Mauser](https://mauser.es/035-0414/conversor-12vdc-5vdc-3a-15w-com-ficha-dc-5-5x2-1mm) |
| Armario Fematel IP65 | 10 | 63,16 | 631,60 | [MediaLectro](https://medialectro.es/material-de-electricidad/cajas-y-tapaderas-fematel/cajas-y-armarios-estancos/2506-armario-estanco-abs-ip65-400x300x200mm.html) |
| Soportes, garita, cables y protecciones (estimación) | 10 lotes | 112,90 | 1.129,00 | Pendiente de oferta |
| Dell PowerEdge T430 reacondicionado (32 GB, 2 SSD 1 TB, RAID) | 1 | 1.332,21 | 1.332,21 | [ComprarOrdenador](https://www.comprarordenador.com/go9/IDPRODKITSERVER/77353FREEDOS/servidor-dell-t430-e5-2673v3-xeon32gb-ssd-2tb2x1tb) |
| SAI Salicru SPS 2000 ONE BL | 1 | 183,99 | 183,99 | [PcComponentes](https://www.pccomponentes.com/salicru-sps-2000-one-bl-sai-linea-interactiva-con-4-salidas-schuko-2000va-1200w) |
| WD Elements 2 TB, copia externa | 1 | 129,41 | 129,41 | [PcComponentes, catálogo](https://www.pccomponentes.com/marcas/western-digital/discos-duros/2tb) |

Accesorios incluidos en la estimación agrupada: [garita TFA](https://www.tiendafotovoltaica.es/epages/61359426.mobile/es_ES/%3BClassicView%3D1?ObjectPath=%2FShops%2F61359426%2FProducts%2F%2298.1114.02+garita+TFA%22), [soporte solar inclinable](https://www.tiendafotovoltaica.es/Soporte-de-panel-solar-inclinable-10-a-60), [cable MC4](https://mauser.es/019-1162/cable-de-energia-solar-4mm-con-conector-mc4-y-terminal-rojo-negro-2x5m), [cable SEN5X](https://www.digikey.es/es/products/detail/sensirion-ag/SEN5X-JUMPER-6-PIN-JST-GHR-06V-S-CABLE-SET/20507225), [fusibles](https://mauser.es/electronica/fusibles-y-accesorios). Faltan definir mástil, anclajes, prensaestopas y protección de muestreo y batería. No están cotizados individualmente.

## 3. Presupuesto completo

| Partida | Total € |
|---|---:|
| Sensores de 10 nodos | 1.871,10 |
| Control, AFE y ADC | 471,70 |
| PCB y accesorios (estimación) | 700,00 |
| Alimentación solar | 2.271,00 |
| Carcasas, soportes, cableado y protecciones | 1.760,60 |
| Servidor, SAI y backup | 1.645,61 |
| Instalación (estimación) | 1.000,00 |
| Calibración (estimación) | 1.000,00 |
| Transporte e imprevistos (estimación) | 540,50 |
| **Total provisional** | **11.260,51** |
| **Margen hasta 12.000 €** | **739,49** |

El total incluye los diez nodos, servidor, SAI, copia de seguridad, instalación, calibración, transporte e imprevistos. La batería figura agotada en la consulta anterior. El coste de la PCB y de la calibración de 40 celdas puede variar. **No se ha demostrado aún que el proyecto completo pueda comprarse por menos de 12.000 €.**

## 4. Cómo funciona

```text
Sensores → ESP32-C6 (Rust) → Wi-Fi / HTTPS
                                  ↓
                     Servidor municipal Ubuntu
                                  ↓
                       Rust / Axum / SQLite
                                  ↓
                          Panel de los colegios
```

Cada nodo tendrá una credencial propia y una cola local para guardar muestras cuando falle la red. El diseño prevé recuperar la comunicación sin duplicar registros. El servidor conserva los datos y muestra lecturas recientes y medias. Los modos real y simulado deben permanecer separados. No publicar credenciales ni abrir el puerto interno a Internet.

**Energía y exterior:** panel de 100 W, batería LiFePO4 de 30 Ah, caja IP65 para electrónica y toma de aire a unos 1,5 m. Con 1,5 horas solares pico y un rendimiento supuesto del 65 %, se estiman 97,5 Wh/día; a 4 W de consumo medio, 3,2 días teóricos sin sol. El margen diario es solo 1,5 Wh. Validar consumo, sombras, frío, protección de carga bajo cero y montaje seguro. La estación completa no está certificada IP65.

## 5. Probar el código actual en Ubuntu Server 26.04

No necesitas sensores para ejecutar la simulación.

**Instala Git y las dependencias:**

```bash
sudo apt update
sudo apt install -y git build-essential pkg-config curl python3 nodejs ca-certificates
git clone https://github.com/RiveMaster/SIGMA-Rust.git
cd SIGMA-Rust
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source "$HOME/.cargo/env"
```

**Compila y ejecuta:**

```bash
cargo test --all-targets
cargo build --release
test -f tokens.json || python3 deploy/generar_tokens.py
python3 deploy/demo.py
```

Abre `http://localhost:8080`. Si accedes desde otro ordenador, ejecuta allí:

```bash
ssh -L 8080:127.0.0.1:8080 usuario@IP_SERVIDOR
```

Usa Ctrl+C para detener la demo. Para actualizar el repositorio:

```bash
git pull --ff-only origin master
cargo build --release
```

No regeneres los tokens existentes. Recuerda que la demo publicada todavía no simula los cuatro gases adicionales en todos los nodos.

## 6. Referencias de calidad del aire (OMS 2021)

| Contaminante | Referencia | Media |
|---|---:|---|
| PM2.5 | 15 µg/m³ | 24 h |
| PM10 | 45 µg/m³ | 24 h |
| NO₂ | 25 µg/m³ | 24 h |
| O₃ | 100 µg/m³ | 8 h |
| SO₂ | 40 µg/m³ | 24 h |
| CO | 4 mg/m³ | 24 h |

Referencias anuales: PM2.5 5, PM10 15 y NO₂ 10 µg/m³; ozono en temporada máxima: 60 µg/m³. Las medias cortas tienen condiciones estadísticas; el código actual utiliza una cobertura mínima del 75 % de minutos válidos y no calcula aún las referencias anuales o estacionales. No comparar una lectura instantánea con estas guías ni afirmar que el aire es seguro por estar por debajo de ellas. SIGMA no es una estación oficial ni una alarma sanitaria.

Fuentes: [OMS](https://www.who.int/es/news-room/fact-sheets/detail/ambient-%28outdoor%29-air-quality-and-health) · [Tabla de guías OMS](https://www.ncbi.nlm.nih.gov/books/NBK574582/table/fm-ch1.tab1/) · [BOE: RD 102/2011](https://www.boe.es/eli/es/rd/2011/01/28/102/con) · [Red oficial de La Rioja](https://www.larioja.org/medio-ambiente/es/atmosfera/calidad-aire/estaciones-medicion) · [PVGIS](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en).

## 7. Qué falta antes de fabricar los diez nodos

1. Diseñar y ensayar la PCB de cuatro canales y adaptar el código a Rust embebido en ESP32-C6. El modelo Alphasense de ocho tensiones no se puede reutilizar directamente.
2. Habilitar todos los gases en los diez nodos, con calibración individual, pruebas de fallos y separación entre mediciones reales y simuladas.
3. Calibrar un prototipo con instrumentos de referencia: sensibilidad, interferencias, ruido, deriva, humedad e incertidumbre. La resolución del SPEC de NO₂ puede ser insuficiente cerca de 13 ppb (guía diaria OMS).
4. Medir autonomía solar, validar el montaje y obtener precios completos, stock y costes de calibración. Confirmar que el servidor reacondicionado se admite y tiene soporte adecuado.
5. Actualizar firmware, CSV y Excel. Replicar solo cuando el prototipo y el presupuesto estén validados.

## 8. Documentación técnica

- [Código Rust](src/) y [scripts de instalación y pruebas](deploy/).
- [Auditoría del software v0.4](AUDITORIA.md) y [esquema de calibración anterior](calibration.schema.md).
- [README técnico histórico completo](https://github.com/RiveMaster/SIGMA-Rust/blob/1170fb1d8c6ef1f75a6dbcf133ac25048a35f39d/README.md): instrucciones detalladas de Linux/A64, API, almacenamiento, calibración Alphasense y referencias del diseño antiguo.
- [Presupuesto CSV anterior](presupuesto.csv) y [Excel anterior](presupuestos/SIGMA_Componentes_Precios_Links.xlsx): **archivos históricos**, no corresponden a la lista de compra actual.

Licencia del código: [MIT](LICENSE).
