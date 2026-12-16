# qualcomm/ConvNext-Base

## Resumen

ConvNext-Base es una implementación del modelo de clasificación de imágenes ConvNeXt-Base (arquitectura de red convolucional pura presentada en el paper "A ConvNet for the 2020s", arXiv:2201.03545) exportada y optimizada por Qualcomm para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing. El modelo clasifica imágenes de ImageNet y también puede emplearse como backbone en modelos más complejos. Qualcomm distribuye los pesos ya compilados en formatos ONNX, QNN_DLC y TFLITE, listos para ejecutarse en la NPU de sus plataformas.

El modelo tiene 88,6 millones de parámetros, acepta entradas de 224x224 píxeles y se ofrece en precisión float (338 MB) y cuantizado w8a16 (88,7 MB). Su relevancia radica en que permite ejecutar clasificación de imágenes en tiempo real en dispositivos móviles y de borde, con latencias de entre 1,9 y 20 ms según el chipset, sin necesidad de GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, variante Base) |
| Parámetros totales | 88,6 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantización | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (exportados por Qualcomm AI Hub Models); checkpoint original en PyTorch/torchvision |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional diseñada para competir con los Vision Transformers modernos. Su arquitectura se inspira en el diseño de Swin Transformer pero mantiene únicamente operaciones convolucionales: emplea convoluciones depthwise de kernel 7x7, normalización LayerNorm en lugar de BatchNorm, función de activación GELU, menos capas de normalización y un esquema de bloques invertidos con proporción de expansión 4. La variante Base tiene 88,6 millones de parámetros y opera sobre imágenes de 224x224.

El checkpoint incluido corresponde a los pesos preentrenados en ImageNet que Qualcomm toma de la implementación oficial de torchvision (`torchvision.models.convnext`). Qualcomm no ha realizado un entrenamiento propio: su aportación es la compilación, perfilado y optimización del modelo para la NPU de sus chipsets mediante Qualcomm AI Hub Workbench, con exportaciones a ONNX Runtime, QNN (Qualcomm Neural Network) y TFLite. No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, uso de técnicas de regularización como stochastic depth o mixup) más allá de lo publicado en el paper de ConvNeXt y en la documentación de torchvision.

## Capacidades

- Clasificación de imágenes de ImageNet (1000 clases) con resolución de entrada de 224x224.
- Uso como backbone de extracción de características para modelos de visión más complejos (detección, segmentación, clasificación personalizada).
- Inferencia en NPU de chipsets Qualcomm (Snapdragon, Dragonwing) con latencias de milisegundos.
- Ejecución en dispositivos móviles y de borde sin GPU dedicada.
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivos objetivo) mediante la librería Qualcomm AI Hub Models.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo se integra en apps Android mediante los assets TFLITE u ONNX y clasifica fotos en la NPU del dispositivo con latencias de 2-20 ms, sin enviar datos a la nube.
- Moderación de contenido visual en el borde: permite filtrar imágenes en cámaras o dispositivos IoT antes de subirlas, reduciendo ancho de banda y mejorando la privacidad.
- Backbone para modelos de visión personalizados: se puede reentrenar con pesos ajustados y exportar de nuevo con Qualcomm AI Hub Models para tareas específicas como detección de defectos o clasificación de productos.
- Automatización industrial con visión artificial: en cámaras industriales basadas en chipsets Dragonwing o QCS, el modelo clasifica piezas o estados de producción en tiempo real (10-20 ms por inferencia).
- Sistemas de reconocimiento en vehículos o robótica de borde: la variante w8a16 (88,7 MB) cabe en memoria limitada y permite clasificación continua con bajo consumo energético.
- Prototipado rápido de pipelines de visión: los assets ONNX float permiten validar el modelo en un PC antes de desplegarlo en el dispositivo Qualcomm objetivo, usando ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo proporciona métricas de rendimiento de inferencia por chipset:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 3,206 | 1-190 | NPU |
| Snapdragon 8 Elite Gen 6 | ONNX | float | 3,087 | 0-186 | NPU |
| Snapdragon X2 Elite | ONNX | float | 3,528 | 2-2 | NPU |
| Snapdragon 8 Gen 3 | ONNX | float | 5,364 | 0-318 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 18,503 | 1-309 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 1,940 | 0-207 | NPU |
| Snapdragon 8 Gen 3 | ONNX | w8a16 | 3,456 | 0-268 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a16 | 6,981 | 0-266 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 20,229 | 1-4 | NPU |

La cuantización w8a16 reduce el tiempo de inferencia entre un 30 % y un 60 % respecto a float en los mismos chipsets, a costa de una posible pérdida de precisión no cuantificada en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 338 MB en float y 88,7 MB en w8a16 (tamaño del modelo; la memoria pico medida en dispositivo oscila entre 1 y 318 MB según chipset y precisión).
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite, Dragonwing QCS6490, QCS8450, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM mediante ONNX Runtime o PyTorch, aunque no es el objetivo de la exportación.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QAIRT (2.51), QNN_DLC, TFLITE; también es posible cargar el checkpoint original con torchvision en PyTorch.
- Latencia y throughput estimados: 1,94-20,23 ms por inferencia en NPU según chipset y precisión (ver tabla de rendimiento). El throughput depende de la plataforma; no se proporciona en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ConvNext-Base (Qualcomm) | 88,6 M | 224x224 | BSD-3-Clause | HF + Qualcomm AI Hub | Exportado para NPU Qualcomm |
| ConvNext-Base (torchvision original) | 88,6 M | 224x224 | BSD-3-Clause | PyTorch Hub / torchvision | Pesos ImageNet sin optimizar para NPU |
| ResNet-50 | 25,6 M | 224x224 | BSD-3-Clause | torchvision | Menor tamaño, menor precisión típica en ImageNet |
| ViT-Base/16 | 86 M | 224x224 | Apache-2.0 (según implementación) | Varios repositorios | Transformer de visión, requiere más memoria y cómputo |

No se dispone de datos de precisión comparativa en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado en ImageNet, hereda los sesgos de ese dataset (clases desequilibradas, sesgos demográficos y culturales en las categorías de personas y objetos).
- Riesgo de alucinación: no aplica en sentido generativo, pero el modelo puede asignar clases incorrectas con alta confianza en imágenes fuera de distribución o ambiguas.
- Limitaciones de contexto o idioma: no procesa texto ni lenguaje; solo imágenes de 224x224. No hay soporte multilingüe.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar los términos de los assets exportados por Qualcomm y de QAIRT/ONNX Runtime.
- Caveats para producción: la precisión tras cuantización w8a16 no está documentada; las latencias medidas corresponden a entornos de perfilado de Qualcomm AI Hub y pueden variar en dispositivos reales con cargas concurrentes; el modelo está optimizado para NPU Qualcomm, por lo que en otras plataformas el rendimiento no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ConvNext-Base
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/convnext_base
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/convnext_base
- Implementación torchvision de ConvNeXt: https://github.com/pytorch/vision/blob/main/torchvision/models/convnext.py
- Paper ConvNeXt (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
