# qualcomm/FFNet-78S-LowRes

## Resumen

FFNet-78S-LowRes es una red neuronal convolucional de segmentación semántica de escenas urbanas ("fuss-free network") desarrollada por Qualcomm AI Research y distribuida en el Hub por Qualcomm. Clasifica cada píxel de una imagen de calle en una de 19 clases (carretera, acera, peatón, vehículo, etc.) y está entrenada sobre el dataset Cityscapes. El modelo tiene 26,8 millones de parámetros y trabaja con una resolución de entrada de 1024x512.

El repositorio no contiene los pesos originales de entrenamiento en PyTorch, sino artefactos ya exportados y optimizados para ejecutarse en dispositivos Qualcomm (Snapdragon y Dragonwing): ONNX, QNN_DLC y TFLite, en precisión float y cuantización w8a8. Su relevancia radica en que ofrece inferencia en tiempo real sobre NPU en hardware móvil y de borde, con tiempos de 2,3 a 38 ms según el chipset y la precisión, lo que lo hace apto para sistemas de conducción asistida y robótica embebida.

La licencia es BSD-3-Clause, permisiva para uso comercial, y el pipeline declarado es `image-segmentation`. La información disponible no incluye datos sobre idiomas (no aplica a un modelo de visión) ni métricas de precisión (mIoU) en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FFNet ("fuss-free network"), red convolucional de segmentación semántica; checkpoint `ffnet78S_BCC_cityscapes_state_dict_quarts_pre_down` |
| Parametros totales | 26,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada 1024x512 |
| Tipos de cuantizacion | float y w8a8 (cuantización de 8 bits en pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (float, w8a8), QNN_DLC (float, w8a8), TFLite (float, w8a8) |
| Clases de salida | 19 |
| Tamano del modelo | 102 MB (float), 26,0 MB (w8a8) |
| Dataset de entrenamiento | Cityscapes |
| Libreria | PyTorch (repo), artefactos exportados con Qualcomm AI Hub Workbench |

## Arquitectura y entrenamiento

FFNet es una red convolucional diseñada explícitamente para eliminar complejidad innecesaria en la segmentación semántica: el nombre "fuss-free network" alude a un diseño sin operaciones costosas o frágiles, orientado a despliegue eficiente. El checkpoint utilizado corresponde a la variante 78S con bloques BCC, entrenada sobre Cityscapes con resolución de entrada 1024x512 y 19 clases de salida. El modelo tiene 26,8 M de parámetros.

La información proporcionada no detalla el número de tokens (no aplica), la composición del dataset más allá de Cityscapes, ni si se emplearon técnicas de refuerzo o ajuste fino posteriores. La innovación principal del repositorio no está en el entrenamiento sino en el pipeline de exportación: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para NPU de Qualcomm, generando artefactos QNN_DLC y TFLite además de ONNX, con cuantización w8a8 que reduce el tamaño de 102 MB a 26 MB y acelera la inferencia entre 2 y 4 veces según el chipset.

## Capacidades

- Segmentación semántica por píxel de escenas urbanas en 19 clases (carretera, acera, edificio, vegetación, peatón, vehículo, señal, etc.).
- Inferencia en tiempo real sobre NPU de Qualcomm: 8,4 ms en Snapdragon 8 Elite Gen 5 For Galaxy (float) y 2,26 ms en el mismo chipset con w8a8.
- Ejecución en dispositivos móviles, portátiles Snapdragon X y plataformas de borde Dragonwing.
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada propias, dispositivo y runtime objetivo) mediante la librería `qai-hub-models`.
- Soporte de múltiples runtimes: ONNX Runtime, QNN (Qualcomm AI Engine Direct) y TFLite.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües; es un modelo puramente de visión.

## Casos de uso

- Conducción asistida y ADAS embebido: segmentación de carretera, carril, peatones y vehículos en tiempo real sobre la NPU del vehículo, con latencias de 2 a 13 ms que permiten procesar vídeo a 30-60 fps sin cargar la CPU.
- Robótica móvil y vehículos autónomos de interior: percepción de superficies transitables y obstáculos en robots con SoC Qualcomm, usando el artefacto w8a8 de 26 MB para minimizar huella de memoria.
- Realidad aumentada en móvil: superposición de efectos o avisos anclados a clases semánticas (acera, edificio, carretera) en aplicaciones Android, aprovechando el tag `android` y la ejecución en NPU.
- Analítica de tráfico urbano en el borde: conteo y clasificación de peatones y vehículos en cámaras IP con Snapdragon o Dragonwing, sin enviar vídeo a la nube.
- Sistemas de asistencia a personas con discapacidad visual: descripción de escenas de calle en dispositivos portátiles, con inferencia local de baja latencia.
- Prototipado e investigación en segmentación eficiente: punto de partida para fine-tuning sobre otros datasets de escenas y reexportación con formas de entrada personalizadas mediante `qai-hub-models`.
- Evaluación comparativa de hardware: el modelo sirve como benchmark reproducible para medir rendimiento de NPU entre distintos chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, QCS8550, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU, accuracy) en la información disponible. La model card sí incluye una tabla de rendimiento de inferencia por dispositivo, de la que se extraen los siguientes datos representativos (runtime ONNX, unidad de cómputo NPU):

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 7,223 | 0 - 187 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 8,445 | 7 - 189 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8 | 2,263 | 2 - 199 |
| Snapdragon 8 Elite For Galaxy Mobile | float | 10,87 | 17 - 192 |
| Snapdragon 8 Elite For Galaxy Mobile | w8a8 | 3,046 | 0 - 192 |
| Snapdragon 8 Gen 3 Mobile | float | 13,497 | 13 - 249 |
| Snapdragon 8 Gen 3 Mobile | w8a8 | 3,858 | 3 - 248 |
| Snapdragon 8 Gen 1 Mobile | float | 33,014 | 0 - 228 |
| Snapdragon 8 Gen 1 Mobile | w8a8 | 6,932 | 3 - 250 |
| Snapdragon X Elite | float | 19,334 | 48 - 48 |
| Snapdragon X Elite | w8a8 | 5,604 | 24 - 24 |
| Snapdragon X2 Elite | float | 10,236 | 10 - 10 |
| Snapdragon X2 Elite | w8a8 | 2,685 | 8 - 8 |
| Dragonwing IQ-8275 | float | 38,12 | 5 - 15 |
| Dragonwing QCS8550 (proxy) | float | 18,576 | 0 - 278 |
| Dragonwing QCS6490 | w8a8 | 25,249 | 2 - 11 |

