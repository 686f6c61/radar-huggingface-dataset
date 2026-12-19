# qualcomm/Swin-Base

## Resumen

Swin-Base es un modelo de visión por computador de tipo backbone basado en la arquitectura Swin Transformer, publicado por Qualcomm en su repositorio `qualcomm/Swin-Base` de Hugging Face. El modelo clasifica imágenes del dataset ImageNet a una resolución de entrada de 224x224 y puede utilizarse como extractor de características en modelos más complejos. Qualcomm lo distribuye en formatos pre-exportados y optimizados para ejecutarse en dispositivos con NPU de Qualcomm (Snapdragon, Dragonwing y QCS), no como un checkpoint de entrenamiento estándar.

El repositorio contiene artefactos ONNX, QNN_DLC y TFLITE en precisión float y w8a16, generados con Qualcomm AI Hub Workbench y la librería `ai-hub-models` (versión 0.70.0). Con 88,8 millones de parámetros y un tamaño de 339 MB en float (90,2 MB en w8a16), el modelo está pensado para despliegue en el borde (edge), con tiempos de inferencia de entre 6 y 27 ms en NPU según el chipset.

Su relevancia radica en que permite ejecutar un backbone Swin-Base en hardware móvil y embebido de Qualcomm con cuantización w8a16 y aceleración por NPU, algo poco habitual en modelos de visión de este tamaño. La licencia es BSD-3-Clause, permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (backbone de visión jerárquico con atención por ventanas desplazadas) |
| Parametros totales | 88,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (pre-exportados); checkpoint PyTorch vía torchvision |

## Arquitectura y entrenamiento

Swin-Base es un transformer de visión jerárquico que construye representaciones por etapas reduciendo progresivamente la resolución espacial y duplicando el número de canales. La atención se calcula dentro de ventanas locales no solapadas y se desplaza entre bloques (shifted windows), lo que reduce el coste computacional respecto a la atención global y permite procesar imágenes de alta resolución. La implementación de referencia es la de `torchvision.models.swin_transformer`, y el checkpoint incluido corresponde a un modelo preentrenado en ImageNet.

Qualcomm no entrena el modelo desde cero en este repositorio: toma la implementación de torchvision y genera artefactos optimizados para sus NPUs mediante Qualcomm AI Hub Workbench. No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino o regularización adicionales. La innovación destacable es la cadena de exportación y cuantización a w8a16 para QNN_DLC, ONNX y TFLITE, que permite ejecutar el backbone en NPU con latencias de milisegundos.

## Capacidades

- Clasificación de imágenes de ImageNet a 224x224 como tarea principal.
- Extracción de características como backbone para tareas downstream (detección, segmentación, clasificación fine-tuned).
- Ejecución acelerada en NPU de Qualcomm (Snapdragon, Dragonwing, QCS) vía QNN_DLC, ONNX Runtime y TFLITE.
- Cuantización w8a16 para reducir el tamaño a 90,2 MB y mejorar la latencia en dispositivo.
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada, dispositivo destino) mediante la librería `ai-hub-models`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo se integra en apps Android mediante ONNX Runtime o TFLITE y clasifica imágenes a 224x224 en 6-27 ms en NPU, adecuado para filtrado o etiquetado en tiempo real en el dispositivo.
- Backbone para modelos de detección o segmentación en el borde: al ser un backbone jerárquico, se puede conectar a cabezas de detección o segmentación y exportar con formas de entrada personalizadas usando `ai-hub-models`.
- Procesamiento de vídeo en cámaras inteligentes: con latencias de 6-20 ms por fotograma en chipsets Snapdragon y Dragonwing, permite clasificar fotogramas a decenas de FPS sin salir del dispositivo.
- Automatización industrial con Dragonwing/QCS: el modelo se despliega en plataformas IoT industriales de Qualcomm para inspección visual y control de calidad en línea.
- Prototipado y evaluación en Qualcomm AI Hub Workbench: permite medir latencia y memoria en dispositivos reales antes de comprometerse con un despliegue, usando los artefactos pre-exportados.
- Fine-tuning y reexportación para dominios específicos: se puede partir del checkpoint de torchvision, ajustar con datos propios y recompilar con la librería de Qualcomm para obtener un modelo cuantizado a w8a16 para el chipset objetivo.
- Investigación en eficiencia de transformers de visión: sirve como referencia para comparar latencias entre precisión float y w8a16 en distintas generaciones de NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo incluye métricas de rendimiento en dispositivo (latencia y memoria pico en NPU) para distintos chipsets y precisiones. Extracto representativo:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 7,396 | 0 - 390 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 5,963 | 0 - 414 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 9,126 | 1 - 374 | NPU |
| Snapdragon X Elite | ONNX | float | 18,313 | 176 - 176 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 15,831 | 91 - 91 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 27,417 | 1 - 518 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 19,675 | 1 - 540 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 19,955 | 1 - 5 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 13,998 | 1 - 5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 17,913 | 0 - 195 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 15,202 | 0 - 194 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 95,109 | 0 - 663 | NPU |

