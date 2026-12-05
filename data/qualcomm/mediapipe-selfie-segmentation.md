# qualcomm/MediaPipe-Selfie-Segmentation

## Resumen

MediaPipe-Selfie-Segmentation es un modelo ligero de segmentacion semantica de imagenes especializado en separar a una persona del fondo en fotografias tipo selfie y en imagenes de videoconferencia, tanto en formato cuadrado como apaisado. El modelo original procede de la implementacion de Google dentro del repositorio MediaPipe, y esta ficha corresponde a la version reempaquetada y optimizada por Qualcomm para ejecutarse en dispositivos con chips Snapdragon y otros aceleradores de la compania.

La relevancia de esta version radica en que Qualcomm distribuye pesos pre-exportados en multiples runtimes (ONNX, QNN_DLC y TFLITE) y precisiones (float, w8a16, w8a8), listos para desplegar sobre la NPU de sus SoCs. Con solo 106.000 parametros y un tamano de checkpoint de 447 KB en float, el modelo esta pensado para inferencia en el borde (edge), no para servidores.

No es un modelo de lenguaje ni un transformer generativo: es una red convolucional de segmentacion binaria de persona frente a fondo con seis clases de salida, entrenada para resoluciones de entrada muy bajas (144x256 apaisado, 256x256 cuadrado). Su interes para desarrolladores es la latencia sub-milisegundo en NPU y su huella de memoria minima, no sus capacidades cognitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de segmentacion semantica (implementacion MediaPipe Selfie Segmentation) |
| Parametros totales | 106K |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (pre-exportados); PyTorch como libreria base |

## Arquitectura y entrenamiento

El modelo es una red convolucional de segmentacion semantica derivada del modulo `selfie_segmentation` de MediaPipe. Trabaja sobre dos resoluciones de entrada segun el caso de uso: 144x256 para imagenes apaisadas (videoconferencia) y 256x256 para imagenes cuadradas (selfie). Genera seis clases de salida, aunque su funcion principal es producir una mascara de persona frente a fondo.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento (no aplica), la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo de vision). La innovacion tecnica destacable no esta en la arquitectura sino en el proceso de optimizacion de Qualcomm: compilacion con QAIRT 2.51 y exportacion a ONNX Runtime 1.30.0, QNN_DLC y TFLITE, con variantes cuantizadas w8a16 y w8a8 que permiten ejecutar la inferencia en la NPU del chipset con un consumo de memoria de decenas de MB o menos.

## Capacidades

- Segmentacion semantica de persona frente a fondo en imagenes de selfie y videoconferencia.
- Soporte de dos relaciones de aspecto: cuadrada (256x256) y apaisada (144x256).
- Seis clases de salida en la cabeza de segmentacion.
- Inferencia en NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Ejecucion en tiempo real gracias a latencias por debajo del milisegundo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla de la segmentacion.

## Casos de uso

- Videollamadas con desenfoque o reemplazo de fondo: el modelo genera la mascara de persona en resolucion 144x256 apaisada y permite aplicar un efecto de blur o sustitucion en tiempo real sobre la NPU, con latencia inferior a 1 ms en Snapdragon 8 Gen 3.
- Edicion fotografica en aplicaciones moviles: recorte automatico de retratos en formato cuadrado (256x256) para stickers, avatares o fondos transparentes, ejecutandose en el propio dispositivo sin enviar la imagen a la nube.
- Reuniones virtuales en portatiles con Snapdragon X Elite: integracion en clientes de videoconferencia para separar al hablante del entorno con un consumo de memoria de 2 MB en NPU.
- Preprocesado en pipelines de vision por computador: usar la mascara como etapa previa para aislar al sujeto antes de tareas de reconocimiento facial, estimacion de pose o analisis de gestos.
- Transmision en directo (streaming): aplicacion de fondos virtuales o censura del entorno en emisiones desde movil, gracias a la latencia sub-milisegundo y al bajo consumo energetico de la NPU.
- Dispositivos IoT y camaras inteligentes con Qualcomm Dragonwing (IQ-8275, QCS8550): segmentacion continua de personas en videoporteros o sistemas de videovigilancia con inferencia local y sin dependencia de red.
- Aplicaciones de realidad aumentada: separacion del usuario del fondo para composicion en tiempo real en gafas o visores con SoC Qualcomm.

## Benchmarks y rendimiento

