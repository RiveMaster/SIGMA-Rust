<img width="730" height="750" alt="sa" src="https://github.com/user-attachments/assets/2903df01-43a8-4d07-996a-c86d7af983f1" />
<img width="1752" height="897" alt="da" src="https://github.com/user-attachments/assets/51b7d57d-88b7-46a4-9e41-6c980c19e710" />

# SIGMA · Calidad del aire en colegios[SIGMA_montaje_interactivo.html](https://github.com/user-attachments/files/36311819/SIGMA_montaje_interactivo.html)


SIGMA es una propuesta para medir la calidad del aire exterior en **10 colegios de Logroño**. Cada estación tendrá sus propios sensores, energía solar y conexión Wi-Fi. Los datos se enviarán cada minuto a un servidor municipal.

| Objetivo | Valor |
|---|---|
| Estaciones | 10 Pro idénticas (SIGMA-01 a SIGMA-10) |
| Presupuesto máximo, IVA incluido | 12.000 € |
| Coste provisional | 11.260,51 € |
| Margen provisional | 739,49 € |
| Software | Rust · Ubuntu Server 26.04 LTS |

> **Estado del proyecto:** el diseño de compra propuesto usa ESP32-C6 y sensores SPEC. El código publicado es v0.4, para Linux/Olimex A64 y Alphasense; solo SIGMA-10 simula los gases adicionales. El nuevo firmware, las calibraciones individuales y el prototipo están pendientes. Los presupuestos antiguos del repositorio no corresponden a este nuevo diseño.

## 1. Presupuesto de una estación Pro

Cada colegio tendrá los mismos componentes. Para calcular el coste de una estación, se divide el material en cuatro grupos: sensores, electrónica, alimentación y protección.

Los precios son los de la consulta anterior (IVA español incluido o calculado al 21 %). No son cotizaciones cerradas ni se ha comprobado nuevamente el stock. Las tiendas muestran precios públicos sin exigir cuenta profesional para consultarlos; el pago no se ha verificado. Confirmar referencias, cantidades, IVA y portes antes de comprar.

### 1.1. Sensores

