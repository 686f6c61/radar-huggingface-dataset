# qualcomm/Swin-Base

## Resumen

Swin-Base es un modelo de visión por computador tipo backbone basado en Swin Transformer, publicado por Qualcomm en su repositorio de Hugging Face (qualcomm/Swin-Base). Se trata de una exportación optimizada del Swin-Base original de torchvision, preparada específicamente para su despliegue en dispositivos con aceleración NPU de Qualcomm (Snapdragon, Dragonwing, QCS). El modelo clasifica imágenes del dataset ImageNet a resolución 224x224 y puede emplearse como backbone para tareas visuales más complejas.

La relevancia de esta ficha radica en que no es un modelo entrenado desde cero por Qualcomm, sino un paquete de artefactos pre-exportados (ONNX, QNN_DLC, TFLITE) con cuantización float y w8a16, listos para ejecutarse en el stack QAIRT de Qualcomm. Con 88,8 millones de parámetros y un tamaño de 339 MB en float (90,2 MB en w8a16), está pensado para inferencia en el borde (edge), no para servidores.

El repositorio tiene un tamaño de 33 GB, lo que refleja la inclusión de múltiples artefactos compilados para distintos runtimes y chipsets, más que el peso del modelo en sí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (backbone jerárquico con shifted windows) |
| Parametros totales | 88,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (y checkpoint PyTorch vía torchvision) |

## Arquitectura y entrenamiento

Swin-Base es un transformer jerárquico de visión que introduce el mecanismo de *shifted windows* para limitar la atención a ventanas locales y reducir el coste computacional frente a ViT. La implementación de referencia procede de `torchvision.models.swin_transformer` y el checkpoint corresponde a ImageNet. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de ajuste fino adicionales por parte de Qualcomm.

La aportación de Qualcomm no es arquitectónica sino de despliegue: compilación y perfilado mediante Qualcomm AI Hub Workbench para generar artefactos optimizados para NPU. Se ofrecen variantes en precisión float y w8a16, esta última con cuantización de pesos a 8 bits y activaciones a 16 bits, lo que reduce el tamaño del modelo de 339 MB a 90,2 MB.

## Capacidades

- Clasificación de imágenes de ImageNet a 224x224.
- Uso como backbone extraíble de características para modelos visuales más complejos (detección, segmentación, clasificación personalizada).
- Inferencia acelerada en NPU de Qualcomm mediante los runtimes ONNX, QNN_DLC y TFLITE.
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada propias, dispositivo y runtime objetivo) a través de la librería `ai-hub-models`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo cabe en 90,2 MB en w8a16 y se ejecuta en NPU en torno a 6-20 ms según chipset, lo que permite clasificación en tiempo real en cámaras de smartphone sin salida a la nube.
- Backbone para modelos de visión personalizados: al ser un Swin-Base estándar de torchvision, se puede ajustar con datos propios y reexportar con la librería de Qualcomm para el dispositivo objetivo.
- Procesamiento en cámaras inteligentes y dispositivos IoT con Snapdragon o Dragonwing: la inferencia en NPU con 1-5 MB de memoria pico en algunos chipsets (p. ej., IQ-8275) lo hace apto para hardware con recursos muy limitados.
- Automatización industrial en el borde: clasificación de piezas o defectos en líneas de producción usando QCS8550 o QCS8450, con latencias de 15-27 ms.
- Aplicaciones de realidad aumentada en móvil: extracción de características visuales como etapa previa a tareas de seguimiento o reconocimiento, aprovechando la NPU del Snapdragon 8 Gen 3 o superior.
- Prototipado y validación en Qualcomm AI Hub Workbench: perfilado de rendimiento y memoria por chipset antes de comprometerse con un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de rendimiento de inferencia por chipset en la model card:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 6,731 | 1-380 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 | 7,396 | 0-390 | NPU |
| ONNX | float | Snapdragon X2 Elite | 7,611 | 2-2 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 12,56 | 0-528 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 27,417 | 1-518 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 | 5,963 | 0-414 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 3 | 10,723 | 0-538 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 1 | 19,675 | 1-540 | NPU |
| ONNX | w8a16 | Dragonwing IQ-8275 | 13,998 | 1-5 | NPU |

La cuantización w8a16 reduce la latencia entre un 15 y un 30 % en los chipsets listados, a costa de una precisión de clasificación no reportada en la información disponible.

## Requisitos de hardware

- VRAM/RAM: 339 MB en float, 90,2 MB en w8a16 (tamaño de pesos); memoria pico de inferencia entre 1 y 540 MB según chipset y precisión.
- GPU/SoC recomendados: NPU de Snapdragon 8 Gen 1 o superior, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181, QCS8450/QCS8550, QCS6490.
- No está pensado para GPU de consumo (RTX 4090, etc.); puede ejecutarse en CPU/GPU vía ONNX Runtime, pero el rendimiento optimizado es en NPU de Qualcomm.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC), TFLITE, y exportación personalizada con `ai-hub-models`.
- Latencia: 6,7-27,4 ms en float y 5,96-37,56 ms en w8a16 según chipset (datos de la model card).

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| Swin-Base (Qualcomm) | 88,8 M | 224x224 | BSD-3-Clause | Backbone visual optimizado para NPU Qualcomm |
| Swin-Base (torchvision) | 88,8 M | 224x224 | BSD-3-Clause | Implementación de referencia PyTorch |
| ViT-Base | ~86 M | 224x224 | Apache-2.0 (según variante) | Transformer plano de visión |
| ResNet-50 | ~25,6 M | 224x224 | BSD-3-Clause | CNN clásica |

La diferencia clave de la versión de Qualcomm frente al Swin-Base de torchvision es la disponibilidad de artefactos precompilados y perfilados para NPU, no la arquitectura ni los pesos.

## Limitaciones y advertencias

- No se reportan métricas de precisión (top-1/top-5) en la información disponible; no se puede verificar el impacto de la cuantización w8a16 en la exactitud.
- Modelo exclusivamente visual: no procesa texto, audio ni lenguaje natural.
- Entrada fija a 224x224 en la configuración por defecto; otras resoluciones requieren reexportación.
- La licencia BSD-3-Clause permite uso comercial, pero conviene revisar los términos de los artefactos derivados de torchvision y del dataset ImageNet.
- El rendimiento optimizado depende del stack QAIRT y de chipsets Qualcomm; en otros hardware el rendimiento no está garantizado.
- El repositorio ocupa 33 GB por la acumulación de artefactos; no es adecuado para descarga ligera sin seleccionar el runtime concreto.
- Riesgo de sesgo heredado del entrenamiento en ImageNet (clases limitadas, sesgos de representación del dataset).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Swin-Base
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/swin_base
- Repositorio ai-hub-models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/swin_base
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper Swin Transformer (arXiv:2103.14030): https://arxiv.org/abs/2103.14030
