# qualcomm/ResNet-2Plus1D

## Resumen

ResNet-2Plus1D es una red neuronal convolucional para clasificación de vídeo desarrollada originalmente por Facebook AI Research (Diba et al., 2017) y empaquetada por Qualcomm para su despliegue optimizado en dispositivos con hardware Qualcomm (Snapdragon y Dragonwing). El modelo factoriza la convolución 3D en una convolución espacial 2D seguida de una convolución temporal 1D, lo que reduce el coste computacional frente a un 3D puro manteniendo la capacidad de modelar movimiento. Qualcomm distribuye pesos preexportados en varios formatos (ONNX, QNN_DLC, TFLITE) y precisiones (float y w8a8) listos para ejecutarse sobre la NPU de sus chips.

El checkpoint incluido está entrenado sobre Kinetics-400, un dataset de 400 clases de acciones humanas, con una resolución de entrada de 112x112 píxeles. El modelo tiene 31,5 millones de parámetros y ocupa 120 MB en float o 30,8 MB en cuantización w8a8. Su relevancia actual radica en que permite clasificación de vídeo en tiempo real en el propio dispositivo (on-device), con latencias inferiores a 6 ms en las NPU de las generaciones más recientes de Snapdragon.

Este repositorio no contiene un modelo de lenguaje ni un modelo generativo: es un backbone de visión para vídeo, orientado a tareas de reconocimiento de acciones y comprensión de vídeo en entornos móviles y embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con convoluciones (2+1)D (factorización espacial 2D + temporal 1D) |
| Parametros totales | 31,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de vídeo 112x112) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLITE |
| Resolucion de entrada | 112x112 |
| Dataset de entrenamiento | Kinetics-400 |
| Tamano del modelo | 120 MB (float), 30,8 MB (w8a8) |
| Libreria | pytorch |

## Arquitectura y entrenamiento

La arquitectura ResNet (2+1)D sustituye cada convolución 3D de un ResNet convencional por dos operaciones sucesivas: una convolución 2D sobre el plano espacial y una convolución 1D sobre el eje temporal. Esta factorización aumenta el número de no linealidades por bloque y reduce el número de parámetros y operaciones respecto a una convolución 3D completa, lo que facilita el entrenamiento y mejora la eficiencia en inferencia. La implementación de referencia es la de `torchvision.models.video.resnet` (familia r2plus1d).

El checkpoint distribuido está entrenado sobre Kinetics-400, con 400 clases de acciones. No se detallan en la información disponible el número de tokens/fotogramas de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino adicionales (RLHF/DPO no aplican a este tipo de modelo). Qualcomm no aporta detalles sobre el proceso de entrenamiento original; su contribución es la exportación, compilación y perfilado del modelo para las NPU de sus chips mediante Qualcomm AI Hub Workbench.

## Capacidades

- Clasificación de vídeo en 400 clases de acciones (Kinetics-400).
- Reconocimiento de acciones humanas y comprensión espacio-temporal de secuencias de vídeo.
- Inferencia on-device acelerada por NPU en chips Qualcomm Snapdragon y Dragonwing.
- Ejecución en precisión float y en cuantización w8a8 (entero de 8 bits) para reducir memoria y latencia.
- Exportación a múltiples runtimes: ONNX Runtime, QNN (Qualcomm Neural Network) y TensorFlow Lite.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de modalidades de audio o lenguaje.

## Casos de uso

