# qualcomm/FCN-ResNet50

## Resumen

FCN-ResNet50 es un modelo de segmentación semántica de imágenes que emplea una red completamente convolucional (FCN) con un backbone ResNet50. Está desarrollado por Qualcomm y distribuido a través de su plataforma Qualcomm AI Hub, con el objetivo de ofrecer una versión preexportada y optimizada del modelo original de `torchvision` para su despliegue eficiente en dispositivos con chipsets Snapdragon y Dragonwing. Resuelve el problema de llevar segmentación semántica a entornos de borde (móvil, IoT, automoción embebida) donde el cómputo y la memoria son limitados.

El modelo se entrenó sobre el dataset COCO con etiquetas VOC (checkpoint `COCO_WITH_VOC_LABELS_V1`), segmentando 21 clases semánticas a una resolución de entrada de 224x224. Con 33,0 millones de parámetros y un tamaño de 126 MB en precisión float (32,2 MB en cuantización w8a8), es un modelo compacto pensado para inferencia en NPU.

Su relevancia actual radica en que Qualcomm publica artefactos listos para producción en múltiples runtimes (ONNX, QNN_DLC, TFLITE) y ofrece métricas de latencia medidas en hardware real, lo que facilita la integración en pipelines de visión por computador sobre dispositivos Qualcomm sin necesidad de reentrenar ni reexportar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCN (fully convolutional network) con backbone ResNet50 |
| Parametros totales | 33,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | float y w8a8 (int8 pesos y activaciones) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (pytorch como librería base) |

## Arquitectura y entrenamiento

La arquitectura es una red completamente convolucional para segmentación semántica construida sobre un backbone ResNet50, siguiendo la implementación de referencia de `torchvision.models.segmentation.fcn`. La cabeza de segmentación produce un mapa de 21 clases a partir de la entrada de 224x224 píxeles. El checkpoint utilizado es `COCO_WITH_VOC_LABELS_V1`, es decir, un modelo entrenado sobre COCO pero mapeado a las 21 clases del vocabulario de Pascal VOC.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste fino adicionales (RLHF/DPO no aplican a este tipo de modelo). La innovación principal del repositorio no reside en la arquitectura, sino en el proceso de exportación y compilación mediante Qualcomm AI Hub Workbench, que genera artefactos optimizados para NPU con cuantización w8a8 y métricas de rendimiento por chipset.

## Capacidades

- Segmentación semántica de imágenes en 21 clases (vocabulario Pascal VOC) sobre entradas de 224x224.
- Inferencia optimizada en NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Ejecución en múltiples runtimes: ONNX Runtime, QNN (Qualcomm Neural Network) y TensorFlow Lite.
- Soporte de precisión float y cuantización w8a8 para reducir tamaño y latencia.
- Exportación personalizada mediante la librería `ai-hub-models` (pesos ajustados, formas de entrada y configuraciones de dispositivo).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Segmentación en tiempo real en móvil: con latencias de 6,3 ms (w8a8) en Snapdragon 8 Elite Gen 5, es adecuado para aplicaciones de cámara que necesitan separar sujeto y fondo en cada fotograma.
- Vehículo y automoción embebida: sobre Dragonwing QCS8550 o IQ-8275 permite segmentar escenas de carretera (peatones, vehículos, vía) a unos 13-14 ms por inferencia en w8a8, encajando en presupuestos de tiempo real.
- IoT industrial y domótica: en chipsets de bajo consumo como QCS6490 (106 ms en w8a8) se puede usar para control de calidad visual o detección de obstáculos en cámaras fijas.
- Preprocesado para pipelines de visión: generar máscaras semánticas que alimenten etapas posteriores (detección, tracking, OCR) en dispositivos sin GPU dedicada.
- Realidad aumentada: separar regiones de la escena para aplicar efectos o sustituciones de fondo con latencia inferior a 30 ms en gamas altas.
- Prototipado y evaluación en Qualcomm AI Hub: usar el modelo como referencia para medir el rendimiento de un chipset antes de comprometerse con un diseño de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, pixel accuracy) en la información disponible. Sí se dispone de métricas de latencia medidas en hardware real:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Unidad de cómputo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 15,395 | NPU |
| Snapdragon 8 Elite Gen 6 | ONNX | float | 21,671 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 30,966 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 6,295 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 7,826 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 6,589 | NPU |
| Snapdragon 8 Gen 3 | ONNX | w8a8 | 9,669 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a8 | 15,716 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a8 | 13,084 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 14,034 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 106,46 | NPU |

La cuantización w8a8 reduce la latencia aproximadamente 3-5 veces respecto a float en los mismos chipsets, a costa de una pérdida de precisión no cuantificada en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 126 MB en float, 32,2 MB en w8a8 para los pesos; el rango de memoria pico medido oscila entre 1 MB y 449 MB según chipset y precisión.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. Puede ejecutarse en CPU/GPU genérica vía ONNX Runtime o PyTorch, pero sin las optimizaciones de Qualcomm.
- Cabe en cualquier dispositivo consumer con chipset Snapdragon de gama media o alta; no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime (1.30.0), QNN SDK (QAIRT 2.51), TensorFlow Lite, y la librería `ai-hub-models` para exportación.
- Latencia: entre 6,3 ms y 106 ms por inferencia en w8a8 según chipset; entre 15,4 ms y 85,6 ms en float.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Clases | Licencia | Enfoque |
|---|---|---|---|---|---|
| FCN-ResNet50 (Qualcomm) | 33,0 M | 224x224 | 21 | BSD-3-Clause | Segmentación semántica optimizada para NPU Qualcomm |
| DeepLabV3-ResNet50 (torchvision) | ~39 M | variable | 21 | BSD-3-Clause | Segmentación semántica, mayor precisión típica, sin optimización de borde |
| LR-ASPP MobileNetV3 (torchvision) | ~3,2 M | variable | 21 | BSD-3-Clause | Segmentación ligera para móvil, menor precisión |

La comparativa se limita a alternativas de la misma familia (segmentación semántica VOC/COCO). No se dispone de datos de calidad (mIoU) para FCN-ResNet50 en la información proporcionada, por lo que la comparación de rendimiento se restringe a parámetros y disponibilidad.

## Limitaciones y advertencias

- Solo segmenta 21 clases del vocabulario Pascal VOC; no cubre categorías fuera de ese conjunto.
- Resolución de entrada fija de 224x224, lo que limita la precisión en objetos pequeños o escenas de alta resolución.
- No se han publicado métricas de calidad (mIoU) en la información disponible; el rendimiento real depende del dominio de aplicación.
- La cuantización w8a8 puede degradar la precisión de segmentación en clases poco representadas.
- El modelo está optimizado para hardware Qualcomm; en otras plataformas pierde las ventajas de latencia y eficiencia.
- Riesgo de sesgo heredado del dataset COCO/VOC (posible infrarrepresentación de ciertas categorías y contextos geográficos).
- Licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar los términos de los artefactos preexportados y del SDK QAIRT.
- No es un modelo generativo ni de lenguaje: no debe evaluarse con métricas de texto ni usarse para tareas fuera de segmentación de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/FCN-ResNet50
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/fcn_resnet50
- Repositorio ai-hub-models (FCN-ResNet50): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/fcn_resnet50
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/segmentation/fcn.py
- Paper FCN (arXiv:1411.4038): https://arxiv.org/abs/1411.4038
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
