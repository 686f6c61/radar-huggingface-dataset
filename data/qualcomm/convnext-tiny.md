# qualcomm/ConvNext-Tiny

## Resumen

ConvNext-Tiny es un modelo de clasificacion de imagenes derivado de la implementacion de ConvNeXt-Tiny en torchvision, publicado por Qualcomm en su repositorio `qualcomm/ConvNext-Tiny` dentro del ecosistema Qualcomm AI Hub Models. El modelo esta entrenado sobre ImageNet (1.000 clases) y puede emplearse tambien como backbone para tareas de vision mas complejas. Qualcomm redistribuye aqui los pesos pre-exportados y optimizados para ejecutarse en dispositivos con aceleracion NPU de Qualcomm (Snapdragon, Dragonwing, QCS), incluyendo artefactos en ONNX, QNN_DLC y TFLITE en precisiones float, w8a16 y w8a8.

El modelo tiene 28,6 millones de parametros y procesa entradas de 224x224 pixeles. Su relevancia actual radica en que permite desplegar clasificacion de imagenes en el borde (moviles, portatiles ARM, IoT industrial) con latencias inferiores a 3 ms por inferencia en NPU de gama alta, y con tamanos de artefacto de 109 MB en float o 28,9 MB en w8a16. La licencia BSD-3-Clause facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura modernizada, inspirada en transformers) |
| Parametros totales | 28,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 pixeles) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |
| Tamano del modelo | 109 MB (float), 28,9 MB (w8a16) |
| Resolucion de entrada | 224x224 |
| Dataset de referencia | ImageNet (1.000 clases) |
| Runtime objetivo | QAIRT 2.51, ONNX Runtime 1.30.0 |

## Arquitectura y entrenamiento

ConvNeXt-Tiny es una red neuronal convolucional disenada por Liu et al. (paper arXiv:2201.03545) que moderniza la CNN clasica adoptando decisiones de diseno propias de los transformers de vision: kernels grandes (7x7) en la depthwise convolution, normalizacion LayerNorm en lugar de BatchNorm, funcion de activacion GELU, menos capas de normalizacion y una relacion de expansion invertida en el bloque MLP. El resultado es una red convolucional pura que compite con ViT en precision manteniendo la eficiencia computacional de las CNN.

El checkpoint redistribuido por Qualcomm corresponde al modelo ConvNeXt-Tiny preentrenado en ImageNet procedente de torchvision. La model card no detalla el proceso de entrenamiento (epocas, aumentos de datos, optimizador, regularizacion) ni si hubo fases adicionales de ajuste. Qualcomm no reentrena el modelo: su aportacion es la exportacion y optimizacion para el stack QAIRT y la compilacion a formatos ejecutables en NPU (QNN_DLC) y en runtime generico (ONNX, TFLITE), con cuantizacion de pesos a 8 bits y activaciones a 16 o 8 bits.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet.
- Extraccion de caracteristicas: puede usarse como backbone en modelos de deteccion, segmentacion o clasificacion especifica tras fine-tuning.
- Inferencia en el borde sobre NPU de Qualcomm con latencias de 0,86 a 8,57 ms segun chipset y precision.
- Ejecucion en tres runtimes: ONNX Runtime, Qualcomm QNN (QNN_DLC) y TensorFlow Lite.
- Cuantizacion w8a16 y w8a8 para reducir el tamano del artefacto hasta un 74 % respecto a float.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente visual de clasificacion.

## Casos de uso

- Clasificacion de imagenes en moviles Android: el modelo se integra en aplicaciones mediante ONNX Runtime o QNN con latencias de 1-9 ms en Snapdragon 8 Gen 1 a 8 Elite Gen 6, adecuado para filtrado o etiquetado en tiempo real de fotos capturadas por camara.
- Vision por computador en dispositivos IoT industriales: sobre plataformas Dragonwing (IQ-8275, QCS8550, IQ-9075), con 2,7-4,1 ms por inferencia, permite inspeccion visual de producto en linea de produccion sin depender de la nube.
- Backbone para fine-tuning en tareas especificas: al ser una CNN con 28,6 M de parametros y licencia BSD-3-Clause, se puede reentrenar para deteccion de defectos, clasificacion medica o reconocimiento de especies con datasets propios.
- Preprocesado y filtrado en pipelines de datos: clasificar rapidamente imagenes antes de enviarlas a modelos mayores (por ejemplo, filtrar imagenes relevantes para un VLM o para un sistema de moderacion).
- Clasificacion en portatiles ARM con Snapdragon X Elite / X2 Elite: 1,3-2,6 ms por inferencia con ONNX float en NPU, util para aplicaciones de escritorio que necesitan etiquetado local sin GPU dedicada.
- Prototipado y validacion en Qualcomm AI Hub Workbench: permite compilar, perfilar y evaluar el modelo en dispositivos alojados antes de comprometerse con un despliegue en produccion.
- Clasificacion offline en camaras o dispositivos sin conectividad: el artefacto w8a16 de 28,9 MB cabe en memoria de dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (top-1, top-5) en la informacion disponible. La model card solo proporciona metricas de latencia y memoria por chipset en NPU.

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,114 | 1-78 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,311 | 0-82 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,266 | 0-78 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 1,538 | 0-81 |
| Snapdragon X2 Elite | ONNX | float | 1,333 | 2-2 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 2,026 | 0-135 |
| Snapdragon X Elite | ONNX | float | 2,647 | 57-57 |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 4,062 | 0-5 |
| Qualcomm Dragonwing IQ-9075 | ONNX | float | 3,682 | 1-5 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 8,572 | 0-137 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 0,86 | 0-96 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 1,083 | 0-98 |
| Snapdragon X2 Elite | ONNX | w8a16 | 0,883 | 1-1 |
| Snapdragon X Elite | ONNX | w8a16 | 2,187 | 29-29 |

