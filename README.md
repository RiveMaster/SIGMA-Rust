# SIGMA · Red municipal de calidad ambiental escolar

## Propuesta vigente de hardware: diez estaciones Pro idénticas (10/12/2026)

**Objetivo:** diez colegios, todos con los mismos tipos de mediciones independientes, una muestra por minuto, servidor municipal con Ubuntu Server 26.04 LTS, software en Rust y presupuesto máximo de **12.000 € IVA incluido para todo el proyecto**. No se trata de copiar las lecturas de SIGMA-10 al resto de estaciones.

**Estado:** propuesta de adquisición y prototipo pendiente de validar. El código publicado sigue siendo v0.4 (Linux/Olimex A64 y piloto Alphasense SIGMA-10); la versión v0.5 auditada en ZIP aún no está publicada. Este README documenta el nuevo diseño ESP32-C6/SPEC, no implica que el firmware nuevo esté implementado ni que se haya demostrado su precisión o coste final. Las secciones de v0.2/v0.4 al final son documentación histórica del código existente, no la lista de compra vigente. Los CSV y Excel antiguos también corresponden al diseño previo.

### Qué medirán las diez estaciones

| Parámetro | Sensor propuesto | Unidad |
|---|---|---|
| CO₂ | Sensirion SCD41 (Adafruit 5190) | ppm |
| NO₂ | SPEC 110-507 | µg/m³ |
| O₃ | SPEC 110-406 | µg/m³ |
| SO₂ | SPEC 110-601 | µg/m³ |
| CO | SPEC 110-102 | mg/m³ |
| PM2.5 / PM10 | Sensirion SEN55 | µg/m³ |
| COV / NOx | Sensirion SEN55 | índices sin unidad |
| Temperatura / humedad / presión | BME280 | °C / % / hPa |

OX no es un séptimo contaminante independiente de la OMS: el OX-B431 de Alphasense responde a oxidantes NO₂+O₃. En este rediseño el SPEC 110-406 es un candidato específico para O₃; debe evaluarse la sensibilidad cruzada a NO₂ y otros gases según ficha técnica y ensayos. No trasladar sin validación la resta OX−NO₂ del código anterior. Los índices NOx y COV no son concentraciones de NO₂ ni de COV individuales.

### Lista de compra — sensores y electrónica (10 estaciones)

Importes de referencia del presupuesto anterior, con IVA español incluido o calculado al 21 %. Los enlaces permiten consultar precios públicos sin cuenta profesional; no se ha verificado el proceso de pago, todos los portes ni la disponibilidad de diez unidades. No son ofertas vinculantes. Verificar el carrito, descuentos y referencias antes de comprar.

