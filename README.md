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

> **Estado del proyecto:** el diseño de compra propuesto usa ESP32-C6 y sensores SPEC. El código publicado es v0.4, para Linux/Olimex A64 y Alphasense; las diez estaciones simulan las 12 variables; en modo real, los gases adicionales siguen restringidos a SIGMA-10. El nuevo firmware, las calibraciones individuales y el prototipo están pendientes. Los presupuestos antiguos del repositorio no corresponden a este nuevo diseño.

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

Arquitectura objetivo. `mqtt-hibrido` reúne el servidor Rust con su API HTTP y el transporte MQTT experimental para nodos Linux. El firmware ESP32-C6 sigue pendiente.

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
| HTTPS POST | API de recepción original y compatibilidad | Peticiones sencillas, autenticadas y fáciles de depurar. El puente MQTT experimental llama a la API mediante HTTP **solo en localhost**, no por Internet. |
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

- **Fiabilidad:** no basta el PUBACK de MQTT: el nodo conserva la muestra local hasta recibir un ACK de aplicación después de que la API confirme el almacenamiento. La clave nodo + fecha evita duplicados; el transporte MQTT experimental mantiene esta lógica.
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

**Estado del código (`mqtt-hibrido`):** conserva la API de recepción HTTPS POST y añade el puente MQTT experimental y la demo local. El cambio automático de MQTT a HTTPS directo, el firmware ESP32-C6 y las actualizaciones OTA completas están pendientes de implementación o validación.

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

No necesitas sensores para ejecutar la simulación MQTT. La demo crea un broker aislado en localhost, un puente Python, el servidor Rust y diez nodos simulados; no es una instalación de producción.

**Instala Git y las dependencias:**

```bash
sudo apt update
sudo apt install -y git build-essential pkg-config curl python3 python3-venv nodejs ca-certificates mosquitto mosquitto-clients
git clone --branch mqtt-hibrido https://github.com/RiveMaster/SIGMA-Rust.git
cd SIGMA-Rust
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source "$HOME/.cargo/env"
```

**Compila y ejecuta:**

```bash
cargo test --all-targets
cargo build --release
test -f tokens.json || python3 deploy/generar_tokens.py
python3 -m venv .venv
.venv/bin/python -m pip install "paho-mqtt>=2,<3"
.venv/bin/python deploy/demo.py
```

Abre `http://localhost:8080`. Si accedes desde otro ordenador, ejecuta allí:

```bash
ssh -L 8080:127.0.0.1:8080 usuario@IP_SERVIDOR
```

Usa Ctrl+C para detener la demo. Para actualizar el repositorio:

```bash
git fetch origin
git switch mqtt-hibrido
git pull --ff-only origin mqtt-hibrido
cargo build --release
```

No regeneres los tokens existentes. La demo simula las 12 variables en las diez estaciones, con una muestra cada cinco segundos y valores independientes. Comprueba en la API que SQLite ha recibido una muestra nueva y completa de cada nodo antes de anunciar `Comprobación OK: 10/10 nodos, 12/12 variables por nodo`. Si faltan lecturas, indica los nodos y campos pendientes (espera máxima de 120 segundos). Los datos reales permanecen separados. En modo real, el lector de gases de referencia sigue limitado al nodo Pro; el firmware ESP32-C6 y las calibraciones individuales siguen pendientes.

### Si Mosquitto no puede abrir el archivo de la demo en Ubuntu 26.04

Ejecuta `sudo journalctl -k --since "10 minutes ago" | grep -i mosquitto`. Si aparece una denegación de AppArmor para `/tmp/sigma-mqtt-.../broker/mosquitto.conf`, el perfil del paquete impide leer la configuración temporal privada. Comprueba primero que existe `/etc/apparmor.d/mosquitto` y que incluye `<local/mosquitto>`.

Añade una excepción de solo lectura limitada a los tres archivos del broker cuyo propietario es el usuario que ejecuta la demo:

```bash
sudo mkdir -p /etc/apparmor.d/local
sudo touch /etc/apparmor.d/local/mosquitto
rule='owner /tmp/sigma-mqtt-*/broker/{mosquitto.conf,passwd,acl} r,'
sudo grep -Fxq "$rule" /etc/apparmor.d/local/mosquitto || printf '%s\n' "$rule" | sudo tee -a /etc/apparmor.d/local/mosquitto
sudo apparmor_parser -r /etc/apparmor.d/mosquitto
```

