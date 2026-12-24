# qualcomm/MaskRCNN

## Resumen

MaskRCNN es la implementación de Mask R-CNN optimizada por Qualcomm para su despliegue en dispositivos con chipsets Snapdragon, Dragonwing y plataformas de automoción de la compañía. Parte del checkpoint Mask R-CNN ResNet-50 FPN V2 de `torchvision` (paper original arXiv:1703.06870) y lo distribuye como artefactos preexportados en ONNX y QNN_DLC listos para ejecutarse en la NPU de Qualcomm.

La tarea es segmentación de instancias: detectar objetos en una imagen y generar una máscara de segmentación por instancia. El modelo procesa entradas de 800x800 píxeles, tiene 46,4 millones de parámetros, 177 MB en float y 91 clases de salida.

Su relevancia radica en que no es un modelo nuevo de investigación, sino un artefacto de despliegue: Qualcomm lo compila, perfila y evalúa con Qualcomm AI Hub Workbench, ofreciendo tiempos de inferencia medidos sobre hardware concreto (entre 31,8 ms y 122,2 ms según chipset y runtime). Es útil para quien necesite visión por computador en el borde con aceleración NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mask R-CNN (ResNet-50 FPN V2, con cabezas de clasificación, regresión de cajas y máscaras) |
| Parametros totales | 46,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 800x800 píxeles) |
| Tipos de cuantizacion | no disponible en la información proporcionada (los artefactos publicados son float: ONNX float y QNN_DLC float) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (float), QNN_DLC (float); exportación personalizada mediante la librería Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

Mask R-CNN extiende Faster R-CNN añadiendo una rama que predice máscaras de segmentación en paralelo a la rama de reconocimiento de cajas delimitadoras. La implementación de referencia es la de `pytorch/vision`, con backbone ResNet-50 y Feature Pyramid Network (variante FPN V2). La salida cubre 91 clases.

Qualcomm no entrena el modelo: toma el checkpoint público de `torchvision`, lo exporta y lo compila para sus runtimes y NPUs. No se documentan en la información disponible datos de entrenamiento propios, número de tokens, composición del dataset ni etapas de RLHF/DPO, que no aplican a este tipo de modelo. La innovación aportada por este repositorio es exclusivamente de despliegue: artefactos preexportados para ONNX Runtime 1.30.0 y QAIRT 2.51, y la posibilidad de reexportar con pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo mediante la librería `qai_hub_models` (v0.70.0).

## Capacidades

- Detección de objetos con cajas delimitadoras.
- Segmentación de instancias con máscara de alta calidad por cada objeto detectado.
- Clasificación en 91 categorías de salida.
- Procesamiento de imágenes de 800x800 píxeles como entrada.
- Ejecución acelerada en NPU de Qualcomm (el "Primary Compute Unit" reportado en todas las mediciones es NPU).
- Exportación con formas de entrada personalizadas y checkpoints ajustados mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Segmentación de instancias en aplicaciones móviles Android: el modelo está etiquetado para Android y compilado para Snapdragon, con tiempos de inferencia de 31,8 ms en Snapdragon 8 Elite Extreme Gen 6 y 54,6 ms en Snapdragon 8 Elite For Galaxy Mobile, lo que permite procesar vídeo en tiempo real en el dispositivo sin enviar imágenes a la nube.
- Visión en automoción: los artefactos QNN_DLC incluyen perfiles para SA8650P, SA8255P y SA8295P (112-122 ms), plataformas de cabina y ADAS donde la segmentación de objetos puede alimentar funciones de asistencia.
- Robótica e IoT industrial: sobre Dragonwing IQ-8275, IQ-9075 o QCS8550 la inferencia ronda los 89-118 ms con consumo de memoria de 57-486 MB, adecuado para inspección visual en cámaras fijas.
- Segmentación asistida en edición de imagen: generar máscaras por instancia para recorte o retoque automático en aplicaciones de escritorio con Snapdragon X Elite o X2 Elite (83,4 ms y 40,5 ms respectivamente).
- Investigación y prototipado: usar el ONNX float universal como línea base reproducible de Mask R-CNN ResNet-50 FPN V2 antes de probar variantes ajustadas.
- Ajuste fino y reexportación: partir del checkpoint de `torchvision`, reentrenar con un dataset propio de clases y reexportar con `qai_hub_models` para el chipset objetivo, manteniendo el flujo de compilación y perfilado de Qualcomm AI Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mAP, COCO, etc.) en la información disponible. Los datos publicados son de rendimiento de inferencia y memoria por chipset y runtime. Extracto representativo de la tabla del autor:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|
| ONNX float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 31,839 | 105 - 1535 | NPU |
| ONNX float | Snapdragon X2 Elite | 40,541 | 264 - 264 | NPU |
| ONNX float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 41,015 | 110 - 1337 | NPU |
| ONNX float | Snapdragon 8 Elite For Galaxy Mobile | 54,56 | 134 - 1508 | NPU |
| ONNX float | Snapdragon X Elite | 83,389 | 263 - 263 | NPU |
| ONNX float | Dragonwing QCS8550 (Proxy) | 88,582 | 110 - 185 | NPU |
| ONNX float | Dragonwing IQ-9075 | 114,149 | 134 - 145 | NPU |
| ONNX float | Snapdragon 8 Gen 1 Mobile | 114,556 | 139 - 2959 | NPU |
| QNN_DLC float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 33,846 | 0 - 1450 | NPU |
| QNN_DLC float | Dragonwing IQ-8275 | 107,729 | 0 - 58 | NPU |
| QNN_DLC float | SA8650P | 122,238 | 1 - 1758 | NPU |

