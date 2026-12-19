# qualcomm/FFNet-78S

## Resumen

FFNet-78S es una red neuronal de segmentación semántica de imágenes de escenas urbanas ("fuss-free network"), desarrollada por Qualcomm AI Research y publicada en el repositorio `qualcomm/FFNet-78S` de Hugging Face. Está entrenada sobre el conjunto de datos Cityscapes y clasifica cada píxel en una de 19 clases (carretera, acera, peatón, vehículo, etc.). El modelo forma parte del ecosistema Qualcomm AI Hub Models, que ofrece artefactos pre-exportados y optimizados para ejecutarse en la NPU de chipsets Qualcomm Snapdragon y Dragonwing.

El modelo cuenta con 27,5 millones de parámetros y procesa entradas de resolución 2048x1024. Su relevancia radica en que está pensado para despliegue en el borde (edge): el repositorio incluye exportaciones en ONNX, QNN_DLC y TFLite, tanto en precisión float como cuantizadas w8a8, con tiempos de inferencia medidos de entre 4 y 55 ms según el chipset. La arquitectura "fuss-free" prioriza la simplicidad de diseño sin sacrificar calidad de segmentación, lo que facilita su integración en pipelines de visión por computador en dispositivos móviles y de automoción.

La licencia es BSD-3-Clause, permisiva para uso comercial, y el modelo se distribuye bajo la librería PyTorch con el pipeline `image-segmentation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FFNet ("fuss-free network"), red de segmentación semántica (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 27,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; resolución de entrada 2048x1024) |
| Tipos de cuantizacion | float y w8a8 (cuantización de pesos y activaciones a 8 bits) |
| Idiomas soportados | No disponible (modelo de visión, sin componente lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint `ffnet78S_dBBB_cityscapes_state_dict_quarts`), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

FFNet-78S es una red de segmentación semántica perteneciente a la familia FFNet ("fuss-free network"), una arquitectura diseñada por Qualcomm AI Research para segmentación de imágenes con un diseño simplificado. La información proporcionada no detalla la composición interna de capas (bloques, mecanismos de atención o conexiones skip), por lo que no se puede describir con precisión su topología más allá de su naturaleza de red convolucional/de segmentación dedicada a visión.

El modelo está entrenado sobre el conjunto de datos Cityscapes, un benchmark de segmentación semántica de escenas urbanas con 19 clases de píxel. La información disponible no especifica el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de ajuste fino como RLHF o DPO (no aplicables habitualmente a modelos de visión). La innovación destacable es la optimización para hardware Qualcomm: el repositorio proporciona artefactos compilados y perfilados con Qualcomm AI Hub Workbench para ejecución en NPU, con versiones float y w8a8.

## Capacidades

- Segmentación semántica de imágenes de escenas urbanas con 19 clases por píxel (carretera, acera, peatón, vehículo, etc.).
- Procesamiento de entradas a resolución 2048x1024.
- Inferencia optimizada en NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Exportación a múltiples runtimes: ONNX, QNN_DLC y TFLite.
- Cuantización w8a8 para reducir el tamaño del modelo (de 105 MB en float a 26,7 MB en w8a8) y acelerar la inferencia.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de visión.

## Casos de uso

- Conducción autónoma y ADAS: el modelo segmenta la escena en tiempo real (entre 4 y 55 ms según chipset) para identificar carretera, peatones y vehículos, integrándose en la NPU de plataformas de automoción como Qualcomm Dragonwing QCS8550 o QCS6490.
- Asistencia a la conducción en dispositivos móviles: al ejecutarse en Snapdragon 8 Elite con 4,265 ms en w8a8, permite aplicaciones de navegación aumentada o alertas de obstáculos en smartphones.
- Robótica de interior y exterior: la segmentación de 19 clases permite a robots móviles distinguir superficies transitables (carretera, acera) de obstáculos, con latencias compatibles con control en bucle cerrado.
- Análisis de vídeo urbano en el borde: cámaras de vigilancia o sensores IoT con chipsets Dragonwing IQ-8275 pueden procesar frames a 2048x1024 sin enviar datos a la nube, reduciendo latencia y preservando privacidad.
- Sistemas de realidad aumentada: la segmentación por píxel permite superponer elementos virtuales respetando la geometría de la escena (por ejemplo, ocluir objetos virtuales tras peatones).
- Prototipado y evaluación de modelos de segmentación: el repositorio permite exportar con configuraciones personalizadas (pesos ajustados, formas de entrada propias) mediante la librería Qualcomm AI Hub Models, útil para investigación y validación en Cityscapes.
- Vehículos aéreos no tripulados (drones): con chipsets de bajo consumo como QCS6490 (49,9 ms en w8a8), el modelo puede ejecutarse a bordo para segmentación de terreno en misiones de inspección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de segmentación (mIoU, etc.) en la información disponible. Sí se proporcionan métricas de rendimiento de inferencia por chipset:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 13,087 | 30 - 224 | NPU |
| Snapdragon 8 Elite Gen 6 | ONNX | float | 14,453 | 13 - 207 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 14,309 | 6 - 221 | NPU |
| Snapdragon X2 Elite | ONNX | float | 15,691 | 24 - 24 | NPU |
| Snapdragon X Elite | ONNX | float | 34,409 | 31 - 31 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 55,121 | 3 - 276 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 55,834 | 5 - 33 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 52,055 | 7 - 35 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 4,265 | 24 - 232 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 5,851 | 15 - 224 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 4,794 | 24 - 24 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 12,073 | 24 - 24 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a8 | 16,315 | 7 - 293 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 11,26 | 6 - 34 | NPU |
| Dragonwing IQ-9075 | ONNX | w8a8 | 13,42 | 6 - 34 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 49,916 | 6 - 33 | NPU |

La cuantización w8a8 reduce los tiempos de inferencia entre un 60 % y un 75 % respecto a float en los chipsets comparados, a costa de una precisión numérica menor.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad (mIoU) ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas como SegFormer, DeepLabV3+ o BiSeNet. A continuación se indica únicamente lo que se conoce de FFNet-78S frente a la categoría genérica:

| Aspecto | FFNet-78S | Alternativas de segmentación (no verificadas en esta ficha) |
|---|---|---|
| Parámetros | 27,5 M | No disponible |
| Resolución de entrada | 2048x1024 | No disponible |
| Licencia | BSD-3-Clause | No disponible |
| Formatos de despliegue | ONNX, QNN_DLC, TFLite (float y w8a8) | No disponible |
| Optimización NPU Qualcomm | Sí, perfilado en AI Hub | No disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente sobre Cityscapes, por lo que su rendimiento fuera de escenas urbanas de estilo similar puede degradarse notablemente.
- No se han publicado métricas de calidad de segmentación (mIoU) en la información disponible; no se puede garantizar su precisión sin evaluarla en el caso de uso concreto.
- La cuantización w8a8 reduce el tamaño y la latencia, pero puede introducir pérdida de precisión en los bordes de segmentación; conviene validarla con datos propios.
- El repositorio ocupa 11,3 GB, aunque los artefactos individuales son mucho menores (105 MB en float, 26,7 MB en w8a8); hay que descargar solo el artefacto necesario.
- La licencia BSD-3-Clause permite uso comercial, pero exige conservar el aviso de copyright y la cláusula de exención de responsabilidad.
- No es un modelo de propósito general: no admite texto, audio, tool calling ni razonamiento; su uso está restringido a segmentación semántica de imágenes.
- Los tiempos de inferencia reportados corresponden a condiciones de perfilado en AI Hub Workbench y pueden variar según la carga térmica, la versión del SDK (QAIRT 2.51) y el runtime.
- No se dispone de información sobre sesgos del modelo ni sobre su comportamiento en condiciones de iluminación adversa, clima o dominios distintos de Cityscapes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/FFNet-78S
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/ffnet_78s
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/ffnet_78s
- Implementación de referencia FFNet (Qualcomm AI Research): https://github.com/Qualcomm-AI-research/FFNet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv): https://arxiv.org/abs/2206.08236
- Descarga de artefactos pre-exportados (ejemplo ONNX float): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.70.0/ffnet_78s-onnx-float.zip
- Descarga de artefactos pre-exportados (ejemplo ONNX w8a8): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.70.0/ffnet_78s-onnx-w8a8.zip
