# qualcomm/SwinV2-Base

## Resumen

SwinV2-Base es la implementación de Qualcomm del backbone de visión Swin Transformer V2, publicada en el repositorio `qualcomm/SwinV2-Base` de Hugging Face. No es un modelo nuevo: es una exportación optimizada del SwinV2-Base de `torchvision` (paper arXiv:2111.09883) para su despliegue en dispositivos con aceleración NPU de Qualcomm, con checkpoints preentrenados en ImageNet y artefactos listos para los runtimes QNN_DLC y TFLITE.

El modelo resuelve dos problemas: clasificación de imágenes de 256x256 píxeles y extracción de características como backbone para tareas de visión más complejas (detección, segmentación, etc.). Su relevancia actual radica en que Qualcomm proporciona artefactos cuantizados (w8a16) y compilados para chipsets Snapdragon y Dragonwing, con tiempos de inferencia medidos en NPU que van de 8,7 ms a 38,9 ms según el chipset.

Con 88,8 millones de parámetros, un checkpoint de 339 MB en float y 90,2 MB en w8a16, está pensado para despliegue en el borde (móvil, automoción, IoT industrial) más que para entrenamiento o investigación en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer V2 (vision transformer jerárquico con ventanas desplazadas) |
| Parametros totales | 88,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (visión; resolución de entrada 256x256) |
| Tipos de cuantizacion | float, w8a16 (QNN_DLC); float (TFLITE) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | QNN_DLC, TFLITE y checkpoint PyTorch (repo de 1,8 GB) |

## Arquitectura y entrenamiento

SwinV2-Base es un transformer de visión jerárquico que introduce el mecanismo de atención por ventanas desplazadas (shifted window attention) de Swin, en su versión V2 publicada en el paper arXiv:2111.09883. La V2 incorpora mejoras como atención con log-spaced continuous relative position bias, normalización post-LN con scaled cosine attention y técnicas de regularización para escalar el modelo a resoluciones mayores. Qualcomm parte de la implementación de `torchvision` y no modifica la arquitectura, solo el pipeline de exportación y compilación.

El checkpoint incluido está preentrenado en ImageNet, según la model card. No se detallan en la información disponible el número de tokens/imágenes de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales. La innovación destacable de este repositorio no está en el entrenamiento sino en el despliegue: exportación a QNN_DLC y TFLITE con cuantización w8a16, compilación para NPU de Qualcomm y métricas de rendimiento por chipset medidas con Qualcomm AI Hub Workbench.

## Capacidades

- Clasificación de imágenes de 256x256 píxeles sobre las clases de ImageNet.
- Extracción de características como backbone para modelos de visión de mayor complejidad (detección, segmentación, clasificación fine-tuned).
- Ejecución en NPU de Qualcomm con los runtimes QNN_DLC y TFLITE.
- Cuantización w8a16 para reducir el tamaño del modelo de 339 MB a 90,2 MB.
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada propias) mediante la librería `ai-hub-models`.
- No dispone de capacidades de generación de texto, tool calling, agentes, multilingüismo, visión generativa ni modos de razonamiento.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo se ejecuta en NPU con latencias de 9,5 a 14,8 ms en Snapdragon 8 Elite y 8 Elite Gen 5, lo que permite clasificación en tiempo real en aplicaciones de cámara o galería.
- Automoción y sistemas embebidos: con tiempos de 29,6 a 38,9 ms en Snapdragon X Elite, SA8295P o QCS8450, es adecuado para tareas de percepción en cabina o sistemas ADAS de bajo nivel.
- Backbone para fine-tuning en tareas de visión específicas: al ser un checkpoint ImageNet con arquitectura estándar de `torchvision`, se puede reentrenar para detección, segmentación o clasificación de dominio con datasets propios y luego reexportar con `ai-hub-models`.
- IoT industrial con Dragonwing: chipsets como IQ-8275, IQ-9075 o Q-8750 ejecutan el modelo en 24-32 ms con w8a16, útil para inspección visual en línea de producción.
- Prototipado y evaluación en Qualcomm AI Hub Workbench: permite compilar, perfilar y medir el modelo en dispositivos alojados antes de integrarlo en un producto.
- Reducción de huella en dispositivos con memoria limitada: la variante w8a16 de 90,2 MB cabe en dispositivos con poca RAM y mantiene latencias cercanas a la versión float (por ejemplo, 10,2 ms frente a 10,9 ms en Snapdragon 8 Elite Gen 5 for Galaxy).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia por chipset. Se reproduce una selección representativa:

