# qualcomm/TrOCR

## Resumen

TrOCR es un modelo de reconocimiento optico de caracteres (OCR) de extremo a extremo que combina un encoder de vision basado en transformer de imagenes con un decoder de texto autorregresivo. Esta ficha describe la version publicada por Qualcomm en Hugging Face (qualcomm/TrOCR), que no es un modelo entrenado desde cero por Qualcomm, sino una exportacion optimizada del checkpoint trocr-small-handwritten de Microsoft, preparada para ejecutarse en dispositivos con aceleracion NPU de Qualcomm (Snapdragon y Dragonwing).

El modelo resuelve la transcripcion de texto manuscrito e impreso en imagenes a texto plano, sustituyendo los pipelines clasicos de OCR (deteccion de regiones + reconocimiento por CNN/RNN + CTC) por un unico modelo secuencia-a-secuencia. La relevancia de esta version concreta reside en que Qualcomm la distribuye precompilada en formatos ONNX, QNN_DLC y TFLITE listos para desplegar en el SDK QAIRT 2.51, con latencias medidas en el rango de 1 a 3 ms por paso de decoder en NPU.

El modelo es pequeno: 23,0 M de parametros en el encoder y 38,3 M en el decoder, con una resolucion de entrada de 320x320. Esta pensado para inferencia en el borde (smartphones, portatiles ARM, plataformas automotrices e IoT), no para servidores de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de vision transformer (ViT) + decoder transformer autorregresivo (seq2seq) |
| Parametros totales | 61,3 M (23,0 M encoder + 38,3 M decoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (decoder con generacion token a token; limite de tokens de salida no especificado) |
| Tipos de cuantizacion | float (los assets publicados son float; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponible (entrenado sobre texto en ingles segun el checkpoint original de Microsoft) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (assets preexportados); checkpoint base PyTorch via ai-hub-models |
| Resolucion de entrada | 320x320 |
| Tamano en disco | 146 MB (decoder) + 87,8 MB (encoder) en float |
| Tamano del repo | 16,7 GB (incluye todos los assets y variantes) |

## Arquitectura y entrenamiento

La arquitectura sigue el diseno TrOCR original: un encoder ViT que procesa la imagen de entrada (320x320) y extrae una secuencia de representaciones, y un decoder transformer que genera la transcripcion token a token condicionada por esas representaciones mediante atencion cruzada. El checkpoint de partida es trocr-small-handwritten de Microsoft, que fue entrenado sobre el dataset IAM de escritura manuscrita en ingles. Qualcomm no aporta informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; esos detalles pertenecen a la model card original de Microsoft.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en el despliegue: Qualcomm exporta el modelo a ONNX, QNN_DLC (formato del SDK QAIRT) y TFLITE, y lo compila y perfila con Qualcomm AI Hub Workbench para ejecutarlo en la NPU (Hexagon) de sus chipsets. El repositorio ai-hub-models permite reexportar con pesos personalizados, formas de entrada distintas y configuraciones de dispositivo objetivo.

## Capacidades

- Reconocimiento de texto manuscrito en imagenes (image-to-text), con salida a nivel de wordpiece.
- Reconocimiento de texto impreso, aunque el checkpoint de partida esta especializado en manuscrito.
- Generacion autorregresiva de la transcripcion completa sin necesidad de un modulo CTC separado.
- Inferencia en dispositivo (on-device) con aceleracion NPU en chipsets Qualcomm.
- Exportacion a multiples runtimes (ONNX Runtime, QNN, TFLite) desde una unica base.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de agentes.
- No dispone de modo thinking, vision general (solo OCR) ni audio.
- Capacidad multilingue: no documentada; el checkpoint base esta orientado a ingles.

## Casos de uso

- Digitalizacion de notas manuscritas en aplicaciones moviles: el modelo cabe en el NPU de un Snapdragon 8 Gen 3 con latencia de decoder de ~1,5 ms por paso, lo que permite transcribir notas en tiempo real sin enviar imagenes a la nube.
- Escaneo de formularios y recibos en dispositivos de campo: al ejecutarse en TFLITE o QNN sobre plataformas Dragonwing, se puede desplegar en terminales IoT sin conectividad y con requisitos de privacidad estrictos.
- Accesibilidad para personas con discapacidad visual: integracion en gafas o moviles que lean texto manuscrito en voz alta mediante un pipeline OCR + TTS local.
- Digitalizacion de archivos historicos manuscritos: el checkpoint small-handwritten esta entrenado sobre IAM, por lo que es adecuado para manuscrito en ingles con estilo caligrafico controlado, siempre que se valide sobre el corpus concreto.
- Procesamiento por lotes en el borde para digitalizacion de inventarios o etiquetas: el bajo consumo de memoria (rango de 0 a 283 MB de pico segun chipset) permite ejecutarlo junto a otras tareas en el mismo dispositivo.
- Prototipado rapido en investigacion de OCR: la licencia MIT y la disponibilidad de pesos en ONNX/TFLITE facilitan la experimentacion y el ajuste fino sobre dominios especificos.
- Integracion en sistemas automotrices (SA8295P, SA8650P, SA8255P): reconocimiento de matriculas o documentos en cabina con inferencia local.

## Benchmarks y rendimiento

La model card no publica metricas de calidad (CER, WER, exact match) sobre IAM u otros corpus. Si publica latencias de inferencia del decoder por chipset y runtime:

| Runtime | Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Gen 6 Mobile | float | 1,16 | 2 - 111 |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | float | 1,288 | 3 - 180 |
| ONNX | Snapdragon 8 Gen 3 Mobile | float | 1,479 | 0 - 283 |
| ONNX | Snapdragon 8 Gen 1 Mobile | float | 2,35 | 3 - 226 |
| ONNX | Snapdragon X Elite | float | 1,985 | 68 - 68 |
| QNN_DLC | Snapdragon 8 Elite Gen 6 Mobile | float | 1,262 | 0 - 106 |
| QNN_DLC | Snapdragon 8 Gen 3 Mobile | float | 1,466 | 0 - 280 |
| QNN_DLC | Qualcomm SA8295P | float | 2,526 | 0 - 43 |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy | float | 1,264 | 0 - 175 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo en float ocupa ~234 MB (encoder 87,8 MB + decoder 146 MB), por lo que cabe holgadamente en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; el objetivo principal es la NPU de chipsets Qualcomm. En servidor puede ejecutarse en cualquier GPU NVIDIA (T4, A10, A100, H100) o incluso en CPU.
- Cabe en GPU consumer: si, en cualquier RTX o GTX con 2 GB o mas; tambien en CPU.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm QAIRT 2.51 (QNN), TFLite, y el repositorio ai-hub-models para reexportacion. Tambien es posible cargar el checkpoint original de Microsoft con transformers de Hugging Face en PyTorch.
- Latencia: 1,16 a 2,8 ms por paso de decoder en NPU Qualcomm segun chipset y runtime. El throughput completo depende del numero de tokens generados por imagen.
- Memoria pico en dispositivo: entre 0 y 283 MB segun chipset y runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|
| qualcomm/TrOCR (esta ficha) | 61,3 M | 320x320 | MIT | Hugging Face + AI Hub | OCR manuscrito optimizado para NPU Qualcomm |
| microsoft/trocr-small-handwritten | ~61 M | 384x384 (original) | MIT | Hugging Face | OCR manuscrito en PyTorch |
| microsoft/trocr-base-handwritten | ~334 M | 384x384 | MIT | Hugging Face | OCR manuscrito, mayor precision |
| Tesseract (LSTM) | no disponible | imagen completa | Apache 2.0 | Repositorio | OCR clasico, no neuronal end-to-end |

La ventaja de la version de Qualcomm frente al checkpoint original de Microsoft es el despliegue en el borde con NPU y formatos precompilados; la desventaja es que no anade mejoras de precision y fija la resolucion de entrada a 320x320.

## Limitaciones y advertencias

- El checkpoint de partida esta entrenado principalmente sobre manuscrito en ingles (IAM); el rendimiento en otros idiomas o en texto impreso generico no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion: como modelo generativo autorregresivo, puede producir transcripciones plausibles pero incorrectas en imagenes borrosas, rotadas o con ruido.
- No se han publicado metricas de calidad (CER/WER) en esta publicacion; hay que validar sobre el corpus objetivo antes de produccion.
- La resolucion de entrada esta fijada a 320x320 en los assets preexportados; imagenes de mayor resolucion requieren reescalado o reexportacion con formas personalizadas.
- Los assets publicados son solo en float; no hay variantes cuantizadas (int8) listas para usar, lo que limita el ahorro de memoria en dispositivos muy restringidos.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del checkpoint original de Microsoft y de los datasets de entrenamiento (IAM tiene sus propias condiciones de uso academico).
- El repositorio ocupa 16,7 GB por incluir todas las variantes de runtime y chipset; descargar solo el asset necesario.
- La optimizacion esta atada al ecosistema Qualcomm (QAIRT, QNN); fuera de el, usar ONNX Runtime o PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/TrOCR
- Modelo original de Microsoft: https://huggingface.co/microsoft/trocr-small-handwritten
- Repositorio ai-hub-models (TroCR): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/trocr
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/trocr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper TrOCR (arXiv:2109.10282): https://arxiv.org/abs/2109.10282
- Web de Qualcomm: https://www.qualcomm.com/
