# qualcomm/EfficientNet-B0

## Resumen

EfficientNet-B0 es una red neuronal convolucional para clasificación de imágenes, publicada originalmente en el artículo "EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks" (arXiv:1905.11946). Este repositorio de Qualcomm contiene los pesos pre-exportados y optimizados para su despliegue en dispositivos con aceleración NPU de Qualcomm (Snapdragon y Dragonwing), además del checkpoint base compatible con PyTorch.

El modelo clasifica imágenes en las 1000 clases de ImageNet a una resolución de entrada de 224x224 y también puede utilizarse como backbone en arquitecturas más complejas. Con 5,27 millones de parámetros y un tamaño de 20,1 MB en precisión float (6,99 MB en w8a16), está diseñado para inferencia de baja latencia en el borde: en los chipsets Snapdragon más recientes se han medido tiempos de inferencia inferiores a 1 ms sobre NPU.

Su relevancia actual radica en que ofrece un pipeline completo de despliegue en el borde (ONNX, QNN_DLC y TFLite) con cuantización mixta y métricas de rendimiento por chipset, lo que facilita integrar visión por computador en aplicaciones móviles y de IoT sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN con scaling compuesto) |
| Parametros totales | 5,27 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float, w8a16_mixed_int16 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint), ONNX, QNN_DLC, TFLite |

## Arquitectura y entrenamiento

EfficientNet-B0 es una red convolucional diseñada mediante scaling compuesto, que escala de forma equilibrada profundidad, anchura y resolución de entrada. Emplea bloques MBConv (inverted residual con squeeze-and-excitation) y se entrena sobre el conjunto de datos ImageNet con 1000 clases. El checkpoint incluido en este repositorio corresponde al modelo de referencia de `torchvision.models.efficientnet`, entrenado sobre ImageNet.

Qualcomm no entrena el modelo desde cero: toma la implementación de referencia y genera artefactos pre-exportados y compilados con Qualcomm AI Hub Workbench para distintos runtimes (ONNX Runtime, QAIRT/QNN y TFLite). La variante cuantizada w8a16_mixed_int16 reduce el tamaño a 6,99 MB manteniendo latencias comparables a float en NPU. No se dispone de detalles sobre el número exacto de tokens o épocas de entrenamiento en la información proporcionada.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet a 224x224.
- Uso como backbone para tareas de visión más complejas (detección, segmentación, clasificación fine-tuned).
- Inferencia en el borde acelerada por NPU en chipsets Qualcomm Snapdragon y Dragonwing.
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada propias) mediante la librería Qualcomm AI Hub Models.
- Ejecución en múltiples runtimes: ONNX Runtime, QAIRT/QNN y TFLite.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo se ejecuta en NPU con latencias por debajo de 1 ms en Snapdragon 8 Elite Gen 5, lo que permite clasificar fotogramas de cámara en tiempo real sin enviar datos a la nube.
- Filtrado y moderación de contenido en el dispositivo: clasificación rápida de imágenes subidas por el usuario para detectar categorías no permitidas antes de su procesamiento posterior.
- Backbone para modelos de visión personalizados: se parte del checkpoint ImageNet y se fine-tunea la cabeza de clasificación para dominios específicos (por ejemplo, defectos industriales o especies vegetales).
- Visión en IoT y robótica: con 6,99 MB en w8a16 y consumo reducido en NPU, es adecuado para dispositivos con recursos limitados que necesitan clasificación continua.
- Preprocesado en pipelines de cámaras de seguridad: clasificación de escenas o eventos a nivel de fotograma en chipsets Dragonwing IQ para reducir el ancho de banda enviado al servidor.
- Prototipado rápido con ONNX/TFLite: al ofrecer artefactos listos para ONNX Runtime y TFLite, permite validar modelos de clasificación en entornos de escritorio y móviles antes de optimizar para NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de latencia y memoria por chipset en la model card:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,493 | 1 - 43 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,544 | 0 - 43 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,654 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 1,309 | 13 - 13 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 2,749 | 1 - 84 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 1,5 | 1 - 5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 1,253 | 0 - 15 | NPU |
| Dragonwing Q-8750 | ONNX | float | 0,697 | 0 - 42 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16_mixed_int16 | 0,569 | 0 - 65 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16_mixed_int16 | 0,612 | 1 - 1 | NPU |
| Snapdragon X Elite | ONNX | w8a16_mixed_int16 | 1,495 | 6 - 6 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16_mixed_int16 | 6,14 | 0 - 178 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ocupa 20,1 MB en float y 6,99 MB en w8a16, por lo que cabe en memoria de cualquier dispositivo móvil o embebido.
- GPU recomendadas: no requiere GPU dedicada; el despliegue objetivo es NPU de Qualcomm (Snapdragon 8 Gen 1 en adelante, Snapdragon X Elite/X2 Elite y familia Dragonwing).
- Cabe en consumer GPU: sí, cualquier GPU consumer puede ejecutarlo (por ejemplo, mediante ONNX Runtime o PyTorch), aunque el diseño está orientado a NPU.
- Opciones de despliegue: ONNX Runtime, Qualcomm QAIRT/QNN, TFLite y PyTorch (checkpoint original). La librería Qualcomm AI Hub Models permite compilar y exportar con configuraciones personalizadas.
- Latencia y throughput estimados: según la tabla anterior, entre 0,493 ms y 2,749 ms por inferencia en float sobre NPU, y entre 0,569 ms y 6,14 ms en w8a16_mixed_int16, dependiendo del chipset.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Enfoque de despliegue | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-B0 (Qualcomm) | 5,27 M | 224x224 | BSD-3-Clause | NPU Qualcomm, ONNX, TFLite | Hugging Face + AI Hub |
| EfficientNet-B0 (torchvision) | 5,27 M | 224x224 | BSD-3-Clause | PyTorch | torchvision |
| MobileNetV3-Small | ~2,5 M | 224x224 | Apache 2.0 | PyTorch, TFLite | torchvision / TensorFlow |
| ResNet-50 | ~25,6 M | 224x224 | BSD-3-Clause | PyTorch, ONNX | torchvision |

La diferencia clave de esta versión de Qualcomm frente al checkpoint de torchvision es la disponibilidad de artefactos precompilados y métricas por chipset para NPU. Frente a MobileNetV3-Small, EfficientNet-B0 ofrece más parámetros y, en general, mayor precisión en ImageNet, a costa de un tamaño algo mayor. ResNet-50 es sustancialmente más grande y costoso de ejecutar en el borde.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet, hereda los sesgos de dicho conjunto (representación desigual de clases y dominios).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de clasificación errónea en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no es un modelo lingüístico; no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar los términos de los artefactos específicos de Qualcomm y de QAIRT/ONNX Runtime.
- Caveats para producción: las métricas de latencia corresponden a chipsets concretos y a versiones específicas de SDK (QAIRT 2.51, ONNX Runtime 1.28.0/1.30.0); el rendimiento puede variar con otras versiones. El modelo está limitado a 224x224 y a las 1000 clases de ImageNet salvo fine-tuning. El tamaño del repo (2,2 GB) incluye múltiples artefactos exportados, no solo el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientNet-B0
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientnet_b0
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/efficientnet_b0
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/efficientnet.py
- Artículo EfficientNet: https://arxiv.org/abs/1905.11946
