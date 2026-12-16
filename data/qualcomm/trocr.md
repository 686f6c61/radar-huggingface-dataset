# qualcomm/TrOCR

## Resumen

TrOCR es un modelo de reconocimiento óptico de caracteres (OCR) de extremo a extremo que combina un encoder de visión tipo transformer con un decoder de texto a nivel de wordpiece. Esta ficha corresponde a la variante publicada por Qualcomm, derivada del checkpoint `microsoft/trocr-small-handwritten`, y optimizada para su despliegue en dispositivos con aceleración NPU de Qualcomm (Snapdragon, Dragonwing y plataformas QCS/SA). El modelo resuelve la transcripción de texto presente en imágenes, incluyendo escritura manuscrita, sin necesidad de segmentación previa de líneas ni de motores OCR clásicos.

La relevancia de esta versión radica en que Qualcomm distribuye artefactos ya exportados en formatos ONNX, QNN_DLC y TFLITE, listos para ejecutarse en la NPU de sus chipsets con latencias de inferencia del decoder en torno a 1-2 ms. El repositorio ocupa 16,7 GB e incluye los ficheros pre-exportados para distintos runtimes. La arquitectura es un transformer encoder-decoder con 23,0M parámetros en el encoder y 38,3M en el decoder (61,3M en total), con resolución de entrada de 320x320 píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ViT encoder + decoder de texto wordpiece) |
| Parametros totales | 61,3M (encoder 23,0M + decoder 38,3M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float (los artefactos publicados son de precisión float) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch; artefactos exportados en ONNX, QNN_DLC y TFLITE |
| Resolucion de entrada | 320x320 |
| Tamano del checkpoint | Decoder 146 MB (float), encoder 87,8 MB (float) |
| Checkpoint base | microsoft/trocr-small-handwritten |

## Arquitectura y entrenamiento

TrOCR sigue un esquema encoder-decoder de transformer. El encoder procesa la imagen (resolución 320x320) y extrae representaciones visuales; el decoder genera la secuencia de texto a nivel de wordpiece de forma autorregresiva. Este diseño end-to-end elimina la necesidad de detectar y segmentar líneas de texto antes del reconocimiento, a diferencia de los pipelines OCR tradicionales.

La versión de Qualcomm es una exportación optimizada del checkpoint `microsoft/trocr-small-handwritten`, orientada a la compilación y ejecución en NPU mediante Qualcomm AI Hub Workbench. Los detalles concretos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación destacable de esta variante es la disponibilidad de artefactos pre-exportados para ONNX Runtime, QNN_DLC y TFLITE, con métricas de rendimiento medidas en hardware Qualcomm real.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text) de extremo a extremo.
- Reconocimiento de escritura manuscrita, dado que el checkpoint base es `trocr-small-handwritten`.
- Generación de texto a nivel de wordpiece a partir de la imagen de entrada.
- Ejecución acelerada en NPU de chipsets Qualcomm (Snapdragon, Dragonwing, QCS, SA).
- Exportación con configuraciones personalizadas (pesos fine-tuned, formas de entrada personalizadas) mediante la librería Qualcomm AI Hub Models.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingüe explícito.

## Casos de uso

