# qualcomm/HFNet

## Resumen

HFNet es un modelo de visión por computador especializado en extracción de características locales y globales para tareas de emparejamiento de imágenes y localización visual. Lo publica Qualcomm en su catálogo de Qualcomm AI Hub Models como versión preexportada y optimizada para ejecutarse en la NPU de los chipsets Snapdragon y Dragonwing. No es un modelo de lenguaje, sino una red convolucional de 33,0 millones de parámetros que produce simultáneamente keypoints, descriptores locales, puntuaciones y un descriptor global.

El modelo resuelve el problema clásico de los pipelines de SLAM (Simultaneous Localisation and Mapping), reconstrucción 3D y realidad aumentada, donde hasta ahora se combinaban detectores de esquinas, descriptores manuales y mecanismos de recuperación de imágenes por separado. HFNet unifica todas esas etapas en una única red que se ejecuta en un solo pase, lo que reduce latencia y simplifica el despliegue en dispositivos móviles, robótica y Android.

Es relevante ahora porque Qualcomm ofrece artefactos listos para desplegar en ONNX, QNN_DLC y TFLite con tiempos de inferencia medidos entre 56 y 128 ms sobre NPU en distintos chipsets, además de la librería Python para exportar con pesos personalizados y formas de entrada propias. La licencia BSD-3-Clause permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red convolucional; implementación de referencia en ethz-asl/hfnet) |
| Parametros totales | 33,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | float (precisión flotante); exportación personalizada no disponible en la información proporcionada |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (float) |

Detalles adicionales del modelo:

| Parametro | Valor |
|---|---|
| Tamaño del modelo (float) | 126 MB |
| Formato de entrada | NHWC float32, rango 0..255 |
| Resolución de entrada | 640x480, escala de grises |
| Salidas | Descriptor global, keypoints, puntuaciones de keypoints, puntuaciones densas |
| Pipeline | robotics |
| Modelo origen | hfnet.onnx |

## Arquitectura y entrenamiento

No se detallan datos de entrenamiento (tokens o imágenes, composición del dataset, uso de RLHF/DPO) en la información proporcionada. La arquitectura es una red convolucional que, según la descripción del autor, combina la extracción de keypoints y descriptores locales con la generación de un descriptor global en un único pase, orientada a pipelines de emparejamiento de imágenes y localización. El código de referencia se encuentra en el repositorio de ETH Zürich (ethz-asl/hfnet) y está asociado al artículo arXiv:1812.03506.

La aportación principal de esta publicación de Qualcomm no es una innovación arquitectónica nueva, sino la optimización y empaquetado del modelo para su ejecución en la NPU de chipsets Qualcomm, con la librería Qualcomm AI Hub Models que permite recompilar y exportar el modelo con pesos ajustados, formas de entrada personalizadas y configuraciones específicas de dispositivo y runtime.

## Capacidades

- Extracción de keypoints locales a partir de imágenes en escala de grises de 640x480.
- Cálculo de descriptores locales asociados a cada keypoint.
- Cálculo de puntuaciones de keypoint y mapas densos de puntuación.
- Generación de un descriptor global por imagen para recuperación y emparejamiento a nivel de imagen.
- Emparejamiento de imágenes y localización visual dentro de pipelines de SLAM y odometría visual.
- Ejecución optimizada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing), con tiempos de inferencia medidos por runtime y chipset.
- Soporte de despliegue mediante ONNX Runtime, QNN (QAIRT) y TFLite.
- Capacidad de reexportación con pesos personalizados y formas de entrada propias mediante la librería Qualcomm AI Hub Models.
- No soporta generación de texto, tool calling, agentes, razonamiento multilingüe ni modalidades de audio o lenguaje.

## Casos de uso

