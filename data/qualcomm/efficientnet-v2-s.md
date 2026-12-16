# qualcomm/EfficientNet-V2-s

## Resumen

EfficientNet-V2-s es un modelo de clasificación de imágenes basado en la arquitectura EfficientNetV2, en su variante "small", publicado por Qualcomm en su repositorio de Hugging Face. El modelo original procede de la implementación de `torchvision` y ha sido reexportado y optimizado por Qualcomm para su despliegue en dispositivos con aceleración NPU de la compañía (Snapdragon, Dragonwing y QCS). Clasifica imágenes del dataset ImageNet y puede emplearse como backbone en modelos más complejos.

El interés de esta ficha radica en que no se distribuye como un checkpoint de PyTorch convencional, sino como artefactos preexportados en ONNX, QNN_DLC y TFLITE, con precisión float y cuantización w8a16, listos para ejecutarse en el runtime QAIRT 2.51. Con 21,4 millones de parámetros, una resolución de entrada de 384x384 y un tamaño en disco de 81,7 MB en float (27,2 MB en w8a16), está pensado para inferencia de baja latencia en el borde.

La relevancia actual es práctica: permite integrar clasificación de imágenes en aplicaciones móviles y de borde con latencias de entre 2 y 17 ms según el chipset, sin necesidad de reentrenar ni convertir el modelo manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNetV2-s (CNN con compound scaling y bloques MBConv/Fused-MBConv) |
| Parametros totales | 21,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 384x384) |
| Tipos de cuantizacion | float y w8a16 (pesos de 8 bits, activaciones de 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (y checkpoint PyTorch en el repositorio) |

## Arquitectura y entrenamiento

EfficientNetV2-s es una red neuronal convolucional que aplica escalado compuesto (profundidad, anchura y resolución) sobre bloques MBConv y Fused-MBConv, con atención squeeze-and-excitation. La implementación de referencia proviene de `torchvision.models.efficientnet`, y el checkpoint distribuido está entrenado sobre ImageNet. El modelo opera con una resolución de entrada de 384x384 píxeles.

Qualcomm no ha publicado detalles adicionales sobre el proceso de entrenamiento (número de tokens o imágenes, composición del dataset, uso de técnicas de regularización como progressive learning o AutoAugment) en la información disponible. La aportación de Qualcomm se centra en la exportación y optimización para sus runtimes: compilación con Qualcomm AI Hub Workbench, perfilado y evaluación en dispositivos reales, y generación de artefactos en ONNX, QNN_DLC y TFLITE con precisión float y w8a16.

## Capacidades

- Clasificación de imágenes de ImageNet (1.000 clases) a resolución 384x384.
- Uso como backbone para modelos de visión más complejos (detección, segmentación, clasificación fine-tuned).
- Inferencia acelerada en NPU de Qualcomm mediante los runtimes ONNX Runtime y QAIRT.
- Ejecución en dispositivos móviles y de borde (Snapdragon, Dragonwing, QCS).
- Exportación personalizada con pesos fine-tuned y formas de entrada propias mediante la librería Qualcomm AI Hub Models.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo puede ejecutarse en la NPU de un Snapdragon 8 Gen 3 con una latencia de 4,076 ms en float y 3,656 ms en w8a16, lo que permite clasificar fotogramas de cámara en tiempo real sin salir del dispositivo.
- Moderación de contenido en el borde: integrado en un pipeline de captura de imagen, clasifica escenas o categorías antes de subir el contenido a la nube, reduciendo ancho de banda y latencia.
- Etiquetado automático de galerías fotográficas: con 21,4 M de parámetros y 27,2 MB en w8a16, cabe en el almacenamiento de un móvil y permite organizar imágenes localmente por categoría.
- Backbone para fine-tuning en tareas específicas: al estar basado en la implementación de `torchvision`, se puede reentrenar con un dataset propio y reexportar con formas de entrada personalizadas usando la librería Qualcomm AI Hub Models.
- Inspección visual en dispositivos industriales de borde: sobre chipsets Dragonwing (por ejemplo, IQ-8275 con 4,914 ms en w8a16), el modelo puede clasificar piezas o defectos en líneas de producción con latencias por debajo de 10 ms.
- Prototipado de visión en PC y portátiles con Snapdragon X Elite: la variante ONNX float se ejecuta en 5,611 ms con un pico de memoria de 46 MB, adecuada para aplicaciones de escritorio que requieran clasificación rápida sin GPU dedicada.
- Evaluación comparativa de runtimes: los artefactos preexportados permiten medir el impacto de float frente a w8a16 en distintos chipsets sin necesidad de convertir el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de latencia y memoria por chipset en la model card:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,976 | 0 - 84 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 2,247 | 2 - 201 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 2,288 | 0 - 80 | NPU |
| Snapdragon X2 Elite | ONNX | float | 2,951 | 2 - 2 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 3,085 | 0 - 196 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 4,076 | 0 - 167 | NPU |
| Snapdragon X Elite | ONNX | float | 5,611 | 46 - 46 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | float | 7,877 | 0 - 6 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 11,218 | 0 - 196 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 1,985 | 1 - 167 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 2,492 | 0 - 164 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 3,656 | 0 - 205 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 6,798 | 1 - 218 | NPU |
| Qualcomm Dragonwing IQ-8275 | ONNX | w8a16 | 4,914 | 1 - 7 | NPU |
| Qualcomm Dragonwing QCS6490 | ONNX | w8a16 | 16,826 | 1 - 6 | NPU |

No se dispone de datos de precisión comparada en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ocupa 81,7 MB en float y 27,2 MB en w8a16, y la memoria pico medida en dispositivos va de 1 MB a 218 MB según el chipset y la precisión.
- GPU recomendadas: el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1/3/Elite/Elite Gen 5/Elite Gen 6, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181/Q-8750/QCS6490/QCS8450/QCS8550). No se proporcionan métricas para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: sí, en móviles y portátiles con Snapdragon; también en cualquier equipo capaz de ejecutar ONNX Runtime o TFLITE en CPU.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput estimados: latencias de 1,976 ms a 16,826 ms según chipset y precisión (ver tabla anterior). No se proporciona throughput en imágenes por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión de este modelo en la información proporcionada, por lo que la comparativa se limita a características estructurales frente a alternativas de la misma familia y categoría.