- Digitalización de formularios manuscritos en dispositivos móviles: el modelo transcribe campos escritos a mano directamente en el terminal, aprovechando la NPU del Snapdragon con latencias de decoder de 1-2 ms.
- Escaneo de documentos en aplicaciones Android: integración mediante ONNX Runtime o TFLITE para convertir fotografías de documentos en texto editable sin conexión a la nube.
- Procesamiento de notas y libretas en tiempo real: la baja latencia (1,288 ms en Snapdragon 8 Elite Gen 5 con ONNX) permite transcripción casi instantánea en flujos de cámara.
- Automatización de archivo en dispositivos de borde: digitalización de registros manuscritos en equipos industriales con Dragonwing IQ-8275 o QCS8550 sin depender de servidores.
- Sistemas embebidos en automoción: plataformas SA8650P y SA8295P pueden ejecutar el modelo para leer texto en cabina o en documentación de mantenimiento.
- Pipelines de OCR en edge computing: uso de los artefactos QNN_DLC para desplegar reconocimiento de texto en dispositivos con NPU Qualcomm dentro de flujos de captura y clasificación documental.
- Fine-tuning y exportación a medida: equipos que necesiten reconocer tipografías o manuscritos específicos pueden reentrenar el checkpoint y reexportarlo con Qualcomm AI Hub Models para su chipset objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de rendimiento de inferencia del decoder por runtime y chipset:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Gen 6 Mobile | 1,16 | 2 - 111 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 1,288 | 3 - 180 | NPU |
| ONNX | Snapdragon 8 Elite For Galaxy | 1,242 | 0 - 193 | NPU |
| ONNX | Snapdragon X2 Elite | 1,31 | 7 - 7 | NPU |
| ONNX | Snapdragon X Elite | 1,985 | 68 - 68 | NPU |
| ONNX | Snapdragon 8 Gen 3 Mobile | 1,479 | 0 - 283 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | 2,35 | 3 - 226 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 6 Mobile | 1,262 | 0 - 106 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy | 1,252 | 0 - 175 | NPU |
| QNN_DLC | Snapdragon X2 Elite | 1,66 | 1 - 1 | NPU |
| QNN_DLC | Snapdragon X Elite | 2,185 | 1 - 1 | NPU |
| QNN_DLC | Snapdragon 8 Gen 3 Mobile | 1,466 | 0 - 280 | NPU |
| QNN_DLC | Qualcomm SA8650P | 2,801 | 1 - 105 | NPU |
| QNN_DLC | Qualcomm SA8255P | 2,801 | 1 - 105 | NPU |
| QNN_DLC | Qualcomm SA8295P | 2,526 | 0 - 43 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy | 1,264 | 0 - 175 | NPU |

Las métricas corresponden al decoder; la información proporcionada no incluye tiempos del encoder ni métricas de precisión del reconocimiento.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint base en float ocupa aproximadamente 234 MB (encoder 87,8 MB + decoder 146 MB); la memoria pico medida en dispositivo varía entre 0 y 283 MB según chipset y runtime.
- GPU recomendadas: no aplica GPU de escritorio; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite; Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450; SA8650P, SA8255P, SA8295P).
- Cabe en hardware de consumo: sí, en dispositivos móviles y portátiles con Snapdragon; no se documenta ejecución en GPU consumer (RTX 4090, etc.) dentro de la información disponible.
- Opciones de despliegue: ONNX Runtime 1.30.0 (con QAIRT 2.51), QNN_DLC (QAIRT 2.51) y TFLITE (QAIRT 2.51); exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput: inferencia del decoder entre 1,16 ms y 2,801 ms según runtime y chipset; memoria pico entre 0 y 283 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qualcomm/TrOCR | 61,3M (23,0M encoder + 38,3M decoder) | No disponible | MIT | Hugging Face, artefactos ONNX/QNN_DLC/TFLITE | Optimizado para NPU Qualcomm |
| microsoft/trocr-small-handwritten | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face | Checkpoint base del que deriva esta versión |
| Otros modelos OCR (no disponibles) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La información proporcionada no incluye datos de benchmarks de precisión ni de otros modelos comparables, por lo que la comparativa se limita a los datos estructurales disponibles.

## Limitaciones y advertencias

- El modelo está especializado en reconocimiento de texto manuscrito (checkpoint base `trocr-small-handwritten`); su rendimiento en texto impreso u otras tipografías no está documentado en la información disponible.
- Los idiomas soportados no están especificados; no se garantiza cobertura multilingüe.
- La longitud de contexto del decoder no está disponible, lo que limita estimar la longitud máxima de texto transcribible por imagen.
- Riesgo de alucinación en la transcripción: como modelo generativo a nivel de wordpiece, puede producir texto plausible no presente en la imagen; no se documentan métricas de precisión (CER/WER) para cuantificar este riesgo.
- Los artefactos publicados son de precisión float; no se documentan variantes cuantizadas (INT8, etc.) en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Microsoft del que deriva.
- El despliegue está orientado a hardware Qualcomm; la ejecución en otras plataformas requeriría exportación adicional no documentada en la información disponible.
- El tamaño del repositorio (16,7 GB) puede ser un inconveniente para entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/TrOCR
- Checkpoint base: https://huggingface.co/microsoft/trocr-small-handwritten
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/trocr
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/trocr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv): https://arxiv.org/abs/2109.10282
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/trocr/releases/v0.69.0/trocr-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/trocr/releases/v0.69.0/trocr-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/trocr/releases/v0.69.0/trocr-tflite-float.zip