- Clasificación de acciones en vídeo en tiempo real en smartphones: el modelo se ejecuta en la NPU con latencias de 1,7 a 5 ms en precisión w8a8 sobre Snapdragon 8 Elite, lo que permite procesar fotogramas a la velocidad de captura de la cámara.
- Análisis de vídeo en wearables y cámaras inteligentes: el tamaño reducido (30,8 MB en w8a8) y el consumo contenido lo hacen apto para dispositivos con memoria y batería limitadas.
- Detección de eventos en videovigilancia embebida: clasificación de acciones (caídas, intrusiones, gestos) directamente en la cámara sin enviar vídeo a la nube, reduciendo latencia y preservando la privacidad.
- Preprocesado para pipelines de vídeo más complejos: uso como extractor de características o clasificador previo que filtre segmentos relevantes antes de un análisis más costoso.
- Aplicaciones de fitness y deporte: reconocimiento de ejercicios o movimientos a partir de la cámara del móvil, con inferencia local y sin conexión.
- Automoción y robótica embebida: reconocimiento de acciones y gestos en plataformas Dragonwing (QCS8550, IQ-8275, etc.) para interacción humano-máquina o monitorización de entorno.
- Prototipado e investigación en clasificación de vídeo: al estar disponible en ONNX y TFLITE, sirve como baseline reproducible para comparar técnicas de cuantización o despliegue en edge.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en Kinetics-400) en la información disponible. La model card únicamente proporciona métricas de latencia y memoria por dispositivo.

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 4,703 | 2 - 199 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 5,085 | 0 - 199 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 5,791 | 0 - 199 | NPU |
| ONNX | float | Snapdragon X2 Elite | 6,103 | 2 - 2 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy | 7,063 | 0 - 192 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 9,203 | 0 - 270 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 20,783 | 2 - 252 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 1,722 | 1 - 175 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite For Galaxy | 2,102 | 0 - 170 | NPU |
| ONNX | w8a8 | Snapdragon X2 Elite | 1,839 | 1 - 1 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 3 | 3,234 | 0 - 212 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 1 | 4,891 | 1 - 213 | NPU |

## Requisitos de hardware

- VRAM estimada: el modelo requiere aproximadamente 120 MB en float y 30,8 MB en w8a8 para los pesos; la memoria de activaciones depende del número de fotogramas de entrada.
- GPU recomendadas: el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing QCS6490, QCS8450, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-8750). No se documentan requisitos para GPU de escritorio.
- Cabe en hardware móvil y embebido; no requiere GPU de consumo para su uso previsto, aunque puede ejecutarse en CPU/GPU genérica vía ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QNN (QAIRT 2.51) y TensorFlow Lite; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia: entre 1,7 ms y 5,8 ms en float/w8a8 sobre las NPU más recientes; hasta 20-24 ms en chips de gama anterior. El throughput no se especifica, pero las latencias indican capacidad de procesar decenas de clips por segundo en hardware de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Dataset | Licencia | Enfoque |
|---|---|---|---|---|---|
| ResNet-2Plus1D (este) | 31,5 M | 112x112 | Kinetics-400 | BSD-3-Clause | Convolución (2+1)D, optimizado para NPU Qualcomm |
| ResNet-3D (r3d_18, torchvision) | ~33 M | 112x112 | Kinetics-400 | BSD-3-Clause | Convolución 3D pura |
| I3D (Inflated 3D) | ~12 M (ResNet-50) | 224x224 | Kinetics-400 | Varía | Inflado de 2D a 3D |
| SlowFast | ~34 M (R50) | 224x224 | Kinetics-400 | Varía | Dos vías (lenta/rápida) |

No se dispone de datos de precisión comparativos en la información proporcionada; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- El modelo solo reconoce las 400 clases de Kinetics-400; no generaliza a acciones fuera de ese vocabulario sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no soporta razonamiento, tool calling ni agentes.
- Rendimiento dependiente del hardware: las latencias publicadas son específicas de las NPU Qualcomm; en otros hardware puede degradarse notablemente.
- La cuantización w8a8 puede introducir pérdida de precisión en la clasificación; no se documenta la caída de exactitud respecto a float.
- Sesgos: al entrenarse sobre Kinetics-400, hereda los sesgos de ese dataset (posible sobrerrepresentación de ciertas acciones, contextos y demografías).
- Riesgo de falsos positivos/negativos en condiciones de iluminación, oclusión o ángulos no representados en el dataset.
- Licencia BSD-3-Clause permite uso comercial con atribución y sin endoso; conviene revisar los términos de los assets preexportados y del SDK QAIRT.
- El repositorio ocupa 8,5 GB, aunque los pesos del modelo son mucho menores; el tamaño se debe a los múltiples formatos y variantes incluidos.
- No se proporcionan métricas de precisión (top-1/top-5), por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ResNet-2Plus1D
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/resnet_2plus1d
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/resnet_2plus1d
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/video/resnet.py
- Paper original (arXiv:1711.11248): https://arxiv.org/abs/1711.11248
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
