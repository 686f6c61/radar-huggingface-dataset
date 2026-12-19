# qualcomm/ResNet101

## Resumen

ResNet101 es una red neuronal convolucional (CNN) de 101 capas publicada originalmente por Microsoft Research en el artículo "Deep Residual Learning for Image Recognition" (arXiv:1512.03385). Qualcomm distribuye en este repositorio una versión pre-exportada y optimizada para ejecutarse en dispositivos con chipsets Snapdragon y Dragonwing, compilada mediante Qualcomm AI Hub Workbench.

El modelo resuelve tareas de clasificación de imágenes sobre ImageNet (entrada de 224x224 píxeles) y puede emplearse como backbone en arquitecturas más complejas, como detectores, segmentadores o pipelines de robótica. Su relevancia radica en la disponibilidad de artefactos listos para desplegar en NPU (ONNX, QNN_DLC y TFLite, en precisión float y cuantización w8a8), con latencias inferiores a 2 ms en los chipsets más recientes.

La arquitectura es ResNet con conexiones residuales, 44,5 millones de parámetros y un peso de 170 MB en float (43,9 MB en w8a8). La licencia es BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (CNN con conexiones residuales, 101 capas) |
| Parametros totales | 44,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | float y w8a8 (8 bits pesos y activaciones) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |
| Entrada | Imagen RGB 224x224 |
| Tamano del modelo | 170 MB (float), 43,9 MB (w8a8) |
| Dataset de referencia | ImageNet |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.30.0 |
| Unidad de cómputo principal | NPU |

## Arquitectura y entrenamiento

ResNet101 es una red convolucional profunda con bloques residuales que emplean conexiones de atajo (skip connections) para facilitar el entrenamiento de redes de más de 100 capas. La implementación de referencia utilizada por Qualcomm procede de `torchvision.models.resnet`. El checkpoint incluido está entrenado sobre ImageNet.

No se ha publicado en la información disponible el número de tokens o épocas de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de clasificación de imágenes). La innovación técnica destacable en este repositorio no es la arquitectura en sí, sino el pipeline de exportación y perfilado de Qualcomm AI Hub, que genera artefactos optimizados para NPU con cuantización w8a8 y métricas de latencia y memoria por chipset.

## Capacidades

- Clasificación de imágenes de ImageNet en 224x224.
- Uso como backbone para modelos de visión de mayor complejidad (detección, segmentación, robótica).
- Inferencia optimizada en NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Soporte de cuantización w8a8 para reducir el peso a 43,9 MB y mejorar la latencia.
- Exportación con formas de entrada personalizadas y pesos ajustados mediante la librería `ai-hub-models`.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de visión).

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo se despliega en NPU con latencias de 0,8 a 4,5 ms según chipset, adecuado para aplicaciones de cámara en tiempo real en smartphones Snapdragon.
- Robótica embebida: como backbone para tareas de percepción en plataformas con Qualcomm Dragonwing (QCS8550, IQ-8275, IQ-9075), donde el bajo consumo y la latencia sub-5 ms son críticos.
- Sistemas de visión en el borde (edge): clasificación de productos, defectos industriales o escenas en dispositivos sin GPU dedicada, aprovechando la cuantización w8a8 de 43,9 MB.
- Extracción de características para modelos downstream: el modelo puede congelarse y usarse como extractor en pipelines de detección o segmentación personalizados.
- Prototipado con exportación a medida: mediante `ai-hub-models` se pueden generar artefactos con formas de entrada propias o checkpoints ajustados para un caso concreto.
- Evaluación comparativa de rendimiento en NPU: el repositorio incluye métricas por chipset que permiten seleccionar el hardware adecuado para una aplicación de clasificación en producción.
- Aplicaciones Android: los tags del repositorio incluyen `android`, lo que indica compatibilidad con el ecosistema de despliegue móvil de Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de inferencia por chipset:

| Chipset | Runtime | Precision | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 1,437 | 0-71 | NPU |
| Snapdragon 8 Elite Gen 6 | ONNX | float | 1,588 | 0-71 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 1,625 | 1-73 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,554 | 1-1 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,81 | 0-87 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 0,829 | 0-86 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 1,117 | 43-43 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a8 | 1,512 | 0-151 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 3,986 | 1-4 | NPU |
| Dragonwing Q-6690 | ONNX | w8a8 | 11,408 | 0-203 | NPU |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 170 MB en float, 43,9 MB en w8a8 (peso del modelo); la memoria pico medida en dispositivo oscila entre 1 MB y 203 MB según chipset y precisión.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. Puede ejecutarse en CPU/GPU genérica mediante el checkpoint PyTorch o los artefactos ONNX.
- Cabe en cualquier dispositivo móvil actual con NPU Snapdragon; también en hardware de borde Dragonwing.
- Opciones de despliegue: ONNX Runtime (1.30.0), QNN_DLC con QAIRT 2.51, TFLite; exportación personalizada con la librería `ai-hub-models` (v0.70.0).
- Latencia y throughput: 0,55 a 11,4 ms por inferencia según chipset y precisión (ver tabla de benchmarks). En los chipsets de gama alta la latencia es inferior a 2 ms, lo que permite decenas o cientos de inferencias por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ResNet101 (este) | 44,5 M | 224x224 | BSD-3-Clause | HF + Qualcomm AI Hub | Optimizado para NPU Qualcomm, artefactos ONNX/QNN/TFLite |
| ResNet50 | ~25,6 M | 224x224 | BSD-3-Clause | torchvision, HF | Menor tamaño y coste, menor precisión en ImageNet |
| ResNet152 | ~60,2 M | 224x224 | BSD-3-Clause | torchvision, HF | Mayor precisión, mayor coste de cómputo |
| MobileNetV3 | ~5,4 M | 224x224 | Apache-2.0 | torchvision, HF | Diseñado para móvil, menor precisión que ResNet101 |

Los datos de precisión comparada no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto ni tiene capacidades conversacionales.
- Entrada fija de 224x224 en la configuración por defecto; para otras resoluciones hay que re-exportar el modelo.
- Riesgo de sesgo heredado del dataset ImageNet (clases y distribución sesgadas hacia categorías occidentales y de objetos cotidianos).
- Precisión limitada a las 1000 clases de ImageNet; para clases personalizadas es necesario ajustar el checkpoint.
- La cuantización w8a8 puede degradar ligeramente la precisión frente a float; no se han publicado métricas de esa degradación.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos de los artefactos derivados de Qualcomm AI Hub.
- El repositorio ocupa 17,2 GB, aunque el modelo en sí pesa 170 MB; el tamaño se debe a los múltiples artefactos y versiones.
- Las latencias publicadas corresponden a dispositivos Qualcomm concretos y no son extrapolables a otros hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/ResNet101
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/resnet101
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/qualcomm-ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/resnet101
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/resnet.py
- Artículo original ResNet (arXiv:1512.03385): https://arxiv.org/abs/1512.03385
- Web de Qualcomm: https://www.qualcomm.com/
