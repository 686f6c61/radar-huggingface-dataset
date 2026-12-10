# qualcomm/Detectron2-Detection

## Resumen

Detectron2-Detection es un modelo de detección de objetos basado en Faster R-CNN con backbone ResNet-50 (checkpoint `faster_rcnn_R_50_C4_1x`), entrenado originalmente sobre el dataset COCO y reexportado por Qualcomm para su despliegue optimizado en dispositivos con aceleración NPU. No es un modelo nuevo entrenado por Qualcomm, sino una versión compilada y cuantizada del modelo de referencia de la librería Detectron2 de Meta AI (FAIR), publicada dentro del catálogo Qualcomm AI Hub Models.

El modelo resuelve la tarea clásica de detección de objetos con cajas delimitadoras y etiquetas de clase sobre 80 categorías de COCO. Su relevancia radica en que Qualcomm distribuye artefactos listos para producción en múltiples runtimes (ONNX, QNN_DLC, TFLite) y precisiones (float, w8a16, w8a8), lo que permite ejecutar la inferencia en la NPU de SoCs Snapdragon y Dragonwing en lugar de en CPU o GPU, con latencias del orden de decenas de milisegundos.

Con 33,8 millones de parámetros y 129 MB en precisión float, es un modelo compacto pensado para visión embebida: móviles, cámaras inteligentes, vehículos industriales y dispositivos IoT con SoC Qualcomm. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Faster R-CNN con backbone ResNet-50 (C4), dos etapas con proposal generator (RPN) y cabecera de detección |
| Parametros totales | 33,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 800x800) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos preexportados); pesos PyTorch originales vía Detectron2 |
| Resolucion de entrada | 800x800 |
| Tamano del modelo (float) | 129 MB |
| Dataset de entrenamiento | COCO (80 clases) |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

Detectron2-Detection emplea la arquitectura Faster R-CNN de dos etapas. La primera etapa es una Region Proposal Network (RPN) que genera propuestas de regiones candidatas; la segunda etapa clasifica y refina las cajas sobre las propuestas. El backbone es ResNet-50 en la variante C4, que extrae el mapa de características de la imagen de entrada a 800x800 píxeles. El checkpoint de referencia es `faster_rcnn_R_50_C4_1x`, el esquema de entrenamiento estándar de 1x (unas 12 épocas sobre COCO train2017) de la implementación original de Detectron2 de Meta AI.

Qualcomm no ha reentrenado el modelo: ha tomado los pesos originales y los ha compilado y cuantizado con Qualcomm AI Hub Workbench para distintos runtimes y precisiones. La cuantización w8a8 aplica pesos y activaciones en 8 bits, mientras que w8a16 mantiene las activaciones en 16 bits. No se documentan en la información disponible detalles sobre RLHF, DPO ni innovaciones arquitectónicas propias; el valor añadido está en el proceso de exportación y optimización para NPU.

## Capacidades

- Detección de objetos con cajas delimitadoras y etiquetas de clase sobre las 80 categorías de COCO (persona, vehículo, animal, mobiliario, utensilios, etc.).
- Inferencia acelerada en NPU de SoCs Qualcomm Snapdragon y Dragonwing mediante QNN, ONNX Runtime o TFLite.
- Ejecución en precisión float, w8a16 y w8a8, con artefactos preexportados para cada combinación.
- Exportación personalizada de pesos, formas de entrada y configuraciones de dispositivo mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola pasada.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Vigilancia y videovigilancia en dispositivos edge: el modelo puede procesar fotogramas de cámara IP en la NPU de un SoC Snapdragon, detectando personas y vehículos con latencias de decenas de milisegundos sin enviar vídeo a la nube.
- Automoción y sistemas ADAS de bajo coste: detección de peatones, vehículos y señales en tiempo real sobre plataformas Dragonwing QCS8550 o IQ-8275, aprovechando la cuantización w8a8 para reducir el consumo energético.
- Robótica industrial y logística: localización de objetos en cintas transportadoras o almacenes mediante cámaras conectadas a módulos Dragonwing IQ-9075, con la RPN ejecutándose en NPU a unos 45 ms por propuesta.
- Aplicaciones móviles de realidad aumentada: detección de objetos del entorno en tiempo real en smartphones con Snapdragon 8 Elite, donde el modelo float corre en torno a 11-18 ms por el proposal generator.
- Análisis de imágenes en drones y cámaras IoT: procesamiento a bordo de fotogramas para conteo de personas, inventario agrícola o inspección de infraestructuras, sin depender de conectividad.
- Preprocesado en pipelines de visión por computador: uso del modelo como extractor de regiones de interés antes de un clasificador o un modelo de segmentación, aprovechando la salida de la RPN y las cajas de la cabecera de detección.
- Prototipado rápido en Qualcomm AI Hub: validación de latencia y memoria en dispositivos reales antes de invertir en un modelo propio, gracias a los artefactos preexportados y al Workbench alojado.

## Benchmarks y rendimiento

