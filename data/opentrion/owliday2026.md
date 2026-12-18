# OpenTrion/owliday2026

## Resumen

owliday2026 es un modelo de deteccion de objetos basado en YOLO26n, afinado por OpenTrion para detectar y contar una unica clase: la mascota "hibou" (buho) de reelyActive. El modelo esta pensado para ejecutarse en un microcontrolador ESP32-S3 dentro del firmware open source LUCIE (modo Watcher, perfil owl), lo que lo situa en el ambito del TinyML y la IA en el borde.

Tecnicamente es un YOLO26n preentrenado en COCO y afinado durante 30 epocas sobre 1.900 imagenes sinteticas de 160x120, exportado a TFLite con cuantizacion completa int8 y una entrada de 128x96 pixeles. El artefacto principal ocupa 2.708.024 bytes y se ejecuta con 16 operadores TFLite Micro, con las convoluciones agrupadas reescritas como `DEPTHWISE_CONV_2D`.

Su relevancia radica en que demuestra un flujo completo de despliegue de un detector YOLO en un MCU con recursos muy limitados: 557 ms por inferencia y 269 Ko de memoria de trabajo en PSRAM sobre una XIAO ESP32-S3 Sense. Es un caso practico de cuantizacion int8 y optimizacion de operadores para hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, derivado de Ultralytics/YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | int8 completo (calibrado sobre 304 imagenes de entrenamiento) |
| Idiomas soportados | no aplica (modelo de vision); la documentacion esta en frances |
| Licencia | AGPL-3.0 |
| Formato de pesos | TFLite (`best_full_integer_quant_dw.tflite`, 2.708.024 bytes) y PyTorch Ultralytics (`best.pt`, 5.331.525 bytes) |

Datos adicionales relevantes:

| Parametro | Valor |
|---|---|
| Entrada del modelo TFLite | `1x96x128x3` int8, imagen RGB 128x96 (valor = pixel - 128) |
| Salida del modelo TFLite | `1x5x252` int8 (252 anclas: centro x, centro y, ancho, alto, score `owl`) |
| Numero de clases | 1 (`owl`) |
| SHA-256 del `.tflite` | `6eab3a38d3e4cb4c9ad70d65b42e48ad3db133578b1d69198353f573e1a4aac5` |
| Operadores TFLite Micro | 16 |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

El modelo parte de YOLO26n preentrenado sobre COCO por Ultralytics y se afina durante 30 epocas con `imgsz` 128 y semilla 44. El conjunto de entrenamiento consta de 1.900 imagenes sinteticas de 160x120 en las que la mascota se compone sobre fotografias de interiores de COCO; los detalles de origen, tamano, anotacion y aumentos se documentan en `DONNEES_ENTRAINEMENT.md`. La cuantizacion es int8 completa, calibrada con 304 imagenes de entrenamiento.

La exportacion a TFLite Micro reescribe las convoluciones agrupadas como `DEPTHWISE_CONV_2D` para reducir el numero de operadores a 16. El modelo entrega una cabeza cruda sin NMS integrada: el firmware LUCIE filtra las cajas con score mayor o igual que 0,5 y aplica despues una NMS con umbral de IoU de 0,7. La imagen de 160x120 de la camara se reduce a 128x96 sin bandas antes de la inferencia.

## Capacidades

