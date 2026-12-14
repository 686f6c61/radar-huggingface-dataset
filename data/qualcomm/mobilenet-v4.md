# qualcomm/MobileNet-v4

## Resumen

MobileNet-v4 es una red neuronal convolucional (CNN) para clasificación de imágenes, publicada por Qualcomm como parte de su catálogo Qualcomm AI Hub Models. El modelo está optimizado para ejecutarse en dispositivos con aceleración NPU de Qualcomm (Snapdragon y Dragonwing), y se distribuye con pesos pre-exportados en múltiples formatos (ONNX, QNN_DLC, TFLITE) tanto en precisión float como cuantizados w8a8. Con 9,68 millones de parámetros y una entrada de 224x224 píxeles, es un modelo de backbone ligero pensado para inferencia en tiempo real en el borde.

La relevancia de esta ficha reside en que no se trata de una implementación genérica del paper MobileNetV4, sino de una versión empaquetada y perfilada por Qualcomm para su SDK QAIRT 2.51, con métricas de latencia medidas sobre hardware concreto. Esto lo convierte en una pieza útil para pipelines de visión en móvil, IoT y computación embebida donde el coste energético y la latencia importan más que la precisión bruta.

El modelo se apoya en la implementación de referencia de jaiwei98 (MobileNetV4-pytorch) y se publica bajo licencia MIT. La información disponible no incluye datos de precisión (top-1, top-5) en ImageNet, ni detalles del dataset de entrenamiento, ni resultados de benchmarks de clasificación; la model card se centra en el rendimiento de inferencia por dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (MobileNetV4), backbone para clasificación de imágenes |
| Parametros totales | 9,68 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 píxeles) |
| Tipos de cuantizacion | float (FP32/FP16 según runtime) y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (pre-exportados); PyTorch para exportación personalizada |

## Arquitectura y entrenamiento

MobileNetV4 es una familia de CNNs diseñada para eficiencia en dispositivos móviles, basada en el paper arXiv:2404.10518. La implementación concreta de este repositorio sigue el trabajo de jaiwei98/MobileNetV4-pytorch y se distribuye con un checkpoint entrenado en ImageNet. La model card no detalla el número de tokens de entrenamiento (no aplica), la composición exacta del dataset, ni si hubo fases de ajuste fino adicionales; solo se indica que el checkpoint es de ImageNet. Tampoco se especifican innovaciones de arquitectura más allá de lo que corresponde a MobileNetV4 (bloques convolucionales eficientes, diseño orientado a NPU), ni técnicas de decodificación especulativa, atención lineal o mecanismos híbridos, ya que no son aplicables a una CNN de clasificación.

El valor técnico diferencial de esta publicación no está en el entrenamiento, sino en el proceso de compilación y perfilado con Qualcomm AI Hub Workbench: el modelo se convierte a formatos QNN_DLC y TFLITE, se cuantiza a w8a8 y se mide su latencia en NPU sobre chipsets concretos. Es, por tanto, un artefacto de despliegue más que una contribución de investigación.

## Capacidades

- Clasificación de imágenes en el dataset ImageNet (1.000 clases) con entrada de 224x224 píxeles.
- Uso como backbone convolucional para modelos de visión más complejos (detección, segmentación, embeddings visuales) mediante fine-tuning o extracción de características.
- Inferencia en tiempo real sobre NPU de Qualcomm, con latencias por debajo del milisegundo en los chipsets más recientes.
- Ejecución en formatos ONNX, QNN_DLC y TFLITE, lo que permite integrarlo en runtimes de Android, Linux embebido y ONNX Runtime.
- Soporte de cuantización w8a8 para reducir el tamaño del modelo de 37,0 MB a 10,2 MB.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión generativa, audio ni modo de pensamiento; es un modelo puramente discriminativo de visión.

## Casos de uso

- Clasificación de imágenes en aplicaciones Android: el modelo se puede integrar mediante TFLITE u ONNX Runtime en una app móvil para etiquetar fotos en el dispositivo, con latencias de 0,3 a 1,4 ms en NPU según el chipset, sin enviar datos a la nube.
- Backbone para detección de objetos en el borde: al ser una CNN ligera de 9,68 M de parámetros, se puede conectar a cabezas de detección (tipo SSD o YOLO ligero) y ejecutar en cámaras IP o dispositivos IoT con Snapdragon, manteniendo el consumo energético bajo.
- Moderación de contenido visual en tiempo real: clasificación rápida de fotogramas de vídeo para filtrar contenido no deseado en plataformas móviles, aprovechando la cuantización w8a8 para reducir el uso de memoria a 10,2 MB.
- Preprocesamiento en pipelines de visión industrial: clasificación de piezas o defectos en líneas de fabricación con hardware Dragonwing (QCS8550, IQ-8275), donde la latencia de 0,5 a 1,2 ms permite inspección a alta cadencia.
- Extracción de características para búsqueda visual: usar la salida del backbone como embedding para indexar imágenes en un dispositivo sin conexión, útil en aplicaciones de galería o realidad aumentada.
- Prototipado rápido con Qualcomm AI Hub Workbench: exportar el modelo con formas de entrada personalizadas o pesos ajustados mediante la librería ai-hub-models, y perfilarlo en dispositivos alojados antes de producir el binario final.
- Aplicaciones de accesibilidad: reconocimiento de objetos para asistencia a personas con discapacidad visual en teléfonos Snapdragon, donde la inferencia local evita la latencia de red y protege la privacidad.