| Componente | Cantidad por estación | Precio unitario (€) | Coste por estación (€) | Compra |
|---|---:|---:|---:|---|
| Sensirion SCD41, Adafruit 5190 | 1 | 53,65 | 53,65 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/5190/15194670) |
| SPEC NO₂ 110-507 | 1 | 21,48 | 21,48 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-507/7689225) |
| SPEC O₃ 110-406 | 1 | 21,25 | 21,25 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-406/7689223) |
| SPEC CO 110-102 | 1 | 21,25 | 21,25 | [DigiKey](https://www.digikey.es/es/products/detail/spec-sensors-a-division-of-interlink-electronics/110-102/6136363) |
| SPEC SO₂ 110-601 | 1 | 21,25 | 21,25 | [DigiKey, catálogo: buscar 110-601](https://www.digikey.es/es/products/filter/sensores-de-gas/530?s=N4IgjCBcoLQCxVAYygMwIYBsDOBTANCAG4B2aWehA9lANogCcArAEwsDMIAuoQA4AuUECAC+YoA) |
| Sensirion SEN55-SDN-T | 1 | 32,17 | 32,17 | [DigiKey](https://www.digikey.es/es/products/detail/sensirion-ag/SEN55-SDN-T/16342756) |
| BME280 Adafruit 2652 | 1 | 16,06 | 16,06 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/2652/5604372) |
| **Subtotal** | | | **187,11** | |

### 1.2. Electrónica

| Componente | Cantidad por estación | Precio unitario (€) | Coste por estación (€) | Compra |
|---|---:|---:|---:|---|
| Olimex ESP32-C6-DevKit-Lipo | 1 | 10,83 | 10,83 | [Olimex](https://www.olimex.com/Products/IoT/ESP32-C6/ESP32-C6-DevKit-Lipo/) |
| Texas Instruments LMP91000 | 4 | 5,07 | 20,28 | [DigiKey](https://www.digikey.es/es/products/detail/texas-instruments/LMP91000SDX-NOPB/2514655) |
| ADS1115 Adafruit 1085 | 1 | 16,06 | 16,06 | [DigiKey](https://www.digikey.es/es/products/detail/adafruit-industries-llc/1085/5761229) |
| PCB, montaje y accesorios (estimación) | 1 | 70,00 | 70,00 | Pendiente de oferta |
| **Subtotal** | | | **117,17** | |

### 1.3. Alimentación eléctrica

| Componente | Cantidad por estación | Precio unitario (€) | Coste por estación (€) | Compra |
|---|---:|---:|---:|---|
| Panel solar monocristalino 100 W | 1 | 59,90 | 59,90 | [Baterías Online](https://bateriasonline.com/es/placas-solar/panel-solar-monocristalino-100w.html) |
| Batería ECO-WORTHY LiFePO4 12,8 V 30 Ah | 1 | 99,99 | 99,99 | [ECO-WORTHY](https://es.eco-worthy.com/products/bateria-litio-lifepo4-12v-30ah) — agotada en la consulta anterior |
| Victron SmartSolar MPPT 75/15 | 1 | 57,60 | 57,60 | [Electricieza](https://tienda.electricieza.es/tienda/smartsolar-mppt-75-15/) |
| Convertidor DC/DC 5 V 3 A | 1 | 9,61 | 9,61 | [Mauser](https://mauser.es/035-0414/conversor-12vdc-5vdc-3a-15w-com-ficha-dc-5-5x2-1mm) |
| **Subtotal** | | | **227,10** | |

### 1.4. Protección y montaje

| Componente | Cantidad por estación | Precio unitario (€) | Coste por estación (€) | Compra |
|---|---:|---:|---:|---|
| Armario Fematel IP65 | 1 | 63,16 | 63,16 | [MediaLectro](https://medialectro.es/material-de-electricidad/cajas-y-tapaderas-fematel/cajas-y-armarios-estancos/2506-armario-estanco-abs-ip65-400x300x200mm.html) |
| Soportes, garita, cables y protecciones (estimación) | 1 lote | 112,90 | 112,90 | Pendiente de oferta |
| **Subtotal** | | | **176,06** | |

### Resumen de una estación

| Grupo | Coste (€) |
|---|---:|
| Sensores | 187,11 |
| Electrónica | 117,17 |
| Alimentación eléctrica | 227,10 |
| Protección y montaje | 176,06 |
| **Total por estación Pro** | **707,44** |

**10 estaciones × 707,44 € = 7074,40 €.**

Cada nodo necesita un ejemplar de cada sensor y controlador, salvo el LMP91000 (cuatro por nodo). Los SPEC requieren electrónica de acondicionamiento: un LMP91000 por gas, selección MENB o multiplexor I²C y un ADS1115 para cuatro señales. La PCB debe diseñarse y validarse; los sensores no son módulos digitales calibrados. Fichas: [LMP91000](https://www.ti.com/product/LMP91000) y [ADS1115](https://www.ti.com/product/ADS1115).

Accesorios incluidos en la estimación agrupada: [garita TFA](https://www.tiendafotovoltaica.es/epages/61359426.mobile/es_ES/%3BClassicView%3D1?ObjectPath=%2FShops%2F61359426%2FProducts%2F%2298.1114.02+garita+TFA%22), [soporte solar inclinable](https://www.tiendafotovoltaica.es/Soporte-de-panel-solar-inclinable-10-a-60), [cable MC4](https://mauser.es/019-1162/cable-de-energia-solar-4mm-con-conector-mc4-y-terminal-rojo-negro-2x5m), [cable SEN5X](https://www.digikey.es/es/products/detail/sensirion-ag/SEN5X-JUMPER-6-PIN-JST-GHR-06V-S-CABLE-SET/20507225), [fusibles](https://mauser.es/electronica/fusibles-y-accesorios). Faltan definir mástil, anclajes, prensaestopas y protección de muestreo y batería. No están cotizados individualmente.

## 2. Presupuesto total del proyecto

Además de fabricar las diez estaciones, se necesitan un servidor y otros servicios comunes. Estos gastos se cuentan una sola vez para todo el proyecto.

| Concepto | Coste total (€) | Compra |
|---|---:|---|
| Dell PowerEdge T430 reacondicionado (32 GB, 2 SSD 1 TB, RAID) | 1.332,21 | [ComprarOrdenador](https://www.comprarordenador.com/go9/IDPRODKITSERVER/77353FREEDOS/servidor-dell-t430-e5-2673v3-xeon32gb-ssd-2tb2x1tb) |
| SAI Salicru SPS 2000 ONE BL | 183,99 | [PcComponentes](https://www.pccomponentes.com/salicru-sps-2000-one-bl-sai-linea-interactiva-con-4-salidas-schuko-2000va-1200w) |
| WD Elements 2 TB, copia externa | 129,41 | [PcComponentes, catálogo](https://www.pccomponentes.com/marcas/western-digital/discos-duros/2tb) |
| Instalación de las diez estaciones (estimación) | 1.000,00 | Pendiente de oferta |
| Calibración (estimación) | 1.000,00 | Pendiente de oferta |
| Transporte e imprevistos (estimación) | 540,50 | Pendiente de oferta |
| **Total de gastos comunes** | **4186,11** | |

### Resumen final (IVA incluido)

| Concepto | Importe (€) |
|---|---:|
| 10 estaciones Pro | 7074,40 |
| Gastos comunes | 4186,11 |
| **Total provisional** | **11.260,51** |
| Presupuesto máximo | 12.000,00 |
| **Margen provisional** | **739,49** |

La batería figura agotada en la consulta anterior. El coste de la PCB y de la calibración de 40 celdas puede variar. **No se ha demostrado aún que el proyecto completo pueda comprarse por menos de 12.000 €.** No comprar diez unidades antes de validar el prototipo y cerrar los precios.

## 3. Qué mide cada estación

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

## 4. Cómo funciona

Arquitectura objetivo. El código de referencia en master sigue utilizando HTTPS POST; la evolución MQTT se explica a continuación.

```text
Sensores → ESP32-C6 (Rust, pendiente) → Wi-Fi / MQTT con TLS (propuesto)
                                  ↓
                     Servidor municipal Ubuntu
                                  ↓
                       Rust / Axum / SQLite
                                  ↓
                          Panel de los colegios
```

Cada nodo tendrá una credencial propia y una cola local para guardar muestras cuando falle la red. El diseño prevé recuperar la comunicación sin duplicar registros. El servidor conserva los datos y muestra lecturas recientes y medias. Los modos real y simulado deben permanecer separados. No publicar credenciales ni abrir el puerto interno a Internet.

**Energía y exterior:** panel de 100 W, batería LiFePO4 de 30 Ah, caja IP65 para electrónica y toma de aire a unos 1,5 m. Con 1,5 horas solares pico y un rendimiento supuesto del 65 %, se estiman 97,5 Wh/día; a 4 W de consumo medio, 3,2 días teóricos sin sol. El margen diario es solo 1,5 Wh. Validar consumo, sombras, frío, protección de carga bajo cero y montaje seguro. La estación completa no está certificada IP65.

## 4.1. Por qué hemos elegido estas tecnologías

El objetivo es medir en diez colegios con un presupuesto limitado, reducir el mantenimiento y conservar el control municipal de los datos. Las decisiones siguientes son criterios de diseño, no resultados de pruebas de rendimiento o precisión.

### Software y servidor

| Tecnología | Por qué la elegimos | Qué debemos tener en cuenta |
|---|---|---|
| Rust | Compila a código nativo, no necesita recolector de basura y su sistema de tipos y propiedad ayuda a prevenir errores de memoria y concurrencia. Es útil para un servicio continuo y para compartir lógica entre servidor y nodos. | No elimina todos los fallos; el acceso a hardware y las dependencias deben probarse. Frente a Python exige más desarrollo inicial; frente a C/C++ ofrece mayores garantías de seguridad de memoria en código seguro. |
| Cargo | Gestiona dependencias, compilación y pruebas de Rust con una herramienta común. | Revisar versiones y vulnerabilidades de dependencias. |
| Ubuntu Server 26.04 LTS | Permite administrar un servidor Linux sin entorno gráfico, con paquetes, actualizaciones de seguridad y herramientas conocidas por administradores. | Mantenerlo actualizado y verificar compatibilidad del equipo. |
| Axum y Tokio | Axum implementa la API HTTP y Tokio permite atender conexiones de forma asíncrona. | La versión actual usa acceso a SQLite protegido por un mutex; no es una garantía de escalabilidad ilimitada. |
| SQLite | Diez estaciones producen unas 14.400 muestras al día (5.256.000 al año de 365 días). Una base de datos local evita administrar otro servicio y permite consultas e históricos. WAL y sincronización completa favorecen la recuperación. | Un escritor a la vez; medir rendimiento y crecimiento. PostgreSQL sería una alternativa si aumentan mucho los usuarios, nodos o análisis concurrentes. |
| JSON | Formato legible, fácil de probar y compatible con Rust, Python y la web. Permite distinguir una lectura ausente (`null`) de un cero real. | Más voluminoso que CBOR o formatos binarios; aceptable como punto de partida para diez nodos. |
| HTML, CSS y JavaScript | Panel accesible desde el navegador sin instalar aplicaciones ni depender de servicios externos para la interfaz. | No sustituye a la autenticación del proxy ni a las pruebas de accesibilidad. |
| Python | Facilita la simulación, scripts de administración y el puente MQTT experimental, sin reescribir la adquisición ni la API Rust. | No se ejecutará como firmware del ESP32-C6; el puente experimental añade un proceso que mantener. |
| Caddy / HTTPS | Proxy TLS delante de Axum; permite gestionar certificados y mantener la API interna en localhost. | Configurar DNS, certificados, firewall y política de acceso municipal. |
| Git, GitHub y MIT | Historial de cambios, revisión de código, colaboración y licencia permisiva para reutilizar el software propio. | No publicar tokens, claves, bases de datos reales ni calibraciones privadas; revisar licencias de dependencias. |

### Comunicaciones: por qué MQTT + HTTPS

Al principio se eligió HTTPS POST porque diez envíos por minuto son una carga pequeña, el servidor puede responder a cada petición y no se necesita un broker. Con la necesidad de enviar órdenes y avisos a un colegio concreto, proponemos una arquitectura híbrida.

| Método | Uso en SIGMA | Motivo |
|---|---|---|
| MQTT sobre TLS (habitualmente 8883) | Mediciones, estado y avisos individuales | Publicación/suscripción bidireccional, mensajes pequeños, reconexión y canales independientes por nodo. QoS 1 permite reintentos, aunque puede duplicar mensajes. |
| HTTPS POST | API de recepción original y compatibilidad | Peticiones sencillas, autenticadas y fáciles de depurar. En la rama experimental, el puente llama a la API mediante HTTP **solo en localhost**, no por Internet. |
| HTTPS GET | Panel web y futura descarga de archivos de actualización | Compatible con navegadores y descargas de archivos; permite verificar certificados, tamaño, hash y, para firmware, firma digital. La descarga e instalación OTA aún no están implementadas. |
| Mosquitto | Broker MQTT en el servidor municipal | Software abierto que distribuye mensajes entre nodos, administrador y puente. Evita desarrollar un broker propio. |
| Wi-Fi | Conexión de las estaciones a la red del colegio | Aprovecha infraestructura existente si hay cobertura y autorización, sin contratar diez líneas móviles. | 

```mermaid
flowchart LR
    N["Nodo Linux / futuro ESP32-C6"] <-->|MQTT con TLS| M["Mosquitto"]
    A["Administrador autorizado"] -->|Aviso a un nodo| M
    M <-->|Mediciones y ACK| B["Puente Python"]
    B -->|HTTP POST en localhost| R["API Rust"]
    R --> D["SQLite"]
    W["Navegador"] -->|HTTPS| P["Caddy"]
    P --> R
    N -.->|Futura descarga HTTPS firmada| F["Archivos de actualización"]
```

Ejemplo de canales MQTT para SIGMA-04: `sigma/real/SIGMA-04/mediciones`, `estado`, `comandos`, `ack` y `recibido` (cada sufijo bajo el mismo prefijo). Cada estación tiene credenciales y permisos propios. El modo demo utiliza `sigma/demo/...`.

- **Fiabilidad:** no basta el PUBACK de MQTT: el nodo conserva la muestra local hasta recibir un ACK de aplicación después de que la API confirme el almacenamiento. La clave nodo + fecha evita duplicados; la rama experimental mantiene esta lógica.
- **Seguridad:** TLS, certificado verificado, credenciales distintas y reglas ACL por nodo. MQTT no es cifrado por sí solo. La demo usa un broker local sin TLS exclusivamente para pruebas.
- **Actualización remota:** MQTT notifica a qué nodo va el archivo; el mecanismo experimental valida y guarda el aviso, no ejecuta órdenes arbitrarias. HTTPS para descargar y verificar firmware firmado es un objetivo pendiente, así como la instalación segura, protección contra versiones antiguas y recuperación ante fallos.
- **Alternativas:** WebSocket mantiene un canal bidireccional pero obliga a diseñar más lógica de distribución; TCP/UDP directos requieren más trabajo de protocolo y seguridad (UDP no garantiza entrega); CoAP puede ahorrar recursos, pero integra peor con la infraestructura web prevista. MQTT introduce un broker, más configuración y un punto adicional de fallo. La ventaja energética frente a HTTPS debe medirse, no darse por demostrada.

### Sensores y electrónica

| Componente | Por qué se propone |
|---|---|
| SCD41 | Mide CO₂ mediante tecnología fotoacústica NDIR; proporciona una medición específica de CO₂ en lugar de estimarlo a partir de COV. Es complementario a los seis contaminantes de la OMS. Validar condiciones exteriores y calibración. |
| SEN55 | Integra partículas PM2.5/PM10 e índices COV/NOx en un módulo, reduciendo cableado y número de sensores. Los índices no son concentraciones de gases; requiere flujo de aire y protección frente a condensación. |
| SPEC 110-507 (NO₂), 110-406 (O₃), 110-102 (CO), 110-601 (SO₂) | Cuatro celdas electroquímicas específicas para completar los seis contaminantes prioritarios junto con las partículas. Se proponen por su coste frente a Alphasense, para equipar los diez colegios por igual. Falta demostrar sensibilidad, selectividad, calibración e incertidumbre; no se garantiza equivalencia con instrumentos oficiales. |
| BME280 | Mide temperatura, humedad y presión en un solo módulo. Aporta contexto meteorológico y datos para evaluar compensaciones ambientales, sin garantizar por sí mismo la corrección de los gases. |
| ESP32-C6 | Microcontrolador con Wi-Fi integrado y menor coste que un ordenador Linux completo. Puede reducir el consumo, pero hay que medirlo con los sensores reales. El firmware Rust embebido está pendiente; Olimex A64/Linux sigue siendo la plataforma del código de referencia. |
| I²C | Permite comunicar varios sensores digitales con dos líneas de señal y masa común. Verificar niveles de 3,3 V, direcciones y longitud del bus; un cortocircuito puede afectar a varios sensores. |
| 4 × LMP91000 | Cada celda SPEC necesita acondicionamiento de su pequeña corriente y polarización adecuada. Un circuito por gas permite ajustar el canal; resolver la dirección I²C compartida y mantener la polarización. |
| ADS1115 | Convertidor analógico-digital de 16 bits con cuatro entradas para digitalizar las cuatro salidas del acondicionamiento. Los 16 bits no garantizan la precisión de las concentraciones. |
| PCB y conectores | Una placa común permite repetir el montaje y reducir errores de cableado en las diez estaciones. El circuito, referencias analógicas, protección y costes todavía deben validarse. |

### Energía, montaje y almacenamiento

| Elemento | Por qué se propone |
|---|---|
| Panel solar de 100 W | Evita depender de una toma de corriente en cada patio. Se ha elegido como compromiso entre precio, tamaño y potencia; el margen estimado en invierno es pequeño. |
| LiFePO4 de 30 Ah | Almacena energía para la noche y días nublados; química con buena vida de ciclos y estabilidad térmica relativa. Validar protección de carga bajo cero, capacidad, BMS y disponibilidad. |
| MPPT Victron 75/15 | Adapta el punto de trabajo del panel para aprovechar energía solar y gestionar la carga. Configurar el perfil de batería y comprobar límites eléctricos. |
| DC/DC 5 V | Reduce la tensión variable de la batería a una alimentación apropiada para la electrónica de 5 V; los circuitos de 3,3 V requieren su regulación correspondiente. |
| Caja IP65 y prensaestopas | Protegen la electrónica del polvo y chorros de agua según la clasificación de la envolvente; la estación montada no está certificada y el muestreo necesita acceso al aire. |
| Garita, mástil y soporte | Ayudan a evitar radiación solar directa sobre sensores meteorológicos y permiten una posición de muestreo representativa y un panel orientable. Comprobar viento, anclajes y seguridad escolar. |
| Fusibles, cables y borneras | Protegen los conductores y facilitan mantenimiento; dimensionar protecciones según corriente, sección y capacidad de corte. |
| Dell PowerEdge T430 reacondicionado | Permite concentrar base de datos, API, broker y panel en un servidor municipal con 32 GB RAM y dos SSD, dentro del presupuesto provisional. Confirmar soporte, consumo, garantía y aceptación municipal. |
| RAID 1, SAI y disco externo | El espejo reduce el impacto de un fallo de disco, el SAI protege frente a cortes y la copia independiente permite recuperar datos. RAID no es una copia de seguridad; probar restauraciones. |
| Cola local y muestra cada minuto | Permiten seguir midiendo si falla la red y obtener series comparables entre colegios sin tráfico excesivo. El nodo Linux guarda hasta 10.080 muestras (7 días a 1/min); el almacenamiento del ESP32-C6 aún debe dimensionarse. |
| Diez estaciones iguales | Simplifican compras, repuestos, mantenimiento y comparación de colegios. Cada una mide independientemente y necesita calibración propia. |

La calibración, instalación y reserva de imprevistos son necesarias para que el proyecto sea utilizable y mantenible, no solo para comprar sensores. Los 11.260,51 € siguen siendo una estimación; no son una oferta cerrada.

**Estado de esta rama (`master`):** el código v0.4 utiliza HTTPS POST para las mediciones. La arquitectura híbrida se desarrolla en la [rama mqtt-hibrido](https://github.com/RiveMaster/SIGMA-Rust/tree/mqtt-hibrido); aún no está integrada en master.

## Montaje visual de una estación Pro

> Esquema conceptual para el prototipo ESP32-C6/SPEC. No es un plano eléctrico definitivo. La placa de acondicionamiento, los niveles, la protección eléctrica y el soporte mecánico requieren validación antes de energizar o instalar el equipo en un colegio.

```mermaid
flowchart TD
    PV["Panel solar 100 W"] --> MPPT["Regulador MPPT 75/15"]
    MPPT <-->|Carga| BAT["Batería LiFePO4 12,8 V / 30 Ah"]
    BAT --> F["Distribución DC protegida"]
    F --> DC["Convertidor 5 V"]
    DC --> ESP["ESP32-C6 · lógica 3,3 V"]
    DC --> SEN["SEN55 · alimentación 5 V"]
    ESP <-->|I2C| SEN
    ESP <-->|I2C| SCD["SCD41 · CO₂"]
    ESP <-->|I2C| BME["BME280 · meteorología"]
    SPEC["4 celdas SPEC · NO₂ / O₃ / SO₂ / CO"] --> AFE["4 LMP91000 · PCB a validar"]
    AFE -->|4 salidas analógicas| ADC["ADS1115"]
    ADC <-->|I2C| ESP
    ESP -->|Wi-Fi / MQTT con TLS propuesto| SERVER["Servidor Ubuntu · SQLite"]
    SERVER --> WEB["Panel web SIGMA"]
```

| Paso | Montaje |
|---|---|
| 1. Estructura | Fijar base y mástil dimensionados para viento; montar soporte solar y armario. |
| 2. Caja | Sujetar batería, regulador, protecciones y electrónica. Separar cables de potencia de señales. Comprobar espacio y disipación térmica. |
| 3. Sensores | Colocar el BME280 en garita ventilada; SCD41, SEN55 y celdas SPEC en compartimentos de muestreo protegidos de lluvia, comunicados con el aire exterior. Mantener separadas entrada y salida del SEN55. |
| 4. Cableado | Aislar panel y batería antes de manipular. Dimensionar fusibles y cables, comprobar polaridad y tensiones. Conectar batería al MPPT antes del panel, siguiendo el manual del fabricante. Las salidas LMP91000 hacia el ADS1115 son analógicas; el ADS1115 se comunica con ESP32 por I²C. |
| 5. Pruebas | Comprobar alimentación, comunicación, fallos de sensores, pérdida de Wi-Fi y recuperación de datos. Calibrar gases antes de publicar concentraciones. |

Las señales I²C deben respetar lógica de 3,3 V. No alimentar todos los sensores directamente a 5 V. El punto de muestreo a unos 1,5 m es orientativo; evitar fuentes locales no representativas y accesos de alumnos. Verificar orientación e inclinación con un estudio solar del emplazamiento. La caja IP65 protege la electrónica, no debe impedir el acceso del aire a los sensores. Montaje y protecciones por personal competente.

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

## 9. Montaje del circuito interno
1. Alimentación de la ESP32-C6
La electricidad seguirá este recorrido:
Panel solar de 100 W
        ↓
Regulador Victron MPPT 75/15
        ↕
Batería LiFePO4 de 12,8 V y 30 Ah
        ↓
Distribución protegida mediante fusibles
        ↓
Convertidor DC/DC de 5 V
        ↓
ESP32-C6 y sensores


La ESP32-C6 recibe 5 V regulados mediante su entrada de alimentación correspondiente. Para los componentes que necesitan 3,3 V se utilizará una alimentación regulada adecuada, dimensionada para todos ellos.

Nunca debemos conectar directamente los 12,8 V de la batería a la ESP32-C6 ni a su conector para baterías LiPo.
2. Pines que utilizaremos en la ESP32-C6
Propongo utilizar el bus I²C disponible en el conector UEXT de la Olimex.
Pin o señal	Función	Color de cable propuesto
5 V	Alimentación	Rojo
3,3 V	Alimentación de sensores	Naranja
GND	Masa común	Negro
GPIO6 (SDA)	Transmisión de datos I²C	Azul
GPIO7 (SCL)	Reloj I²C	Amarillo

Los GPIO6 y GPIO7 corresponden a las señales SDA y SCL del diseño Olimex. 
PDF+1

3. Conectar el SCD41 — CO₂
Este sensor se conecta directamente mediante cuatro cables.
SCD41 Adafruit	Conexión
VIN	3,3 V
GND	GND común
SDA	GPIO6
SCL	GPIO7

Dirección I²C: 0x62. 
Adafruit Learning System

4. Conectar el SEN55 — Partículas, COV y NOx
Este sensor necesita 5 V de alimentación, aunque sus señales de comunicación son compatibles con la lógica de 3,3 V.
Pin SEN55	Nombre	Conexión
1	VDD	5 V
2	GND	GND común
3	SDA	GPIO6
4	SCL	GPIO7
5	SEL	GND
6	NC	Sin conectar

Dirección I²C: 0x69. 
alldatasheet.es+1


La conexión SEL a GND activa la interfaz I²C.
5. Conectar el BME280 — Meteorología
BME280 Adafruit	Conexión
VIN	3,3 V
GND	GND común
SDI	GPIO6 (SDA)
SCK	GPIO7 (SCL)

Dirección I²C predeterminada: 0x77. 
Adafruit Learning System


Este sensor estará situado fuera del armario estanco, dentro de la garita meteorológica.
6. Conectar los cuatro sensores SPEC
Los sensores electroquímicos no se pueden conectar directamente a la ESP32-C6. Cada uno necesita su propio LMP91000, que acondiciona la señal eléctrica generada por el sensor.
Sensor	Gas	Conexión
SPEC 110-507	NO₂	LMP91000 nº 1
SPEC 110-406	O₃	LMP91000 nº 2
SPEC 110-102	CO	LMP91000 nº 3
SPEC 110-601	SO₂	LMP91000 nº 4

Cada celda tiene tres electrodos que se conectarán a su correspondiente circuito LMP91000.
Electrodo del sensor	LMP91000
WE (trabajo)	WE
RE (referencia)	RE
CE (contraelectrodo)	CE

La polarización, ganancia y tensión de referencia deben configurarse específicamente para cada modelo de sensor.
Conexión de los LMP91000
Señal LMP91000	Conexión
VDD	3,3 V
GND	GND común
SDA	GPIO6
SCL	GPIO7
MENB	GPIO independiente por LMP91000
VOUT	Entrada analógica del ADS1115

Los cuatro LMP91000 tienen la misma dirección I²C (0x48), por lo que debemos utilizar sus pines MENB para seleccionarlos individualmente durante la comunicación, manteniendo la polarización de los sensores. 
ti.com+1

7. Conectar el ADS1115
El ADS1115 convierte las señales analógicas de los cuatro LMP91000 en datos digitales que puede leer la ESP32.
ADS1115	Conexión
VDD / VIN	3,3 V
GND	GND común
SDA	GPIO6
SCL	GPIO7
ADDR	3,3 V
A0	VOUT del LMP91000 de NO₂
A1	VOUT del LMP91000 de O₃
A2	VOUT del LMP91000 de CO
A3	VOUT del LMP91000 de SO₂
ALRT	Sin conectar inicialmente

Al configurar ADDR a 3,3 V, el ADS1115 tendrá la dirección 0x49, evitando el conflicto con los LMP91000. 
Adafruit Learning System+1

8. Resumen de las conexiones
Componente	Alimentación	Comunicación	Dirección
ESP32-C6	5 V	Wi-Fi	—
SCD41	3,3 V	I²C	0x62
SEN55	5 V	I²C	0x69
BME280	3,3 V	I²C	0x77
ADS1115	3,3 V	I²C	0x49
LMP91000 nº 1	3,3 V	I²C / analógica	0x48
LMP91000 nº 2	3,3 V	I²C / analógica	0x48
LMP91000 nº 3	3,3 V	I²C / analógica	0x48
LMP91000 nº 4	3,3 V	I²C / analógica	0x48
SPEC NO₂	Mediante LMP91000	Analógica	—
SPEC O₃	Mediante LMP91000	Analógica	—
SPEC CO	Mediante LMP91000	Analógica	—
SPEC SO₂	Mediante LMP91000	Analógica	—

9. Cómo realizaría el montaje
Utilizaría una PCB personalizada para SIGMA, sobre la que instalaríamos la ESP32-C6, los cuatro LMP91000, el ADS1115 y los conectores para los sensores. Esto reduciría la cantidad de cables sueltos y facilitaría la fabricación de las diez estaciones idénticas.

Antes de fabricar la PCB: falta definir los cuatro GPIO de selección MENB, las resistencias pull-up del bus I²C, el circuito de referencia analógica, el desacoplamiento y la polarización de las celdas. También hay que comprobar la capacidad de alimentación de 3,3 V y mantener las entradas analógicas del ADS1115 dentro de su rango permitido.

Las conexiones anteriores constituyen la propuesta funcional del circuito, no un diseño eléctrico validado listo para fabricar.

<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>SIGMA | Montaje interactivo</title><style>
:root{color-scheme:light;--green:#146b55;--ink:#172b35;--muted:#586a72;--line:#dce6e6;--bg:#f4f8f7}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif}main{max-width:1450px;margin:auto;padding:22px}header{display:flex;justify-content:space-between;align-items:center;gap:15px;margin-bottom:16px}h1{font-size:clamp(23px,3vw,34px);line-height:1.15;margin:4px 0}h2{font-size:20px;margin:6px 0}p{margin:8px 0}small,.muted{color:var(--muted)}.brand{font-weight:800;letter-spacing:3px;color:var(--green)}.tag{border:1px solid #c5d8d0;padding:6px 10px;border-radius:20px;font-size:12px;color:var(--green);white-space:nowrap}.notice{border-left:4px solid #bd7a21;background:#fff8e9;padding:12px 15px;margin-bottom:18px;border-radius:6px}.layout{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(290px,1fr);gap:16px}.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:15px;box-shadow:0 3px 14px #183a3410}.diagram{padding:10px;overflow:auto}svg{display:block;width:100%;height:auto;min-width:690px}.controls{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:15px 0}button,select{font:inherit;border:1px solid #cbd9d6;border-radius:8px;background:white;color:var(--ink);padding:9px 13px;cursor:pointer}button.primary{background:var(--green);color:white;border-color:var(--green)}button:disabled{opacity:.42;cursor:not-allowed}button:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid #54acb2;outline-offset:2px}.progress{height:7px;background:#dfe9e5;border-radius:8px;overflow:hidden}.progress div{height:100%;background:var(--green);transition:width .25s}.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-top:12px}.steps button{font-size:12px;padding:7px 4px;line-height:1.2}.steps .active{background:#dcefe6;border-color:var(--green);color:#07523e;font-weight:700}.steps .done{border-color:#b3d1c5}.stepno{font-size:12px;font-weight:800;color:var(--green);letter-spacing:1px}.pinlist{margin:12px 0;border-collapse:collapse;width:100%;font-size:14px}.pinlist td{padding:7px 4px;border-bottom:1px solid var(--line)}.pinlist td:first-child{font-family:ui-monospace,monospace;font-size:13px;font-weight:650}.check{padding:10px;background:#f0f7f3;border-radius:8px;margin:12px 0;display:block}.check input{margin-right:8px;accent-color:var(--green)}.legend{display:flex;gap:14px;flex-wrap:wrap;font-size:12px;color:var(--muted);padding:8px}.swatch{display:inline-block;width:20px;height:4px;vertical-align:middle;border-radius:3px;margin-right:5px}.foot{margin-top:16px;font-size:13px}.foot a{color:var(--green)}.part,.wire{transition:opacity .4s}.part.future{opacity:.18}.wire.future{opacity:0}.part.current .shell{stroke:#198266;stroke-width:3}.wire.current{stroke-width:4.5;stroke-dasharray:10 5;animation:draw 1s linear infinite}.wire{fill:none;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}.wire.data{stroke:#247ac1}.wire.analog{stroke:#8a48ba}.wire.control{stroke:#bd8b35;stroke-dasharray:5 5}.wire.power{stroke:#b6403d}.wire.test{stroke:#168269}.diagram text{font-family:system-ui,sans-serif;fill:var(--ink);font-size:13px}.diagram .sub{font-size:11px;fill:#53666c}.diagram .tiny{font-size:10px}.diagram .white{fill:white}.diagram .shell{fill:white;stroke:#9db7b0;stroke-width:1.5}.diagram .chip{fill:#163f39;stroke:#398b74;stroke-width:1.4}.diagram .label{font-weight:700}.diagram .section{font-size:12px;font-weight:800;letter-spacing:1.2px;fill:#607a71}.diagram .wirelabel{font-size:11px;font-weight:700;paint-order:stroke;stroke:#f7fbf9;stroke-width:5px;stroke-linejoin:round}.diagram .junction{fill:#247ac1}.testbox{background:#e8f4ee;padding:10px;border-radius:8px;margin-top:12px}.testbox[hidden]{display:none} @keyframes draw{to{stroke-dashoffset:-30}}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}@media(max-width:850px){main{padding:12px}.layout{grid-template-columns:1fr}header{align-items:flex-start}.tag{white-space:normal}.steps{grid-template-columns:repeat(3,1fr)}}
</style></head><body><main><header><div><div class="brand">SIGMA / LAB</div><h1>Montaje interactivo de una estación</h1><p class="muted">Olimex ESP32-C6 · 7 sensores · 4 canales electroquímicos</p></div><span class="tag">GUÍA FUNCIONAL · v1</span></header><div class="notice"><strong>Seguridad:</strong> animación didáctica, no un plano de fabricación. Montar sin alimentación. La PCB de los LMP91000, los GPIO MENB, las referencias analógicas y las protecciones todavía requieren validación. No conecta ni controla hardware real.</div>
<div class="layout"><section class="card diagram" aria-label="Esquema de conexiones"><svg id="board" viewBox="0 0 1000 710" role="img" aria-label="Conexiones funcionales de los sensores a ESP32-C6"><rect x="5" y="5" width="990" height="700" rx="15" fill="#f7fbf9" stroke="#d7e4de"/><g id="wires"></g><g id="parts"></g></svg><div class="legend"><span><i class="swatch" style="background:#247ac1"></i>Bus I²C (SDA + SCL)</span><span><i class="swatch" style="background:#8a48ba"></i>Salida analógica</span><span><i class="swatch" style="background:#bd8b35"></i>Selección MENB</span><span><i class="swatch" style="background:#b6403d"></i>Alimentación funcional</span></div><small>Las líneas agrupan señales; no representan conductores individuales. Las alimentaciones se detallan en cada paso.</small></section><aside class="card"><div class="stepno" id="stepno"></div><h2 id="title"></h2><p id="desc"></p><table class="pinlist" id="pins"></table><label class="check"><input type="checkbox" id="check"><span id="checktext"></span></label><div class="testbox" id="testbox" hidden><strong>Verificación virtual</strong><p id="testresult">Selecciona el ensayo para ver el resultado simulado.</p><button id="testbutton">Ejecutar ensayo virtual</button></div><div class="progress" role="progressbar" aria-label="Progreso del tutorial" aria-valuemin="0" aria-valuemax="100"><div id="bar"></div></div><div class="controls"><button id="prev">← Anterior</button><button class="primary" id="next">Siguiente →</button><button id="play">▶ Reproducir</button><button id="reset">Reiniciar</button><label>Ritmo <select id="speed"><option value="8000">Lento (8 s)</option><option value="5000" selected>Normal (5 s)</option><option value="2500">Rápido (2,5 s)</option></select></label></div><div class="steps" id="steps"></div><p class="muted" id="count" aria-live="polite"></p></aside></div><section class="card foot"><strong>Documentación para contrastar antes de montar</strong><p><a href="https://www.olimex.com/Products/IoT/ESP32-C6/ESP32-C6-DevKit-Lipo/open-source-hardware">Olimex ESP32-C6-DevKit-Lipo</a> · <a href="https://github.com/Sensirion/embedded-i2c-sen5x">Sensirion SEN5x</a> · <a href="https://www.ti.com/product/LMP91000">TI LMP91000</a> · <a href="https://www.ti.com/product/ADS1115">TI ADS1115</a>. Consultar también las fichas exactas de cada celda SPEC y de los módulos Adafruit comprados. La caja de electrónica debe permanecer protegida; colocar los sensores de aire en un compartimento ventilado y el BME280 en una garita. La animación no verifica el montaje físico.</p></section></main>
<script>
'use strict';
const steps=[
 {t:'Preparación',s:'Preparar',d:'Aislar panel y batería. Identificar conectores y revisión de la placa. Instalar la electrónica en su soporte sin conectar todavía ninguna fuente.',p:[['Panel / batería','Desconectados'],['ESP32-C6','Sin tensión'],['Sensores','Identificar referencia y pin 1']],c:'He revisado la identificación de los componentes (simulado).'},
 {t:'Distribución de alimentación',s:'Alimentación',d:'El convertidor de 5 V alimentará la ESP32-C6 por una entrada admitida y el SEN55. Una regulación dimensionada de 3,3 V alimentará los demás circuitos. No unir los raíles positivos.',p:[['DC/DC 5 V','Entrada 5 V admitida de la placa'],['3,3 V regulados','Circuitos de 3,3 V'],['GND','Masa común; diseño analógico a validar']],c:'He identificado los raíles independientes y la masa (simulado).'},
 {t:'SCD41 · CO₂',s:'SCD41',d:'Conectar el módulo Adafruit SCD41 al bus compartido. Confirmar la tensión admitida en VIN y las resistencias pull-up del módulo.',p:[['VIN','3,3 V'],['GND','GND común'],['SDA','GPIO6'],['SCL','GPIO7'],['Dirección','0x62']],c:'He identificado los cuatro cables del SCD41 (simulado).'},
 {t:'SEN55 · partículas e índices',s:'SEN55',d:'Alimentar el SEN55 con 5 V, no 3,3 V. Sus señales I²C admiten lógica de 3,3 V. SEL debe estar a masa antes o al aplicar alimentación; NC queda libre.',p:[['1 VDD','5 V'],['2 GND','GND común'],['3 SDA','GPIO6'],['4 SCL','GPIO7'],['5 SEL','GND'],['6 NC','Sin conexión'],['Dirección','0x69']],c:'He identificado SEL, VDD y NC (simulado).'},
 {t:'BME280 · meteorología',s:'BME280',d:'Conectar el módulo Adafruit BME280 al mismo bus I²C; su ubicación final será una garita ventilada y protegida de la radiación solar directa.',p:[['VIN','3,3 V'],['GND','GND común'],['SDI / SDA','GPIO6'],['SCK / SCL','GPIO7'],['Dirección','0x77 prevista; comprobar módulo']],c:'He identificado sus conexiones y ubicación (simulado).'},
 {t:'ADS1115 · conversión analógica',s:'ADS1115',d:'Instalar el ADC de cuatro entradas. Seleccionar 0x49 conectando ADDR a VDD para no coincidir con los LMP91000. A0–A3 quedan reservadas para sus salidas analógicas.',p:[['VIN','3,3 V'],['GND','GND común'],['SDA / SCL','GPIO6 / GPIO7'],['ADDR','VDD (3,3 V) → 0x49'],['ALRT','Sin conectar inicialmente']],c:'He reservado las cuatro entradas analógicas (simulado).'},
 ...[['NO₂','110-507','A0'],['O₃','110-406','A1'],['CO','110-102','A2'],['SO₂','110-601','A3']].map(([gas,model,a],i)=>({t:'SPEC '+model+' · '+gas,s:gas,d:'Conectar los electrodos de esta celda a su propio LMP91000 sobre una PCB diseñada y validada. Mantener el acondicionamiento alimentado y seleccionar individualmente el acceso I²C con MENB activo en bajo. No conectar la celda directamente al ADC ni a la ESP32-C6.',p:[['WE / RE / CE','Electrodos homónimos del LMP91000'],['VDD / AGND / DGND','3,3 V / masas del diseño validado'],['SDA / SCL','GPIO6 / GPIO7'],['MENB','GPIO independiente nº '+(i+1)+' (pendiente)'],['VREF / C1 / C2','Circuito analógico pendiente'],['VOUT',a+' del ADS1115']],c:'He identificado el canal '+a+' y su LMP91000 (simulado).'})),
 {t:'Comprobación antes de encender',s:'Revisión',d:'No energizar el montaje real hasta validar continuidad, polaridad, ausencia de cortocircuitos, tensión de cada raíl, pull-ups, pines MENB y límites del ADC. Las celdas requieren polarización, calibración e intervalos de estabilización específicos.',p:[['5 V / 3,3 V','Separados, medidos bajo carga'],['I²C','0x62, 0x69, 0x77, 0x49'],['0x48','Un LMP91000 seleccionado cada vez'],['A0–A3','Rango permitido del ADC'],['PCB','Validación técnica pendiente']],c:'He leído las comprobaciones necesarias (no es una certificación).'},
 {t:'Prueba virtual del flujo de datos',s:'Ensayo virtual',d:'La animación representa cómo las lecturas digitales y los canales analógicos llegan a la ESP32-C6. El futuro firmware Rust procesará las lecturas y enviará datos por Wi-Fi/MQTT. Aquí no se realizan lecturas reales.',p:[['Digital','SCD41 / SEN55 / BME280 → I²C'],['Analógico','SPEC → LMP91000 → ADS1115 → I²C'],['Salida','ESP32-C6 → Wi-Fi (simulado)']],c:'He comprendido el recorrido de los datos.'}
];
const NS='http://www.w3.org/2000/svg', parts=document.querySelector('#parts'), wires=document.querySelector('#wires');
function el(tag,attrs={},parent=parts,content){let n=document.createElementNS(NS,tag);for(const[k,v]of Object.entries(attrs))n.setAttribute(k,v);if(content!==undefined)n.textContent=content;parent.append(n);return n;}
function txt(parent,x,y,content,cls='',anchor='start'){return el('text',{x,y,class:cls,'text-anchor':anchor},parent,content);}
function group(step){return el('g',{class:'part','data-step':step});}
function rect(g,x,y,w,h,cls='shell',r=9){return el('rect',{x,y,width:w,height:h,rx:r,class:cls},g)}
function box(step,x,y,w,h,title,sub,extra){let g=group(step);rect(g,x,y,w,h);txt(g,x+12,y+22,title,'label');txt(g,x+12,y+40,sub,'sub');if(extra)txt(g,x+12,y+56,extra,'tiny');return g;}
function wire(step,path,cls,label,lx,ly){let g=el('g',{'data-step':step,class:'wire-group'},wires);el('path',{d:path,class:'wire '+cls},g);if(label)txt(g,lx,ly,label,'wirelabel');return g;}
function dot(g,x,y,c){el('circle',{cx:x,cy:y,r:3.6,fill:c},g)}
txt(parts,25,28,'01 · ALIMENTACIÓN Y CONTROL','section');
let supply=box(1,25,43,205,70,'Fuente DC regulada','5 V → placa y SEN55','3,3 V → circuitos compatibles');
let esp=group(0);rect(esp,25,170,205,385,'shell',14);rect(esp,42,187,170,345,'chip',10);el('rect',{x:68,y:215,width:118,height:83,rx:4,fill:'#c8d1d1',stroke:'#ecf0ef'},esp);txt(esp,127,245,'ESP32-C6','label','middle');txt(esp,127,265,'Olimex DevKit-Lipo','tiny','middle');for(let i=0;i<9;i++){el('circle',{cx:54,cy:313+i*20,r:4,fill:'#d4b269'},esp);el('circle',{cx:200,cy:313+i*20,r:4,fill:'#d4b269'},esp)};txt(esp,73,338,'SDA · GPIO6','white');txt(esp,73,358,'SCL · GPIO7','white');txt(esp,73,398,'MENB × 4','white');txt(esp,73,418,'GPIO por definir','white tiny');txt(esp,73,470,'GND / 5 V','white');txt(esp,73,490,'según revisión','white tiny');el('rect',{x:106,y:515,width:45,height:25,rx:4,fill:'#c6cece'},esp);txt(esp,127,576,'Placa principal · vista simbólica','sub','middle');
wire(1,'M127 113 V170','power','5 V',139,144);
txt(parts,280,28,'02 · SENSORES DIGITALES','section');
box(2,280,43,210,70,'SCD41 · CO₂','I²C 0x62 · 3,3 V','VIN / GND / SDA / SCL');
box(3,520,43,210,70,'SEN55 · PM / COV / NOx','I²C 0x69 · 5 V','SEL → GND · NC libre');
box(4,760,43,215,70,'BME280 · T / HR / P','I²C 0x77 · 3,3 V','VIN / GND / SDI / SCK');
wire(2,'M230 335 H255 V140 H385 V113','data','SDA + SCL',270,134);wire(3,'M385 140 H625 V113','data');wire(4,'M625 140 H867 V113','data');
let adc=box(5,280,305,190,222,'ADS1115 · ADC','I²C 0x49 · 3,3 V','ADDR → VDD');
for(let i=0;i<4;i++){txt(adc,450,382+i*37,'A'+i,'label','end');dot(adc,470,378+i*37,'#8a48ba');}
wire(5,'M255 335 H280','data','I²C',238,326);
txt(parts,520,183,'03 · CUATRO CANALES DE GAS','section');
const gases=[['NO₂','110-507'],['O₃','110-406'],['CO','110-102'],['SO₂','110-601']];
for(let i=0;i<4;i++){let y=205+i*103,mid=y+36,st=6+i;
 let afe=box(st,560,y,180,73,'LMP91000 #'+(i+1),'I²C 0x48 · MENB '+(i+1),'VOUT → A'+i);
 let cell=box(st,815,y,160,73,'SPEC '+gases[i][1],gases[i][0]+' · electroquímico','WE / RE / CE');
 wire(st,`M740 ${mid} H815`,'analog','3 electrodos',749,mid-7);
 let end=378+i*37,track=510+i*11;
 wire(st,`M560 ${mid} H${track} V${end} H470`,'analog','A'+i,480,end-6);
 // Shared I2C and independent MENB are represented by a labeled control trunk below, not pin-level traces.
}
let control=box(6,280,590,695,84,'Bus I²C + cuatro controles MENB','SDA GPIO6 · SCL GPIO7 · selección individual de cada LMP91000','VREF, polarización y asignación GPIO: pendientes de diseño');
wire(6,'M230 400 H245 V632 H280','control','MENB',248,618);
// Keep power details in the pin tables, avoiding a misleading physical wiring netlist.
let note=group(1);txt(note,25,615,'Alimentación por componente:','label');txt(note,25,634,'5 V · 3,3 V · GND','sub');txt(note,25,651,'Consultar el paso activo.','sub');
let test=group(11);rect(test,770,131,205,43,'shell');txt(test,872,149,'Wi-Fi / MQTT','label','middle');txt(test,872,164,'Flujo simulado','tiny','middle');wire(11,'M230 192 H255 V167 H770','test');
let current=0,timer=null,checked=new Set();const $=id=>document.getElementById(id);
function render(){const s=steps[current];$('stepno').textContent=`PASO ${current+1} DE ${steps.length}`;$('title').textContent=s.t;$('desc').textContent=s.d;$('pins').replaceChildren();for(const [a,b] of s.p){const tr=document.createElement('tr');for(const v of [a,b]){let td=document.createElement('td');td.textContent=v;tr.append(td)}$('pins').append(tr)}$('checktext').textContent=s.c;$('check').checked=checked.has(current);let percent=Math.round(current/(steps.length-1)*100);$('bar').style.width=percent+'%';document.querySelector('.progress').setAttribute('aria-valuenow',percent);$('prev').disabled=current===0;$('next').disabled=current===steps.length-1;$('testbox').hidden=current!==11;$('testresult').textContent='Selecciona el ensayo para ver el resultado simulado.';$('count').textContent=`${checked.size} de ${steps.length} pasos revisados · avance visual ${percent}%`;document.querySelectorAll('.part,.wire-group').forEach(g=>{const step=+g.dataset.step;g.classList.toggle('future',step>current);g.classList.toggle('current',step===current);g.style.opacity=step>current?(g.classList.contains('part')?'.17':'0'):'1';g.querySelectorAll('.wire').forEach(w=>w.classList.toggle('current',step===current));});document.querySelectorAll('#steps button').forEach((b,i)=>{b.classList.toggle('active',i===current);b.classList.toggle('done',checked.has(i));b.setAttribute('aria-current',i===current?'step':'false')});if(current===steps.length-1)stop();}
function stop(){if(timer!==null)clearInterval(timer);timer=null;$('play').textContent='▶ Reproducir'}
function go(n){current=Math.max(0,Math.min(steps.length-1,n));render()}
function play(){if(timer!==null){stop();return}if(current===steps.length-1)go(0);$('play').textContent='Ⅱ Pausar';timer=setInterval(()=>go(current+1),Number($('speed').value))}
steps.forEach((s,i)=>{const b=document.createElement('button');b.textContent=`${i+1}. ${s.s}`;b.addEventListener('click',()=>{stop();go(i)});$('steps').append(b)});
$('prev').onclick=()=>{stop();go(current-1)};$('next').onclick=()=>{stop();go(current+1)};$('play').onclick=play;$('reset').onclick=()=>{stop();checked.clear();go(0)};$('speed').onchange=()=>{if(timer!==null){stop();play()}};$('check').onchange=()=>{if($('check').checked)checked.add(current);else checked.delete(current);$('count').textContent=`${checked.size} de ${steps.length} pasos revisados · avance visual ${Math.round(current/(steps.length-1)*100)}%`;document.querySelectorAll('#steps button')[current].classList.toggle('done',checked.has(current))};$('testbutton').onclick=()=>{$('testresult').textContent='Simulación: 3 módulos digitales y 4 canales analógicos representados; flujo de datos hacia la ESP32-C6. No se han medido tensiones ni sensores reales.'};render();
</script></body></html>


<svg font-family="-apple-system-body, ui-sans-serif, -apple-system, system-ui, &quot;Segoe UI&quot;, Helvetica, &quot;Apple Color Emoji&quot;, Arial, sans-serif, &quot;Segoe UI Emoji&quot;, &quot;Segoe UI Symbol&quot;" font-weight="400" data-d-component="svg" fill="currentColor" style="color:rgb(13, 13, 13)" viewBox="0 0 340 350" width="100%" xmlns="http://www.w3.org/2000/svg"><defs><pattern id="solar" width="25" height="19" patternUnits="userSpaceOnUse"><rect width="25" height="19" fill="#204975" stroke="#90b5d6" stroke-width="1"/></pattern></defs><rect x="163" y="58" width="13" height="274" rx="2" fill="#94a3b8"/><path d="M66 70 L243 23 L277 64 L99 111 Z" fill="url(#solar)" stroke="#94a3b8" stroke-width="4"/><text x="169" y="14" font-size="12" fill="currentColor" text-anchor="middle">Panel solar 100 W</text><rect x="84" y="126" width="169" height="119" rx="5" fill="#dbe4eb" stroke="#64748b" stroke-width="2"/><path d="M72 126 L168 108 L265 126 L265 135 L72 135 Z" fill="#94a3b8" stroke="#64748b"/><rect x="96" y="143" width="145" height="90" rx="4" fill="#edf2f6" stroke="#64748b"/><text x="168" y="161" font-size="12" fill="#26384a" font-weight="bold" text-anchor="middle">Caja IP66 cerrada</text><text x="168" y="179" font-size="11" fill="#26384a" text-anchor="middle">ESP32-C6 · MPPT</text><text x="168" y="195" font-size="11" fill="#26384a" text-anchor="middle">Batería · protecciones</text><text x="168" y="211" font-size="11" fill="#26384a" text-anchor="middle">PCB · ADC</text><rect x="114" y="245" width="10" height="8" rx="2" fill="#64748b"/><rect x="142" y="245" width="10" height="8" rx="2" fill="#64748b"/><rect x="195" y="245" width="10" height="8" rx="2" fill="#64748b"/><rect x="220" y="245" width="10" height="8" rx="2" fill="#64748b"/><rect x="85" y="270" width="164" height="47" rx="5" fill="#e2ece7" stroke="#559477"/><path d="M94 308 v5" stroke="#559477" stroke-width="2"/><path d="M107 308 v5" stroke="#559477" stroke-width="2"/><path d="M120 308 v5" stroke="#559477" stroke-width="2"/><path d="M133 308 v5" stroke="#559477" stroke-width="2"/><path d="M146 308 v5" stroke="#559477" stroke-width="2"/><path d="M159 308 v5" stroke="#559477" stroke-width="2"/><path d="M172 308 v5" stroke="#559477" stroke-width="2"/><path d="M185 308 v5" stroke="#559477" stroke-width="2"/><path d="M198 308 v5" stroke="#559477" stroke-width="2"/><path d="M211 308 v5" stroke="#559477" stroke-width="2"/><path d="M224 308 v5" stroke="#559477" stroke-width="2"/><path d="M237 308 v5" stroke="#559477" stroke-width="2"/><text x="167" y="286" font-size="11" fill="#265c45" font-weight="bold" text-anchor="middle">Módulo ventilado</text><text x="167" y="300" font-size="10" fill="#265c45" text-anchor="middle">SEN55 · SCD41 · SPEC</text><path d="M252 200 H295 V232" fill="none" stroke="#94a3b8" stroke-width="5"/><path d="M274 232 L285 225 H305 L316 232 Z" fill="#f3f4f6" stroke="#94a3b8"/><path d="M274 241 L285 234 H305 L316 241 Z" fill="#f3f4f6" stroke="#94a3b8"/><path d="M274 250 L285 243 H305 L316 250 Z" fill="#f3f4f6" stroke="#94a3b8"/><path d="M274 259 L285 252 H305 L316 259 Z" fill="#f3f4f6" stroke="#94a3b8"/><path d="M274 268 L285 261 H305 L316 268 Z" fill="#f3f4f6" stroke="#94a3b8"/><text x="295" y="286" font-size="10" fill="currentColor" text-anchor="middle">BME280</text><path d="M107 340 v-17 m-4 5 l4 -5 4 5" fill="none" stroke="#16a34a" stroke-width="2"/><path d="M153 340 v-17 m-4 5 l4 -5 4 5" fill="none" stroke="#16a34a" stroke-width="2"/><path d="M214 340 v-17 m-4 5 l4 -5 4 5" fill="none" stroke="#16a34a" stroke-width="2"/></svg>
Licencia del código: [MIT](LICENSE).
