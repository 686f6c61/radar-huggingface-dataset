# qualcomm/FCN-ResNet50

## Resumen

FCN-ResNet50 es un modelo de segmentación semántica de imágenes que utiliza ResNet50 como backbone y una cabeza de red totalmente convolucional (FCN, Fully Convolutional Network). Lo publica Qualcomm en su repositorio de Hugging Face como parte de Qualcomm AI Hub Models, una colección de modelos preexportados y optimizados para ejecutarse en dispositivos con chipsets Qualcomm (Snapdragon, Dragonwing, QCS). El modelo segmenta imágenes en 21 clases de salida, correspondientes al checkpoint COCO_WITH_VOC_LABELS_V1.

El modelo resuelve la tarea de segmentación semántica pixel a pixel, asignando una etiqueta de clase a cada píxel de una imagen de entrada de 224x224. Su relevancia actual radica en que ofrece artefactos listos para desplegar en NPU de Qualcomm en múltiples formatos (ONNX, QNN_DLC y TFLITE) y en dos precisiones (float y w8a8), con métricas de latencia y memoria publicadas por dispositivo, lo que facilita la integración en aplicaciones móviles y de borde sin necesidad de recompilar el modelo desde cero.

La arquitectura es una CNN de tipo encoder-decoder con backbone ResNet50 y 33,0 millones de parámetros. El repositorio ocupa 12,2 GB e incluye los pesos y artefactos de exportación. La licencia es BSD-3-Clause y el pipeline declarado es `image-segmentation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCN (Fully Convolutional Network) con backbone ResNet50 |
| Parametros totales | 33,0 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 224x224) |
| Tipos de cuantizacion | float (FP32) y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |
| Numero de clases de salida | 21 |
| Checkpoint | COCO_WITH_VOC_LABELS_V1 |
| Tamano del modelo | 126 MB (float) / 32,2 MB (w8a8) |
| Resolucion de entrada | 224x224 |

## Arquitectura y entrenamiento

FCN-ResNet50 es una red totalmente convolucional construida sobre un backbone ResNet50, tomada de la implementación de `torchvision.models.segmentation.fcn`. La FCN sustituye las capas densas del clasificador por convoluciones, lo que permite generar un mapa de segmentación de la misma resolución espacial que la entrada (o una versión reducida con upsampling). El checkpoint utilizado es COCO_WITH_VOC_LABELS_V1, que proporciona 21 clases de salida combinando las categorías de COCO con las etiquetas de VOC.

No se dispone de información sobre el número de tokens de entrenamiento (no aplica a un modelo de visión), la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO. La innovación principal del repositorio no está en la arquitectura (que es una FCN-ResNet50 estándar), sino en el pipeline de exportación y optimización de Qualcomm AI Hub Models, que compila el modelo para NPU de Qualcomm mediante QAIRT (Qualcomm AI Runtime) y ONNX Runtime, con soporte para cuantización w8a8 y perfiles de rendimiento por chipset.

## Capacidades

- Segmentación semántica de imágenes pixel a pixel con 21 clases de salida.
- Generación de máscaras de segmentación a partir de imágenes de entrada de 224x224.
- Ejecución en NPU de chipsets Qualcomm (Snapdragon, Dragonwing, QCS) con latencias publicadas por dispositivo.
- Exportación a múltiples formatos: ONNX, QNN_DLC y TFLITE, en precisión float y w8a8.
- Compilación y exportación personalizada mediante la librería Qualcomm AI Hub Models (pesos propios, formas de entrada personalizadas, configuración de dispositivo y runtime).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de visión).
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Segmentación en aplicaciones móviles de borde: el modelo puede ejecutarse en NPU de Snapdragon 8 Elite con latencias de 27-31 ms en float y 6-8 ms en w8a8, lo que permite segmentación en tiempo real en apps Android de fotografía o edición.
- Segmentación de imágenes en dispositivos IoT y cámaras inteligentes: con 32,2 MB en w8a8 y latencias de 13-15 ms en chipsets como Dragonwing IQ-8275 o QCS8550, es adecuado para procesamiento local sin conexión a la nube.
- Automatización de análisis de escenas en robótica y drones: la segmentación de 21 clases permite distinguir objetos y superficies en tiempo real en plataformas con chipsets Qualcomm.
- Preprocesado para pipelines de visión por computador: las máscaras generadas pueden alimentar etapas posteriores de detección, seguimiento o clasificación en sistemas embebidos.
- Prototipado y validación de modelos de segmentación: al estar basado en la implementación de torchvision, sirve como referencia para comparar y validar modelos propios antes de exportarlos con Qualcomm AI Hub Models.
- Despliegue en producción con requisitos de bajo consumo: la cuantización w8a8 reduce el tamaño a 32,2 MB y las latencias a una fracción de las de float, lo que facilita la integración en dispositivos con restricciones de memoria y energía.
- Evaluación comparativa de rendimiento por chipset: las métricas publicadas por dispositivo (latencia y memoria pico) permiten seleccionar el chipset adecuado para una aplicación concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mIoU, accuracy) en la información disponible. La model card únicamente proporciona métricas de rendimiento de inferencia (latencia y memoria pico) por dispositivo y precisión. A modo de resumen representativo:

| Modelo | Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| FCN-ResNet50 | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 30,966 | 1-407 | NPU |
| FCN-ResNet50 | ONNX | float | Snapdragon 8 Elite For Galaxy | 27,174 | 5-326 | NPU |
| FCN-ResNet50 | ONNX | float | Snapdragon X Elite | 43,506 | 65-65 | NPU |
| FCN-ResNet50 | ONNX | float | Snapdragon 8 Gen 1 | 85,587 | 0-300 | NPU |
| FCN-ResNet50 | ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 6,295 | 1-230 | NPU |
| FCN-ResNet50 | ONNX | w8a8 | Snapdragon 8 Elite For Galaxy | 7,826 | 0-190 | NPU |
| FCN-ResNet50 | ONNX | w8a8 | Snapdragon X Elite | 13,437 | 29-29 | NPU |
| FCN-ResNet50 | ONNX | w8a8 | Snapdragon 8 Gen 1 | 15,716 | 1-263 | NPU |
| FCN-ResNet50 | ONNX | w8a8 | Dragonwing IQ-8275 | 14,034 | 4-8 | NPU |
| FCN-ResNet50 | ONNX | w8a8 | Dragonwing QCS8550 (Proxy) | 13,084 | 3-9 | NPU |

La cuantización w8a8 reduce la latencia aproximadamente entre 4 y 6 veces respecto a float en los chipsets comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU de escritorio; el modelo está orientado a NPU de dispositivos Qualcomm. En float ocupa 126 MB de pesos y en w8a8 32,2 MB.
- GPU recomendadas: no aplica; el despliegue objetivo son NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, QCS8450, QCS6490, entre otros).
- Cabe en GPU consumer: no es el caso de uso principal, pero al ser un modelo de 33 M de parámetros y 126 MB en float, podría ejecutarse en cualquier GPU consumer con PyTorch, aunque sin las optimizaciones de NPU.
- Opciones de despliegue: ONNX Runtime (con QAIRT 2.51), QNN_DLC (QAIRT 2.51), TFLITE (QAIRT 2.51) y la librería Qualcomm AI Hub Models para exportación personalizada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: latencias de 6,3-15,7 ms en w8a8 y 15,4-85,6 ms en float según chipset (ver tabla de benchmarks). El throughput no se publica explícitamente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión para comparar con alternativas. A nivel de arquitectura y despliegue, se puede comparar con otras implementaciones de FCN-ResNet50 y con modelos de segmentación ligeros:

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| FCN-ResNet50 (Qualcomm) | 33,0 M | 224x224 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| FCN-ResNet50 (torchvision) | ~33 M | configurable | BSD-3-Clause | torchvision |
| DeepLabV3-ResNet50 (torchvision) | ~42 M | configurable | BSD-3-Clause | torchvision |
| MobileNetV3-based segmentation | menor | configurable | variable | torchvision / otros |

La ventaja diferencial del modelo de Qualcomm es la disponibilidad de artefactos preexportados y optimizados para NPU de Qualcomm con métricas de rendimiento por dispositivo, algo que no ofrecen las implementaciones genéricas de torchvision.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado con COCO/VOC, hereda los sesgos de dichos datasets.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en segmentación, el riesgo es de etiquetado erróneo en clases poco representadas o en escenas fuera de la distribución de COCO/VOC.
- Limitaciones de contexto o idioma: no aplica (modelo de visión); la resolución de entrada está fijada en 224x224 para los artefactos preexportados, lo que limita el detalle de las máscaras.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin endoso; revisar los términos de los pesos originales de COCO/VOC si se redistribuyen.
- Caveats para producción: las métricas de rendimiento publicadas corresponden a dispositivos concretos y versiones de SDK (QAIRT 2.51, ONNX Runtime 1.30.0); el rendimiento puede variar con otras configuraciones. La cuantización w8a8 puede degradar la precisión de segmentación respecto a float, aunque no se publican datos de mIoU para cuantificarlo. El modelo está orientado a NPU de Qualcomm; en otras plataformas el rendimiento no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/FCN-ResNet50
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/fcn_resnet50
- Repositorio Qualcomm AI Hub Models (FCN-ResNet50): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/fcn_resnet50
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/segmentation/fcn.py
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de FCN (arXiv:1411.4038): https://arxiv.org/abs/1411.4038
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
