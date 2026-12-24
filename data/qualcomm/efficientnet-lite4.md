# qualcomm/EfficientNet-Lite4

## Resumen

EfficientNet-Lite4 es una red neuronal convolucional para clasificación de imágenes, derivada de la familia EfficientNet (paper arXiv:1905.11946) y en su variante "Lite" optimizada para dispositivos de borde y móviles. El repositorio `qualcomm/EfficientNet-Lite4` no contiene el modelo original en PyTorch puro, sino pesos pre-exportados y compilados mediante Qualcomm AI Hub para ejecutarse en aceleradores NPU de Qualcomm (Snapdragon, Dragonwing, QCS), además de los scripts para reexportar con configuraciones personalizadas.

El modelo está entrenado sobre ImageNet y puede usarse tanto como clasificador directo de 1.000 clases como backbone congelado o ajustable para tareas de visión más específicas (detección, segmentación, clasificación custom). Con 13,01 M de parámetros, entrada de 300x300 px y un tamaño en float de 51,9 MB, es una opción de baja huella de memoria para inferencia en tiempo real en móviles y sistemas embebidos.

Su relevancia ahora radica en que Qualcomm publica artefactos listos para desplegar (ONNX float/w8a8, QNN_DLC, TFLite) con métricas de latencia por chipset, lo que elimina la fricción de compilación a NPU para desarrolladores que necesitan clasificación de imágenes en el borde sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (EfficientNet-Lite, basada en EfficientNet con MBConv y compound scaling) |
| Parametros totales | 13,01 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 300x300) |
| Tipos de cuantizacion | float y w8a8 (exportaciones ONNX, QNN_DLC y TFLITE) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

EfficientNet-Lite4 pertenece a la familia de CNN basadas en bloques MBConv (Mobile Inverted Bottleneck) con conexiones residuales y squeeze-and-excitation, escaladas de forma compuesta (profundidad, anchura y resolución de entrada). La variante "Lite" de EfficientNet simplifica el entrenamiento y la inferencia en hardware móvil: sustituye SE por operaciones más simples y restringe las funciones de activación a ReLU/ReLU6 en lugar de Swish, lo que facilita la cuantización a enteros de 8 bits.

Los pesos del repositorio están entrenados sobre ImageNet (checkpoint indicado como "Imagenet" en la model card) y corresponden a la implementación de EfficientNet-Lite de RangiLyu. No hay información en la model card sobre composición detallada del dataset, número exacto de tokens (no aplica), uso de RLHF/DPO ni innovaciones adicionales en el entrenamiento; los detalles de preentrenamiento se remiten al paper original de EfficientNet (arXiv:1905.11946). El repositorio añade, además, compilación y perfilado mediante Qualcomm AI Hub Workbench para cada target.

## Capacidades

- Clasificación de imágenes de 1.000 clases de ImageNet con entrada de 300x300 px.
- Uso como backbone en modelos compuestos (detección, segmentación, clasificación multisectorial).
- Inferencia en NPU de dispositivos Qualcomm con latencias por debajo del milisegundo en chipsets de gama alta (ver benchmarks).
- Soporte de cuantización a w8a8 para reducir memoria y latencia frente a float.
- Exportación a ONNX, QNN_DLC y TFLite para distintos runtimes.
- Reexportación con pesos propios, formas de entrada custom y configuraciones por dispositivo mediante la librería `ai-hub-models`.
- No soporta tool calling, agentes, ni capacidades multilingües (es un modelo de visión).

## Casos de uso

- Clasificación de fotos en móvil offline: el modelo corre en NPU (por ejemplo, 0,6 ms en Snapdragon 8 Elite Gen 5 con w8a8) y permite etiquetar imágenes en la galería o la cámara sin subir datos a la nube.
- Detección visual en apps de campo: como backbone congelado de un detector ligero, permite reconocer objetos en inspecciones agrícolas o de infraestructura donde la conectividad es limitada.
- Filtrado de contenido en aplicaciones de cámara: clasificación rápida para moderación previa de imágenes antes de subirlas a un servicio, con coste de memoria mínimo (61-76 MB pico).
- Automatización de inventario en almacenes: integrado en terminales industriales con SoC Dragonwing/IQ, clasifica piezas en cinta con latencias de 1-4 ms por imagen.
- Clasificación de cultivos y plagas en drones o dispositivos agrícolas: el modelo de 51,9 MB en float y con soporte w8a8 se ajusta a presupuestos de memoria reducidos.
- Prototipado de modelos específicos: usar el backbone con fine-tuning para clasificación de productos, defectos de fabricación o flora, partiendo de los pesos de ImageNet.
- Evaluación de rendimiento en distintos chipsets: el repositorio aporta tablas de latencia por Snapshot de versión, útil para benchmarks comparativos entre Snapdragon, Dragonwing y QCS en fase de diseño de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 de ImageNet, latencias de otros modelos) en la información disponible. La model card sí aporta métricas de inferencia por chipset y runtime. Los valores destacados de la tabla de rendimiento son:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,984 | 1-59 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,162 | 1-59 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 1,125 | 0-61 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,599 | 0-76 | NPU |
| Snapdragon X Elite | ONNX | float | 2,735 | 29-29 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 1,232 | 14-14 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 5,316 | 1-106 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a8 | 1,759 | 0-124 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 4,394 | 1-5 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 1,182 | 0-5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a8 | 1,224 | 0-91 | NPU |
| QCS6490 | ONNX | w8a8 | 5,504 | 0-5 | NPU |

