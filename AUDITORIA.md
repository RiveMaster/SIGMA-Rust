# Auditoría SIGMA v0.4.0

## Alcance y resultados
Fuente de partida: ZIP original sigma_rust.zip (v0.2.0) y requisitos de las diapositivas de licitación SIGMA (10 colegios, servidor municipal, fotovoltaica y batería, software/hardware abierto, techo 12.000 €). Se revisaron las directrices OMS 2021 y documentación de fabricantes. La propuesta v0.3 anterior se comunicó en texto, pero no estaba implementada en el ZIP v0.2.0.

Se realizaron dos ciclos completos de diez rondas. Tras el primero se mejoró la adquisición de tensiones brutas para permitir calibración sin concentraciones publicadas y se amplió la prueba SQL de ozono. Se reinició el contador. Resultado final en AUDITORIA_RESULTADOS.txt: diez rondas consecutivas, cada una con diez grupos de comprobaciones disponibles (100/100). Se ejecutaron SQL real en SQLite Python, verificación sintáctica JavaScript con Node, generación de tokens y comprobaciones estructurales y aritméticas de código/documentación. No equivalen a 100 ensayos de hardware ni a diez compilaciones Rust. No se dispone de rustc/cargo, ni conectividad para descargarlo, ni placa ni sensores. GitHub Actions se incluye para la futura ejecución de Cargo; no se ha ejecutado. Los resultados son reproducibles con Python 3.11+ y Node.js.

## Hallazgos y correcciones
1. Cobertura sanitaria incompleta: se contemplan seis contaminantes de OMS; 10 nodos Basic y un candidato Pro (SIGMA-10) sujeto a presupuesto y validación. NOx no se interpreta como NO₂.
2. SEN55: límite máximo de 50 °C, no 60 °C. SCD41: hasta 60 °C. Meteorología faltante o HR >90% inhiben lecturas afectadas; no garantiza ausencia de condensación.
3. Gas electroquímico: lectura de ocho señales de dos ADS1115, control de rango, estabilización de 24 h tras arranque, registro de tensiones sin calibración, modelo experimental por sensor y bloqueo de concentraciones no autorizadas. NO₂/O₃ se separan en ppb, no por sustracción de masas. Sin coeficientes reales no se producen concentraciones de gases reales.
4. Unidades: CO mg/m³; PM, NO₂, O₃, SO₂ µg/m³. Gases convertidos a masa de referencia a 293.15 K / 101325 Pa. Datos ausentes: null.
5. Ventanas: 24 h y 8 h según contaminante, minutos distintos completos, cobertura ≥75% (regla interna), exclusión de calibraciones no autorizadas. No se implementan todavía referencias anuales o temporada de ozono.
6. Presupuesto: 11.450 € base; ampliación condicionada de hasta 550 € (total objetivo 12.000 €). No hay precio confirmado de sensores/ISB/calibración y no se debe comprometer la compra. Si no cabe, mantener Basic y datos de referencia regional claramente separados.
7. Energía: 146.25 Wh/día en hipótesis de 1.5 HSP y eficiencia 65%; consumo máximo de equilibrio ~6.09 W. Autonomía 5.33 días teóricos a 4 W, 3.56 a 6 W. Medición real, PVGIS y seguridad eléctrica/mecánica pendientes.
8. Persistencia: duplicados exactos idempotentes, distintos 409, rechazo 409/422 preservado en cuarentena sin sobrescritura, solo HTTP 200 confirma eliminación de pendiente. Credenciales y datos reales excluidos de Git.
9. Panel: seis contaminantes, ventanas y unidades, aviso de atraso, identificación de simulación y calibración. Los datos ausentes no equivalen a cero; no se afirma seguridad sanitaria por estar bajo referencia.
10. Documentación: manual revisado, contrato de calibración, presupuesto, CI y pruebas reproducibles. No se incluye la licitación original ni credenciales.

## Puertas de aceptación pendientes (antes de adquirir 10 nodos)
- Compilar en Linux ARM64 y x86_64; `cargo test --all-targets`, `cargo build --release`, demo completa y pruebas HTTP de autorización, idempotencia, cuarentena y recuperación.
- Medir tensiones, pull-ups, I2C, ganancia y ruido de ISB/ADC; validar conexiones, alimentación y condiciones ambientales de los sensores. Confirmar referencias de módulos y obtener cotizaciones.
- Co-ubicación con instrumentos de referencia bajo autorización; evaluar incertidumbre, sesgo, interferencias, humedad, deriva y límite de detección cerca de los valores OMS; no aceptar un modelo que no supere la validación independiente. No hay homologación oficial.
- Medir energía real en invierno, validar cobertura Wi-Fi y acceso TLS, ubicación y montaje seguro; ensayar cortes de energía y recuperación.
- Cerrar precio con IVA, instalación, calibración y reserva; comprobar alcance interior si el Ayuntamiento exige también aulas. Integración automática de datos públicos, análisis anual, temporada de ozono y modelos IA pendientes.

## Fuentes verificadas
- OMS ficha: https://www.who.int/es/news-room/fact-sheets/detail/ambient-%28outdoor%29-air-quality-and-health
- OMS tabla: https://www.ncbi.nlm.nih.gov/books/NBK574582/table/fm-ch1.tab1/
- Sensirion SEN55: https://sensirion.com/products/catalog/SEN55
- Sensirion SCD41: https://sensirion.com/products/catalog/SCD41
- Olimex hardware abierto: https://www.olimex.com/Products/OLinuXino/A64/A64-OLinuXino/open-source-hardware
- Alphasense OX: https://www.alphasense.com/products/view-by-target-gas/ox-b431
- Smart Citizen electroquímica: https://docs.smartcitizen.me/knowledge/air/chemical/Alphasense_Electrochemical/
- Texas Instruments ADS1115: https://www.ti.com/product/ADS1115
- Red La Rioja: https://www.larioja.org/medio-ambiente/es/atmosfera/calidad-aire/estaciones-medicion
