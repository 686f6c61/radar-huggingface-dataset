# qualcomm/Inception-v3

## Resumen

Inception-v3 es una red neuronal convolucional para clasificación de imágenes, publicada originalmente por Google en 2015 (paper arXiv:1512.00567). Esta ficha corresponde a la versión distribuida por Qualcomm en Hugging Face (`qualcomm/Inception-v3`), que no es un modelo nuevo sino una exportación precompilada y optimizada de la implementación de torchvision para ejecutarse en dispositivos con chips Qualcomm (Snapdragon, Dragonwing) a través de Qualcomm AI Hub.

El modelo clasifica imágenes en las 1000 clases de ImageNet y también puede emplearse como backbone para tareas de visión por computador más complejas (detección, segmentación, fine-tuning). Su relevancia actual radica en el despliegue en el borde: Qualcomm ofrece assets listos para usar en ONNX, QNN_DLC y TFLite, en precisión float y cuantización w8a8, con tiempos de inferencia inferiores a 1 ms en NPUs de la gama Snapdragon 8 Elite.

La arquitectura es una CNN con 23,9 millones de parámetros y entrada de 224x224 píxeles. El repositorio ocupa 9,7 GB porque incluye múltiples artefactos exportados para distintos runtimes y chipsets, no porque el modelo en sí sea grande (el checkpoint float pesa 90,9 MB y la versión w8a8, 23,3 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (Inception-v3, factorización de convoluciones) |
| Parametros totales | 23,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (librería declarada), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

Inception-v3 es una red convolucional profunda que introduce la factorización de convoluciones (por ejemplo, convoluciones 3x3 descompuestas en 1x3 y 3x1) y el uso de módulos Inception con ramas paralelas, lo que reduce el coste computacional manteniendo capacidad representativa. La versión de Qualcomm se basa en la implementación de `torchvision.models.inception` y utiliza el checkpoint entrenado sobre ImageNet.

No se dispone de detalles sobre el proceso de entrenamiento original en la información proporcionada (número de tokens o épocas, composición del dataset, uso de RLHF/DPO, etc.), más allá de que el checkpoint está entrenado sobre ImageNet. La innovación destacable de esta distribución no está en la arquitectura sino en el pipeline de exportación y perfilado de Qualcomm AI Hub Workbench, que compila el modelo para NPUs Qualcomm y publica métricas de latencia y memoria por chipset.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet.
- Uso como backbone para modelos de visión más complejos (detección, segmentación, clasificación fine-tuned).
- Inferencia optimizada en NPU de dispositivos Qualcomm (Snapdragon y Dragonwing).
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada personalizadas, dispositivo y runtime objetivo) mediante la librería `ai-hub-models`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo se ejecuta en la NPU de un Snapdragon 8 Elite en torno a 1 ms por inferencia en float y 0,4 ms en w8a8, lo que permite clasificación en tiempo real en la cámara del teléfono sin enviar datos a la nube.
- Backbone para fine-tuning en tareas de visión específicas: al ser una CNN compacta de 23,9 M de parámetros con licencia BSD-3-Clause, es adecuada como punto de partida para clasificación de dominios concretos (defectos industriales, especies, productos) con recursos limitados.
- Pipeline de visión en el borde para IoT industrial: los assets QNN_DLC y TFLite permiten desplegar en chipsets Dragonwing (QCS6490, QCS8550, IQ-8275) con latencias de 0,8-3,1 ms en w8a8.
- Prototipado rápido con ONNX Runtime: la exportación ONNX float/w8a8 es universal y permite validar el modelo en un PC antes de portarlo a hardware Qualcomm.
- Aplicaciones de accesibilidad en móvil: reconocimiento de objetos o escenas en tiempo real con consumo de memoria bajo (rango de pico de 0-135 MB según chipset y precisión).
- Investigación y benchmarking de cuantización: la disponibilidad de variantes float y w8a8 con métricas publicadas por dispositivo facilita estudiar el impacto de la cuantización en latencia y memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card sí publica métricas de rendimiento de inferencia por chipset:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 1,072 | 0-45 | NPU |
| ONNX | float | Snapdragon 8 Elite | 1,291 | 0-46 | NPU |
| ONNX | float | Snapdragon X Elite | 2,141 | 46-46 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 3,674 | 0-67 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,41 | 0-71 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite | 0,519 | 0-71 | NPU |
| ONNX | w8a8 | Snapdragon X Elite | 0,768 | 22-22 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 1 | 0,985 | 0-109 | NPU |
| ONNX | w8a8 | Dragonwing QCS6490 | 3,112 | 0-4 | NPU |
| ONNX | w8a8 | Dragonwing IQ-8275 | 0,881 | 0-5 | NPU |

## Requisitos de hardware

- VRAM/RAM para inferencia: el checkpoint float ocupa 90,9 MB y la versión w8a8, 23,3 MB; la memoria pico medida en dispositivo va de 0 a 135 MB según chipset y precisión.
- GPU recomendadas: el modelo está optimizado para NPUs Qualcomm (Snapdragon 8 Elite, 8 Gen 1, X Elite, X2 Elite, Dragonwing QCS6490/QCS8550/IQ-8275/IQ-9075/IQ-X7181/Q-8750). No se proporcionan métricas para GPU de escritorio (A100, H100, RTX 4090).
- Cabe en cualquier GPU consumer y en CPU: con 23,9 M de parámetros y 224x224 de entrada, es un modelo muy ligero; puede ejecutarse en CPU sin problema.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QAIRT (2.51), QNN_DLC, TFLite; exportación personalizada con la librería `ai-hub-models` v0.70.0.
- Latencia y throughput: 0,35-4,06 ms por inferencia en NPU Qualcomm según chipset, precisión y runtime (ver tabla de benchmarks); no se publica throughput agregado.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia cualitativa, Inception-v3 (23,9 M de parámetros, 299x299 original / 224x224 en esta exportación) es una CNN clásica de 2015; alternativas contemporáneas de tamaño similar incluyen MobileNetV2/V3 o ResNet-50, pero no se dispone de métricas comparativas en esta ficha.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto ni mantiene contexto conversacional; no debe evaluarse con criterios de LLM.
- Clasificación limitada a las 1000 clases de ImageNet; fuera de ese dominio requiere fine-tuning.
- Riesgo de sesgo heredado del dataset ImageNet (desequilibrios de clases, sesgos culturales y de representación).
- Riesgo de error en imágenes fuera de distribución, con iluminación adversa, oclusiones o dominios distintos al de entrenamiento.
- La cuantización w8a8 reduce latencia pero puede degradar la precisión; no se publican métricas de precisión para comparar float frente a w8a8.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos de los assets de Qualcomm AI Hub y de los runtimes (ONNX Runtime, QAIRT, TFLite) que tengan sus propias licencias.
- El repositorio de 9,7 GB contiene múltiples artefactos; descargar solo el asset necesario para el chipset y runtime objetivo.
- Las métricas de rendimiento están medidas en hardware Qualcomm concreto y no son extrapolables a otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Inception-v3
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/inception_v3
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (Inception-v3): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/inception_v3
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/inception.py
- Paper original (arXiv:1512.00567): https://arxiv.org/abs/1512.00567
- Web de Qualcomm: https://www.qualcomm.com/
- Wikipedia (Qualcomm): https://en.wikipedia.org/wiki/Qualcomm
