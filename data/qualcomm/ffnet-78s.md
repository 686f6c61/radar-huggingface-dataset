# qualcomm/FFNet-78S

## Resumen

FFNet-78S es una red neuronal de segmentacion semantica de escenas urbanas desarrollada por Qualcomm AI Research, publicada en el repositorio `qualcomm/FFNet-78S` de Hugging Face. El modelo asigna una clase por pixel (carretera, acera, peaton, vehiculo, etc.) entre 19 categorias, y esta entrenado sobre el dataset Cityscapes. La arquitectura "fuss-free network" (FFNet) se describe en el articulo arXiv:2206.08236 y se caracteriza por una topologia simple y sin operaciones complejas, pensada para maximizar la eficiencia en hardware.

Lo relevante de esta ficha no es el modelo en si, sino su empaquetado: Qualcomm distribuye pesos pre-exportados y optimizados para sus aceleradores (NPU) en formatos ONNX, QNN_DLC y TFLITE, tanto en precision float como cuantizados w8a8. Con 27,5 millones de parametros y un tamano de 105 MB en float (26,7 MB en w8a8), el modelo esta disenado para inferencia en dispositivo (edge) sobre chipsets Snapdragon y Dragonwing, con tiempos de inferencia de entre 4 y 56 ms segun chipset y precision.

El repositorio tiene un tamano de 11,3 GB, lo que refleja que contiene multiples artefactos exportados para distintos runtimes y configuraciones, no solo los pesos de PyTorch. La licencia es BSD-3-Clause, permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FFNet ("fuss-free network"), red neuronal convolucional para segmentacion semantica |
| Parametros totales | 27,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 2048x1024) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint original), ONNX, QNN_DLC, TFLITE |
| Numero de clases de salida | 19 |
| Tamano del modelo | 105 MB (float), 26,7 MB (w8a8) |
| Resolucion de entrada | 2048x1024 |

## Arquitectura y entrenamiento

FFNet es una red convolucional de segmentacion semantica disenada bajo el principio de "fuss-free": evita bloques complejos, conexiones densas innecesarias y operaciones costosas, de modo que la red resultante sea facil de compilar y ejecutar en aceleradores de bajo consumo. El checkpoint utilizado se identifica como `ffnet78S_dBBB_cityscapes_state_dict_quarts`, lo que indica una variante 78S de la familia FFNet entrenada sobre Cityscapes.

El entrenamiento se realizo sobre Cityscapes, un dataset de imagenes de escenas urbanas con anotaciones por pixel en 19 clases. La informacion disponible no detalla el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales (RLHF/DPO no aplican a un modelo de vision). Tampoco se documentan innovaciones tecnicas especificas mas alla de la propia arquitectura FFNet y del proceso de cuantizacion w8a8 para NPU.

## Capacidades

- Segmentacion semantica por pixel de escenas urbanas con 19 clases (carretera, acera, peaton, vehiculo, vegetacion, cielo, etc.).
- Inferencia en dispositivo (edge) sobre NPU de Qualcomm, con tiempos de 4 a 56 ms segun chipset y precision.
- Ejecucion en precision float y en w8a8 cuantizado, con reduccion de tamano de 105 MB a 26,7 MB.
- Exportacion a ONNX, QNN_DLC y TFLITE para distintos runtimes (QAIRT 2.51, ONNX Runtime 1.30.0).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Conduccion autonoma y ADAS en vehiculo: el modelo segmenta la escena a 2048x1024 y clasifica carretera, carril, peatones y vehiculos en menos de 20 ms en chipsets Snapdragon 8 Elite, lo que permite integrarlo en bucles de percepcion en tiempo real.
- Asistencia a la conduccion en movil: al ejecutarse en NPU con 26,7 MB en w8a8, cabe en un telefono de gama alta y puede alimentar funciones de alerta de peatones o deteccion de bordes de calzada sin depender de la nube.
- Robotica movil y drones: la segmentacion de escenas urbanas permite a robots de reparto o drones de bajo consumo identificar superficies transitables y obstaculos, con inferencia local y latencia de decenas de milisegundos.
- Analisis de video urbano en camaras edge: camaras inteligentes con chipset Dragonwing pueden procesar flujos de video y generar mapas de segmentacion para conteo de peatones o monitorizacion de trafico.
- Prototipado de pipelines de percepcion: los formatos ONNX y TFLITE permiten integrar el modelo en prototipos con ONNX Runtime o TensorFlow Lite antes de portar a NPU con QNN_DLC.
- Investigacion en segmentacion eficiente: FFNet sirve como linea base reproducible para comparar tecnicas de cuantizacion w8a8 y despliegue en aceleradores heterogeneos.
- Aplicaciones de realidad aumentada: la segmentacion por pixel de la calzada y el entorno permite superponer elementos virtuales sobre superficies reales en aplicaciones moviles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, accuracy) en la informacion disponible. La model card solo incluye metricas de rendimiento en hardware (tiempos de inferencia y memoria pico). Se muestran a continuacion los datos disponibles para una seleccion de chipsets:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 13,087 | 30 - 224 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 14,309 | 6 - 221 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 14,453 | 13 - 207 | NPU |
| Snapdragon X2 Elite | ONNX | float | 15,691 | 24 - 24 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 18,674 | 14 - 209 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 25,923 | 13 - 296 | NPU |
| Snapdragon X Elite | ONNX | float | 34,409 | 31 - 31 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 55,121 | 3 - 276 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 4,265 | 24 - 232 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a8 | 5,851 | 15 - 224 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 7,585 | 9 - 291 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 16,315 | 7 - 293 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | w8a8 | 11,26 | 6 - 34 | NPU |
| Qualcomm Dragonwing QCS8550 (Proxy) | ONNX | w8a8 | 11,499 | 24 - 54 | NPU |
| Qualcomm Dragonwing QCS6490 | ONNX | w8a8 | 49,916 | 6 - 33 | NPU |

