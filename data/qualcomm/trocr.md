# qualcomm/TrOCR

## Resumen

TrOCR es un modelo de reconocimiento óptico de caracteres (OCR) de extremo a extremo que combina un codificador de imágenes basado en transformer con un decodificador de texto a nivel de wordpiece. Qualcomm publica en este repositorio una exportación optimizada de la variante `trocr-small-handwritten` de Microsoft, compilada y perfilada con Qualcomm AI Hub Workbench para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing.

El modelo resuelve el problema de transcribir texto manuscrito o impreso contenido en una imagen a texto plano, sin necesidad de pipelines OCR clásicos con segmentación de líneas o caracteres. Su relevancia radica en que ofrece archivos pre-exportados en ONNX, QNN_DLC y TFLITE listos para ejecutarse en la NPU de dispositivos Qualcomm, con tiempos de inferencia del decodificador inferiores a 3 ms en la mayoría de chipsets listados.

La arquitectura es un encoder-decoder transformer con 23,0 M de parámetros en el codificador y 38,3 M en el decodificador (61,3 M en total), con resolución de entrada de 320x320 píxeles y pesos en precisión float. El repositorio ocupa 16,7 GB e incluye los artefactos de exportación para distintos runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (ViT + transformer de texto) |
| Parametros totales | 61,3 M (23,0 M codificador + 38,3 M decodificador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | float (los artefactos publicados son float; no se listan variantes cuantizadas) |
| Idiomas soportados | No disponible (el checkpoint base es `trocr-small-handwritten`, orientado a texto en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |
| Resolucion de entrada | 320x320 |
| Tamano en disco (float) | 87,8 MB codificador + 146 MB decodificador |
| Pipeline | image-to-text |

## Arquitectura y entrenamiento

TrOCR sigue un esquema encoder-decoder de extremo a extremo: un codificador de imágenes tipo Vision Transformer procesa la imagen de entrada (320x320) y un decodificador transformer autoregresivo genera la secuencia de wordpieces correspondiente al texto reconocido. Esta variante concreta parte del checkpoint `trocr-small-handwritten` de Microsoft, por lo que hereda su entrenamiento en texto manuscrito.

Qualcomm no aporta en esta ficha detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo original de Microsoft (referenciado en el paper arXiv:2109.10282). La contribución de Qualcomm es la exportación, compilación y perfilado del modelo para NPUs de sus chipsets mediante Qualcomm AI Hub Workbench, con artefactos listos para ONNX Runtime, QNN y TFLite.

## Capacidades

- Reconocimiento de texto manuscrito e impreso en imágenes (image-to-text).
- Generación de texto a nivel de wordpiece a partir de la representación visual.
- Ejecución en NPU de dispositivos Qualcomm (Snapdragon 8 Gen 1, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, QCS8550, QCS8450, SA8650P, SA8255P, SA8295P, entre otros).
- Exportación personalizable con pesos ajustados, formas de entrada propias y configuraciones de dispositivo/runtime mediante la librería `ai-hub-models`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Digitalización de notas manuscritas en aplicaciones móviles: el modelo se ejecuta en la NPU del teléfono con tiempos de decodificador de 1,2-2,4 ms, lo que permite transcribir capturas de cuadernos o pizarras sin enviar imágenes a la nube.
- Procesamiento de formularios y documentos en dispositivos de borde: con entrada de 320x320 y artefactos TFLITE/ONNX, se puede integrar en escáneres portátiles o terminales industriales para extraer campos de texto.
- Automatización de archivo documental en hardware Snapdragon: la exportación QNN_DLC permite desplegar en equipos con Dragonwing IQ-8275 o QCS8550 para clasificación y transcripción local de documentos.
- Sistemas de accesibilidad en movilidad: lectura en voz alta de texto manuscrito capturado por cámara, aprovechando la baja latencia del decodificador (1,16-2,8 ms según chipset y runtime).
- Reconocimiento de etiquetas y rótulos en logística: integración en dispositivos de mano con Snapdragon para leer códigos y anotaciones manuscritas en almacenes.
- Pipelines de OCR en vehículo o automoción: los chipsets SA8650P, SA8255P y SA8295P listados permiten ejecutar el modelo en cabina para leer documentos o notas del conductor.
- Fine-tuning y exportación a medida: equipos que necesiten adaptar el reconocimiento a una caligrafía o dominio concreto pueden partir del checkpoint y reexportar con la librería de Qualcomm AI Hub Models.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (como tasas de error de caracteres o palabras) en la información disponible. La model card sí incluye métricas de latencia y memoria por chipset y runtime. Extracto representativo del decodificador:

| Runtime | Chipset | Tiempo de inferencia (ms) | Rango de memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Gen 6 Mobile | 1,16 | 2 - 111 | NPU |
| ONNX | Snapdragon 8 Elite For Galaxy Mobile | 1,242 | 0 - 193 | NPU |
| ONNX | Snapdragon X Elite | 1,985 | 68 - 68 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | 2,35 | 3 - 226 | NPU |
| QNN_DLC | Snapdragon 8 Elite For Galaxy Mobile | 1,236 | 0 - 190 | NPU |
| QNN_DLC | Snapdragon X Elite | 2,185 | 1 - 1 | NPU |
| QNN_DLC | Qualcomm SA8650P | 2,801 | 1 - 105 | NPU |
| TFLITE | Snapdragon 8 Elite For Galaxy Mobile | 1,266 | 0 - 193 | NPU |
| TFLITE | Snapdragon 8 Gen 1 Mobile | 2,313 | 0 - 225 | NPU |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los pesos en float suman aproximadamente 234 MB (87,8 MB codificador + 146 MB decodificador); la memoria pico medida en NPU oscila entre 1 MB y 226 MB según chipset y runtime.
- GPU recomendadas: no se documentan GPU de escritorio; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, SA8650P, SA8255P, SA8295P).
- Cabe en hardware de consumo: sí, en dispositivos móviles y portátiles con Snapdragon; no se aportan datos para GPU consumer tipo RTX.
- Opciones de despliegue: ONNX Runtime (ONNX Runtime 1.30.0 con QAIRT 2.51), QNN_DLC (QAIRT 2.51), TFLITE (QAIRT 2.51), y exportación personalizada con la librería `ai-hub-models`.
- Latencia y throughput: decodificador entre 1,16 ms y 2,801 ms según chipset y runtime; no se proporciona throughput del codificador ni de la secuencia completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qualcomm/TrOCR | 61,3 M (23,0 M + 38,3 M) | No disponible | OCR encoder-decoder optimizado para NPU Qualcomm | MIT | Hugging Face + artefactos ONNX/QNN/TFLITE |
| microsoft/trocr-small-handwritten | No disponible en la información | No disponible | OCR encoder-decoder original | No disponible en la información | Hugging Face |
| Otros modelos OCR de la familia TrOCR (base/large) | No disponible en la información | No disponible | OCR encoder-decoder | No disponible en la información | Hugging Face |

La información disponible solo permite comparar con el checkpoint original de Microsoft del que deriva; no se aportan datos de parámetros, contexto ni licencia de las otras variantes de TrOCR.

## Limitaciones y advertencias

- El checkpoint base es `trocr-small-handwritten`; el rendimiento en texto impreso, otras caligrafías o idiomas distintos del inglés no está documentado en esta ficha.
- No se publican métricas de calidad (CER/WER) en la información disponible, por lo que no se puede evaluar la precisión esperada sin pruebas propias.
- La resolución de entrada está fijada en 320x320; textos muy pequeños o imágenes de alta resolución pueden requerir preprocesado.
- Los artefactos publicados son en precisión float; no se listan variantes cuantizadas, lo que limita el ahorro de memoria en dispositivos muy restringidos.
- La licencia MIT del repositorio de Qualcomm aplica a los artefactos publicados; conviene verificar la licencia del checkpoint original de Microsoft antes de uso comercial.
- El modelo está orientado a NPU Qualcomm; su despliegue en GPU o CPU genéricas no está perfilado en la información disponible.
- Riesgo de alucinación en la generación de texto: como modelo generativo autoregresivo, puede producir transcripciones incorrectas en imágenes de baja calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/TrOCR
- Checkpoint base de Microsoft: https://huggingface.co/microsoft/trocr-small-handwritten
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/trocr
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/trocr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de TrOCR (arXiv:2109.10282): https://arxiv.org/abs/2109.10282
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/trocr/releases/v0.70.0/trocr-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/trocr/releases/v0.70.0/trocr-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/trocr/releases/v0.70.0/trocr-tflite-float.zip
