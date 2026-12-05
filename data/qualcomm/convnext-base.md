# qualcomm/ConvNext-Base

## Resumen

ConvNext-Base es un modelo de clasificación de imágenes basado en la arquitectura ConvNeXt, publicado por Qualcomm en su repositorio de Hugging Face. Se trata de la implementación de referencia de ConvNeXt-Base disponible en torchvision, reexportada y optimizada por Qualcomm para su despliegue en dispositivos con aceleración NPU (Snapdragon y Dragonwing). El modelo clasifica imágenes de ImageNet en 224x224 píxeles y también puede utilizarse como backbone para tareas de visión más complejas.

La relevancia de esta ficha no reside en la arquitectura en sí (ConvNeXt es un trabajo de Meta AI de 2022, arXiv:2201.03545), sino en el empaquetado: Qualcomm distribuye artefactos pre-exportados en ONNX, QNN_DLC y TFLite, con variantes en float y en cuantización w8a16, listos para ejecutarse en la NPU de chipsets móviles y de cómputo en el borde. Esto permite a desarrolladores de Android y de plataformas embebidas desplegar un clasificador de imágenes con latencias de pocos milisegundos sin necesidad de realizar el proceso de conversión y compilación por su cuenta.

El modelo tiene 88,6 millones de parámetros, ocupa 338 MB en float y 88,7 MB en w8a16, y se distribuye bajo licencia BSD-3-Clause, lo que facilita su uso comercial. No es un modelo generativo ni multimodal: es un clasificador de imágenes puro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, inspirada en diseños transformer) |
| Parametros totales | 88,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | float (FP32/FP16 según runtime) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes; etiquetas de ImageNet en inglés) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (pre-exportados); checkpoint PyTorch vía torchvision |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional pura que moderniza el diseño de ResNet incorporando decisiones arquitectónicas propias de los transformers de visión: convoluciones depthwise de 7x7, normalización LayerNorm en lugar de BatchNorm, función de activación GELU, menos capas de normalización y un diseño de bloques con proporción invertida (estilo bottleneck invertido). La variante Base consta de cuatro etapas con anchos 128, 256, 512 y 1024, y profundidades 3, 3, 27 y 3 bloques respectivamente.

El checkpoint incluido en este repositorio es el preentrenado en ImageNet (1.000 clases), tal como se distribuye en torchvision. No se documenta en la información disponible el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO, etc.), más allá de que se trata de un entrenamiento supervisado de clasificación sobre ImageNet. La innovación técnica relevante en este paquete no está en el entrenamiento, sino en el pipeline de exportación de Qualcomm AI Hub: compilación a QNN_DLC para la NPU Hexagon, cuantización w8a16 y perfiles de rendimiento medidos por chipset.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet a resolución 224x224.
- Extracción de características: puede usarse como backbone convolucional para detección, segmentación o clasificación con cabezas personalizadas.
- Inferencia acelerada en NPU de chipsets Qualcomm Snapdragon y Dragonwing mediante los artefactos QNN_DLC y ONNX.
- Ejecución en CPU/GPU genérica mediante el artefacto ONNX float con ONNX Runtime.
- Despliegue en Android y en plataformas embebidas mediante TFLite.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües en el sentido de procesamiento de lenguaje; las etiquetas de salida son las clases de ImageNet en inglés.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Clasificación de imágenes en aplicaciones Android: integración del artefacto TFLite u ONNX con el SDK de Qualcomm para etiquetar fotos en el dispositivo con latencias de 3 a 18 ms según el chipset, sin enviar datos a la nube.
- Moderación de contenido visual en el borde: uso del clasificador para filtrar categorías de ImageNet en tiempo real en cámaras o dispositivos IoT, aprovechando la NPU y el bajo consumo.
- Backbone para modelos de visión personalizados: fine-tuning del checkpoint de torchvision y reexportación con Qualcomm AI Hub Models para tareas específicas (por ejemplo, inspección industrial o clasificación médica).
- Automatización de inventario y logística: clasificación de productos o piezas en líneas de montaje mediante cámaras conectadas a módulos Dragonwing, con la variante w8a16 para reducir memoria y latencia.
- Prototipado rápido en investigación de visión: uso del modelo como baseline reproducible de ConvNeXt-Base con pesos ImageNet y métricas de latencia ya perfiladas por chipset.
- Sistemas de asistencia a la conducción de bajo coste: clasificación de escenas o señales en plataformas embebidas con NPU, como componente auxiliar dentro de un pipeline mayor.
- Filtrado previo en pipelines de datos: clasificación masiva de imágenes para etiquetado automático o deduplicación antes de un procesamiento más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información proporcionada. La model card solo incluye métricas de latencia y memoria por chipset. Se reproduce una selección representativa:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 2,813 | 0 - 185 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 3,206 | 1 - 190 | NPU |
| Snapdragon X2 Elite | ONNX | float | 3,528 | 2 - 2 | NPU |
| Snapdragon 8 Gen 3 | ONNX | float | 5,364 | 0 - 318 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 18,503 | 1 - 309 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 1,940 | 0 - 207 | NPU |
| Snapdragon 8 Gen 3 | ONNX | w8a16 | 3,456 | 0 - 268 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a16 | 6,981 | 0 - 266 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 4,695 | 1 - 5 | NPU |

