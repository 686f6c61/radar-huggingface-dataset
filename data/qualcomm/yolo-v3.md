# qualcomm/Yolo-v3

## Resumen

Yolo-v3 (variante YoloV3 Tiny) es un modelo de deteccion de objetos en tiempo real publicado por Qualcomm en su repositorio de Hugging Face, dentro del ecosistema Qualcomm AI Hub Models. El modelo predice cajas delimitadoras (bounding boxes) y clases de objetos sobre imagenes de entrada a una resolucion de 416x416 pixeles. Esta basado en la implementacion de Ultralytics de YOLOv3, referenciada en el paper arXiv:1804.02767.

El modelo esta disenado y optimizado especificamente para ejecutarse en dispositivos Qualcomm (Snapdragon, Dragonwing y plataformas QCS), aprovechando la NPU del chipset mediante runtimes ONNX y QNN_DLC. Con 11,5 millones de parametros y un tamano de 43,9 MB en float (16,9 MB en cuantizacion w8a16), es un modelo ligero orientado a inferencia en el borde (edge computing) con latencias inferiores a 2 ms en los chipsets mas recientes.

Su relevancia actual radica en que permite desplegar deteccion de objetos en movil, automocion y dispositivos IoT con aceleracion por hardware especifico de Qualcomm, algo critico para aplicaciones de vision en tiempo real donde el consumo energetico y la latencia son restrictivos. La licencia AGPL-3.0 y la imposibilidad de distribuir los pesos pre-exportados por restricciones de licencia son factores determinantes para su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv3 Tiny (red neuronal convolucional, detector de objetos de una etapa) |
| Parametros totales | 11,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 416x416) |
| Tipos de cuantizacion | float (FP), w8a16 (pesos int8, activaciones int16) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (checkpoint), exportable a ONNX y QNN_DLC |

Datos adicionales de la model card: resolucion de entrada 416p (416x416), checkpoint YoloV3 Tiny, tamano en float 43,9 MB, tamano en w8a16 16,9 MB, pipeline object-detection, libreria pytorch, tamano del repo 0,4 GB.

## Arquitectura y entrenamiento

Yolo-v3 en esta ficha corresponde a la variante YoloV3 Tiny, una red convolucional de una etapa (one-stage detector) que predice simultaneamente cajas delimitadoras y clases sobre una unica pasada de la imagen. La implementacion de referencia procede del repositorio de Ultralytics (rama v8 de su fork de YOLOv3), y el articulo original es el paper arXiv:1804.02767. La arquitectura Tiny reduce el numero de capas y canales respecto al YOLOv3 completo para minimizar el coste computacional, lo que explica sus 11,5 M de parametros y su tamano de 43,9 MB en precision float.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre si se aplicaron tecnicas de ajuste fino adicionales (RLHF, DPO u otras). La model card indica que los archivos pre-exportados estan optimizados para dispositivos Qualcomm y que el modelo se compila, perfila y evalua mediante Qualcomm AI Hub Workbench. La innovacion tecnica destacable es la exportacion y compilacion a runtimes ONNX y QNN_DLC para ejecucion en NPU, con soporte de cuantizacion w8a16 que reduce el tamano del modelo de 43,9 MB a 16,9 MB.

## Capacidades

- Deteccion de objetos en imagenes: prediccion de cajas delimitadoras y clases de objetos sobre entradas de 416x416 pixeles.
- Inferencia en tiempo real: latencias de entre 0,88 ms y 39,7 ms segun chipset, runtime y precision.
- Ejecucion en NPU de chipsets Qualcomm: Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, QCS8450, SA8295P, entre otros.
- Soporte de cuantizacion w8a16 para reducir huella de memoria y latencia.
- Exportacion configurable mediante la libreria Qualcomm AI Hub Models (pesos personalizados, formas de entrada personalizadas, configuraciones de dispositivo y runtime).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision por computador.

## Casos de uso

- Deteccion de objetos en aplicaciones moviles Android: el modelo puede integrarse en apps que necesiten reconocer objetos en camara en tiempo real, aprovechando la NPU del Snapdragon para mantener latencias por debajo de 2 ms en chipsets de gama alta.
- Vision para automocion en plataformas SA8295P: util para sistemas de asistencia a la conduccion o monitorizacion de cabina que requieran deteccion de objetos con latencia de 8,9 ms en QNN_DLC float.
- Vigilancia y analisis de video en dispositivos IoT con Dragonwing IQ-8275: el modelo cabe en 5-9 MB de memoria pico en runtime ONNX float, adecuado para camaras conectadas con recursos limitados.
- Robotica de bajo consumo en QCS8550: la inferencia de 3,4-3,9 ms permite bucles de control reactivos en robots moviles o drones con deteccion de obstaculos.
- Procesamiento en el borde para ciudades inteligentes: deteccion de vehiculos y peatones en camaras urbanas con Snapdragon X Elite a 3,8-4,1 ms, sin depender de la nube.
- Prototipado rapido con Qualcomm AI Hub Workbench: el flujo de compilacion, perfilado y evaluacion permite validar el modelo en dispositivos alojados antes de desplegarlo en produccion.
- Aplicaciones de realidad aumentada en movil: la deteccion de objetos a 416x416 con latencias sub-2 ms en Snapdragon 8 Elite Gen 6 permite superponer informacion sobre objetos reconocidos en tiempo real.

