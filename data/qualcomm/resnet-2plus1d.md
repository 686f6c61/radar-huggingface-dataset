# qualcomm/ResNet-2Plus1D

## Resumen

ResNet-2Plus1D es una red neuronal convolucional para clasificación de vídeo publicada por Qualcomm en su repositorio de Hugging Face. No se trata de un modelo de lenguaje, sino de un backbone de visión por computador que factoriza las convoluciones 3D en dos operaciones sucesivas: una convolución espacial 2D y otra temporal 1D. Esta descomposición reduce el coste computacional frente a una convolución 3D completa manteniendo la capacidad de modelar información temporal en secuencias de vídeo.

El modelo está optimizado específicamente para dispositivos Qualcomm (Snapdragon, Dragonwing) mediante el ecosistema Qualcomm AI Hub Models y el runtime QAIRT. Se distribuye en formatos pre-exportados ONNX, QNN_DLC y TFLITE, tanto en precisión float como cuantizado w8a8, con el objetivo de ejecutar inferencia en NPU con latencias del orden de milisegundos.

Con 31,5 millones de parámetros y un checkpoint entrenado sobre Kinetics-400, está pensado para aplicaciones de comprensión de vídeo en el borde (edge computing): clasificación de acciones, análisis de escenas y procesamiento en tiempo real en móviles, cámaras inteligentes y plataformas embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (2+1)D: convolución 3D factorizada en 2D espacial + 1D temporal |
| Parametros totales | 31,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | No disponible (modelo de visión por computador) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (y checkpoint PyTorch en el repositorio) |

## Arquitectura y entrenamiento

La arquitectura ResNet (2+1)D sustituye las convoluciones 3D estándar por una convolución 2D espacial seguida de una convolución 1D temporal. Esta factorización reduce el número de parámetros y operaciones respecto a una convolución 3D completa, a la vez que introduce una no linealidad adicional entre las dos operaciones, lo que según el paper original (arXiv:1711.11248) mejora la capacidad de representación temporal. La implementación de referencia procede de `torchvision.models.video.resnet`.

El checkpoint incluido está entrenado sobre Kinetics-400, el conjunto de referencia para clasificación de acciones en vídeo. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo fases de ajuste adicionales. La resolución de entrada es de 112x112 píxeles. El modelo se distribuye ya exportado y compilado para el runtime QAIRT 2.51 de Qualcomm, con variantes para ONNX Runtime 1.30.0, QNN_DLC y TFLITE, lo que permite ejecutarlo en NPU de chipsets Snapdragon y Dragonwing.

## Capacidades

- Clasificación de vídeo: predicción de acciones y categorías sobre secuencias de vídeo (checkpoint Kinetics-400).
- Extracción de características espacio-temporales como backbone para tareas posteriores (detección de acciones, segmentación temporal, reconocimiento de gestos).
- Inferencia en el borde en NPU de dispositivos Qualcomm, con latencias de milisegundos.
- Ejecución en precisión float y cuantización w8a8, esta última con reducción de tamaño (30,8 MB frente a 120 MB) y de latencia.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de acciones en tiempo real en móviles: el modelo procesa clips de vídeo a 112x112 y clasifica la acción con latencias de 1,7 a 5 ms en NPU Snapdragon 8 Elite, lo que permite integrarlo en aplicaciones de cámara o grabación sin penalizar la batería.
- Videovigilancia inteligente en cámaras embebidas: con 30,8 MB en w8a8, cabe en plataformas con memoria limitada y puede detectar eventos (caídas, intrusiones, comportamientos anómalos) localmente sin enviar vídeo a la nube.
- Análisis de contenido deportivo: clasificación automática de jugadas y acciones en grabaciones, usando el modelo como backbone o como clasificador directo sobre Kinetics-400.
- Indexación y etiquetado automático de vídeo: generación de metadatos de acciones para bibliotecas de vídeo, plataformas de streaming o archivos audiovisuales.
- Detección de gestos en interfaces de usuario: reconocimiento de gestos de la mano en dispositivos con cámara para control sin contacto en entornos industriales o sanitarios.
- Monitorización industrial: clasificación de secuencias de vídeo de líneas de producción para detectar operaciones incorrectas o estados anómalos en tiempo real.
- Backbone para fine-tuning: al ser un backbone ResNet (2+1)D, puede reentrenarse con pesos personalizados mediante la librería Qualcomm AI Hub Models para tareas específicas de vídeo.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1, top-5) sobre Kinetics-400. Sí publica latencias de inferencia por dispositivo y precisión:

| Dispositivo | Runtime | Precision | Latencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 4,703 | 2 - 199 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 5,085 | 0 - 199 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 5,791 | 0 - 199 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 7,063 | 0 - 192 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 9,203 | 0 - 270 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 20,783 | 2 - 252 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 1,722 | 1 - 175 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 2,102 | 0 - 170 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 3,234 | 0 - 212 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 4,891 | 1 - 213 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 16,022 | 1 - 6 | NPU |

No se han publicado resultados de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ocupa 120 MB en float y 30,8 MB en w8a8, y se ejecuta en NPU con memoria pico de entre 1 y 270 MB según dispositivo.
- GPU recomendadas: el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS6490, QCS8450, QCS8550, Q-8750). No hay datos de rendimiento en GPU de escritorio.
- Cabe en hardware consumer: sí, en móviles y plataformas embebidas con NPU Qualcomm; también en cualquier equipo capaz de ejecutar ONNX Runtime o TFLite en CPU/GPU, aunque sin las optimizaciones de NPU.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput: entre 1,7 y 5 ms en w8a8 en los Snapdragon más recientes; entre 4,7 y 20,8 ms en float; hasta 16 ms en w8a8 en Dragonwing QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-2Plus1D (Qualcomm) | 31,5 M | 112x112 | No disponible | BSD-3-Clause | ONNX, QNN_DLC, TFLITE, PyTorch |
| ResNet-3D (torchvision) | No disponible | No disponible | No disponible | BSD-3-Clause | PyTorch |
| I3D | No disponible | No disponible | No disponible | No disponible | TensorFlow/PyTorch (comunidad) |
| R(2+1)D original (paper) | No disponible | No disponible | No disponible | No disponible | Implementaciones de terceros |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- El checkpoint está entrenado sobre Kinetics-400; su precisión fuera de ese dominio (otras acciones, condiciones de cámara, dominios industriales o médicos) no está documentada y requerirá fine-tuning.
- No se publican métricas de precisión (top-1/top-5), por lo que no es posible evaluar su calidad frente a alternativas sin pruebas propias.
- La resolución de entrada es fija a 112x112; vídeos de mayor resolución requieren redimensionado previo, con la pérdida de detalle que ello implica.
- La cuantización w8a8 reduce el tamaño y la latencia, pero puede degradar la precisión; no se documenta la caída exacta.
- El modelo está optimizado para hardware Qualcomm; en otras plataformas se ejecutará sin las optimizaciones de NPU y con latencias potencialmente mayores.
- Al ser un modelo de visión, no tiene capacidades de lenguaje, razonamiento simbólico ni generación de texto.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar los términos del checkpoint base de torchvision y de Kinetics-400 para usos derivados.
- No se documentan sesgos del modelo; al tratarse de un clasificador de acciones, puede heredar sesgos de Kinetics-400 en cuanto a vocabulario de acciones y distribución de escenas.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ResNet-2Plus1D
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/resnet_2plus1d
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/resnet_2plus1d
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/video/resnet.py
- Paper R(2+1)D: https://arxiv.org/abs/1711.11248
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
