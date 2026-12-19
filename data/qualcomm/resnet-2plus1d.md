# qualcomm/ResNet-2Plus1D

## Resumen

ResNet-2Plus1D es una red neuronal convolucional para clasificación de vídeo que factoriza la convolución 3D en una convolución espacial 2D seguida de una convolución temporal 1D. El modelo original procede de la implementación de torchvision (paper arXiv:1711.11248) y esta ficha corresponde a la versión exportada y optimizada por Qualcomm para sus dispositivos (Snapdragon, Dragonwing y QCS), publicada en el repositorio `qualcomm/ResNet-2Plus1D` de Hugging Face.

El checkpoint está entrenado sobre Kinetics-400 y tiene 31,5 millones de parámetros, con una entrada de 112x112 píxeles. Qualcomm distribuye artefactos pre-exportados en ONNX, QNN_DLC y TFLITE, en precisión float y cuantización w8a8, listos para ejecutarse en la NPU de chipsets Qualcomm con tiempos de inferencia de entre 1,7 ms y 24 ms según el dispositivo.

Su relevancia actual radica en que permite desplegar un backbone de clasificación de vídeo en el borde (móvil, IoT, automoción) con consumo de memoria muy reducido (30,8 MB en w8a8) y sin necesidad de reentrenar ni reexportar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (2+1)D: convolución 3D factorizada en 2D espacial + 1D temporal |
| Parametros totales | 31,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (modelo de clasificación de vídeo, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

La arquitectura ResNet (2+1)D sustituye las convoluciones 3D de un ResNet convencional por dos operaciones sucesivas: una convolución 2D sobre el plano espacial y una convolución 1D sobre el eje temporal. Esta factorización reduce el número de parámetros y aumenta la no linealidad entre las dos operaciones, lo que facilita el entrenamiento y mejora la precisión en tareas de reconocimiento de acciones respecto a convoluciones 3D completas. El modelo sigue la implementación de `torchvision.models.video.resnet`.

El checkpoint incluido en este repositorio está entrenado sobre Kinetics-400, el conjunto de referencia de clasificación de acciones en vídeo. La model card no detalla el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo discriminativo de visión). La innovación destacable de esta versión es la optimización para NPU de Qualcomm mediante el flujo de Qualcomm AI Hub Workbench (QAIRT 2.51), que compila el modelo a QNN_DLC y TFLITE y permite cuantización w8a8 con una reducción de tamaño de 120 MB (float) a 30,8 MB.

## Capacidades

- Clasificación de vídeo en 400 clases de Kinetics-400 (acciones humanas y de objetos).
- Procesamiento de clips de vídeo con resolución de entrada 112x112 píxeles.
- Inferencia en el borde sobre NPU de chipsets Qualcomm (Snapdragon, Dragonwing, QCS).
- Ejecución en tres runtimes: ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite.
- Cuantización w8a8 para reducir memoria y latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente discriminativo de visión.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de generación de texto.

## Casos de uso