Los datos publicados corresponden únicamente al submodelo `proposal_generator` (RPN) en runtime ONNX sobre distintos SoCs. No se han publicado resultados de benchmarks estándar de detección (mAP en COCO, por ejemplo) en la información disponible.

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 11,231 | 33 - 560 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | float | 14,29 | 33 - 536 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 13,635 | 28 - 540 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | float | 17,938 | 27 - 536 | NPU |
| Snapdragon X2 Elite | float | 15,207 | 74 - 74 | NPU |
| Snapdragon X Elite | float | 29,773 | 72 - 72 | NPU |
| Snapdragon 8 Gen 3 Mobile | float | 21,884 | 1 - 577 | NPU |
| Snapdragon 8 Gen 1 Mobile | float | 45,266 | 2 - 572 | NPU |
| Dragonwing IQ-8275 | float | 47,702 | 23 - 35 | NPU |
| Dragonwing QCS8550 (Proxy) | float | 29,95 | 11 - 394 | NPU |
| QCS8450 | float | 45,266 | 2 - 572 | NPU |
| Dragonwing IQ-9075 | float | 45,632 | 25 - 36 | NPU |
| Dragonwing IQ-X7181 | float | 29,773 | 72 - 72 | NPU |
| Dragonwing Q-8750 | float | 17,938 | 27 - 536 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a16 | 9,447 | 12 - 456 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | w8a16 | 13,636 | 13 - 442 | NPU |
| Snapdragon X2 Elite | w8a16 | 9,107 | 37 - no disponible | NPU |

La cuantización w8a16 reduce el tiempo de inferencia del proposal generator entre un 30 % y un 40 % respecto a float en los SoCs comparables. No se dispone de datos de latencia para la cabecera de detección ni del pipeline completo en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo está pensado para NPU integrada en SoC. En float ocupa 129 MB de pesos; en w8a8 se reduce aproximadamente a un cuarto.
- GPU recomendadas: no aplica; Qualcomm distribuye artefactos para NPU de Snapdragon y Dragonwing, no para GPU NVIDIA o AMD.
- Cabe en consumer GPU: el modelo es lo bastante pequeño (33,8 M parámetros) para ejecutarse en cualquier GPU consumer moderna vía PyTorch/Detectron2, pero esa no es la ruta soportada oficialmente por Qualcomm.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm QNN (QAIRT 2.51), TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput: el proposal generator corre entre 9 y 48 ms según SoC y precisión (ver tabla de benchmarks); el pipeline completo añade la cabecera de detección, cuyo tiempo no se detalla en la información disponible.
- Memoria pico: entre 1 y 577 MB según dispositivo y precisión, con variaciones notables entre SoCs.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detectron2-Detection (Qualcomm) | 33,8 M | 800x800 | Detección COCO, 80 clases | Apache 2.0 | Hugging Face, Qualcomm AI Hub |
| YOLOv8n | ~3,2 M | 640x640 | Detección COCO, 80 clases | AGPL-3.0 | Ultralytics, ampliamente desplegado |
| YOLOv8s | ~11,2 M | 640x640 | Detección COCO, 80 clases | AGPL-3.0 | Ultralytics |
| Faster R-CNN ResNet-50 (original) | ~41,5 M | 800x800 | Detección COCO, 80 clases | Apache 2.0 (Detectron2) | GitHub FAIR |

No se dispone de valores de mAP comparativos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad. Detectron2-Detection destaca frente a YOLOv8 por su licencia Apache 2.0 (YOLOv8 usa AGPL-3.0, restrictiva para uso comercial cerrado) y por los artefactos precompilados para NPU Qualcomm, pero es más pesado y lento que las variantes nano y small de YOLO.

## Limitaciones y advertencias

- Modelo de dos etapas: más lento y con mayor consumo de memoria que detectores de una etapa como YOLO, lo que puede ser limitante en dispositivos de gama baja.
- Entrenado exclusivamente sobre COCO: el rendimiento fuera de las 80 clases de COCO (objetos médicos, industriales específicos, texto en imágenes) será pobre sin fine-tuning.
- La cuantización w8a8 puede degradar la precisión de detección respecto a float; Qualcomm no publica en la información disponible métricas de mAP para las versiones cuantizadas.
- Dependencia del ecosistema Qualcomm: los artefactos QNN_DLC solo se ejecutan en SoCs Qualcomm con QAIRT; el soporte en otros hardwares requiere reexportación.
- Riesgo de sesgos heredados del dataset COCO: infrarrepresentación de ciertas demografías, contextos geográficos y condiciones de iluminación.
- Riesgo de alucinación en el sentido de falsos positivos y cajas mal localizadas en escenas con oclusión, objetos pequeños o imágenes de baja resolución.
- No procesa lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de las dependencias (Detectron2, PyTorch, QAIRT) y de los datasets originales.
- El repositorio tiene muy pocas descargas (27) y un solo like en el momento de la consulta, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Detectron2-Detection
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/detectron2_detection
- Repositorio AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/detectron2_detection
- Workbench de Qualcomm AI Hub: https://workbench.aihub.qualcomm.com
- Implementación original de Detectron2 (Meta AI): https://github.com/facebookresearch/detectron2/
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Qualcomm (Wikipedia): https://en.wikipedia.org/wiki/Qualcomm