## Benchmarks y rendimiento

La model card no publica metricas de precision (mAP, IoU) sobre datasets de deteccion como COCO. Los unicos datos de rendimiento disponibles son los tiempos de inferencia y memoria pico por chipset, runtime y precision, resumidos a continuacion para los casos mas representativos:

| Chipset | Runtime | Precision | Tiempo inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 0,88 | 2 - 168 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a16 | 1,057 | 2 - 162 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 1,396 | 2 - 63 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | QNN_DLC | float | 1,549 | 0 - 141 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 1,598 | 2 - 2 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,908 | 0 - 145 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 3,795 | 5 - 5 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 4,394 | 1 - 93 | NPU |
| Dragonwing IQ-8275 | QNN_DLC | float | 5,984 | 0 - 3 | NPU |
| QCS8550 (Proxy) | QNN_DLC | float | 3,44 | 0 - 4 | NPU |
| SA8295P | QNN_DLC | float | 8,917 | 0 - 148 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 39,709 | 2 - 180 | NPU |

No se han publicado resultados de benchmarks de precision (mAP, recall) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo requiere 43,9 MB en float y 16,9 MB en w8a16 para los pesos. La memoria pico en ejecucion varia entre 0 y 188 MB segun chipset y runtime (por ejemplo, 2-168 MB en Snapdragon 8 Elite Extreme Gen 6 con ONNX w8a16, 0-145 MB en Snapdragon 8 Elite Gen 5 con ONNX float).
- GPU recomendadas: el modelo esta optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, QCS8450, SA8295P, entre otros). No se proporcionan datos de ejecucion en GPU NVIDIA (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, por su tamano (43,9 MB float) cabe holgadamente en cualquier GPU consumer, aunque la model card solo documenta rendimiento en NPU Qualcomm.
- Opciones de despliegue: exportacion mediante la libreria Qualcomm AI Hub Models a ONNX y QNN_DLC; ejecucion en dispositivos Qualcomm a traves de Qualcomm AI Hub Workbench. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de objetos).
- Latencia y throughput: latencias de 0,88 ms a 39,7 ms segun chipset, runtime y precision (ver tabla de benchmarks). El throughput no se publica de forma explicita, pero a 0,88 ms por inferencia en Snapdragon 8 Elite Extreme Gen 6 con ONNX w8a16 se superan las 1.000 inferencias por segundo en teoria.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible datos de modelos comparables (por ejemplo, YOLOv5, YOLOv8, SSD o EfficientDet) con sus parametros, contexto, rendimiento o licencia. La model card solo referencia la implementacion de Ultralytics de YOLOv3 y el paper arXiv:1804.02767. Por tanto, la comparativa detallada se considera no disponible.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yolo-v3 (Qualcomm) | 11,5 M | 416x416 | AGPL-3.0 | Hugging Face (sin pesos pre-exportados) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios requiere analisis legal cuidadoso y, en muchos casos, liberar el codigo derivado.
- Restriccion de distribucion: la model card indica explicitamente que, por restricciones de licencia, no se pueden distribuir los assets pre-exportados del modelo; el usuario debe compilar y exportar el modelo por su cuenta con la libreria Qualcomm AI Hub Models.
- Precision no documentada: no se publican metricas de mAP ni de recall en la informacion disponible, lo que impide evaluar la calidad de deteccion frente a alternativas.
- Dependencia de hardware Qualcomm: el rendimiento documentado es exclusivamente en NPU de chipsets Qualcomm; no hay datos de ejecucion en GPU NVIDIA, CPU u otras plataformas.
- Modelo Tiny: la variante YoloV3 Tiny prioriza velocidad sobre precision; en escenarios con objetos pequenos o multitud de clases puede ser insuficiente frente a variantes mayores.
- Riesgo de alucinacion en deteccion: como todo detector, puede producir falsos positivos y falsos negativos, especialmente en condiciones de baja iluminacion, oclusion o dominios no representados en el entrenamiento.
- Sesgos: no se documenta informacion sobre sesgos del dataset de entrenamiento ni sobre el rendimiento por clase o por grupo demografico.
- Idiomas: no aplica, pero no se documenta el conjunto de clases soportadas ni su cobertura.
- Entrada fija de 416x416: no se documenta soporte de resoluciones dinamicas en los pesos pre-exportados; las formas personalizadas requieren re-exportacion.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Yolo-v3
- Repositorio Qualcomm AI Hub Models (Yolo-v3): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolov3
- Qualcomm AI Hub Models (repositorio general): https://github.com/qualcomm/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion de referencia Ultralytics YOLOv3: https://github.com/ultralytics/yolov3/tree/v8
- Paper YOLOv3: https://arxiv.org/abs/1804.02767
- Demo visual: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/yolov3/web-assets/model_demo.png