## Requisitos de hardware

- Inferencia en NPU de Qualcomm: el modelo esta optimizado para Snapdragon 8 Gen 1/3/Elite/Elite Gen 5/Elite Gen 6, Snapdragon X Elite/X2 Elite y plataformas Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Memoria pico reportada: entre 1 MB y 137 MB segun chipset y precision; el modelo en si ocupa 109 MB en float y 28,9 MB en w8a16.
- No requiere GPU dedicada: el objetivo es ejecucion en NPU integrada o en CPU via ONNX Runtime / TFLite.
- Despliegue: ONNX Runtime 1.30.0, Qualcomm QAIRT 2.51 (QNN_DLC), TensorFlow Lite; exportacion personalizada mediante la libreria `qai-hub-models` de Qualcomm.
- Latencia: 0,86-8,57 ms por inferencia segun chipset y precision (ver tabla de benchmarks).
- Throughput: no disponible de forma explicita; a partir de las latencias, en chipsets de gama alta se superan las 500-1.000 inferencias por segundo en teoria, aunque no se reporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ConvNext-Tiny (Qualcomm) | 28,6 M | 224x224 | BSD-3-Clause | Clasificacion ImageNet, optimizado NPU Qualcomm | Hugging Face + AI Hub |
| ConvNeXt-Tiny (torchvision, original) | 28,6 M | 224x224 | BSD-3-Clause | Clasificacion ImageNet, pesos PyTorch sin optimizar | torchvision |
| ResNet-50 | 25,6 M | 224x224 | BSD-3-Clause | Clasificacion ImageNet, CNN clasica | torchvision |
| MobileNetV3-Large | 5,5 M | 224x224 | Apache-2.0 | Clasificacion ImageNet, orientado a movil | torchvision |

La ventaja de la version de Qualcomm frente al ConvNeXt-Tiny original de torchvision es la disponibilidad de artefactos precompilados para NPU (QNN_DLC, ONNX, TFLITE) y metricas de latencia por chipset. Frente a MobileNetV3, ConvNeXt-Tiny es mas grande (28,6 M vs 5,5 M) pero suele ofrecer mayor precision top-1 en ImageNet; no se dispone de cifras de precision en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision sin capacidades de texto, razonamiento ni generacion: no es un LLM ni un VLM.
- Solo clasifica en las 1.000 clases de ImageNet; para clases fuera de ese vocabulario requiere fine-tuning.
- No se reportan metricas de precision (top-1/top-5) ni evaluacion de sesgos en la model card; el rendimiento real fuera de ImageNet no esta documentado.
- La cuantizacion w8a8 y w8a16 puede degradar la precision respecto a float; no se proporcionan datos de esa degradacion.
- Las latencias reportadas corresponden a NPU de Qualcomm con QAIRT 2.51; en otras plataformas (CPU x86, GPU NVIDIA) el rendimiento no esta caracterizado.
- El repo de Hugging Face ocupa 11,5 GB, muy superior al tamano del modelo (109 MB), probablemente por incluir multiples artefactos y versiones; conviene descargar solo los ficheros necesarios.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin respaldo; revisar los terminos del modelo ConvNeXt original y de torchvision.
- No se detalla el proceso de entrenamiento ni la composicion del dataset mas alla de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ConvNext-Tiny
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/convnext_tiny
- Repositorio ai-hub-models (ConvNext-Tiny): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/convnext_tiny
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/convnext.py
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Web de Qualcomm: https://www.qualcomm.com/
