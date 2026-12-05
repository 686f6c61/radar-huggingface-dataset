# qualcomm/EfficientNet-V2-s

## Resumen

EfficientNet-V2-s es una red neuronal convolucional para clasificación de imágenes, publicada originalmente por Google Research y reempaquetada por Qualcomm para su despliegue optimizado en dispositivos con hardware Snapdragon y Dragonwing. El modelo clasifica imágenes del dataset ImageNet y también puede emplearse como backbone en arquitecturas más complejas (detección, segmentación, clasificación multietiqueta). Qualcomm distribuye pesos pre-exportados a formatos ONNX, QNN_DLC y TFLite, compilados y perfilados con Qualcomm AI Hub Workbench para ejecución en la NPU del dispositivo.

A diferencia de un modelo generativo, este es un clasificador visual puro: recibe una imagen de 384x384 píxeles y devuelve logits sobre las 1.000 clases de ImageNet. Con 21,4 millones de parámetros y un tamaño de 81,7 MB en float (27,2 MB en cuantización w8a16), está pensado para inferencia en el borde (edge), no en servidor. La relevancia actual reside en su latencia: entre 2 y 11 ms por imagen en las NPU de las últimas generaciones Snapdragon, lo que lo hace apto para pipelines de visión en tiempo real en móvil, wearables y dispositivos IoT.

La licencia es BSD-3-Clause, lo que permite uso comercial sin restricciones significativas. El repositorio de Hugging Face contiene únicamente los artefactos de despliegue y la documentación de exportación; no incluye el código de entrenamiento ni la model card original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2 (CNN con bloques MBConv y Fused-MBConv, scaling compuesto) |
| Parametros totales | 21,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | float (FP32/FP16 según runtime), w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (pesos originales PyTorch vía torchvision) |

## Arquitectura y entrenamiento

EfficientNetV2-s es una CNN que combina bloques Fused-MBConv en las etapas iniciales (para acelerar el entrenamiento en hardware moderno) con bloques MBConv en las etapas profundas, siguiendo el esquema de scaling compuesto que ajusta simultáneamente profundidad, anchura y resolución. La resolución de entrada es 384x384 y el checkpoint distribuido está entrenado sobre ImageNet (1.000 clases). El modelo original se describe en el paper arXiv:2104.00298 ("EfficientNetV2: Smaller Models and Faster Training").

Qualcomm no ha reentrenado el modelo: parte de la implementación de `torchvision.models.efficientnet` y exporta los pesos a formatos compilables para la NPU. El proceso de exportación incluye compilación con Qualcomm AI Hub Workbench y perfilado en dispositivos reales. La cuantización w8a16 se aplica como paso de optimización posterior, reduciendo el tamaño de 81,7 MB a 27,2 MB. No se documentan en la información disponible detalles sobre el dataset de entrenamiento más allá de ImageNet, ni sobre técnicas de RLHF/DPO (no aplicables a un clasificador).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet.
- Uso como backbone para modelos de visión más complejos (detección, segmentación, clasificación multietiqueta) mediante extracción de features.
- Inferencia en NPU de Qualcomm con latencias de milisegundos (ver tabla de rendimiento).
- Soporte de cuantización w8a16 para reducir huella de memoria y acelerar la inferencia.
- Exportación a ONNX, QNN_DLC y TFLite para distintos runtimes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y discriminativo.

## Casos de uso