Los datos publicados por Qualcomm corresponden a tiempos de inferencia por dispositivo con runtime ONNX en precision float sobre NPU:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,311 | 1 - 32 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,330 | 1 - 30 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,342 | 0 - 32 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,345 | 2 - 2 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0,377 | 0 - 30 | NPU |
| Qualcomm Dragonwing Q-8750 | ONNX | float | 0,377 | 0 - 30 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,459 | 0 - 42 | NPU |
| Snapdragon X Elite | ONNX | float | 0,699 | 2 - 2 | NPU |
| Qualcomm Dragonwing IQ-X7181 | ONNX | float | 0,699 | 2 - 2 | NPU |
| Qualcomm Dragonwing QCS8550 (Proxy) | ONNX | float | 0,694 | 1 - 3 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 0,781 | 0 - 5 | NPU |
| Qualcomm Dragonwing IQ-9075 | ONNX | float | 0,843 | 1 - 5 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 0,977 | 1 - 52 | NPU |
| Qualcomm QCS8450 | ONNX | float | 0,977 | 1 - 52 | NPU |

No se han publicado en la informacion disponible resultados de benchmarks de calidad de segmentacion (IoU, mIoU, precision/recall de mascara) ni comparaciones con otros modelos de segmentacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint float ocupa 447 KB; la memoria pico medida en NPU oscila entre 2 MB y 52 MB segun el chipset y la precision.
- GPU recomendadas: no aplica en el entorno objetivo; el modelo esta optimizado para NPU de Qualcomm. En servidor podria ejecutarse en cualquier GPU convencional, pero no es su caso de uso.
- Cabe en cualquier dispositivo movil o embebido con SoC Qualcomm moderno; no requiere GPU de consumo dedicada.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE; exportacion personalizada mediante la libreria Qualcomm AI Hub Models.
- Latencia: entre 0,311 ms y 0,977 ms por inferencia en NPU, segun el chipset (medido en precision float con ONNX).
- Throughput: no disponible de forma explicita; dada la latencia, permitiria mas de 1.000 inferencias por segundo en los chipsets mas rapidos, aunque el dato no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| MediaPipe-Selfie-Segmentation (esta ficha) | 106K | 144x256 / 256x256 | Apache 2.0 | Segmentacion selfie en NPU Qualcomm | Hugging Face, Qualcomm AI Hub |
| MediaPipe Selfie Segmentation (Google, original) | no disponible | 256x256 | Apache 2.0 | Segmentacion selfie en CPU/GPU movil | Repositorio MediaPipe |
| Otros modelos de segmentacion de persona (p. ej. variantes de U2-Net o MODNet) | no disponible en la informacion | no disponible | variable | Segmentacion de retrato de mayor calidad | Hugging Face y repositorios publicos |

No se dispone en la informacion proporcionada de datos de rendimiento de calidad (IoU) que permitan una comparacion cuantitativa con esos modelos. La comparativa se limita a parametros, licencia y enfoque de despliegue.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto, no razona y no admite instrucciones en lenguaje natural.
- Calidad de segmentacion no documentada en la informacion disponible; no se han publicado metricas de IoU ni evaluaciones cualitativas en esta ficha.
- Entrenado para escenas de selfie y videoconferencia con una persona; puede degradarse con multiples personas, fondos complejos u objetos que se confundan con el sujeto.
- Resolucion de entrada muy baja (144x256 o 256x256); los bordes de la mascara pueden ser imprecisos en imagenes de alta resolucion sin post-procesado.
- Optimizado para hardware Qualcomm; en otras plataformas la aceleracion por NPU no esta garantizada y el rendimiento puede ser inferior.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de la implementacion original de MediaPipe de Google y de los runtimes (ONNX Runtime, QAIRT) por separado.
- Riesgo de sesgo en la deteccion de personas segun tono de piel, iluminacion o contexto, no cuantificado en la informacion disponible.
- No apto para tareas de autenticacion, control de acceso ni decisiones que requieran precision critica sobre la identidad de la persona.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/MediaPipe-Selfie-Segmentation
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/mediapipe_selfie
- Repositorio Qualcomm AI Hub Models (MediaPipe Selfie): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mediapipe_selfie
- Implementacion original de MediaPipe Selfie Segmentation (Google): https://github.com/google/mediapipe/tree/master/mediapipe/modules/selfie_segmentation
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm ID: https://myaccount.qualcomm.com/signup
- Web corporativa de Qualcomm: https://www.qualcomm.com/
