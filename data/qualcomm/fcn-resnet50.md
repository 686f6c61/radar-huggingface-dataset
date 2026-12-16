# qualcomm/FCN-ResNet50

## Resumen

FCN-ResNet50 es un modelo de segmentación semántica de imágenes publicado por Qualcomm en formato pre-exportado y optimizado para ejecutarse en dispositivos con hardware Qualcomm (Snapdragon, Dragonwing). Se basa en la implementación de FCN-ResNet50 de `torchvision`, con un backbone ResNet50 y una cabeza totalmente convolucional, y está entrenado sobre el checkpoint COCO_WITH_VOC_LABELS_V1 para segmentar 21 clases del conjunto COCO/VOC.

El modelo no es un modelo de lenguaje ni un modelo generativo: es un modelo de visión por computador clásico (CNN) con 33 millones de parámetros que ocupa 126 MB en precisión float y 32,2 MB en cuantización w8a8. Su relevancia radica en que Qualcomm distribuye artefactos ya compilados (ONNX, QNN_DLC y TFLITE) con soporte para aceleración por NPU, lo que permite desplegar segmentación semántica en móviles, portátiles ARM y plataformas embebidas con latencias del orden de 6-100 ms según chipset y precisión.

La ficha se centra en el uso práctico del modelo en producción: qué artefactos descargar, en qué hardware se ha medido, qué licencia aplica (BSD-3-Clause) y qué limitaciones tiene al tratarse de un modelo de segmentación con resolución de entrada fija de 224x224 y 21 clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FCN (Fully Convolutional Network) con backbone ResNet50 |
| Parametros totales | 33,0 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 224x224) |
| Tipos de cuantizacion | float y w8a8 (cuantización de pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos pre-exportados); repo PyTorch de 12,2 GB |

## Arquitectura y entrenamiento

FCN-ResNet50 sigue el diseño de red totalmente convolucional para segmentación semántica descrito en el paper arXiv:1411.4038. El backbone es ResNet50, una CNN residual de 50 capas, sobre cuya salida se aplica una cabeza FCN que produce un mapa de segmentación con 21 clases de salida. La resolución de entrada es fija de 224x224 píxeles.

El checkpoint utilizado es COCO_WITH_VOC_LABELS_V1, la variante de `torchvision` entrenada para segmentación semántica con las etiquetas combinadas de COCO y VOC (21 clases). No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales por parte de Qualcomm. La contribución de Qualcomm no es el entrenamiento del modelo, sino la exportación y optimización para sus runtimes: los artefactos se compilan con Qualcomm AI Hub Workbench (QAIRT 2.51, ONNX Runtime 1.30.0) y se ejecutan principalmente sobre la NPU de los chipsets Snapdragon y Dragonwing.

## Capacidades

- Segmentación semántica de imágenes en 21 clases (etiquetas COCO/VOC) con resolución de entrada de 224x224.
- Inferencia acelerada en NPU de chipsets Qualcomm, con latencias medidas entre 6 y 106 ms según dispositivo y precisión.
- Ejecución en dos precisiones: float (mayor fidelidad) y w8a8 (menor huella de memoria y mayor velocidad).
- Compatibilidad con tres formatos de despliegue: ONNX, QNN_DLC y TFLITE.
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivo y runtime objetivo) mediante la librería Qualcomm AI Hub Models.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo: es exclusivamente un modelo de visión.

## Casos de uso