La tabla completa de la model card está truncada en la información disponible; los valores restantes pueden consultarse en Qualcomm AI Hub.

## Requisitos de hardware

- VRAM/memoria: el modelo float ocupa 102 MB y el w8a8 26 MB; la memoria pico medida en NPU varía entre 2 MB y 278 MB según chipset y precisión.
- GPU/SoC recomendados: NPU de Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite (Gen 5 y Gen 6), Snapdragon X Elite y X2 Elite, y plataformas Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, QCS6490).
- Cabe en hardware de consumo: sí, en cualquier móvil o portátil con Snapdragon reciente; no está pensado para GPU de escritorio (A100, H100, RTX 4090), aunque los artefactos ONNX podrían ejecutarse en CPU/GPU genérica con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN), TFLite, y exportación personalizada con la librería `qai-hub-models` v0.69.0.
- Latencia y throughput: 2,26 ms (w8a8) a 38,12 ms (float) por inferencia según chipset; en los Snapdragon 8 Elite Gen 5/6 esto supone más de 100 fps en w8a8 y más de 100 fps en float en el modelo Extreme Gen 6.

## Comparativa con modelos similares

No se dispone de datos de precisión de FFNet-78S-LowRes ni de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de referencia estructural:

| Modelo | Parametros | Entrada | Clases | Licencia | Despliegue |
|---|---|---|---|---|---|
| FFNet-78S-LowRes | 26,8 M | 1024x512 | 19 | BSD-3-Clause | ONNX, QNN_DLC, TFLite (NPU Qualcomm) |
| Alternativas de segmentación urbana (p. ej. variantes de FFNet o redes tipo SegFormer/DeepLab) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre Cityscapes, por lo que su rendimiento fuera de escenas urbanas europeas (carreteras, clima o geografía distintos) puede degradarse; no hay datos de generalización en la información disponible.
- No se publican métricas de precisión (mIoU) en la model card; no es posible evaluar su calidad frente a alternativas sin medirla en el propio dataset.
- La cuantización w8a8 acelera la inferencia pero puede introducir pérdida de precisión; no se documenta el impacto en mIoU.
- El repositorio contiene artefactos exportados, no los pesos PyTorch originales; para reentrenar o ajustar hay que acudir al repositorio GitHub de FFNet.
- La licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; conviene revisar los términos de los artefactos QNN_DLC y del SDK QAIRT de Qualcomm, que pueden tener condiciones propias.
- Los tiempos de inferencia dependen del chipset y del runtime; los valores de la tabla son mediciones de Qualcomm AI Hub Workbench y no garantizan el rendimiento en producción.
- No es un modelo de propósito general: no genera texto, no razona y no admite instrucciones en lenguaje natural.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/FFNet-78S-LowRes
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/ffnet_78s_lowres
- Repositorio GitHub de FFNet: https://github.com/Qualcomm-AI-research/FFNet
- Librería Qualcomm AI Hub Models (v0.69.0, FFNet-78S-LowRes): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/ffnet_78s_lowres
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv): https://arxiv.org/abs/2206.08236
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s_lowres/releases/v0.69.0/ffnet_78s_lowres-onnx-float.zip
- Descarga ONNX w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s_lowres/releases/v0.69.0/ffnet_78s_lowres-onnx-w8a8.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s_lowres/releases/v0.69.0/ffnet_78s_lowres-qnn_dlc-float.zip
- Descarga QNN_DLC w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s_lowres/releases/v0.69.0/ffnet_78s_lowres-qnn_dlc-w8a8.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s_lowres/releases/v0.69.0/ffnet_78s_lowres-tflite-float.zip
- Descarga TFLite w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s_lowres/releases/v0.69.0/ffnet_78s_lowres-tflite-w8a8.zip
- Demo visual: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s_lowres/web-assets/model_demo.png
