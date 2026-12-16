# qualcomm/Inception-v3

## Resumen

Inception-v3 es una red neuronal convolucional para clasificación de imágenes en el conjunto ImageNet, originalmente propuesta por Szegedy et al. (2015) y aquí redistribuida por Qualcomm como un paquete de modelos preexportados y optimizados para dispositivos con chipsets Qualcomm. El modelo se basa en la implementación de `torchvision.models.inception` y se ofrece en formatos ONNX, QNN_DLC y TFLITE, tanto en precisión float como cuantizado w8a8, listos para ejecutarse en NPU de plataformas Snapdragon y Dragonwing.

Con 23,9 millones de parámetros y una resolución de entrada de 224x224, Inception-v3 ocupa 90,9 MB en float y 23,3 MB en w8a8. Su relevancia actual radica en que permite desplegar un clasificador de imágenes consolidado en el borde (edge), con tiempos de inferencia de fracciones de milisegundo a pocos milisegundos por imagen en NPU, lo que lo hace adecuado para aplicaciones móviles, embebidas e IoT donde no es viable enviar datos a la nube.

El repositorio de Hugging Face actúa como punto de distribución de artefactos compilados y perfilados con Qualcomm AI Hub Workbench, no como una model card de un modelo entrenado desde cero por Qualcomm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (Inception-v3, convoluciones con factorización y módulos Inception) |
| Parámetros totales | 23,9 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224x224) |
| Tipos de cuantización | float y w8a8 (int8 pesos y activaciones) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

Inception-v3 es una red convolucional profunda de 42 capas que emplea módulos Inception con convoluciones factorizadas (por ejemplo, 7x7 descompuestas en 1x7 y 7x1) y técnicas de regularización como label smoothing y batch normalization auxiliar. El checkpoint distribuido corresponde a los pesos de ImageNet de la implementación de torchvision, entrenados sobre el conjunto ImageNet (1000 clases).

Qualcomm no ha reentrenado el modelo: su aportación consiste en la exportación, compilación y perfilado para el runtime QAIRT (Qualcomm AI Runtime) y para ONNX Runtime y TFLite. La cuantización w8a8 se aplica sobre los pesos y activaciones para reducir el tamaño a 23,3 MB y acelerar la inferencia en NPU. No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones de decodificación, dado que no es un modelo generativo.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet.
- Uso como backbone convolucional para modelos de visión más complejos (detección, segmentación, clasificación fine-tuned).
- Inferencia en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3/Elite, Dragonwing QCS8550, QCS8450, IQ-8275, IQ-9075, entre otros).
- Ejecución en precisión float o cuantizada w8a8.
- Despliegue mediante ONNX Runtime, TFLITE y QNN_DLC.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo se integra en aplicaciones Android mediante TFLITE o QNN_DLC y clasifica fotos en NPU con latencias de 0,4 a 3,7 ms según chipset, sin conexión a la red.
- Filtrado y moderación de contenido en el borde: permite etiquetar imágenes subidas por usuarios en el propio dispositivo antes de enviarlas a un servidor, reduciendo tráfico y coste de cómputo en la nube.
- Backbone para fine-tuning en tareas específicas: al ser una CNN estándar de torchvision, se puede reentrenar con un conjunto propio (por ejemplo, defectos de fabricación) y reexportar con Qualcomm AI Hub Models usando pesos personalizados.
- Visión en cámaras de vigilancia o IoT industrial: con 23,3 MB en w8a8 y consumo reducido en NPU, es viable en dispositivos con recursos limitados como Dragonwing QCS6490 o IQ-8275 para clasificar eventos en tiempo real.
- Clasificación en vehículos o robótica embebida: sirve como componente de percepción de bajo coste en plataformas con Snapdragon Ride o Dragonwing, donde la latencia por fotograma inferior a 2 ms facilita pipelines de tiempo real.
- Prototipado y benchmarking de hardware: Qualcomm AI Hub Workbench permite perfilar el modelo en distintos chipsets para comparar latencia y memoria pico antes de decidir el despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card únicamente reporta métricas de inferencia por chipset. A continuación se muestran algunos ejemplos representativos de la tabla de rendimiento proporcionada:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,934 | 0 - 42 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,072 | 0 - 45 | NPU |
| Snapdragon X2 Elite | ONNX | float | 1,12 | 1 - 1 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 1,552 | 0 - 63 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 3,674 | 0 - 67 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 0,41 | 0 - 71 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,353 | 0 - 0 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 0,61 | 0 - 109 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 0,985 | 0 - 109 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 3,112 | 0 - 4 | NPU |