- Segmentación de escenas en aplicaciones móviles: el modelo puede clasificar píxeles en 21 categorías sobre imágenes de 224x224 directamente en la NPU de un Snapdragon 8 Gen 3 con una latencia de 9,7 ms en w8a8, lo que permite procesamiento en tiempo real en la cámara del dispositivo sin enviar datos a la nube.
- Preprocesado para pipelines de visión en robótica embebida: en plataformas Dragonwing (por ejemplo, IQ-8275 con 14 ms en w8a8), el modelo puede separar regiones de interés (suelo, obstáculos, personas) antes de ejecutar detectores o planificadores de movimiento.
- Segmentación de imágenes médicas o industriales como paso previo a clasificación: al producir una máscara por píxel con 21 clases, se puede usar como extractor de regiones para alimentar modelos posteriores de inspección de calidad o análisis.
- Prototipado rápido en portátiles ARM con Snapdragon X Elite: con 13,4 ms en w8a8 y 43,5 ms en float, es adecuado para demos de segmentación en local sin GPU dedicada.
- Automatización de recorte y edición de imagen en aplicaciones de escritorio o móviles: la máscara de 21 clases permite generar recortes por categoría (persona, vehículo, vegetación) de forma local y con bajo consumo.
- Evaluación comparativa de runtimes y cuantizaciones en hardware Qualcomm: al existir artefactos equivalentes en float y w8a8 para ONNX, QNN_DLC y TFLITE, el modelo sirve como referencia para medir el impacto de la cuantización y del backend en latencia y memoria pico.
- Segmentación en vehículos o cámaras de vigilancia con cómputo limitado: la variante w8a8 de 32,2 MB cabe en memoria de dispositivos con pocos recursos y ofrece latencias por debajo de 20 ms en varios chipsets de gama alta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, accuracy, etc.) en la información disponible. La model card solo proporciona métricas de rendimiento de inferencia (tiempo y memoria pico) por chipset y precisión:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 15,395 | 4 - 295 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 21,671 | 4 - 340 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 27,174 | 5 - 326 | NPU |
| Snapdragon X2 Elite | ONNX | float | 28,372 | 3 - 3 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 30,966 | 1 - 407 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 32,756 | 0 - 449 | NPU |
| Snapdragon X Elite | ONNX | float | 43,506 | 65 - 65 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 82,965 | 3 - 10 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 85,587 | 0 - 300 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 6,295 | 1 - 230 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 6,589 | 1 - 1 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a8 | 7,826 | 0 - 190 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 9,669 | 0 - 277 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 13,437 | 29 - 29 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a8 | 13,084 | 3 - 9 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 14,034 | 4 - 8 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 15,716 | 1 - 263 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 106,46 | 4 - 7 | NPU |

La cuantización w8a8 reduce la latencia entre 2,5 y 5 veces respecto a float en los chipsets comparados, y reduce el tamaño del modelo de 126 MB a 32,2 MB.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 126 MB en float y 32,2 MB en w8a8 para los pesos; la memoria pico medida en dispositivo oscila entre 1 MB y 449 MB según chipset y precisión.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, QCS8550, QCS6490, QCS8450, Q-8750, IQ-9075, IQ-X7181).
- Cabe en hardware de consumo: sí, en móviles y portátiles ARM con chipsets Snapdragon; no se proporcionan datos para GPU de consumo NVIDIA/AMD.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput: 6,3-106,5 ms por inferencia en w8a8 y 15,4-85,6 ms en float según chipset; no se proporciona throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FCN-ResNet50 (Qualcomm) | 33,0 M | 224x224 | 21 | BSD-3-Clause | ONNX, QNN_DLC, TFLITE |
| FCN-ResNet50 (torchvision) | 33,0 M | configurable | 21 | BSD-3-Clause | PyTorch |
| DeepLabV3-ResNet50 (torchvision) | no disponible en la información | configurable | 21 | BSD-3-Clause | PyTorch |
| LR-ASPP MobileNetV3 (torchvision) | no disponible en la información | configurable | 21 | BSD-3-Clause | PyTorch |

La información disponible solo permite comparar con la implementación original de `torchvision`, de la que este modelo es una exportación optimizada. No se dispone de datos de benchmarks de calidad para comparar mIoU con DeepLabV3 u otras alternativas de segmentación.

## Limitaciones y advertencias

- Resolución de entrada fija de 224x224: objetos pequeños o escenas de alta resolución pueden perder detalle al reescalarse.
- Solo 21 clases (etiquetas COCO/VOC): no cubre categorías fuera de ese conjunto y no admite segmentación de instancias ni de cosas no incluidas en el dataset.
- No se han publicado métricas de calidad (mIoU, precisión por clase) en la información disponible; no se puede evaluar su rendimiento de segmentación sin medirlo.
- El modelo está optimizado para hardware Qualcomm; en GPU de escritorio o CPU genéricas su rendimiento puede ser inferior al de otras implementaciones.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; conviene revisar las condiciones de los checkpoints originales de COCO/VOC y de `torchvision`.
- Al ser un modelo de visión clásico, no tiene capacidades de razonamiento, texto ni agentes; no debe usarse para tareas fuera de la segmentación semántica.
- El repositorio ocupa 12,2 GB, aunque los artefactos de despliegue individuales son mucho menores (126 MB en float, 32,2 MB en w8a8); conviene descargar solo el artefacto necesario.
- Los tiempos de inferencia publicados corresponden a mediciones en dispositivos concretos con versiones específicas de QAIRT y ONNX Runtime; pueden variar con otras versiones o condiciones térmicas.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/FCN-ResNet50
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/fcn_resnet50
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/fcn_resnet50
- Implementación original en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/segmentation/fcn.py
- Paper FCN (arXiv:1411.4038): https://arxiv.org/abs/1411.4038
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
