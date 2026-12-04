# qualcomm/FFNet-78S

## Resumen

FFNet-78S es una red neuronal convolucional para segmentación semántica de imágenes de escenas urbanas, desarrollada originalmente por Qualcomm AI Research y publicada en el artículo "Fuss-Free Networks" (arXiv:2206.08236). El modelo asigna una clase por píxel entre 19 categorías (calzada, acera, peatón, vehículo, vegetación, etc.) y está entrenado sobre el dataset Cityscapes. La versión alojada en Hugging Face bajo el identificador `qualcomm/FFNet-78S` no es el checkpoint de investigación original, sino un paquete de artefactos pre-exportados y optimizados para ejecutarse en la NPU de dispositivos con chipsets Qualcomm Snapdragon y Dragonwing.

El modelo tiene 27,5 millones de parámetros y opera sobre entradas de resolución 2048x1024 píxeles. Su relevancia actual reside en la eficiencia: con cuantización w8a8 ocupa 26,7 MB y alcanza tiempos de inferencia de 4,3 ms en el Snapdragon 8 Elite Gen 5, lo que lo hace apto para percepción en tiempo real en movilidad (automoción, robótica, drones, realidad aumentada) sin depender de la nube.

Conviene subrayar que esta ficha describe un modelo de visión por computador, no un modelo de lenguaje: no genera texto, no razona de forma multi-paso y no soporta tool calling. Los campos de la ficha relativos a contexto, idiomas o cuantizaciones de pesos tipo GGUF no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN "fuss-free" (FFNet), sin operaciones de atención ni componentes específicos de resolución; backbone convolucional con cabecera de segmentación |
| Parametros totales | 27,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 2048x1024) |
| Tipos de cuantizacion | float (FP32/FP16 según runtime) y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (float y w8a8), QNN_DLC (float y w8a8), TFLite (float y w8a8); checkpoint PyTorch (`ffnet78S_dBBB_cityscapes_state_dict_quarts`) |
| Tamano del modelo | 105 MB en float; 26,7 MB en w8a8 |
| Resolucion de entrada | 2048x1024 |
| Numero de clases de salida | 19 (Cityscapes) |
| Dataset de entrenamiento | Cityscapes |
| Tamano del repositorio | 11,3 GB |

## Arquitectura y entrenamiento

FFNet (Fuss-Free Network) es una familia de redes convolucionales diseñada por Qualcomm AI Research con el objetivo explícito de eliminar componentes costosos en dispositivos de borde: evita operaciones de atención, módulos multi-escala complejos y bloques específicos de resolución. La variante 78S se corresponde con una configuración concreta de profundidad y ancho dentro de esa familia, con 27,5 M de parámetros. La salida es un mapa denso de 19 clases por píxel, alineado con la taxonomía de Cityscapes.

El entrenamiento se realizó sobre Cityscapes, un corpus de imágenes urbanas capturadas en ciudades alemanas con anotaciones densas a nivel de píxel. La model card no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron etapas de refinamiento posteriores; esos datos deben consultarse en el artículo arXiv:2206.08236. La innovación principal es la propia arquitectura "fuss-free": al minimizar operaciones irregulares y favorecer capas convolucionales estándar, el modelo se compila de forma limpia a NPU y se cuantiza a w8a8 con pérdida de precisión reducida.

El repositorio de Hugging Face no contiene el entrenamiento, sino el pipeline de exportación de Qualcomm AI Hub Models (v0.68.0) que genera artefactos ONNX, QNN_DLC y TFLite para chipsets concretos, además de los perfiles de rendimiento medidos con Qualcomm AI Hub Workbench.

## Capacidades