## Benchmarks y rendimiento

La model card no publica resultados de precisión (top-1/top-5 en ImageNet) ni comparaciones con otros modelos en tareas de clasificación. Sí incluye una tabla de latencia de inferencia por dispositivo y precisión, que se resume a continuación con los valores más representativos:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,448 | 0-41 | NPU |
| ONNX | float | Snapdragon X2 Elite | 0,370 | 2-2 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 0,613 | 0-74 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 1,442 | 0-79 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,339 | 0-54 | NPU |
| ONNX | w8a8 | Snapdragon X2 Elite | 0,278 | 1-1 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 3 | 0,426 | 0-84 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 1 | 0,754 | 0-90 | NPU |

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K ni equivalentes de visión como top-1 en ImageNet) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para NPU integrada. En memoria del dispositivo, el tamaño es de 37,0 MB en float y 10,2 MB en w8a8.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo son NPU de Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- ¿Cabe en GPU de consumo? No hay datos de ejecución en GPU consumer (RTX 4090, etc.); el modelo es lo bastante pequeño como para caber en cualquier GPU, pero la model card no reporta métricas en ese hardware.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE; exportación personalizada mediante la librería ai-hub-models de Qualcomm.
- Latencia y throughput: latencias de 0,278 a 1,878 ms por inferencia en NPU según chipset y precisión (ver tabla de benchmarks). El throughput no se reporta explícitamente, pero a 0,3 ms por imagen equivale a más de 3.000 imágenes por segundo en el mejor caso teórico.

## Comparativa con modelos similares

No se dispone de datos de precisión ni de comparaciones oficiales con otros backbones en la información proporcionada. A modo orientativo, se comparan características estructurales con alternativas habituales de la misma categoría, sin afirmar rendimiento superior o inferior:

| Modelo | Parámetros | Entrada | Formatos | Licencia | Enfoque |
|---|---|---|---|---|---|
| MobileNet-v4 (este) | 9,68 M | 224x224 | ONNX, QNN_DLC, TFLITE | MIT | Optimizado para NPU Qualcomm |
| MobileNetV3 | ~5,4 M (large) | 224x224 | PyTorch, TFLITE, ONNX | Apache 2.0 | Backbone móvil genérico |
| EfficientNet-B0 | ~5,3 M | 224x224 | PyTorch, TFLITE, ONNX | Apache 2.0 | Escalado compuesto |
| ResNet-18 | ~11,7 M | 224x224 | PyTorch, ONNX | BSD-3 | CNN clásica de referencia |

La comparación de precisión y latencia entre estos modelos no está disponible en la información proporcionada; se recomienda consultar el paper de MobileNetV4 (arXiv:2404.10518) para datos de accuracy.

## Limitaciones y advertencias

- No se publican métricas de precisión (top-1/top-5) en la model card, por lo que no es posible evaluar su calidad de clasificación sin ejecutar validación propia.
- El checkpoint está entrenado en ImageNet; el rendimiento en dominios alejados de ese dataset (imágenes médicas, satelitales, industriales) puede degradarse sin fine-tuning.
- La cuantización w8a8 puede introducir pérdida de precisión respecto a float; no se documenta la caída exacta en accuracy.
- El modelo está optimizado y perfilado para hardware Qualcomm; su uso en otras NPU o GPU no está validado en esta publicación.
- No dispone de capacidades de texto, razonamiento, tool calling ni agentes; cualquier caso de uso que requiera lenguaje queda fuera de su alcance.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar las licencias de las dependencias (QAIRT, ONNX Runtime) y del checkpoint original de jaiwei98.
- Riesgo de sesgo heredado del dataset ImageNet (clases desbalanceadas, etiquetas culturalmente sesgadas); no se documentan análisis de sesgo.
- Al ser un modelo de clasificación cerrada a 1.000 clases, no puede detectar objetos fuera de ese vocabulario sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/MobileNet-v4
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/mobilenet_v4
- Repositorio ai-hub-models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mobilenet_v4
- Implementación de referencia MobileNetV4-pytorch: https://github.com/jaiwei98/MobileNetV4-pytorch
- Paper MobileNetV4: https://arxiv.org/abs/2404.10518
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
