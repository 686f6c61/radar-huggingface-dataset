# OpenTrion/owliday2026

## Resumen

owliday2026 es un detector de objetos TinyML derivado de Ultralytics YOLO26n, desarrollado por OpenTrion para detectar y contar una mascota con forma de búho (la mascota de reelyActive) en imágenes de una cámara de baja resolución. El modelo está pensado para ejecutarse en un microcontrolador ESP32-S3 dentro del firmware open source LUCIE (modo Watcher, perfil owl), lo que lo convierte en un caso de uso de visión por computador en el extremo (edge AI) con recursos muy limitados.

Técnicamente es un YOLO26n de una sola clase afinado sobre 1.900 imágenes sintéticas de 160×120 y exportado a TFLite con cuantización completa a int8, con una entrada de 128×96 y 252 anclas de salida. El modelo base es Ultralytics/YOLO26 y la licencia es AGPL-3.0 por herencia de los pesos originales. Su relevancia actual radica en demostrar un pipeline completo de detección en un microcontrolador de gama baja con operadores TFLite Micro y sin necesidad de GPU.

No se dispone de información sobre el número exacto de parámetros del modelo, su longitud de contexto (no aplica, es un detector) ni resultados de benchmarks estándar; la model card solo reporta métricas sobre el conjunto sintético de validación y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (Ultralytics), detector de una sola clase, exportado a TFLite |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | int8 completa (full integer quantization), calibrada sobre 304 imágenes |
| Idiomas soportados | no aplica (modelo de visión); la model card está en francés |
| Licencia | AGPL-3.0 |
| Formato de pesos | TFLite (`best_full_integer_quant_dw.tflite`, 2.708.024 bytes) y PyTorch Ultralytics (`best.pt`, 5.331.525 bytes) |
| Entrada | tensor `1×96×128×3` int8 (RGB 128×96, valor = píxel − 128) |
| Salida | tensor `1×5×252` int8 (cx, cy, w, h, score owl por ancla) |
| Operadores | 16 operadores TFLite Micro; convoluciones agrupadas reescritas como `DEPTHWISE_CONV_2D` |
| Post-procesado | cabeza cruda sin NMS integrada; umbral de score 0,5 y NMS con IoU 0,7 en el firmware |
| SHA-256 del `.tflite` | `6eab3a38d3e4cb4c9ad70d65b42e48ad3db133578b1d69198353f573e1a4aac5` |

## Arquitectura y entrenamiento

El modelo parte de YOLO26n preentrenado sobre COCO por Ultralytics y se afina durante 30 épocas con `imgsz` 128 y semilla 44. El conjunto de entrenamiento consta de 1.900 imágenes sintéticas de 160×120 en las que la mascota se superpone sobre fotografías de interiores de COCO; los detalles de origen, anotación y aumentos se documentan en el archivo `DONNEES_ENTRAINEMENT.md` del repositorio. La cuantización es int8 completa, calibrada con 304 imágenes del propio conjunto de entrenamiento, y el export a TFLite reescribe las convoluciones agrupadas como operaciones depthwise para reducir el conjunto de operadores a 16, todos compatibles con TFLite Micro.

La innovación principal no está en la arquitectura (es un YOLO26n estándar) sino en el pipeline de despliegue: entrada reducida a 128×96, salida de 252 anclas con cinco valores por ancla y post-procesado mínimo en el firmware. La imagen de la cámara (160×120) se reescala a 128×96 sin bandas. El modelo se integra en el firmware LUCIE (licencia MIT) mediante un script de descarga que verifica el hash SHA-256 del `.tflite`.

## Capacidades

- Detección de objetos de una sola clase: localiza y cuenta la mascota búho en imágenes RGB de baja resolución.
- Salida de cajas delimitadoras en formato centro-x, centro-y, ancho y altura normalizados respecto a la entrada, más un score de clase `owl`.
- Inferencia en microcontrolador ESP32-S3 mediante TFLite Micro, sin necesidad de GPU ni de sistema operativo completo.
- Post-procesado configurable en el firmware: umbral de score y NMS con IoU ajustable (valores por defecto 0,5 y 0,7).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de un solo paso.
- No dispone de modo thinking ni de otras capacidades especiales más allá de la detección.

## Casos de uso