- Clasificación de acciones en dispositivos móviles: el modelo se ejecuta en la NPU de un Snapdragon 8 Elite en 5,8 ms (float) o 1,7 ms (w8a8), lo que permite clasificar fotogramas de vídeo en tiempo real en una aplicación de cámara o galería sin enviar datos a la nube.
- Vigilancia y análisis de vídeo en el borde: en cámaras IP con chipset QCS8550 o QCS6490, el modelo procesa clips localmente (3,6 ms en w8a8) para detectar acciones como caídas, intrusiones o comportamientos anómalos, reduciendo el ancho de banda necesario.
- Automoción y sistemas de asistencia: integrado en la NPU de plataformas Dragonwing (IQ-8275, IQ-9075), permite reconocer gestos o acciones del conductor con latencias de 3,9 a 21,6 ms, compatible con requisitos de tiempo real.
- Indexado y etiquetado automático de vídeo: en servidores con ONNX Runtime, el modelo etiqueta clips de archivos multimedia para búsqueda semántica o moderación de contenido, aprovechando su tamaño reducido (120 MB en float).
- Detección de eventos en IoT industrial: en dispositivos con Snapdragon X Elite o X2 Elite (1,8 a 3,6 ms en w8a8), se usa para monitorizar líneas de producción mediante vídeo y detectar acciones incorrectas de operarios o maquinaria.
- Prototipado de pipelines de vídeo: al estar disponible en torchvision y en formatos ONNX/TFLite, sirve como backbone base para fine-tuning en datasets propios de acciones específicas antes de reexportar con Qualcomm AI Hub Models.
- Aplicaciones de realidad aumentada: la baja latencia en NPU permite clasificar la acción del usuario (caminar, saltar, saludar) para desencadenar respuestas interactivas en gafas o visores con chipset Qualcomm.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1, top-5) sobre Kinetics-400. Los únicos datos de rendimiento disponibles son tiempos de inferencia y memoria pico por dispositivo:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 4,703 | 2 - 199 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 5,085 | 0 - 199 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 5,791 | 0 - 199 | NPU |
| ONNX | float | Snapdragon X2 Elite | 6,103 | 2 - 2 | NPU |
| ONNX | float | Snapdragon X Elite | 11,895 | 61 - 61 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 20,783 | 2 - 252 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 1,722 | 1 - 175 | NPU |
| ONNX | w8a8 | Snapdragon X2 Elite | 1,839 | 1 - 1 | NPU |
| ONNX | w8a8 | Snapdragon X Elite | 3,588 | 29 - 29 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 1 | 4,891 | 1 - 213 | NPU |
| ONNX | w8a8 | Dragonwing QCS6490 | 16,022 | 1 - 6 | NPU |
| ONNX | w8a8 | Dragonwing IQ-8275 | 3,893 | 0 - 6 | NPU |
| ONNX | w8a8 | Dragonwing QCS8550 (Proxy) | 3,564 | 2 - 7 | NPU |

No se han publicado resultados de benchmarks de precisión (top-1/top-5) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 120 MB en float y 30,8 MB en w8a8 para los pesos; la memoria pico medida en dispositivo oscila entre 1 MB y 252 MB según chipset y precisión.
- GPU recomendadas: no aplica en el flujo principal; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS6490, QCS8450, QCS8550). En GPU convencional puede ejecutarse vía ONNX Runtime o PyTorch, pero no hay métricas publicadas.
- Cabe en GPU consumer: sí, por tamaño (120 MB en float), aunque no hay datos de latencia en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite, PyTorch (torchvision), y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput estimados: 1,7 a 24 ms por inferencia en NPU según dispositivo y precisión; el throughput no está publicado, pero a 1,7 ms por clip en w8a8 en Snapdragon 8 Elite Gen 5 se superan las 500 inferencias por segundo en teoría.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-2Plus1D (Qualcomm) | 31,5 M | 112x112 | clips de vídeo (Kinetics-400) | BSD-3-Clause | Hugging Face, ONNX/QNN/TFLite |
| ResNet-3D (torchvision) | ~46 M (R3D-18) | 112x112 | clips de vídeo | BSD-3-Clause | PyTorch |
| SlowFast (torchvision) | ~34 M (R50) | 224x224 | clips de vídeo | BSD-3-Clause | PyTorch |
| VideoMAE (ViT) | 86 M+ | 224x224 | clips de vídeo | CC-BY-NC / Apache según variante | Hugging Face |

La comparativa se basa en arquitecturas de la misma familia disponibles en torchvision y Hugging Face; no se dispone de métricas de precisión comparadas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre Kinetics-400, hereda los sesgos de ese dataset (predominio de acciones humanas de países occidentales, clases desbalanceadas).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar una clase incorrecta con alta confianza en escenas fuera de distribución.
- Limitaciones de contexto o idioma: no procesa texto ni audio; solo clasifica vídeo. La resolución de entrada fija (112x112) limita el detalle espacial.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar las condiciones del checkpoint original de torchvision.
- Caveats para producción: los artefactos están compilados para QAIRT 2.51 y ONNX Runtime 1.30.0; versiones distintas pueden requerir reexportación. La cuantización w8a8 puede degradar la precisión respecto a float y no se han publicado métricas de esa degradación. El repo ocupa 8,5 GB, muy superior al tamaño del modelo (120 MB), por lo que conviene descargar solo el artefacto necesario.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ResNet-2Plus1D
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/resnet_2plus1d
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/resnet_2plus1d
- Implementación torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/video/resnet.py
- Paper ResNet (2+1)D: https://arxiv.org/abs/1711.11248
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