Para latencias adicionales y métricas de precisión por chipset, la model card remite a la página del modelo en Qualcomm AI Hub.

## Requisitos de hardware

- Inferencia en NPU Qualcomm: los artefactos QNN_DLC y ONNX están pensados para ejecutarse en aceleradores NPU de Snapdragon, Dragonwing y QCS, con memoria pico desde 0 MB hasta 124 MB según el chipset y la precisión.
- Tamaño de pesos: 51,9 MB en float; en w8a8 la huella se reduce aproximadamente a un cuarto (orden de 13-15 MB, no confirmado en la model card).
- Despliegue en PC/GPU x86: el modelo puede ejecutarse como un checkpoint ONNX/TFLite común en CPU o GPU, pero la información disponible no incluye requisitos ni latencias para esa ruta.
- GPUs recomendadas: no disponible en la model card; el target de diseño son chipsets Qualcomm listados en la tabla de rendimiento.
- Opciones de despliegue: ONNX Runtime (1.30.0 con QAIRT 2.51), QNN_DLC (QAIRT 2.51), TFLite (QAIRT 2.51), y la librería `ai-hub-models` para compilación y exportación custom.
- Latencia: de 0,599 ms (w8a8 en Snapdragon 8 Elite Gen 5 For Galaxy) a 5,504 ms (w8a8 en QCS6490) según chipset y precisión.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-Lite4 (Qualcomm) | 13,01 M | 300x300 px | no disponible | Apache-2.0 | ONNX, QNN_DLC, TFLITE, PyTorch |
| EfficientNet-B0 | ~5,3 M | 224x224 px | no disponible en la info | Apache-2.0 (según TensorFlow) | TF/SavedModel, PyTorch ports |
| MobileNetV2 | ~3,5 M | 224x224 px | no disponible en la info | Apache-2.0 | TF, TFLite, PyTorch |
| MobileNetV3-Large | ~5,4 M | 224x224 px | no disponible en la info | Apache-2.0 | TF, TFLite, PyTorch |

La comparativa se limita a tamaños típicos de la familia de modelos de clasificación de borde; los datos de precisión y disponibilidad exactos de las alternativas no se han publicado en la información proporcionada. La ventaja diferencial de este repositorio es la disponibilidad de artefactos compilados para NPU Qualcomm con métricas de latencia por chipset.

## Limitaciones y advertencias

- No hay datos de precisión (top-1/top-5) en el repositorio; no se puede afirmar su rendimiento de clasificación sin evaluar el checkpoint de ImageNet.
- Riesgo de sesgos heredados de ImageNet (clases sesgadas hacia objetos de países occidentales y categorías no presentes en el dataset).
- Riesgo de alucinación/clasificación errónea fuera de la distribución de ImageNet; el modelo no está pensado para categorías abiertas.
- Sin soporte lingüístico ni multimodal: no es un modelo de texto ni de descripción de imágenes.
- Las exportaciones w8a8 pueden degradar la precisión frente a float; se recomienda medir top-1 en validación propia antes de producción.
- La mayoría de las métricas de latencia corresponden a NPU Qualcomm; el rendimiento en CPU/GPU de propósito general no está documentado.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones de uso de Qualcomm AI Hub y de las SDKs asociadas (QAIRT) para distribución de binarios.
- La versión del repositorio está fijada a v0.70.0 de `ai-hub-models`; los artefactos y latencias pueden cambiar en versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/EfficientNet-Lite4
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/efficientnet_lite4
- Repositorio Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/efficientnet_lite4
- Implementación de EfficientNet-Lite de RangiLyu: https://github.com/RangiLyu/EfficientNet-Lite
- Paper EfficientNet: https://arxiv.org/abs/1905.11946
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