Las métricas corresponden al subgrafo `proposal_generator` según la información disponible.

## Requisitos de hardware

- Memoria pico reportada por Qualcomm: entre 0 y 2959 MB según chipset y runtime (por ejemplo, 58 MB en Dragonwing IQ-8275 con QNN_DLC y 2593 MB en Snapdragon 8 Gen 1 con QNN_DLC).
- Peso del modelo en float: 177 MB.
- GPU recomendadas: no aplica; el objetivo son NPUs de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, SA8650P, SA8255P, SA8295P).
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no disponible en la información proporcionada; los artefactos están orientados a NPU de Qualcomm.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC con QAIRT 2.51, o exportación personalizada con la librería Qualcomm AI Hub Models v0.70.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: 31,8-122,2 ms por inferencia según chipset y runtime (tabla anterior).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MaskRCNN (Qualcomm, este) | 46,4 M | Imagen 800x800 | BSD-3-Clause | ONNX y QNN_DLC para NPU Qualcomm |
| Mask R-CNN ResNet-50 FPN V2 (`torchvision`) | ~44 M (checkpoint de referencia) | Imagen variable | BSD-3-Clause | Pesos PyTorch en `torchvision` |
| Mask R-CNN original (Facebook AI Research, 2017) | ~44 M (ResNet-50) | Imagen variable | BSD-3-Clause (implementación) | Detectron2 |

No se dispone de datos comparativos de precisión (mAP) en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- El modelo es una exportación de `torchvision`, no un entrenamiento nuevo: hereda los sesgos y errores del checkpoint público original.
- Riesgo de alucinación en el sentido de falsos positivos en detección y máscaras imprecisas en objetos ocluidos o de pequeño tamaño; no se publican métricas de calidad que permitan acotarlo.
- El tamaño de entrada está fijado en 800x800 píxeles en los artefactos exportados; para otras resoluciones hay que reexportar con la librería.
- Solo se publican artefactos en precisión float; no hay versiones cuantizadas en la información disponible, lo que limita la reducción de memoria pico.
- Las cifras de rendimiento son por subgrafo (`proposal_generator`), no necesariamente la latencia extremo a extremo del pipeline completo.
- Licencia BSD-3-Clause: uso comercial permitido con atribución y sin aval del autor; revisar las condiciones de las dependencias de `torchvision` y QAIRT.
- Las capacidades quedan restringidas a visión por computador; no hay soporte de texto, herramientas ni agentes.
- La información disponible está truncada en la tabla de rendimiento (última fila incompleta).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MaskRCNN
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/maskrcnn
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Librería Qualcomm AI Hub Models (v0.70.0, MaskRCNN): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/maskrcnn
- Implementación de referencia `torchvision`: https://github.com/pytorch/vision
- Paper Mask R-CNN: https://arxiv.org/abs/1703.06870
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/maskrcnn/releases/v0.70.0/maskrcnn-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/maskrcnn/releases/v0.70.0/maskrcnn-qnn_dlc-float.zip
- Imagen de demostración: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/maskrcnn/web-assets/model_demo.png
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Qualcomm (web corporativa): https://www.qualcomm.com/