| Chipset | Runtime | Precision | Tiempo inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | QNN_DLC | w8a16 | 8,706 | 0-466 |
| Snapdragon 8 Elite Gen 5 for Galaxy | QNN_DLC | w8a16 | 10,165 | 0-481 |
| Snapdragon 8 Elite Gen 5 for Galaxy | QNN_DLC | float | 10,86 | 0-453 |
| Snapdragon X2 Elite | QNN_DLC | w8a16 | 10,706 | 0-0 |
| Snapdragon X Elite | QNN_DLC | w8a16 | 28,83 | 0-0 |
| Snapdragon 8 Gen 1 Mobile | QNN_DLC | float | 38,933 | 0-583 |
| Dragonwing IQ-8275 | QNN_DLC | w8a16 | 24,198 | 1-4 |
| SA8295P | QNN_DLC | float | 38,907 | 0-412 |

Todas las mediciones se ejecutan en NPU. No hay datos de throughput en lote ni de precisión tras cuantización w8a16.

## Requisitos de hardware

- VRAM/RAM para inferencia: 339 MB en float, 90,2 MB en w8a16. La memoria pico medida en dispositivo varía entre 0 y 869 MB según chipset y configuración.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. En GPU convencional se usaría el checkpoint PyTorch de `torchvision`, no los artefactos QNN_DLC/TFLITE.
- Cabe en dispositivos de borde: sí, en chipsets Snapdragon y Dragonwing con NPU. No está pensado para GPUs de consumo como RTX 4090, aunque el checkpoint PyTorch podría ejecutarse en ellas sin la optimización de Qualcomm.
- Opciones de despliegue: QNN_DLC (QAIRT 2.51) y TFLITE para dispositivos Qualcomm; PyTorch/`torchvision` para servidor o entrenamiento; exportación personalizada mediante `ai-hub-models`.
- Latencia y throughput: latencias de 8,7 a 38,9 ms por imagen en NPU según chipset y precisión (ver tabla de benchmarks). No se publica throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Licencia | Despliegue en NPU Qualcomm | Disponibilidad |
|---|---|---|---|---|---|
| SwinV2-Base (Qualcomm) | 88,8 M | 256x256 | BSD-3-Clause | Si (QNN_DLC, TFLITE) | Hugging Face + AI Hub |
| SwinV2-Base (torchvision) | 88,8 M | configurable | BSD-3-Clause | No precompilado | PyTorch/torchvision |
| ViT-Base | ~86 M | 224x224 | Apache-2.0 (segun implementacion) | No en este repo | torchvision, timm |
| ConvNeXt-Base | ~89 M | 224x224 | MIT/Apache segun variante | No en este repo | torchvision, timm |

No se dispone de datos de precisión comparada en la información proporcionada, por lo que la comparativa se limita a parámetros, resolución, licencia y disponibilidad de artefactos optimizados.

## Limitaciones y advertencias

- Solo clasifica las clases de ImageNet; para otras etiquetas requiere fine-tuning.
- No se publican métricas de precisión (top-1/top-5) ni el impacto de la cuantización w8a16 en la precisión, por lo que hay que validar en el dominio objetivo antes de producción.
- Resolución de entrada fija de 256x256 en los artefactos exportados; otras resoluciones requieren reexportación.
- Los artefactos QNN_DLC y TFLITE están atados a versiones concretas de QAIRT (2.51) y a chipsets Qualcomm; no son portables a otras plataformas sin reexportar.
- Licencia BSD-3-Clause permite uso comercial con atribución; revisar los términos del checkpoint ImageNet subyacente y de `torchvision`.
- Riesgo de sesgo heredado del dataset ImageNet (clases desbalanceadas, sesgos de representación).
- No es un modelo generativo: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- El repositorio tiene pocas descargas y likes (6 y 1 en el momento de la consulta), lo que sugiere poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SwinV2-Base
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/swinv2_base
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio `ai-hub-models` (SwinV2-Base): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/swinv2_base
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Paper Swin Transformer V2: https://arxiv.org/abs/2111.09883
- Demo (imagen): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/swinv2_base/web-assets/model_demo.png