- SLAM en robótica móvil: el modelo produce en un solo pase keypoints y descriptores locales, lo que permite construir el front-end de odometría visual y el grafo de poses con menos componentes de software que un pipeline basado en ORB o SuperPoint.
- Realidad aumentada en móvil: con inferencia de 56-128 ms en NPU de Snapdragon, el modelo puede alimentar el seguimiento de planos y el anclaje de objetos superimados en aplicaciones Android sin saturar la CPU.
- Localización de vehículos y robots autónomos: el descriptor global sirve para recuperar la imagen más cercana en una base de datos de mapas y, después, los descriptores locales permiten el refinamiento geométrico de la pose.
- Reconstrucción 3D con Structure from Motion: los keypoints y descriptores locales alimentan el emparejamiento entre vistas para generar nubes de puntos dispersas en aplicaciones de fotogrametría.
- Inspección industrial o agricultura de precisión: el modelo se integra en dispositivos Dragonwing/IQ para tareas de navegación y emparejamiento visual en entornos con cómputo limitado.
- Sistemas de cámaras multi-dispositivo: el descriptor global permite el matching entre vistas de dispositivos distintos y los descriptores locales refinan la correspondencia para aplicaciones de vídeo colaborativo o vigilancia.
- Localización indoor y navegación asistida: con resolución fija de 640x480 en escala de grises, el modelo encaja en pipelines de bajo consumo energético para dispositivos sin GPU dedicada.
- Automoción y edge en chipset SA8295P: la versión QNN_DLC ha sido medida en este chipset con 128,179 ms, lo que permite su integración en unidades de infoentretenimiento o sistemas de cámaras embarcadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (precisión de localización, recall de keypoints, mAP de recuperación, etc.) en la información disponible. Sí se proporcionan tiempos de inferencia medidos sobre NPU por runtime y chipset. Se muestran a continuación los valores representativos:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad principal |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | 56,345 | 0 - 199 | NPU |
| ONNX | Snapdragon 8 Elite Gen 6 Mobile | 62,340 | 0 - 190 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 66,673 | 9 - 219 | NPU |
| ONNX | Snapdragon X Elite | 122,081 | 67 - 67 | NPU |
| QNN_DLC | Snapdragon 8 Elite Extreme Gen 6 Mobile | 56,404 | 0 - 197 | NPU |
| QNN_DLC | Qualcomm SA8295P | 128,179 | 0 - 197 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 68,956 | 2 - 217 | NPU |
| TFLITE | Snapdragon 8 Gen 1 Mobile | 120,953 | 5 - 327 | NPU |

No se dispone de tablas comparativas de precisión frente a otros métodos de extracción de características en la información proporcionada.

## Requisitos de hardware

- Modelo de 33,0 M de parámetros y 126 MB en float32; la memoria pico medida en NPU oscila entre 0 y 327 MB según chipset y runtime.
- Computación objetivo: NPU de chipsets Qualcomm Snapdragon y Dragonwing, con soporte de ONNX Runtime, QNN (QAIRT) y TFLite.
- GPUs de escritorio (A100, H100, RTX 4090, etc.): no es el objetivo de esta publicación; el modelo se sirve como artefactos para NPU de Qualcomm y no se proporcionan datos de ejecución en GPU convencional.
- Consumo y latencia: entre 56 ms y 128 ms por inferencia en los chipsets listados, con variaciones de memoria entre 0 y 327 MB.
- Despliegue: descarga directa de los artefactos preexportados (ONNX, QNN_DLC, TFLITE) o exportación personalizada mediante la librería `qai_hub_models` de Qualcomm AI Hub Models. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con alternativas (tipo SuperPoint, ORB, D2-Net u otras redes de emparejamiento). Los datos disponibles son exclusivamente los del propio modelo en distintos chipsets.

| Modelo | Tamaño | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| HFNet (Qualcomm) | 33,0 M perfect. / 126 MB float | BSD-3-Clause | Hugging Face + Qualcomm AI Hub | Keypoints, descriptores locales y descriptor global en un solo pase |
| SuperPoint | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |
| ORB / métodos manuales | no disponible | no disponible | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- El modelo está restringido a imágenes en escala de grises de 640x480 con formato NHWC float32 y rango 0..255, lo que limita su uso directo con otras resoluciones sin reexportación.
- No se han publicado en la información disponible métricas de precisión, recall, robustez frente a cambios de iluminación, oclusiones o condiciones adversas; la calidad del emparejamiento debe validarse en el caso de uso concreto.
- Las métricas de rendimiento medidas corresponden a NPU de chipsets Qualcomm; no se dispone de datos para GPU o CPU de propósito general.
- No hay información sobre sesgos de entrenamiento, composición del dataset ni cobertura geográfica o de dominios visuales.
- Aunque la licencia BSD-3-Clause permite uso comercial con atribución, conviene revisar la licencia y condiciones del código de referencia de ETH Zürich (ethz-asl/hfnet) para el modelo base.
- Los artefactos están fijados a versiones concretas de SDK (QAIRT 2.51 para QNN_DLC y TFLite, ONNX Runtime 1.30.0 para la versión ONNX); cualquier cambio de versión puede afectar a la compatibilidad y al rendimiento medido.
- No se dispone de soporte de cuantización documentado en la información proporcionada; la ejecución en NPU con precisión float puede consumir más memoria que variantes enteras.
- Algunos chipsets recogen el rango de memoria pico como "0 - X MB", lo que sugiere picos no medidos o estimaciones; interpretarlo solo como referencia orientativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/HFNet
- Ficha en Qualcomm AI Hub: https://aihub.qualcomm.com/models/hfnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (HFNet): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/hfnet
- Repositorio de la implementación original de HFNet (ETH Zürich): https://github.com/ethz-asl/hfnet
- Artículo arXiv asociado: https://arxiv.org/abs/1812.03506
- Descarga artefacto ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/hfnet/releases/v0.70.0/hfnet-onnx-float.zip
- Descarga artefacto QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/hfnet/releases/v0.70.0/hfnet-qnn_dlc-float.zip
- Descarga artefacto TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/hfnet/releases/v0.70.0/hfnet-tflite-float.zip