- Conteo automático de la mascota en una cámara de interior: el modelo detecta y cuenta búhos en imágenes de 160×120 reescaladas a 128×96, adecuado para aplicaciones de vigilancia o inventario en el hogar con un ESP32-S3 y una cámara de bajo coste.
- Firmware de dispositivos IoT con presupuesto de memoria muy reducido: el `.tflite` ocupa 2,7 MB y usa 16 operadores TFLite Micro, lo que permite integrarlo en placas como la XIAO ESP32-S3 Sense sin memoria externa adicional.
- Prototipado de edge AI en educación e investigación: sirve como ejemplo reproducible de un pipeline completo (entrenamiento Ultralytics, export TFLite int8, calibración, verificación de hash y despliegue en microcontrolador).
- Aplicaciones de detección de un objeto concreto en escenarios controlados: al estar entrenado sobre fondos de interior de COCO, es adecuado para entornos domésticos u oficinas con iluminación similar.
- Integración en el firmware LUCIE (modo Watcher, perfil owl): el script `fetch_models.py` del repositorio descarga y verifica el modelo, y el README explica cómo compilar, flashear y lanzar el modo owliday en una XIAO ESP32-S3 Sense.
- Filtro de presencia en cámaras de bajo consumo: al ser un detector de una sola clase y salida pequeña (252 anclas), puede ejecutarse de forma continua en un microcontrolador para activar eventos cuando aparece la mascota.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (COCO mAP, latencia, throughput) en la información disponible. La model card solo reporta métricas sobre el conjunto sintético propio, con umbral de score 0,5:

| Metrica | Valor |
|---|---|
| Exactitud del número de búhos (validación, sintético) | 94,7 % de las imágenes |
| Exactitud del número de búhos (test, sintético) | 97,4 % de las imágenes |
| Falsas detecciones en 80 imágenes sin búho | 0 |
| Latencia en placa | no medida |
| Memoria en placa | no medida |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU de microcontrolador con TFLite Micro.
- GPU recomendadas: no requiere GPU para inferencia; para el reentrenamiento con Ultralytics se recomienda una GPU consumer (por ejemplo, RTX 3060 o superior) o una A100/H100 si se amplía el conjunto de datos.
- Cabe en consumer GPU: sí, y también en microcontroladores; el `.tflite` ocupa 2,7 MB y el `.pt` 5,3 MB.
- Opciones de despliegue: TFLite Micro en ESP32-S3 (vía firmware LUCIE); el `.pt` puede ejecutarse con Ultralytics en Python para validación o reentrenamiento.
- Latencia y throughput estimados: no disponibles; la model card indica explícitamente que la latencia y la memoria en la placa aún no se han medido para este modelo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el modelo deriva de Ultralytics/YOLO26 (YOLO26n), pero no se han publicado datos comparativos de parámetros, contexto ni rendimiento frente a otras alternativas TinyML en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| owliday2026 | no disponible | no aplica | 94,7 % val / 97,4 % test (sintético) | AGPL-3.0 | Hugging Face |
| Ultralytics/YOLO26 (base) | no disponible | no aplica | no disponible | AGPL-3.0 | Ultralytics |
| Alternativas TinyML | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Nunca se ha evaluado sobre fotografías reales de la mascota: el rendimiento en condiciones reales es desconocido.
- Entrenado con un único dibujo de la mascota y solo con piezas de interior; una versión impresa, de peluche o vista de lado puede no detectarse.
- La latencia y el consumo de memoria en la placa ESP32-S3 no se han medido todavía.
- El conjunto de entrenamiento es sintético (1.900 imágenes) y los fondos provienen de COCO; el modelo puede degradarse con iluminación, ángulos o escenas distintas.
- Licencia AGPL-3.0 para el modelo (`.tflite` y `.pt`) por derivar de pesos YOLO26n de Ultralytics; el uso comercial está sujeto a las obligaciones de la AGPL.
- La mascota y su dibujo pertenecen a reelyActive, que conserva todos los derechos y solo autorizó su uso para este modelo; no están cubiertos por la licencia del modelo.
- El firmware LUCIE tiene licencia MIT, distinta de la del modelo.
- El post-procesado (umbral de score y NMS) debe implementarse en el firmware; el `.tflite` devuelve la cabeza cruda sin NMS integrada.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTrion/owliday2026
- Firmware LUCIE: https://codeberg.org/opentrion/lucie
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