- Clasificación de imágenes en tiempo real en móvil: con latencias de 2-4 ms en Snapdragon 8 Elite y 8 Gen 3, el modelo puede procesar flujos de cámara a 30-60 FPS en la NPU sin cargar la CPU.
- Preprocesado en pipelines de visión en el dispositivo: usar el modelo como primer filtro para decidir si una imagen requiere un modelo mayor (p. ej., descartar imágenes irrelevantes antes de enviarlas a un servidor).
- Backbone para modelos de detección o segmentación en el borde: al ser exportable a ONNX y QNN_DLC, se puede integrar como extractor de features en arquitecturas tipo YOLO o DeepLab adaptadas a NPU.
- Moderación de contenido visual en aplicaciones móviles: clasificación rápida de imágenes subidas por el usuario para bloquear categorías no permitidas antes de la subida a la nube.
- Automatización industrial y IoT: en dispositivos Dragonwing (QCS8550, IQ-8275), el modelo corre en 5-8 ms, apto para inspección visual de piezas en líneas de producción con hardware de bajo consumo.
- Aplicaciones de accesibilidad: descripción de escenas o etiquetado automático de fotos en el dispositivo, sin enviar imágenes a servidores externos, preservando la privacidad.
- Filtrado y organización de galerías fotográficas: clasificación local de fotos por categoría para búsqueda y agrupación en aplicaciones de galería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo incluye métricas de latencia y memoria por dispositivo. Se reproduce un subconjunto representativo:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 1,976 | 0-84 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 | 2,247 | 2-201 | NPU |
| ONNX | float | Snapdragon X2 Elite | 2,951 | 2-2 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 4,076 | 0-167 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 11,218 | 0-196 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 | 1,985 | 1-167 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 1 | 6,798 | 1-218 | NPU |
| ONNX | w8a16 | Dragonwing QCS6490 | 16,826 | 1-6 | NPU |

La cuantización w8a16 reduce la latencia entre un 10 % y un 40 % según el chipset, a costa de una posible pérdida de precisión no cuantificada en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo float ocupa 81,7 MB de pesos; en w8a16, 27,2 MB. La memoria pico medida en NPU varía entre 1 MB y 218 MB según chipset y precisión.
- GPU recomendadas: no aplica en el contexto de Qualcomm; el modelo está optimizado para NPU de Snapdragon y Dragonwing. En servidor podría ejecutarse en cualquier GPU con ONNX Runtime, pero no se proporcionan métricas.
- Cabe en cualquier dispositivo móvil moderno con NPU Snapdragon (8 Gen 1 en adelante) y en la mayoría de SoCs con soporte ONNX/TFLite.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QAIRT 2.51 (QNN_DLC), TFLite. La librería `qai-hub-models` permite reexportar con pesos personalizados.
- Latencia: 2-11 ms en float en chipsets de gama alta; 2-17 ms en w8a16. Throughput estimado de 90-500 imágenes/segundo según dispositivo, aunque no se documenta explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| EfficientNet-V2-s (este) | 21,4 M | 384x384 | BSD-3-Clause | CNN, optimizado NPU Qualcomm |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache-2.0 (torchvision) | CNN, referencia ligera |
| MobileNetV3-Large | ~5,4 M | 224x224 | Apache-2.0 (torchvision) | CNN móvil, menor precisión |
| ResNet-50 | ~25,6 M | 224x224 | BSD-3-Clause (torchvision) | CNN clásica, mayor coste |

No se dispone de datos de precisión comparada en la información proporcionada, por lo que la comparación se limita a parámetros, resolución y licencia. EfficientNet-V2-s ofrece mayor resolución de entrada (384x384) que MobileNetV3 o EfficientNet-B0, lo que suele traducirse en mejor precisión a costa de más cómputo.

## Limitaciones y advertencias

- Es un clasificador de ImageNet: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- La precisión top-1/top-5 no se documenta en la model card de Qualcomm; hay que remitirse al paper original o a torchvision para validar el rendimiento real.
- La cuantización w8a16 puede degradar la precisión; no se proporcionan métricas de dicha degradación.
- El modelo está entrenado sobre ImageNet, con los sesgos de clases y de representación de ese dataset (categorías occidentales, desbalance de clases).
- No se documentan sesgos adicionales ni evaluaciones de robustez frente a imágenes adversarias.
- Licencia BSD-3-Clause: permite uso comercial y modificación, pero requiere mantener el aviso de copyright y no ofrece garantías.
- El repositorio de Hugging Face solo contiene artefactos de despliegue; para reentrenar o afinar hay que partir de torchvision.
- No apto para tareas fuera de visión por computador (texto, audio, series temporales).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientNet-V2-s
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientnet_v2_s
- Repositorio ai-hub-models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/efficientnet_v2_s
- Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia (torchvision): https://github.com/pytorch/vision/blob/main/torchvision/models/efficientnet.py
- Paper EfficientNetV2: https://arxiv.org/abs/2104.00298
- Descarga de assets (ejemplo ONNX float): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientnet_v2_s/releases/v0.68.0/efficientnet_v2_s-onnx-float.zip
- Qualcomm (empresa): https://www.qualcomm.com/
