# SIGMA · Red municipal de calidad ambiental escolar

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