| Modelo | Parametros | Resolucion de entrada | Licencia | Formatos disponibles | Optimizacion NPU Qualcomm |
|---|---|---|---|---|---|
| EfficientNet-V2-s (Qualcomm) | 21,4 M | 384x384 | BSD-3-Clause | ONNX, QNN_DLC, TFLITE, PyTorch | Sí (QAIRT 2.51) |
| EfficientNetV2-s (torchvision) | 21,4 M | 384x384 | BSD-3-Clause | PyTorch | No |
| EfficientNet-B0 (torchvision) | 5,3 M | 224x224 | BSD-3-Clause | PyTorch | No |
| ResNet-50 (torchvision) | 25,6 M | 224x224 | BSD-3-Clause | PyTorch | No |

La ventaja diferencial de la versión de Qualcomm es la disponibilidad de artefactos preexportados y perfilados para NPU, con métricas de latencia por chipset; las alternativas de `torchvision` requieren conversión manual y no incluyen optimización para hardware Qualcomm.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre ImageNet, hereda los sesgos de dicho dataset (clases desequilibradas, sesgo geográfico y cultural en las categorías).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de clasificación errónea en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto. La entrada está fijada a 384x384 en los artefactos preexportados, aunque se puede reexportar con formas personalizadas.
- Restricciones de licencia: BSD-3-Clause permite uso comercial, modificación y redistribución con atribución y sin endoso; es una licencia permisiva.
- Caveats para producción: los artefactos están compilados para QAIRT 2.51 y ONNX Runtime 1.30.0; versiones distintas pueden requerir reexportación. Las métricas de latencia corresponden a chipsets concretos y no son extrapolables a otros hardware. No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que conviene validar el rendimiento en el dataset objetivo antes de desplegar. El modelo no incluye preprocesado de imagen en los artefactos; el integrador debe aplicar la normalización y el redimensionado adecuados.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientNet-V2-s
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientnet_v2_s
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/efficientnet_v2_s
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/efficientnet.py
- Paper EfficientNetV2 (arXiv:2104.00298): https://arxiv.org/abs/2104.00298
- Web de Qualcomm: https://www.qualcomm.com/
- Página de empresa de Qualcomm: https://www.qualcomm.com/company