La cuantización w8a8 reduce aproximadamente a la mitad el tiempo de inferencia respecto a float en los chipsets comparados.

## Requisitos de hardware

- VRAM/RAM estimada: 90,9 MB en float y 23,3 MB en w8a8 para los pesos; la memoria pico reportada en NPU varía entre 0 y 135 MB según chipset y precisión.
- GPU recomendadas: no aplica específicamente; el modelo está optimizado para NPU de Qualcomm. Puede ejecutarse en GPU convencional mediante ONNX Runtime o PyTorch, pero no se proporcionan métricas para CUDA.
- Cabe en cualquier dispositivo móvil o embebido moderno con NPU Qualcomm; también en GPUs de consumo (por ejemplo, RTX 4090) mediante ONNX Runtime, aunque sin datos de rendimiento publicados.
- Opciones de despliegue: ONNX Runtime (1.30.0), TFLite, QNN_DLC con QAIRT 2.51, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia: entre 0,35 ms y 4,06 ms por imagen en NPU según chipset y precisión (datos de la tabla de rendimiento).
- Throughput: no disponible de forma explícita; a partir de las latencias se infieren cientos o miles de imágenes por segundo en chipsets de gama alta.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inception-v3 (Qualcomm) | 23,9 M | 224x224 | BSD-3-Clause | Hugging Face, Qualcomm AI Hub | Optimizado para NPU Qualcomm, formatos ONNX/QNN_DLC/TFLITE |
| ResNet-50 (torchvision) | ~25,6 M | 224x224 | BSD-3-Clause | torchvision, Hugging Face | CNN clásica, sin optimización específica para NPU Qualcomm |
| MobileNetV3 (torchvision) | ~5,4 M (Large) | 224x224 | BSD-3-Clause | torchvision, Hugging Face | Más ligero, orientado a móvil, menor precisión en ImageNet |
| EfficientNet-B0 (torchvision) | ~5,3 M | 224x224 | BSD-3-Clause | torchvision, Hugging Face | Mejor relación precisión/parámetros que Inception-v3 |

No se dispone de datos de precisión en la información proporcionada para comparar numéricamente el rendimiento de Inception-v3 frente a estas alternativas.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en ImageNet (1000 clases); no reconoce categorías fuera de ese conjunto sin fine-tuning.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que no se puede verificar el rendimiento real del checkpoint distribuido.
- La cuantización w8a8 puede degradar ligeramente la precisión respecto a float; no se reportan datos de dicha degradación.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero el modelo original Inception-v3 tiene consideraciones de patentes y términos de uso de Google que conviene revisar antes de un despliegue comercial.
- El repositorio ocupa 9,7 GB, aunque los artefactos individuales son pequeños; conviene descargar solo el formato y precisión necesarios.
- Las métricas de rendimiento son específicas de chipsets Qualcomm y runtimes concretos; no son extrapolables a GPU o CPU sin medición propia.
- No es un modelo generativo: no soporta texto, diálogo, tool calling ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Inception-v3
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/inception_v3
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (Inception-v3): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/inception_v3
- Implementación torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/inception.py
- Paper original Inception-v3: https://arxiv.org/abs/1512.00567
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