No desactives AppArmor. Ejecuta `.venv/bin/python deploy/demo.py` como usuario habitual, sin sudo. Si el perfil tiene otro nombre, consulta sus inclusiones locales antes de aplicar la regla. La demo conserva las credenciales privadas, el listener 127.0.0.1:18883 y la autenticación MQTT.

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
<svg font-family="-apple-system-body, ui-sans-serif, -apple-system, system-ui, &quot;Segoe UI&quot;, Helvetica, &quot;Apple Color Emoji&quot;, Arial, sans-serif, &quot;Segoe UI Emoji&quot;, &quot;Segoe UI Symbol&quot;" font-weight="400" data-d-component="svg" fill="currentColor" style="color:rgb(13, 13, 13)" viewBox="0 0 340 350" width="100%" xmlns="http://www.w3.org/2000/svg"><defs><pattern id="solar" width="25" height="19" patternUnits="userSpaceOnUse"><rect width="25" height="19" fill="#204975" stroke="#90b5d6" stroke-width="1"/></pattern></defs><rect x="163" y="58" width="13" height="274" rx="2" fill="#94a3b8"/><path d="M66 70 L243 23 L277 64 L99 111 Z" fill="url(#solar)" stroke="#94a3b8" stroke-width="4"/><text x="169" y="14" font-size="12" fill="currentColor" text-anchor="middle">Panel solar 100 W</text><rect x="84" y="126" width="169" height="119" rx="5" fill="#dbe4eb" stroke="#64748b" stroke-width="2"/><path d="M72 126 L168 108 L265 126 L265 135 L72 135 Z" fill="#94a3b8" stroke="#64748b"/><rect x="96" y="143" width="145" height="90" rx="4" fill="#edf2f6" stroke="#64748b"/><text x="168" y="161" font-size="12" fill="#26384a" font-weight="bold" text-anchor="middle">Caja IP66 cerrada</text><text x="168" y="179" font-size="11" fill="#26384a" text-anchor="middle">ESP32-C6 · MPPT</text><text x="168" y="195" font-size="11" fill="#26384a" text-anchor="middle">Batería · protecciones</text><text x="168" y="211" font-size="11" fill="#26384a" text-anchor="middle">PCB · ADC</text><rect x="114" y="245" width="10" height="8" rx="2" fill="#64748b"/><rect x="142" y="245" width="10" height="8" rx="2" fill="#64748b"/><rect x="195" y="245" width="10" height="8" rx="2" fill="#64748b"/><rect x="220" y="245" width="10" height="8" rx="2" fill="#64748b"/><rect x="85" y="270" width="164" height="47" rx="5" fill="#e2ece7" stroke="#559477"/><path d="M94 308 v5" stroke="#559477" stroke-width="2"/><path d="M107 308 v5" stroke="#559477" stroke-width="2"/><path d="M120 308 v5" stroke="#559477" stroke-width="2"/><path d="M133 308 v5" stroke="#559477" stroke-width="2"/><path d="M146 308 v5" stroke="#559477" stroke-width="2"/><path d="M159 308 v5" stroke="#559477" stroke-width="2"/><path d="M172 308 v5" stroke="#559477" stroke-width="2"/><path d="M185 308 v5" stroke="#559477" stroke-width="2"/><path d="M198 308 v5" stroke="#559477" stroke-width="2"/><path d="M211 308 v5" stroke="#559477" stroke-width="2"/><path d="M224 308 v5" stroke="#559477" stroke-width="2"/><path d="M237 308 v5" stroke="#559477" stroke-width="2"/><text x="167" y="286" font-size="11" fill="#265c45" font-weight="bold" text-anchor="middle">Módulo ventilado</text><text x="167" y="300" font-size="10" fill="#265c45" text-anchor="middle">SEN55 · SCD41 · SPEC</text><path d="M252 200 H295 V232" fill="none" stroke="#94a3b8" stroke-width="5"/><path d="M274 232 L285 225 H305 L316 232 Z" fill="#f3f4f6" stroke="#94a3b8"/><path d="M274 241 L285 234 H305 L316 241 Z" fill="#f3f4f6" stroke="#94a3b8"/><path d="M274 250 L285 243 H305 L316 250 Z" fill="#f3f4f6" stroke="#94a3b8"/><path d="M274 259 L285 252 H305 L316 259 Z" fill="#f3f4f6" stroke="#94a3b8"/><path d="M274 268 L285 261 H305 L316 268 Z" fill="#f3f4f6" stroke="#94a3b8"/><text x="295" y="286" font-size="10" fill="currentColor" text-anchor="middle">BME280</text><path d="M107 340 v-17 m-4 5 l4 -5 4 5" fill="none" stroke="#16a34a" stroke-width="2"/><path d="M153 340 v-17 m-4 5 l4 -5 4 5" fill="none" stroke="#16a34a" stroke-width="2"/><path d="M214 340 v-17 m-4 5 l4 -5 4 5" fill="none" stroke="#16a34a" stroke-width="2"/></svg>
Licencia del código: [MIT](LICENSE).