- Segmentación semántica densa de escenas urbanas con 19 clases (calzada, acera, edificio, muro, valla, poste, semáforo, señal de tráfico, vegetación, terreno, cielo, persona, jinete, coche, camión, autobús, tren, motocicleta, bicicleta).
- Inferencia en NPU de chipsets Qualcomm Snapdragon (8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite) y Dragonwing (QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Ejecución en dos precisiones: float y w8a8 cuantizado, con tiempos de inferencia medidos por chipset.
- Exportación a tres runtimes: ONNX Runtime, QNN (QAIRT 2.51) y TFLite.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No procesa audio, vídeo de forma nativa ni secuencias temporales; es un modelo por fotograma.
- Capacidad multilingüe: no aplica.

## Casos de uso

- Percepción en automoción y ADAS: el modelo segmenta la calzada, aceras, peatones y vehículos a 2048x1024 en 4-14 ms sobre NPU de Snapdragon, lo que permite integrarlo en bucles de percepción a 30-60 FPS en sistemas de asistencia a la conducción embebidos.
- Robótica móvil y reparto autónomo: un robot de interior o exterior puede usar la segmentación para distinguir zonas transitables de obstáculos con un consumo energético bajo, gracias al tamaño de 26,7 MB en w8a8 que cabe en memoria de un SoC.
- Drones y cámaras inteligentes: la resolución de entrada 2048x1024 y la latencia sub-20 ms en chips Dragonwing permiten segmentación en tiempo real a bordo sin transmisión de vídeo a la nube.
- Realidad aumentada y gafas inteligentes: la segmentación de cielo, edificios y personas sirve para composición de capas virtuales y oclusión correcta en aplicaciones AR sobre Snapdragon X Elite o X2 Elite.
- Análisis de imágenes satelitales y cartografía urbana: aunque entrenado en Cityscapes, el modelo puede servir como base para fine-tuning en dominios de teledetección con anotaciones densas, aprovechando el pipeline de exportación con pesos personalizados.
- Control de calidad en vídeo de tráfico: procesamiento por fotograma de cámaras de vigilancia urbana para medir ocupación de carriles, flujo de peatones y detección de objetos en la vía, con despliegue en edge boxes basados en QCS8550.
- Prototipado rápido en investigación: el paquete ONNX permite ejecutar el modelo en CPU/GPU de escritorio para validar pipelines de segmentación antes de portar a dispositivo.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de segmentación (mIoU sobre Cityscapes) en la información disponible. Sí incluye tiempos de inferencia y memoria pico medidos con Qualcomm AI Hub Workbench sobre NPU. Se reproducen los datos más relevantes:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | float | 13,087 | 30 - 224 |
| Snapdragon 8 Elite Gen 5 | float | 14,309 | 6 - 221 |
| Snapdragon 8 Elite Gen 6 | float | 14,453 | 13 - 207 |
| Snapdragon X2 Elite | float | 15,691 | 24 - 24 |
| Snapdragon 8 Elite | float | 18,674 | 14 - 209 |
| Snapdragon 8 Gen 3 | float | 25,923 | 13 - 296 |
| Snapdragon X Elite | float | 34,409 | 31 - 31 |
| Snapdragon 8 Gen 1 | float | 55,121 | 3 - 276 |
| Snapdragon 8 Elite Gen 5 | w8a8 | 4,265 | 24 - 232 |
| Snapdragon 8 Elite Gen 6 | w8a8 | 4,794 | 24 - 24 |
| Snapdragon X2 Elite | w8a8 | 4,794 | 24 - 24 |
| Snapdragon 8 Elite | w8a8 | 5,851 | 15 - 224 |
| Snapdragon 8 Gen 3 | w8a8 | 7,585 | 9 - 291 |
| Snapdragon 8 Gen 1 | w8a8 | 16,315 | 7 - 293 |
| Dragonwing IQ-8275 | w8a8 | 11,26 | 6 - 34 |
| Dragonwing QCS8550 (proxy) | w8a8 | 11,499 | 24 - 54 |

La cuantización w8a8 reduce el tiempo de inferencia aproximadamente a un tercio del valor en float en los chipsets de gama alta. No se han publicado resultados de mIoU ni comparaciones de calidad frente a otras redes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de escritorio; el modelo está pensado para NPU de SoC móvil. En float ocupa 105 MB de pesos; en w8a8, 26,7 MB.
- GPU recomendadas: no se documentan; el despliegue objetivo es NPU Qualcomm. Para ejecución en escritorio puede usarse ONNX Runtime sobre CPU o GPU convencional, pero no hay cifras publicadas.
- Cabe en consumer GPU: sí, cualquier GPU con más de 1 GB de memoria puede ejecutar la versión ONNX float, aunque sin optimización específica.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite; exportación personalizada vía Qualcomm AI Hub Models v0.68.0.
- Latencia: 4,3 ms en Snapdragon 8 Elite Gen 5 con w8a8; 14,3 ms en float. En chipsets de gama media (QCS6490) sube a 49,9 ms en w8a8.
- Throughput estimado: no disponible de forma explícita; a partir de la latencia, se puede inferir un rango de 70-230 FPS en los chipsets de gama alta con w8a8, aunque el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Enfoque |
|---|---|---|---|---|---|
| FFNet-78S (este) | 27,5 M | 2048x1024 | 19 | BSD-3-Clause | CNN "fuss-free" optimizada para NPU Qualcomm |
| DeepLabv3+ (MobileNetV3) | ~15 M | variable | 19 (Cityscapes) | BSD-3-Clause (implementación) | CNN con módulo ASPP |
| SegFormer-B0 | 3,7 M | 512x512 | 19 | NVIDIA Source Code License | Transformer jerárquico |
| BiSeNetV2 | ~3,3 M | 1024x512 | 19 | MIT (implementación) | CNN de dos ramas para tiempo real |

La comparación de rendimiento en mIoU no está disponible en la información proporcionada; los datos de latencia de FFNet-78S solo son comparables con otros modelos medidos en el mismo workbench de Qualcomm. La ventaja diferencial de FFNet-78S es la disponibilidad de artefactos precompilados y perfilados para NPU Qualcomm, algo que las alternativas no ofrecen de serie.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en Cityscapes (ciudades alemanas), por lo que su generalización a otras geografías, condiciones meteorológicas extremas o iluminación nocturna no está garantizada.
- No se publican métricas de calidad (mIoU) en la model card, lo que impide evaluar la degradación introducida por la cuantización w8a8 sin pruebas propias.
- Es un modelo puramente visual: no procesa texto, no tiene contexto conversacional y no soporta tool calling ni agentes.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar las condiciones del dataset Cityscapes, que tiene su propia licencia para uso no comercial en investigación.
- El repositorio de 11,3 GB incluye múltiples artefactos por chipset; el peso real del modelo es de decenas de MB, no del tamaño total del repositorio.
- La inferencia está optimizada para NPU Qualcomm; en otras plataformas el rendimiento puede ser notablemente inferior y no está documentado.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentación incorrecta en clases poco representadas o en escenas fuera de dominio.
- No se documentan sesgos demográficos ni geográficos específicos más allá del dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/FFNet-78S
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/ffnet_78s
- Repositorio de exportación en GitHub (v0.68.0): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/ffnet_78s
- Implementación original de FFNet: https://github.com/Qualcomm-AI-research/FFNet
- Artículo "Fuss-Free Networks": https://arxiv.org/abs/2206.08236
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.68.0/ffnet_78s-onnx-float.zip
- Descarga ONNX w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.68.0/ffnet_78s-onnx-w8a8.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.68.0/ffnet_78s-qnn_dlc-float.zip
- Descarga QNN_DLC w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.68.0/ffnet_78s-qnn_dlc-w8a8.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.68.0/ffnet_78s-tflite-float.zip
- Descarga TFLite w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/ffnet_78s/releases/v0.68.0/ffnet_78s-tflite-w8a8.zip
