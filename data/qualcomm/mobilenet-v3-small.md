# qualcomm/MobileNet-v3-Small

## Resumen

MobileNet-v3-Small es una red neuronal convolucional (CNN) para clasificación de imágenes, originalmente descrita en el artículo "Searching for MobileNetV3" (arXiv:1905.02244) y publicada en este repositorio por Qualcomm en una versión pre-exportada y optimizada para ejecutarse en la NPU de sus chips Snapdragon y Dragonwing. No es un modelo de lenguaje: es un backbone visual de 2,54 millones de parámetros y 9,71 MB en float, pensado para inferencia en tiempo real en dispositivos móviles y de borde.

El modelo parte de la implementación de referencia de `torchvision` y se ofrece en varios formatos (ONNX, QNN_DLC, TFLITE) con precisión float y cuantización mixta w8a16, de modo que el desarrollador puede descargar directamente el artefacto listo para desplegar o reexportarlo con la librería Qualcomm AI Hub Models. Su relevancia actual reside en que permite clasificación de imágenes con latencias inferiores al milisegundo en hardware móvil de gama alta, sin necesidad de GPU dedicada ni conexión a la nube.

La ficha se centra en el modelo tal y como se distribuye en Hugging Face (clasificador ImageNet y backbone), no en las variantes de lenguaje de la familia. Las capacidades de generación de texto, tool calling o agentes no aplican a este modelo y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV3-Small (bloques invertidos con SE, activación h-swish) |
| Parametros totales | 2,54 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 px) |
| Tipos de cuantizacion | float; w8a16_mixed_int16 (pesos int8, activaciones mixtas int16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE; checkpoint PyTorch (torchvision) para reexportación |

## Arquitectura y entrenamiento

MobileNetV3-Small es una CNN diseñada mediante Neural Architecture Search (NAS) combinada con optimizaciones manuales. Emplea bloques residuales invertidos con expansión y proyección lineal, convoluciones depthwise separables, módulos de atención Squeeze-and-Excitation (SE) y la función de activación h-swish, más eficiente en hardware que swish. La resolución de entrada es 224x224 píxeles y la salida es una distribución sobre las 1.000 clases de ImageNet.

Los pesos incluidos son el checkpoint preentrenado en ImageNet distribuido con `torchvision`, no un reentrenamiento propio de Qualcomm. La model card no detalla el número de tokens, la composición del dataset ni si hubo ajuste fino adicional, por lo que esos datos se consideran no disponibles. La aportación de Qualcomm es la compilación y el perfilado para la NPU Hexagon mediante QAIRT (Qualcomm AI Runtime) y el SDK QNN, con artefactos preexportados para distintos runtimes.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a partir de entradas de 224x224.
- Uso como backbone convolucional para tareas derivadas (detección, segmentación, embeddings visuales) mediante extracción de características intermedias.
- Inferencia en tiempo real en NPU de dispositivos Qualcomm, con latencias de fracciones de milisegundo.
- Soporte de cuantización mixta w8a16 para reducir el coste de memoria con pérdida mínima de precisión.
- Exportación a ONNX, QNN_DLC y TFLITE para distintos runtimes y plataformas.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales (thinking mode, visión, audio): solo visión, en el sentido de clasificación de imágenes; no hay generación de texto ni audio.

## Casos de uso

- Clasificación de imágenes en tiempo real en aplicaciones Android: el modelo se ejecuta en la NPU con latencias de 0,23-0,8 ms según chipset, lo que permite procesar vídeo a 30-60 fps sin cargar la CPU.
- Preprocesado en cámaras inteligentes: filtrado y etiquetado de fotogramas antes de enviarlos a un modelo mayor, reduciendo el ancho de banda y el coste de cómputo en el dispositivo.
- Detección de contenido en aplicaciones de moderación: clasificación rápida de imágenes subidas por usuarios para marcar categorías de riesgo antes de una revisión más profunda.
- Backbone para modelos de visión personalizados: al ser un checkpoint de 2,54 M de parámetros, se puede ajustar finamente con datos propios y reexportar mediante Qualcomm AI Hub Models para tareas específicas (por ejemplo, inspección industrial o clasificación médica).
- Automatización de inventario y logística: clasificación de productos en entornos de borde donde no hay conectividad ni GPU, aprovechando el bajo consumo de la NPU.
- Prototipado en wearables y dispositivos IoT con Snapdragon: el tamaño de 9,71 MB en float permite incluirlo en imágenes de firmware pequeñas y ejecutarlo con presupuestos de memoria de decenas de MB.
- Aplicaciones de accesibilidad: descripción de escenas a partir de etiquetas de ImageNet en dispositivos móviles, combinada con un modelo de lenguaje local para generar frases.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1/top-5 en ImageNet) para este checkpoint. Sí incluye latencias de inferencia medidas por Qualcomm AI Hub Workbench en distintos chipsets, con runtime ONNX y precisión float y w8a16_mixed_int16:

| Chipset | Precision | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | float | 0,229 | 1 - 34 | NPU |
| Snapdragon 8 Elite Gen 5 | float | 0,250 | 0 - 33 | NPU |
| Snapdragon 8 Elite Gen 6 | float | 0,287 | 1 - 35 | NPU |
| Snapdragon X2 Elite | float | 0,240 | 2 - 2 | NPU |
| Snapdragon X Elite | float | 0,537 | 5 - 5 | NPU |
| Snapdragon 8 Gen 3 | float | 0,364 | 0 - 49 | NPU |
| Snapdragon 8 Gen 1 | float | 0,797 | 1 - 57 | NPU |
| Dragonwing IQ-8275 | float | 0,621 | 0 - 4 | NPU |
| Dragonwing QCS8550 (proxy) | float | 0,542 | 1 - 3 | NPU |
| Snapdragon 8 Elite Gen 5 | w8a16_mixed_int16 | 0,235 | 0 - 38 | NPU |
| Snapdragon 8 Elite | w8a16_mixed_int16 | 0,273 | 0 - 41 | NPU |
| Snapdragon X2 Elite | w8a16_mixed_int16 | 0,228 | 1 - 1 | NPU |
| Snapdragon X Elite | w8a16_mixed_int16 | 0,552 | 0 - 0 | NPU |
| Snapdragon 8 Gen 3 | w8a16_mixed_int16 | 0,383 | 0 - 51 | NPU |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, top-1 ImageNet) en la información disponible. La model card remite a la página de Qualcomm AI Hub para métricas adicionales por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU; el modelo ocupa 9,71 MB en float y menos con cuantización w8a16, por lo que cabe en la memoria compartida de cualquier SoC móvil.
- GPU recomendadas: no requiere GPU; el objetivo es la NPU Hexagon de Qualcomm. En x86 con CUDA puede ejecutarse en cualquier GPU, incluso integradas, dado su tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU, aunque el rendimiento óptimo se obtiene en NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime (float y w8a16), QNN (QAIRT) para NPU Hexagon, TensorFlow Lite para Android, y PyTorch/torchvision para reexportación. La librería Qualcomm AI Hub Models permite recompilar con pesos y formas personalizados.
- Latencia y throughput estimados: 0,23-0,8 ms por inferencia en chipsets Snapdragon/Dragonwing de gama alta según la tabla anterior, lo que equivale a más de 1.000 inferencias por segundo en el mejor caso; la memoria pico se mantiene por debajo de 60 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| MobileNet-v3-Small (este) | 2,54 M | 224x224 | no aplica | BSD-3-Clause | CNN para clasificación en NPU Qualcomm |
| MobileNet-v3-Large | 5,48 M | 224x224 | no aplica | BSD-3-Clause | CNN de mayor capacidad, misma familia |
| EfficientNet-B0 | 5,3 M | 224x224 | no aplica | Apache-2.0 | CNN con scaling compuesto, mayor precisión |
| ResNet-18 | 11,7 M | 224x224 | no aplica | BSD-3-Clause | CNN clásica, más parámetros y latencia |

No se dispone de datos de precisión comparada en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad. Los tres alternativos son modelos de visión, no de lenguaje, y no comparten la optimización específica para NPU Qualcomm que ofrece este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse en ImageNet, hereda los sesgos de ese dataset (representación desigual de clases, sesgos geográficos y culturales en las etiquetas).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de clasificación errónea en clases ambiguas o fuera de distribución.
- Limitaciones de contexto o idioma: no procesa texto ni mantiene contexto conversacional; solo acepta imágenes de 224x224 y devuelve etiquetas de ImageNet.
- Restricciones de licencia: BSD-3-Clause permite uso comercial y modificación con atribución y sin endorsement; conviene revisar los términos de los artefactos preexportados y del SDK QAIRT, que pueden tener condiciones adicionales.
- Caveat para producción: las latencias publicadas corresponden a mediciones de Qualcomm AI Hub Workbench en hardware concreto; el rendimiento real puede variar según el chipset, la versión del SDK y la configuración de la NPU.
- La model card no documenta el proceso de entrenamiento ni la precisión del checkpoint, por lo que no se puede garantizar un nivel de exactitud concreto sin evaluarlo en el caso de uso.
- El repositorio ocupa 0,9 GB, aunque el modelo en sí es de 9,71 MB; el resto corresponde a artefactos y assets.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MobileNet-v3-Small
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/mobilenet_v3_small
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mobilenet_v3_small
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/mobilenetv3.py
- Artículo original: https://arxiv.org/abs/1905.02244
- Web de Qualcomm: https://www.qualcomm.com/