- Deteccion de objetos de una unica clase: la mascota "hibou" de reelyActive.
- Conteo de instancias: el modelo puede devolver mas de una deteccion por imagen (hasta 252 anclas).
- Salida en formato de cajas delimitadoras normalizadas (centro x, centro y, ancho, alto) mas score de clase.
- Inferencia en microcontrolador ESP32-S3 mediante TFLite Micro, con 16 operadores.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un detector de vision puro.
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Vigilancia de camara embebida en interiores: el modelo detecta y cuenta la mascota en el flujo de una camara de 160x120 reducido a 128x96, con 557 ms por inferencia en una XIAO ESP32-S3 Sense, adecuado para aplicaciones de baja frecuencia de muestreo.
- Firmware de bajo consumo con LUCIE: se integra en el modo Watcher (perfil owl) del firmware open source MIT, verificando la integridad del `.tflite` mediante SHA-256 en el script `fetch_models.py`.
- Prototipado TinyML sobre MCU: sirve como referencia reproducible de un pipeline YOLO26n -> PyTorch -> TFLite int8 con reescritura de convoluciones agrupadas a `DEPTHWISE_CONV_2D`.
- Demostraciones de conteo de objetos en el borde: al devolver score por ancla y permitir NMS configurable (score >= 0,5, IoU 0,7), se puede ajustar la sensibilidad para contar instancias en escenas controladas.
- Validacion de cuantizacion int8 en hardware real: el repositorio incluye tanto `best.pt` como el `.tflite` calibrado, lo que permite comparar precision float frente a int8 en el mismo conjunto sintetico.
- Educacion y talleres de IA en el borde: el flujo completo (descarga verificada, compilacion, flasheo y ejecucion en XIAO ESP32-S3 Sense) esta documentado en el README de LUCIE.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud del conteo (validacion, umbral 0,5) | 94,7 % de imagenes con numero de hibous exacto |
| Exactitud del conteo (test, umbral 0,5) | 97,4 % de imagenes con numero de hibous exacto |
| Falsas detecciones | 0 sobre 80 imagenes sin hibou |
| Latencia en XIAO ESP32-S3 Sense | 557 ms por inferencia (medido el 4 de diciembre de 2026) |
| Memoria de trabajo | 269 Ko (arena TFLite Micro, en PSRAM) |

No se han publicado resultados de benchmarks estandar (COCO mAP, etc.) en la informacion disponible. Las metricas anteriores corresponden al conjunto sintetico propio y a la medicion en placa.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecutarse en MCU, no en GPU. El `.tflite` ocupa 2.708.024 bytes y requiere 269 Ko de memoria de trabajo en PSRAM.
- GPU recomendadas: no aplica para inferencia embebida. Para reentrenamiento o exportacion con Ultralytics se usaria una GPU convencional, aunque no se especifica en la informacion disponible.
- Cabe en consumer GPU: si, aunque el objetivo declarado es el microcontrolador; el `.pt` de 5.331.525 bytes es pequeno para cualquier GPU consumer.
- Hardware objetivo verificado: XIAO ESP32-S3 Sense con firmware LUCIE.
- Opciones de despliegue: TFLite Micro en ESP32-S3 (via LUCIE); para el `.pt` se usaria el ecosistema Ultralytics (no detallado en la informacion disponible).
- Latencia y throughput: 557 ms por inferencia en la placa medida, lo que equivale a aproximadamente 1,8 inferencias por segundo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo deriva de Ultralytics/YOLO26 (modelo base declarado), pero no se han publicado metricas comparativas frente a otras variantes (YOLO26s/m, YOLOv8n, etc.) en la documentacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| owliday2026 | no disponible | no aplica | 94,7 % / 97,4 % exactitud de conteo en conjunto sintetico | AGPL-3.0 | Hugging Face (44 descargas, 1 like) |
| Ultralytics/YOLO26 (base) | no disponible | no aplica | no disponible | no disponible en la informacion | no disponible |
| Alternativas TinyML | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Nunca se ha evaluado sobre fotos reales de la mascota: el rendimiento en condiciones reales es desconocido.
- Entrenado con un unico diseno de la mascota y solo con piezas de interior; una version impresa, de peluche o vista de lado puede no detectarse.
- El conjunto de entrenamiento es sintetico (1.900 imagenes de 160x120), lo que limita la generalizacion a escenas reales.
- La cabeza de salida es cruda y sin NMS integrada: el post-procesado (filtro de score >= 0,5 y NMS con IoU 0,7) debe implementarse en el firmware o en la aplicacion.
- Licencia AGPL-3.0 para el modelo (`.tflite` y `.pt`) por derivar de los pesos YOLO26n de Ultralytics; implica obligaciones de copyleft para uso en red.
- La mascota y su diseno pertenecen a reelyActive, que conserva todos los derechos y autorizo su uso para este modelo; no estan cubiertos por la licencia del modelo.
- Las 1.010 fotos de fondo de COCO conservan la licencia Flickr elegida por cada autor.
- El firmware LUCIE tiene licencia MIT, distinta de la del modelo.
- Latencia de 557 ms por inferencia: no apta para aplicaciones en tiempo real de alta frecuencia.
- El modelo solo detecta una clase; no sirve para deteccion generica de objetos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenTrion/owliday2026
- Firmware LUCIE: https://codeberg.org/opentrion/lucie
- Modelo base: Ultralytics/YOLO26 (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Documento de datos de entrenamiento: `DONNEES_ENTRAINEMENT.md` (incluido en el repositorio de Hugging Face)