La cuantización w8a16 reduce la latencia aproximadamente un 40-60 % frente a float en los chipsets medidos, a costa de una posible pérdida de precisión no documentada en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 338 MB en float y 88,7 MB en w8a16 para los pesos; la memoria pico medida en NPU oscila entre 1 y 318 MB según chipset y precisión.
- GPU recomendadas: no aplica de forma nativa; el modelo está pensado para NPU Qualcomm. En GPU genérica puede ejecutarse vía ONNX Runtime o PyTorch, pero sin las optimizaciones de Qualcomm.
- Cabe en GPU consumer: sí, cualquier GPU con al menos 1 GB de VRAM puede ejecutar la variante float; en CPU también es viable por su tamaño reducido.
- Opciones de despliegue: Qualcomm AI Hub Workbench, QNN SDK (QAIRT 2.51), ONNX Runtime 1.30.0, TFLite, PyTorch/torchvision para fine-tuning.
- Latencia y throughput: 1,94-18,5 ms por inferencia en NPU según chipset y precisión (ver tabla anterior); no se documenta throughput agregado por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| ConvNext-Base (Qualcomm) | 88,6 M | 224x224 | no aplica | BSD-3-Clause | Clasificación ImageNet optimizada para NPU Qualcomm |
| ConvNeXt-Base (torchvision/Meta) | 88,6 M | 224x224 | no aplica | BSD-3-Clause | Implementación de referencia, sin optimización para NPU |
| ResNet-50 | 25,6 M | 224x224 | no aplica | BSD-3-Clause | Clasificador CNN clásico, menor precisión típica que ConvNeXt-Base |
| ViT-Base/16 | 86 M | 224x224 | no aplica | Apache-2.0 (según checkpoint) | Transformer de visión, requiere más memoria y atención cuadrática |

No se dispone de datos de precisión comparada en la información proporcionada; la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona, no soporta agentes ni tool calling.
- Sesgos heredados de ImageNet: las 1.000 clases reflejan la distribución y las anotaciones del dataset original, con posibles sesgos geográficos y culturales.
- Riesgo de alucinación en sentido estricto no aplica, pero sí de clasificaciones erróneas o sobreconfiadas en imágenes fuera de distribución.
- La cuantización w8a16 puede degradar la precisión respecto a float; no se documenta la caída exacta en la información disponible.
- Las etiquetas de salida están en inglés y limitadas al vocabulario de ImageNet; no hay soporte multilingüe.
- La licencia BSD-3-Clause permite uso comercial, pero conviene revisar las condiciones de los artefactos pre-exportados y del SDK QAIRT de Qualcomm, que pueden tener términos adicionales.
- El rendimiento medido corresponde a la NPU de chipsets Qualcomm; en otras plataformas las latencias no son extrapolables.
- El repositorio ocupa 25 GB, lo que incluye múltiples artefactos; descargar solo el formato y precisión necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/ConvNext-Base
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/convnext_base
- Repositorio Qualcomm AI Hub Models (ConvNext-Base): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/convnext_base
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/convnext.py
- Paper ConvNeXt (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