La cuantizacion w8a8 reduce el tiempo de inferencia entre 3 y 4 veces respecto a float en los chipsets comparados (por ejemplo, de 14,309 ms a 4,265 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile) y reduce el tamano del modelo de 105 MB a 26,7 MB.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 105 MB en float y 26,7 MB en w8a8 para los pesos; la memoria pico medida en dispositivo oscila entre 3 MB y 296 MB segun chipset y precision.
- GPU recomendadas: no aplica en el sentido habitual; el modelo esta optimizado para NPU de Qualcomm. Los chipsets objetivo son Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, Snapdragon X Elite, X2 Elite, y las plataformas Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS6490, QCS8450 y QCS8550.
- Cabe en GPU de consumo: no hay datos de ejecucion en GPU de consumo (RTX 4090, etc.) en la informacion disponible; el modelo esta pensado para NPU movil y edge.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TensorFlow Lite, y la libreria Qualcomm AI Hub Models para exportar con configuraciones personalizadas.
- Latencia y throughput estimados: entre 4,265 ms y 55,834 ms por inferencia segun chipset, precision y runtime; no se proporciona throughput agregado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad (mIoU) ni de comparativas directas con otros modelos de segmentacion en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales:

| Modelo | Parametros | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| FFNet-78S (este modelo) | 27,5 M | 2048x1024 | BSD-3-Clause | Hugging Face y Qualcomm AI Hub |
| Otras variantes FFNet | no disponible | no disponible | BSD-3-Clause (segun repositorio) | Repositorio Qualcomm-AI-research/FFNet |
| Modelos de segmentacion comparables | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion disponible modelos alternativos concretos con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Cityscapes: el dominio es escenas urbanas de conduccion; el rendimiento fuera de ese dominio (interiores, imagenes aereas, otros paises) no esta documentado y puede degradarse.
- 19 clases fijas: no es un modelo de segmentacion abierta; las categorias estan predefinidas y no se pueden ampliar sin reentrenar.
- Riesgo de alucinacion: en segmentacion, el equivalente son errores de clasificacion por pixel en condiciones de baja visibilidad, oclusion o clases poco representadas; no hay datos publicados de mIoU que permitan cuantificarlo.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribucion y sin endoso; es una licencia permisiva, pero conviene revisar los terminos del dataset Cityscapes para el uso de los pesos derivados.
- Dependencia de hardware Qualcomm: las optimizaciones y los artefactos pre-exportados estan orientados a NPU de Qualcomm; en otros hardware el rendimiento no esta garantizado.
- El repositorio de 11,3 GB contiene multiples artefactos; hay que seleccionar el formato y precision adecuados para el dispositivo objetivo.
- No se documentan sesgos demograficos ni geograficos del dataset de entrenamiento en la informacion disponible.
- Para produccion, verificar la version de QAIRT y ONNX Runtime compatibles con el chipset y el runtime elegido.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/FFNet-78S
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/ffnet_78s
- Repositorio FFNet en GitHub: https://github.com/Qualcomm-AI-research/FFNet
- Libreria Qualcomm AI Hub Models (FFNet-78S): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/ffnet_78s
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Articulo arXiv: https://arxiv.org/abs/2206.08236
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.69.0/ffnet_78s-onnx-float.zip
- Descarga ONNX w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.69.0/ffnet_78s-onnx-w8a8.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.69.0/ffnet_78s-qnn_dlc-float.zip
- Descarga QNN_DLC w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.69.0/ffnet_78s-qnn_dlc-w8a8.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.69.0/ffnet_78s-tflite-float.zip
- Descarga TFLITE w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.69.0/ffnet_78s-tflite-w8a8.zip