| Producto / referencia | Uds./nodo | Uds. total | €/ud. | Total € | Compra / consulta |
|---|---:|---:|---:|---:|---|
| Sensirion SCD41, Adafruit 5190 | 1 | 10 | 53,65 | 536,50 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/5190/15194670) |
| SPEC NO₂ 110-507 | 1 | 10 | 21,48 | 214,80 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-507/7689225) |
| SPEC O₃ 110-406 | 1 | 10 | 21,25 | 212,50 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-406/7689223) |
| SPEC CO 110-102 | 1 | 10 | 21,25 | 212,50 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-102/6136363) |
| SPEC SO₂ 110-601 | 1 | 10 | 21,25 | 212,50 | [DigiKey, catálogo: buscar 110-601](https://www.digikey.es/es/products/filter/sensores-de-gas/530?s=N4IgjCBcoLQCxVAYygMwIYBsDOBTANCAG4B2aWehA9lANogCcArAEwsDMIAuoQA4AuUECAC+YoA) |
| Sensirion SEN55-SDN-T | 1 | 10 | 32,17 | 321,70 | [DigiKey](https://www.digikey.es/es/products/detail/sensirion-ag/SEN55-SDN-T/16342756) |
| BME280 Adafruit 2652 | 1 | 10 | 16,06 | 160,60 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/2652/5604372) |
| Olimex ESP32-C6-DevKit-Lipo | 1 | 10 | 10,83 | 108,30 | [Olimex](https://www.olimex.com/Products/IoT/ESP32-C6/ESP32-C6-DevKit-Lipo/) |
| Texas Instruments LMP91000 | 4 | 40 | 5,07 | 202,80 | [DigiKey](https://www.digikey.es/es/products/detail/texas-instruments/LMP91000SDX-NOPB/2514655) |
| ADS1115 Adafruit 1085 | 1 | 10 | 16,06 | 160,60 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/1085/5761229) |
| PCB, montaje, multiplexación I²C o MENB, referencia analógica, pasivos, almacenamiento y accesorios | 1 lote | 10 | 70,00 | 700,00 | Estimación; diseño y fabricación pendientes |
| **Subtotal** | | | | **3.042,80** | |

Desglose: sensores 187,11 €/nodo, control y AFE/ADC 47,17 €/nodo, PCB y accesorios 70 €/nodo. Los SPEC son celdas amperométricas, no módulos digitales calibrados. Se propone un LMP91000 por gas, con selección de interfaz mediante MENB individual o multiplexor I²C (dirección fija compartida; mantener polarización de cada celda según especificaciones). ADS1115: cuatro entradas analógicas para las cuatro salidas del AFE. Confirmar polarización, ganancia, referencia, offset, ruido, deriva, rango dinámico, compatibilidad de alimentación y resolución efectiva; la selección de 16 bits no demuestra resolución ambiental. Ver [LMP91000](https://www.ti.com/product/LMP91000), [ADS1115](https://www.ti.com/product/ADS1115). El esquema eléctrico y PCB definitivos aún no existen.

### Alimentación, montaje y servidor

| Producto / partida | Cantidad | €/ud. | Total € | Compra / consulta |
|---|---:|---:|---:|---|
| Panel solar monocristalino 100 W | 10 | 59,90 | 599,00 | [Baterías Online](https://bateriasonline.com/es/placas-solar/panel-solar-monocristalino-100w.html) |
| Batería ECO-WORTHY LiFePO4 12,8 V 30 Ah | 10 | 99,99 | 999,90 | [ECO-WORTHY](https://es.eco-worthy.com/products/bateria-litio-lifepo4-12v-30ah) — agotada en consulta previa; protección de carga en frío pendiente |
| Victron SmartSolar MPPT 75/15 | 10 | 57,60 | 576,00 | [Electricieza](https://tienda.electricieza.es/tienda/smartsolar-mppt-75-15/) |
| Convertidor DC/DC 5 V 3 A | 10 | 9,61 | 96,10 | [Mauser](https://mauser.es/035-0414/conversor-12vdc-5vdc-3a-15w-com-ficha-dc-5-5x2-1mm) |
| Armario Fematel IP65 | 10 | 63,16 | 631,60 | [MediaLectro](https://medialectro.es/material-de-electricidad/cajas-y-tapaderas-fematel/cajas-y-armarios-estancos/2506-armario-estanco-abs-ip65-400x300x200mm.html) |
| Soportes, garita, cableado, protección y montaje mecánico | 10 lotes | 112,90 | 1.129,00 | Estimación agrupada; enlaces orientativos abajo |
| Dell PowerEdge T430 reacondicionado (32 GB, 2 SSD 1 TB, RAID) | 1 | 1.332,21 | 1.332,21 | [ComprarOrdenador](https://www.comprarordenador.com/go9/IDPRODKITSERVER/77353FREEDOS/servidor-dell-t430-e5-2673v3-xeon32gb-ssd-2tb2x1tb) |
| SAI Salicru SPS 2000 ONE BL | 1 | 183,99 | 183,99 | [PcComponentes](https://www.pccomponentes.com/salicru-sps-2000-one-bl-sai-linea-interactiva-con-4-salidas-schuko-2000va-1200w) |
| WD Elements 2 TB, copia externa | 1 | 129,41 | 129,41 | [PcComponentes, catálogo](https://www.pccomponentes.com/marcas/western-digital/discos-duros/2tb) |

Accesorios que deben quedar dentro de la partida agrupada: [garita TFA](https://www.tiendafotovoltaica.es/epages/61359426.mobile/es_ES/%3BClassicView%3D1?ObjectPath=%2FShops%2F61359426%2FProducts%2F%2298.1114.02+garita+TFA%22), [soporte solar inclinable](https://www.tiendafotovoltaica.es/Soporte-de-panel-solar-inclinable-10-a-60), [cable MC4](https://mauser.es/019-1162/cable-de-energia-solar-4mm-con-conector-mc4-y-terminal-rojo-negro-2x5m), [cable SEN5X](https://www.digikey.es/es/products/detail/sensirion-ag/SEN5X-JUMPER-6-PIN-JST-GHR-06V-S-CABLE-SET/20507225), [fusibles](https://mauser.es/electronica/fusibles-y-accesorios). Mástil, anclajes, prensaestopas, protección de entrada/salida de aire y compartimento de batería por definir. La partida agrupada no es una cotización de todos ellos.

### Presupuesto provisional integral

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

El límite es de 12.000 € IVA incluido, no un presupuesto por nodo. Las partidas sin cotización deben verificarse con el margen disponible. La batería está pendiente de alternativa disponible; la calibración de 40 celdas y la fabricación electrónica pueden superar los importes asignados. No afirmar cumplimiento presupuestario definitivo sin ofertas completas. No aprobar compras masivas sin prototipo validado.

### Arquitectura y alimentación

- Diez nodos SIGMA-01 a SIGMA-10 con sensores propios, ESP32-C6 Wi-Fi y firmware Rust embebido (por desarrollar). I²C a 3,3 V para lógica, SEN55 a 5 V conforme a su ficha; comprobar pinout, pull-ups, compatibilidad eléctrica y convertidores. Almacenamiento persistente y cola offline, RTC/NTP, HTTPS y credencial individual. No publicar secretos.
- Servidor municipal Ubuntu Server 26.04 LTS, Rust/Axum, SQLite, HTTPS, panel web, copias independientes. Confirmar admisión del servidor reacondicionado, RAID 1, firmware, soporte y consumo. La API y panel v0.4 existen; el registro de calibraciones debe pasar de un único ID global a una autorización individual por nodo. Las diez tarjetas deben tener las mismas variables con valores independientes; ausencia de lectura = null, nunca cero ni copia del nodo 10.
- Consumo objetivo para panel 100 Wp con 1,5 HSP y eficiencia supuesta 65 %: 97,5 Wh/día, equilibrio a 4,06 W medios. Batería 30 Ah × 12,8 V × 80 % = 307,2 Wh utilizables teóricos; a 4 W, 3,2 días sin sol. Margen energético a 4 W: 1,5 Wh/día, insuficiente para afirmar autonomía invernal. Medir potencia real, dimensionar con PVGIS, sombras, temperatura, envejecimiento y pérdidas. Comprobar bloqueo de carga bajo cero. Mantener polarización estable de celdas según fabricante.
- Caja IP65 para electrónica; muestreo ventilado protegido de lluvia y radiación directa, a unos 1,5 m de altura, montaje seguro fuera del alcance. La estación completa no está certificada IP65.

### Referencias sanitarias y aceptación

| Contaminante | Guía OMS 2021 | Ventana |
|---|---:|---|
| PM2.5 | 15 µg/m³ | 24 h |
| PM10 | 45 µg/m³ | 24 h |
| NO₂ | 25 µg/m³ | 24 h |
| O₃ | 100 µg/m³ | 8 h |
| SO₂ | 40 µg/m³ | 24 h |
| CO | 4 mg/m³ | 24 h |

Referencias anuales PM2.5 5, PM10 15, NO₂ 10 µg/m³; ozono temporada máxima 60 µg/m³. Las guías tienen condiciones estadísticas; no comparar lecturas instantáneas ni afirmar homologación. [OMS](https://www.who.int/es/news-room/fact-sheets/detail/ambient-%28outdoor%29-air-quality-and-health) · [Tabla OMS 2021](https://www.ncbi.nlm.nih.gov/books/NBK574582/table/fm-ch1.tab1/) · [PVGIS](https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en).

Los SPEC necesitan calibración individual, compensación ambiental, evaluación de interferencias, ruido, deriva e incertidumbre. La resolución indicada para NO₂ puede ser insuficiente cerca de 13 ppb (guía diaria de 25 µg/m³ aproximadamente a 20 °C y presión de referencia). Validar mediante co-ubicación con instrumentos de referencia y datos independientes; si la sensibilidad/precisión no resulta adecuada, no presentar concentraciones como válidas y revisar diseño o presupuesto. Probar primero un nodo completo; no comprometer las diez unidades antes de superar las pruebas y cerrar costes.

### Descargar y probar el código existente en Ubuntu Server 26.04

```bash
sudo apt update
sudo apt install -y git build-essential pkg-config curl python3 nodejs ca-certificates
git clone https://github.com/RiveMaster/SIGMA-Rust.git
cd SIGMA-Rust
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source "$HOME/.cargo/env"
cargo test --all-targets
cargo build --release
# Solo si no existe tokens.json:
python3 deploy/generar_tokens.py
python3 deploy/demo.py
```

La demo actual v0.4 muestra diez colegios, pero simula gases electroquímicos únicamente en SIGMA-10; **todavía no representa las diez estaciones Pro propuestas**. Acceder por túnel SSH desde otro ordenador: `ssh -L 8080:127.0.0.1:8080 usuario@IP_SERVIDOR` y abrir http://localhost:8080. Para actualizar: `git pull --ff-only origin master` y recompilar. No regenerar tokens existentes.

### Trabajo pendiente

1. Diseñar y validar PCB de cuatro canales SPEC, incluyendo polarización, protección y almacenamiento.
2. Portar adquisición Linux a Rust embebido ESP32-C6; revisar contrato de datos y calibración (cuatro señales, no las ocho WE/AE de Alphasense).
3. Eliminar restricción exclusiva SIGMA-10 en nodo, servidor, calibración y simulador; pruebas de aislamiento por nodo y autorización individual.
4. Validar prototipo en laboratorio y campo, energía, conectividad y seguridad mecánica; cerrar precios y comprobar stock.
5. Actualizar CSV y Excel, publicar firmware y ejecutar pruebas de integración/CI. No se ha modificado el código ni los presupuestos históricos en esta actualización documental.

---

## Documentación histórica del software publicado (v0.4)

Lo siguiente conserva las instrucciones, especificaciones y referencias de la versión Linux publicada. No utilizar sus referencias Alphasense ni sus cantidades Basic/Pro como presupuesto de compra vigente.

Propuesta para 10 colegios de Logroño. Código Rust de referencia, no validado en hardware. Versión 0.4.0. Incluye nodo Linux, API municipal, SQLite, panel HTML sin servicios externos y simulador de diez nodos. Las mediciones reales y simuladas tienen bases de datos y colas distintas. El firmware de la aplicación es libre (MIT); los componentes comerciales pueden incluir firmware propietario. No es una estación oficial ni una alarma sanitaria.

## Ejecutar una demostración (Linux, sin sensores)

Instalar una versión estable reciente de Rust mediante https://rustup.rs/ y herramientas de compilación C, Python 3, certificados CA. En Debian: `sudo apt install build-essential pkg-config python3 ca-certificates`.

```
cargo test
cargo build --release
python3 deploy/generar_tokens.py
python3 deploy/demo.py
```

Abrir http://127.0.0.1:8080. Si ya hay tokens.json, no regenerarlos. Ctrl+C detiene los procesos. No exponer la demostración a Internet. Para verificar: comprobar 10 tarjetas con datos, detener un nodo >3 minutos y verificar retraso, comprobar rechazo de credencial incorrecta y mezcla de modos, repetir un POST idéntico y comprobar que no duplica filas. Probar pérdida de red en un nodo y recuperación de la cola.

## Despliegue real

Nodo recomendado: Olimex A64-OLinuXino-1Ge16GW-EA (Olimage Linux ARM64, Wi-Fi, eMMC). Instalar imagen oficial, configurar la Wi-Fi de cada centro, sincronizar hora por NTP/RTC y comprobar el acceso a la URL municipal. SCD41 sustituye a SCD30 porque su rango de funcionamiento de -10 a 60 °C es más adecuado al exterior; la precisión especificada de CO₂ corresponde a 400–5000 ppm. No usar la numeración de pines de Raspberry Pi del diseño anterior. Habilitar el bus I²C de la expansión UEXT conforme al esquema y overlays de la revisión exacta. Confirmar con `i2cdetect -l` y la documentación del kernel. Configurar el bus I²C a 100 kHz o menos (SCD41 y SEN55); verificar los niveles y tiempos con analizador lógico. El código usa `/dev/i2c-0` por defecto solo como ejemplo; no es una asignación de pines verificada. Crear usuario sigma con permisos i2c, directorio `/var/lib/sigma` privado y `/etc/sigma` con permisos restrictivos. Instalar binario compilado para ARM64 en `/usr/local/bin/nodo`.

| Sensor | Alimentación | I²C 7 bits | Notas |
|---|---|---|---|
| SCD41 en placa adaptadora 3,3 V | 3,3 V | 0x62 | NDIR fotoacústico; ASC desactivada; calibración con referencia conocida |
| SEN55 | 5 V | 0x69 | SEL a GND; comprobar pinout en fabricante; no pull-ups a 5 V |
| BME280 (placa 3,3 V) | 3,3 V | 0x77/0x76 | Separado térmicamente; seleccionar dirección según módulo |

SDA/SCL compartidos a 3,3 V, GND común, cableado corto. Dimensionar reguladores, corriente pico y resistencias pull-up; no alimentar sensores desde GPIO de señal. El SCD41 recibe compensación barométrica con la presión del BME280 cuando está disponible dentro de 700–1200 hPa. SEN55 se mantiene funcionando para estabilizar índices; el software los omite la primera hora tras cada reinicio.

En cada nodo `/etc/sigma/nodo.env` (modo 0600, propiedad root):
```
SIGMA_ID=SIGMA-01
SIGMA_URL=https://sigma.example.org/api/v1/mediciones
SIGMA_TOKEN=TOKEN_REAL_DE_ESE_COLEGIO
SIGMA_COLA=/var/lib/sigma/cola
I2C_BUS=/dev/i2c-0
BME_ADDR=77
INTERVALO=60
```
Sustituir dominio, token, bus y dirección. Crear un único proceso por nodo/cola. Activar la unidad `deploy/sigma-nodo.service` con systemctl tras adaptar grupos. Verificar sincronización efectiva antes de adquisición (time-sync.target por sí solo no garantiza NTP); habilitar servicio de espera NTP apropiado. Los datos no sincronizados no son fiables.

Servidor: equipo dedicado municipal x86-64, CPU 8 núcleos o equivalente, 32 GB RAM, 2 SSD de 1 TB en espejo, Linux Debian estable, SAI, copia de seguridad independiente. Generar tokens una vez en servidor; transferir solo el token correspondiente a cada colegio por canal seguro. Colocar `tokens.json` en `/etc/sigma/tokens.json` legible solo por cuenta de servicio. Instalar binario `servidor` y servicio de ejemplo. Configurar Caddy u otro proxy TLS, DNS y firewall municipales. El servidor escucha exclusivamente 127.0.0.1:8080. No desactivar validación de certificados. No publicar puertos del backend. El panel de lectura no incorpora autenticación; restringir acceso con red municipal/proxy según política de publicación. Rotación de tokens mediante actualización del archivo y reinicio; limitar peticiones en proxy, monitorizar logs y actualizaciones. Si se usa CA interna, instalarla en los nodos y configurar el cliente para confiar en ella; se recomienda certificado público válido para evitar configuración extra.

## Datos y resiliencia
- POST `/api/v1/mediciones`: JSON, Bearer exclusivo por nodo. Campos `node`, `ts` (UTC Unix), `sim`, `co2` ppm, `pm25` y `pm10` µg/m³, `voc` y `nox` índices, `temp` °C, `rh` %, `press` hPa, `no2`, `o3`, `so2` µg/m³, `co` mg/m³, `calibration_id` y `gas_raw_v` (ocho tensiones opcionales en voltios, orden documentado). Ausentes = null. Validación de identificador/rangos/fecha/modo. Clave única nodo+timestamp e inserción idempotente. SQLite WAL y synchronous FULL; se confirma HTTP 200 solo tras inserción o duplicado. No se debe cambiar contenido de una muestra ya enviada con la misma clave; discrepancias devuelven 409.
- Cola persistente en eMMC: escritura temporal + sync + rename, reenvío independiente de lectura, hasta 10.080 muestras (7 días a 1/min), elimina solo con respuesta HTTP 200. Si se llena, conserva antiguas y registra error al rechazar nuevas. Las respuestas 409 y 422 pasan a cuarentena; otras respuestas 4xx conservan y bloquean la cola hasta resolver el problema. Supervisar colas/logs. No recupera muestras de un nodo sin energía. La cuota y cortes eléctricos deben probarse antes de despliegue.
- GET `/api/v1/estado`: 10 colegios, último dato, antigüedad y medias móviles orientativas de 24 h (PM y gases salvo O₃) y 8 h (O₃), con ≥75% de minutos distintos válidos; GET `/api/v1/historial/SIGMA-01`: hasta 24 h de JSON, máximo 10.000 registros. Base real y demo independientes. SQLite retiene histórico completo; acceso analítico municipal mediante copia de solo lectura y exportación. Plan de copias: `sqlite3 sigma-real.sqlite '.backup copia.sqlite'` diariamente a disco separado, probar restauración. Política inicial de retención 5 años a acordar. Volumen 5.256.000 filas/año para 10 nodos a 1/min. A 500 bytes/fila estimados ~2,63 GB/año sin otros márgenes. Reservar 10 GB/año para índices, crecimiento y holgura; 1 TB útil suficiente inicialmente. RAID no sustituye backup.
- Futuro: modelos de predicción PM y detección de anomalías en datos validados; no incluidos como modelos entrenados. Virtualización opcional KVM/libvirt; no necesaria para demo. Integrar datos meteorológicos y estaciones oficiales, separar entrenamiento y evaluación temporal.

## Montaje y energía
Diseño preliminar: consumo objetivo 4 W medio en batería (incluye pérdidas); 96 Wh/día. Panel 150 Wp, MPPT 75/15, batería LiFePO4 12,8 V 50 Ah (640 Wh nominal; 80 % utilizable = 512 Wh teóricos; 5,33 días sin sol a 4 W, antes de frío/envejecimiento), convertidor 5 V 3 A mínimo y fusibles/protección. A 1,5 horas solares pico y rendimiento global supuesto 65 %: 146 Wh/día. Son supuestos, no mediciones ni simulación PVGIS; validar por colegio, sombras, invierno, temperatura y consumos máximos. Con 6 W, consumo 144 Wh/día y autonomía teórica 3,56 días. BMS con bloqueo de carga por frío, controlador compatible y protección contra descarga profunda; comprobar límites de temperatura de batería y sensores. Montaje por personal competente, caja cerrada fuera de alcance, estructura calculada para viento. Entrada de muestreo a ~1,5 m, protegida de lluvia y golpes. Caja IP65 para electrónica, toma y salida de aire separadas y protegidas, garita para BME280; no sellar sensores ni filtrar las partículas a medir. Humedad/condensación y temperatura fuera del rango del SEN55 son riesgos: validar protección y marcar intervalos no válidos; el código aplica un filtro conservador con el BME280 (CO₂ fuera de -10 a 60 °C; SEN55 fuera de -10 a 50 °C; HR >90% o meteorología ausente: omite ambos), pero no detecta condensación automáticamente ni la temperatura interna de los sensores. Estación completa no certificada IP65.

## Presupuesto objetivo (IVA incluido, no cotización vinculante)
Ver presupuesto.csv. 710 €/nodo, 7.100 € para diez; total base con servidor, SAI, copias, instalación, calibración y reserva: 11.450 €. Ampliación Pro opcional condicionada: 550 €, total máximo objetivo 12.000 €. Se supone Wi-Fi municipal/colegial existente, sin SIM ni obra civil importante. Requiere cotizaciones, comprobación de cobertura y revisión de mano de obra antes de cerrar oferta. No incluye nodos interiores: las diapositivas mencionan aulas y patios, pero especifican diez nodos; propuesta centrada en patio según alcance del usuario.

## Fuentes
- Olimex hardware abierto: https://www.olimex.com/Products/OLinuXino/A64/A64-OLinuXino/open-source-hardware
- Lista de precios sin IVA: https://www.olimex.com/prices
- https://sensirion.com/products/catalog/SCD41
- https://github.com/Sensirion/embedded-i2c-scd4x
- https://es.farnell.com/sensirion/sek-scd41-sensor/placa-de-desarrollo-sensor-de/dp/3677907
- https://sensirion.com/products/catalog/SEN55
- https://es.farnell.com/sensirion/sen55-sdn-t/sensor-part-culas-polvo-digital/dp/3953035
- https://www.bosch-sensortec.com/en/products/environmental-sensors/humidity-sensors-bme280
- https://www.victronenergy.com/solar-charge-controllers/smartsolar-mppt-75-10-75-15-100-15-100-20
- https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis_en
- OMS: https://www.who.int/es/news-room/questions-and-answers/item/who-global-air-quality-guidelines
- RD 102/2011: https://www.boe.es/eli/es/rd/2011/01/28/102/con

## Validación pendiente
No se dispone de rustc/cargo ni hardware en el entorno de auditoría: no se ha compilado ni ejecutado el software Rust. Comprobar dependencias y compilar en Linux, ejecutar cargo test y demo; verificar tramas I²C y electrónica con un prototipo, consumo bajo condiciones reales, calibración/co-ubicación con instrumentos de referencia, resistencia exterior, cobertura y recuperación tras apagón antes de replicar. Los sensores de bajo coste no equivalen a instrumentos oficiales. No usar lecturas instantáneas para aplicar límites diarios ni índices NOx como NO₂. Una única altura no identifica inversión térmica. El diseño Basic no incluye viento, ruido ni ozono; Pro contempla ozono tras validación y cotización.

# Revisión v0.4 — esta sección prevalece sobre especificaciones v0.2

**Estado: prototipo, no homologado.** 10 nodos Basic; SIGMA-10 es el candidato a ampliación Pro (9 Basic + 1 Pro si hay cotización viable). Ninguna compra de gases se autoriza hasta validar precio, electrónica, incertidumbre, calibración y consumo. No hay garantía de que la ampliación completa quepa en 550 €. Si no cabe, mantener 10 Basic y usar la red oficial como contexto; no afirmar cobertura hiperlocal de los seis contaminantes. El presupuesto CSV contiene un techo condicional de 12.000 €, no una oferta cerrada. La selección de colegio se confirmará según tráfico y emplazamiento.

## Sensores y OMS
- PM2.5/PM10: SEN55 (-10 a +50 °C), CO₂: SCD41 (-10 a +60 °C; precisión especificada 400–5000 ppm), meteorología: BME280. Si faltan temperatura o humedad o se superan los límites conservadores, no se publican las lecturas afectadas. La humedad exterior no detecta condensación interna; validar protección. CO₂, índices VOC/NOx no son los seis contaminantes OMS; NOx no sustituye NO₂.
- PRO experimental: NO2-B43F, OX-B431, CO-B4, SO2-B4; cuatro ISB específicos y dos ADS1115 (0x48/0x49). Señales WE/AE: ADC1 A0/A1 NO₂, A2/A3 OX; ADC2 A0/A1 CO, A2/A3 SO₂. Alimentación ADC 3,3 V, masa común, entradas entre 0 y VDD; diseño de entrada 0–3,2 V, rango PGA ±4,096 V no autoriza superar VDD. Verificar niveles de salida ISB y acondicionar si necesario; no conectar sin medición y esquema validado. Los sensores requieren alimentación continua y estabilización, 24 h desde arranque es un bloqueo conservador del software, no garantía del fabricante. Sensor OX responde NO₂+O₃; restar en ppb después de calibración compatible, no tensiones ni masas.
- Activar `SIGMA_PRO_ADC=1` solo en SIGMA-10 después de comprobar físicamente la electrónica. Pasadas 24 horas desde el arranque, el nodo almacena las ocho tensiones `gas_raw_v` para ajustar y validar modelos aun sin calibración. Activar `SIGMA_CALIBRATION=/etc/sigma/calibracion-real.json` solo después de calibración de campo. Esquema en `calibration.schema.md`. No se incluyen coeficientes reales ni ficticios de producción. Modelo lineal experimental: ajustar WE/AE, T, HR por canal, validar error cerca de guías OMS en datos independientes; rechazar extrapolación; no asumir que es suficiente para SO₂ o cualquier otro gas. El servidor requiere `SIGMA_APPROVED_CALIBRATION` igual al ID autorizado. Calibración caducada/desconocida implica dato ausente. Coeficientes, seriales y evaluación deben estar archivados por el Ayuntamiento. Masa gaseosa referida a 20 °C/101325 Pa, CO mg/m³, resto µg/m³. Concentraciones negativas/fuera del modelo se omiten, no se convierten en cero. Sin calibración el Pro sigue siendo Basic. La demo simula gases únicamente en SIGMA-10 y queda aislada.
- Ventanas móviles orientativas: PM2.5 15, PM10 45, NO₂ 25, SO₂ 40 µg/m³ y CO 4 mg/m³ (24 h); O₃ 100 µg/m³ (8 h). Se usan minutos distintos completos y ≥75% de datos válidos por ventana, criterio del proyecto. Gases: solo ID de calibración autorizado (no mezcla de épocas). Valores anuales PM2.5 5, PM10 15, NO₂ 10 µg/m³; ozono temporada máxima 60 µg/m³ (promedio de máximas medias diarias de 8 h de seis meses consecutivos de mayor concentración); no calculados aún. Las referencias cortas OMS se interpretan con las condiciones estadísticas de la guía, no como alarma por una lectura ni como certificación. No afirmar aire seguro por estar por debajo. La red oficial La Cigüeña: https://www.larioja.org/medio-ambiente/es/atmosfera/calidad-aire/estaciones-medicion ; sus datos son contexto regional, con fuente, fecha, unidad y estado provisional separados. Integración automática pendiente de interfaz y permisos; no se generan mediciones oficiales ficticias.
- Duplicados exactos se confirman 200, distintos 409. Se mueve una muestra rechazada 409/422 a cuarentena conservando contenido; errores de autenticación y red dejan la cola intacta. Revisar espacio y registros de cuarentena y no borrar sin autorización. Solo HTTP 200 permite eliminar la muestra local.
- Energía: 4 W es objetivo, no consumo medido. 150 Wp × 1,5 HSP × 0,65 = 146,25 Wh/día; equilibrio hasta 6,09 W. A 6 W solo 2,25 Wh/día de margen; no aprobar Pro ni Basic sin campaña PVGIS/sombras y medición real en invierno. 512 Wh teóricos utilizables: 5,33 días a 4 W, 3,56 a 6 W, sin frío/envejecimiento. Revisar carga bajo cero, fusibles, viento, accesibilidad y estanqueidad de estación completa. Wi-Fi existente y acceso HTTPS municipal son condiciones de viabilidad. El software no monitoriza tensión de batería aún.
- Fuentes: https://www.who.int/es/news-room/fact-sheets/detail/ambient-%28outdoor%29-air-quality-and-health ; https://www.ncbi.nlm.nih.gov/books/NBK574582/table/fm-ch1.tab1/ ; https://sensirion.com/products/catalog/SEN55 ; https://sensirion.com/products/catalog/SCD41 ; https://www.alphasense.com/products/view-by-target-gas/ox-b431 ; https://www.ti.com/product/ADS1115 ; https://docs.smartcitizen.me/knowledge/air/chemical/Alphasense_Electrochemical/ .
- Auditoría reproducible: `python3 deploy/auditar.py` ejecuta diez rondas de comprobaciones disponibles (Python, SQL, JS, estructura y reglas). No sustituye a `cargo test --all-targets`, `cargo build --release`, demo real, pruebas de hardware, campo ni cotización. CI incluida pero no ejecutada localmente.
