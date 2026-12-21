# qualcomm/Detectron2-Detection

## Resumen

Detectron2-Detection es un modelo de deteccion de objetos basado en Faster R-CNN (variante R50-C4, backbone ResNet-50) entrenado sobre el conjunto de datos COCO. Qualcomm publica en este repositorio una version del modelo original de Facebook Research (Detectron2) preexportada y optimizada para ejecutarse en dispositivos con aceleradores de Qualcomm (Snapdragon, Dragonwing y QCS), mediante los runtimes ONNX Runtime, QNN_DLC y TFLite.

El modelo cuenta con 33,8 millones de parametros y un tamano en coma flotante de 129 MB, con una resolucion de entrada de 800x800. Su relevancia radica en que permite desplegar deteccion de objetos en el borde (edge) con aceleracion por NPU, algo poco habitual en el ecosistema de modelos de vision publicados en Hugging Face, donde la mayoria se distribuyen como checkpoints de PyTorch sin optimizacion para hardware movil.

Se trata de un modelo discriminativo de vision por computador, no de un modelo de lenguaje, por lo que no dispone de ventana de contexto, capacidades de generacion de texto ni soporte multilingue. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN (checkpoint faster_rcnn_R_50_C4_1x) con backbone ResNet-50 y C4 head |
| Parametros totales | 33,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no aplica (modelo de deteccion de objetos; clases COCO en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (y checkpoint PyTorch dentro del repo) |
| Resolucion de entrada | 800x800 |
| Tamano del repo | 0,5 GB |
| Tamano del modelo (float) | 129 MB |
| Tarea (pipeline) | object-detection |
| Libreria | pytorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Faster R-CNN de dos etapas, tal y como la implementa Detectron2 de Facebook Research. El backbone es una ResNet-50 con configuracion C4 (sin FPN), a la que se anade un Region Proposal Network (RPN, identificado en las metricas como "proposal_generator") que genera propuestas de region, y una cabeza de clasificacion y regresion de cajas sobre las regiones propuestas. El checkpoint de referencia es `faster_rcnn_R_50_C4_1x`, entrenado sobre COCO con el esquema de 1x (aproximadamente 12 epocas en el schedule estandar de Detectron2).

Qualcomm no aporta en la model card detalles sobre el dataset de entrenamiento mas alla de indicar que esta entrenado en COCO, ni sobre tecnicas de ajuste fino, destilacion o aumento de datos. La aportacion del repositorio no es el entrenamiento, sino la exportacion y compilacion del modelo para distintos runtimes y precisiones (float, w8a16 y w8a8) mediante Qualcomm AI Hub Workbench, con el objetivo de ejecutarlo en la NPU de chipsets Qualcomm. El repositorio incluye tambien la libreria `ai-hub-models` para reexportar el modelo con pesos personalizados, formas de entrada propias y configuraciones de dispositivo.

## Capacidades

- Deteccion de objetos en imagenes con las 80 clases del conjunto COCO (persona, vehiculo, animal, mobiliario, etc.).
- Localizacion mediante cajas delimitadoras (bounding boxes) con puntuacion de confianza por deteccion.
- Generacion de propuestas de region mediante el modulo RPN, ejecutable de forma independiente segun las metricas publicadas.
- Inferencia acelerada en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite; Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Ejecucion en tres runtimes: ONNX Runtime, QNN_DLC (runtime nativo de Qualcomm) y TFLite.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, modo thinking, vision multimodal ni audio.

## Casos de uso

- Deteccion de objetos en aplicaciones moviles Android: el modelo se distribuye en formatos ONNX, QNN_DLC y TFLite con etiqueta `android`, por lo que puede integrarse en una app Android para detectar personas, vehiculos o animales en tiempo real sobre la camara, aprovechando la NPU del Snapdragon.
- Videovigilancia en el borde: al ejecutarse en chipsets Dragonwing y QCS orientados a IoT industrial, permite procesar flujos de camara localmente sin enviar video a la nube, reduciendo latencia y coste de ancho de banda.
- Automocion y robotica embebida: la deteccion de peatones, vehiculos y senales de trafico de las clases COCO puede alimentar modulos de percepcion en plataformas con Snapdragon Ride o Dragonwing, con tiempos de inferencia del orden de 9 a 47 ms por etapa segun chipset y precision.
- Analisis de inventario y retail: deteccion de productos y estanterias en imagenes capturadas por dispositivos de mano con Snapdragon, usando la variante w8a8 para minimizar el consumo de memoria.
- Monitorizacion industrial de seguridad: deteccion de presencia de personas en zonas restringidas o de equipos de proteccion, desplegando la variante QNN_DLC en dispositivos Dragonwing IQ-8275 o IQ-9075 con NPU dedicada.
- Prototipado e investigacion en vision por computador: el checkpoint PyTorch y la libreria `ai-hub-models` permiten reexportar el modelo con pesos ajustados a un dominio concreto y medir su rendimiento en dispositivos Qualcomm mediante AI Hub Workbench.
- Aplicaciones de accesibilidad: deteccion de obstaculos y objetos cotidianos en tiempo real en moviles para asistencia a personas con discapacidad visual, aprovechando la baja latencia de la NPU (11-18 ms en las gamas mas recientes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, AP50, etc.) en la informacion disponible. La model card solo incluye metricas de rendimiento (tiempo de inferencia y memoria pico) del modulo `proposal_generator` en distintos chipsets y precisiones:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 11,231 | 33 - 560 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 13,635 | 28 - 540 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 14,29 | 33 - 536 | NPU |
| Snapdragon X2 Elite | ONNX | float | 15,207 | 74 - 74 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 17,938 | 27 - 536 | NPU |
| Dragonwing Q-8750 | ONNX | float | 17,938 | 27 - 536 | NPU |
| Snapdragon X Elite | ONNX | float | 29,773 | 72 - 72 | NPU |
| Dragonwing IQ-X7181 | ONNX | float | 29,773 | 72 - 72 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 29,95 | 11 - 394 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 45,266 | 2 - 572 | NPU |
| QCS8450 | ONNX | float | 45,266 | 2 - 572 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 45,632 | 25 - 36 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 47,702 | 23 - 35 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 9,447 | 12 - 456 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 9,107 | 37 - 37 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 13,636 | 13 - 442 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 21,461 | 29 - 29 | NPU |

La cuantizacion w8a16 reduce el tiempo de inferencia entre un 25 % y un 40 % respecto a float en los chipsets comparables de la tabla.

## Requisitos de hardware

- VRAM/memoria: el modelo en float ocupa 129 MB de pesos; el rango de memoria pico medido en inferencia va de 2 MB a 572 MB segun chipset y precision. En w8a16 la memoria pico baja a 12-456 MB en los casos publicados.
- GPU recomendadas: el modelo esta optimizado para NPU de Qualcomm, no para GPU de escritorio. Los chipsets validados son Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, 8 Elite Extreme Gen 6, X Elite y X2 Elite; y Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550 y QCS8450.
- GPU de consumo (RTX 4090, etc.): no hay datos publicados de ejecucion en GPU NVIDIA o AMD; el modelo puede cargarse en PyTorch/ONNX Runtime sobre cualquier GPU, pero no se han publicado metricas.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm QAIRT 2.51 (QNN_DLC), TFLite, y la libreria `ai-hub-models` para reexportacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia: 9-48 ms para el modulo `proposal_generator` en NPU segun chipset y precision; no se publica la latencia del pipeline completo de deteccion.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Optimizado para NPU Qualcomm | Formatos |
|---|---|---|---|---|---|
| Detectron2-Detection (Qualcomm) | 33,8 M | 800x800 | Apache 2.0 | Si (ONNX, QNN_DLC, TFLite) | ONNX, QNN_DLC, TFLite |
| Detectron2 original (Facebook Research) | ~33,8 M (Faster R-CNN R50-C4) | Configurable | Apache 2.0 | No | PyTorch |
| YOLOv8n / YOLO11n (Ultralytics) | ~3 M | 640x640 | AGPL-3.0 (o licencia comercial) | Parcial (exportacion ONNX/TFLite) | PyTorch, ONNX, TFLite |
| SSD MobileNet v2 (TensorFlow) | ~4,3 M | 300x300 | Apache 2.0 | Parcial | TFLite, ONNX |

No se dispone de datos de precision (mAP) para comparar el rendimiento de deteccion entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta las 80 clases del conjunto COCO; no cubre categorias personalizadas sin reentrenamiento o ajuste fino.
- No se publican metricas de precision (mAP) en la model card, por lo que no es posible verificar la calidad de deteccion de esta exportacion frente al checkpoint original de Detectron2.
- El modelo esta optimizado para hardware Qualcomm; en otros aceleradores (GPU NVIDIA, Apple Silicon, CPU) el rendimiento puede ser muy inferior y no hay metricas publicadas.
- La resolucion de entrada fija de 800x800 limita el rendimiento en escenas con objetos muy pequenos o imagenes de alta resolucion.
- El repositorio incluye varias variantes cuantizadas (w8a16, w8a8) que pueden degradar la precision respecto a float; no se documenta la perdida de mAP asociada.
- Las metricas publicadas corresponden solo al modulo `proposal_generator`, no al pipeline completo de deteccion, por lo que la latencia real de extremo a extremo sera mayor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Detectron2 y el dataset COCO tienen sus propias condiciones que conviene revisar.
- Riesgo de sesgo: al estar entrenado en COCO, hereda los sesgos de representacion del dataset (clases y contextos geograficos limitados).
- No apto para tareas de generacion de texto, razonamiento, codigo ni conversacion; no dispone de capacidades multimodales de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/Detectron2-Detection
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/detectron2_detection
- Repositorio `ai-hub-models` (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/detectron2_detection
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original de Detectron2: https://github.com/facebookresearch/detectron2/
- Registro en Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