En todos los casos la unidad de cómputo principal es la NPU. La cuantización w8a16 reduce la latencia entre un 10 % y un 30 % respecto a float en los chipsets comparados, a costa de un ligero aumento de memoria pico en algunos casos.

## Requisitos de hardware

- VRAM/RAM estimada: 339 MB en float y 90,2 MB en w8a16 para los pesos; la memoria pico medida en dispositivo oscila entre 1 MB y 663 MB según chipset y precisión.
- GPU recomendadas: no aplica para el caso de uso principal, que es NPU de Qualcomm. Para ejecución en GPU convencional se puede usar el checkpoint PyTorch de torchvision, pero no se proporcionan métricas.
- Cabe en hardware de consumo: sí, en dispositivos móviles y embebidos con NPU Qualcomm (Snapdragon 8 Gen 1 en adelante, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, QCS8450, IQ-9075, IQ-X7181, Q-8750, Q-6690, Q-7790). No se proporcionan datos para GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC con QAIRT 2.51, TFLITE con QAIRT 2.51; exportación personalizada con `ai-hub-models` v0.70.0.
- Latencia y throughput: 6-27 ms por inferencia en float y 6-20 ms en w8a16 en los chipsets de gama alta; hasta 95 ms en el Q-6690 en w8a16. El throughput equivalente es de aproximadamente 37-150 FPS en los chipsets más rápidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swin-Base (Qualcomm) | 88,8 M | Imagen 224x224 | BSD-3-Clause | ONNX, QNN_DLC, TFLITE, PyTorch | Optimizado para NPU Qualcomm, w8a16 |
| Swin-Base (torchvision) | 88,8 M | Imagen 224x224 | BSD-3-Clause | PyTorch | Implementación de referencia, sin optimización NPU |
| ViT-Base | ~86 M | Imagen 224x224 (parches 16x16) | Apache 2.0 (según variante) | PyTorch, ONNX | Atención global, mayor coste computacional |
| ResNet-50 | ~25,6 M | Imagen 224x224 | BSD-3-Clause | PyTorch, ONNX | CNN clásica, menor precisión que Swin-Base en ImageNet |

La comparativa se limita a arquitecturas y licencias; no se dispone de datos de precisión (top-1/top-5) para establecer comparaciones cuantitativas de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes: no procesa texto, audio ni secuencias, y no tiene capacidades de razonamiento, tool calling ni agentes.
- No se publican métricas de precisión (top-1/top-5) en la información disponible, por lo que no se puede verificar el rendimiento real frente a otros backbones.
- La cuantización w8a16 puede introducir una degradación de precisión no cuantificada en la model card; conviene validar en el dominio de aplicación antes de producción.
- El modelo está optimizado para NPUs de Qualcomm; en GPUs convencionales o CPUs el rendimiento no está caracterizado y puede ser muy inferior.
- La entrada está fijada a 224x224 en los artefactos pre-exportados; para otras resoluciones hay que reexportar con `ai-hub-models`.
- El repositorio ocupa 33 GB, lo que incluye múltiples artefactos por chipset y precisión; no es necesario descargar el repo completo para usar un artefacto concreto.
- Licencia BSD-3-Clause: permisiva para uso comercial, pero requiere mantener el aviso de copyright y la cláusula de no endoso.
- No se dispone de información sobre sesgos del dataset ImageNet ni sobre el comportamiento en clases poco representadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/Swin-Base
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/swin_base
- Librería Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/swin_base
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Paper Swin Transformer (arXiv:2103.14030): https://arxiv.org/abs/2103.14030
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/swin_base/releases/v0.70.0/swin_base-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/swin_base/releases/v0.70.0/swin_base-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/swin_base/releases/v0.70.0/swin_base-qnn_dlc-float.zip
- Descarga QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/swin_base/releases/v0.70.0/swin_base-qnn_dlc-w8a16.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/swin_base/releases/v0.70.0/swin_base-tflite-float.zip
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
