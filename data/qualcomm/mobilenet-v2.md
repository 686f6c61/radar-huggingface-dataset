# qualcomm/MobileNet-v2

## Resumen

MobileNet-v2 es una red neuronal convolucional ligera para clasificación de imágenes, publicada en el repositorio de Hugging Face de Qualcomm como parte del ecosistema Qualcomm AI Hub Models. El modelo original fue presentado por Google en el artículo "MobileNetV2: Inverted Residuals and Linear Bottlenecks" (arXiv:1801.04381) y esta versión concreta se basa en la implementación de PyTorch de tonylins, reexportada y optimizada por Qualcomm para su despliegue en dispositivos con aceleración NPU (Snapdragon, Dragonwing y QCS).

Con 3,49 millones de parámetros y una entrada de 224x224 píxeles, el modelo ocupa 13,3 MB en precisión float y 4,39 MB en cuantización w8a16. Clasifica imágenes del dataset ImageNet y también puede emplearse como backbone convolucional en arquitecturas más complejas (detección, segmentación, embeddings visuales). Su relevancia actual radica en que Qualcomm distribuye artefactos ya compilados en ONNX, QNN_DLC y TFLITE con latencias sub-milisegundo en NPU, lo que facilita la inferencia en el borde sin necesidad de reentrenar ni reexportar el modelo.

La ficha describe esta variante de Qualcomm, no el modelo original de Google, y se centra en su uso como clasificador de imágenes y backbone en entornos móviles y embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV2: inverted residuals y linear bottlenecks) |
| Parametros totales | 3,49 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 224x224) |
| Tipos de cuantizacion | float, w8a16, w8a16_mixed_int16, w8a8 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |
| Entrada | Imagen RGB 224x224 |
| Salida | 1000 clases ImageNet |
| Tamaño en disco | 13,3 MB (float), 4,39 MB (w8a16) |
| Librería | pytorch |
| Pipeline | image-classification |

## Arquitectura y entrenamiento

MobileNetV2 es una red convolucional diseñada para eficiencia computacional en dispositivos móviles. Su bloque principal es el "inverted residual" con "linear bottleneck": expande los canales con una convolución 1x1, aplica una convolución depthwise 3x3 y proyecta de vuelta con otra 1x1, omitiendo la no linealidad en la proyección final para preservar información en espacios de baja dimensión. Esto reduce operaciones y parámetros frente a CNN tradicionales.

En esta ficha no se proporcionan detalles del entrenamiento original (número de épocas, composición exacta del dataset, uso de RLHF/DPO u otras técnicas de ajuste). El checkpoint incluido corresponde a un modelo entrenado sobre ImageNet, según indica la model card. Qualcomm no documenta en el repositorio el proceso de reentrenamiento ni el pipeline de exportación más allá de la referencia a la librería Qualcomm AI Hub Models.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet a partir de entradas de 224x224 píxeles.
- Uso como backbone convolucional para tareas derivadas: extracción de características, detección de objetos, segmentación o clasificación con cabezas personalizadas.
- Inferencia en tiempo real en dispositivos móviles y embebidos con aceleración NPU (Qualcomm Snapdragon, Dragonwing, QCS).
- Ejecución con cuantización w8a16, w8a8 y w8a16_mixed_int16 para reducir huella de memoria y latencia.
- Compatibilidad con múltiples runtimes: ONNX Runtime, Qualcomm AI Runtime (QAIRT) y TFLite.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo puede ejecutarse en la NPU de un Snapdragon con latencias de 0,22 a 0,85 ms por inferencia, adecuado para etiquetado automático en aplicaciones de cámara o galería.
- Backbone para detección de objetos en móvil: al ser una CNN ligera de 3,49 M de parámetros, se puede conectar a cabezas tipo SSD o YOLO para detección en tiempo real en dispositivos con recursos limitados.
- Moderación de contenido visual: clasificación rápida de imágenes en pipelines de subida de contenido para filtrar categorías no permitidas, con cuantización w8a8 para minimizar el consumo de memoria.
- Clasificación de productos en retail: integración en aplicaciones de escaneo de productos donde el modelo identifica la categoría a partir de una foto, aprovechando la inferencia sub-milisegundo en NPU.
- Extracción de características para búsqueda visual: usar la salida de la capa penúltima como embedding para indexar y recuperar imágenes similares en catálogos o bases de datos locales.
- Automatización industrial en el borde: inspección visual de piezas o clasificación de defectos en dispositivos con Snapdragon o Dragonwing, donde el modelo se ejecuta localmente sin conexión a la nube.
- Prototipado de modelos personalizados: partir de este checkpoint y reentrenar con datos propios mediante la librería Qualcomm AI Hub Models para exportar configuraciones a medida (formas de entrada, pesos ajustados, runtime objetivo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia en NPU para distintos chipsets:

| Runtime | Precision | Chipset | Tiempo de inferencia | Memoria pico | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,284 ms | 0-35 MB | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy | 0,337 ms | 0-37 MB | NPU |
| ONNX | float | Snapdragon X2 Elite | 0,31 ms | 2-2 MB | NPU |
| ONNX | float | Snapdragon X Elite | 0,639 ms | 7-7 MB | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 0,844 ms | 1-62 MB | NPU |
| ONNX | float | Dragonwing IQ-8275 | 0,777 ms | 0-5 MB | NPU |
| ONNX | float | Dragonwing QCS8550 (Proxy) | 0,63 ms | 1-2 MB | NPU |
| ONNX | float | QCS8450 | 0,844 ms | 1-62 MB | NPU |
| ONNX | float | Dragonwing IQ-9075 | 0,79 ms | 0-4 MB | NPU |
| ONNX | float | Dragonwing IQ-X7181 | 0,639 ms | 7-7 MB | NPU |
| ONNX | float | Dragonwing Q-8750 | 0,337 ms | 0-37 MB | NPU |
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 0,254 ms | 1-34 MB | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 0,311 ms | 1-35 MB | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,226 ms | 0-41 MB | NPU |

La model card original incluye más filas para el resto de chipsets y precisiones; la información disponible está truncada en la tabla anterior.

## Requisitos de hardware

- VRAM estimada: inferior a 100 MB en inferencia float (modelo de 13,3 MB más buffers de activación); en w8a16 baja a unos 4,39 MB de pesos.
- GPU recomendadas: no requiere GPU dedicada; está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450, QCS8550).
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU, aunque el rendimiento óptimo se obtiene en NPU.
- Opciones de despliegue: ONNX Runtime 1.28/1.30, Qualcomm AI Runtime (QAIRT 2.51), TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada. No se menciona soporte de vLLM, llama.cpp ni Ollama (son runtimes para LLM, no aplicables a este modelo).
- Latencia estimada: entre 0,226 ms (w8a16 en Snapdragon 8 Elite Gen 5) y 0,844 ms (float en Snapdragon 8 Gen 1) por inferencia en NPU.
- Memoria pico: entre 0 y 62 MB según chipset y precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MobileNet-v2 (Qualcomm) | 3,49 M | 224x224 | Apache 2.0 | Hugging Face, Qualcomm AI Hub |
| MobileNet-v1 | 4,2 M | 224x224 | Apache 2.0 | Disponible en múltiples repositorios |
| EfficientNet-B0 | 5,3 M | 224x224 | Apache 2.0 | Disponible en Hugging Face y TensorFlow Hub |
| ResNet-50 | 25,6 M | 224x224 | Apache 2.0 | Disponible ampliamente |

MobileNet-v2 ofrece un equilibrio entre parámetros y precisión mejor que MobileNet-v1 gracias a los inverted residuals, con menos parámetros que EfficientNet-B0 y ResNet-50. La ventaja específica de esta versión de Qualcomm es la disponibilidad de artefactos precompilados para NPU con latencias documentadas por chipset, algo que no ofrecen los repositorios genéricos de los modelos comparados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al estar entrenado sobre ImageNet, hereda los sesgos de dicho dataset (representación desigual de categorías y contextos culturales).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de contexto o idioma: el modelo no procesa texto; su entrada está fija a 224x224 píxeles y la salida a 1000 clases ImageNet. No admite prompts ni instrucciones en lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas en el repositorio.
- Caveats para producción: las latencias publicadas corresponden a chipsets Qualcomm concretos y a versiones específicas de QAIRT/ONNX Runtime; el rendimiento puede variar en otros hardware. La información de benchmarks de precisión (top-1/top-5) no está disponible en el repositorio, por lo que conviene validar la precisión en el dominio objetivo antes de desplegar. El tamaño del repo (1,6 GB) incluye múltiples artefactos exportados, no solo los pesos del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/MobileNet-v2
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/mobilenet_v2
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mobilenet_v2
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en PyTorch: https://github.com/tonylins/pytorch-mobilenet-v2/tree/master
- Artículo original MobileNetV2 (arXiv:1801.04381): https://arxiv.org/abs/1801.04381
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
