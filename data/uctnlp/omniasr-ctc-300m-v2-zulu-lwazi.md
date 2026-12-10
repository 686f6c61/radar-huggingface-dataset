# uctnlp/omniASR-CTC-300M-v2-Zulu-Lwazi

## Resumen

omniASR-CTC-300M-v2-Zulu-Lwazi es un modelo de reconocimiento automatico del habla (ASR) para isiZulu desarrollado por el grupo uctnlp (University of Cape Town NLP). Se trata de un ajuste fino del checkpoint facebook/omniASR-CTC-300M, originalmente entrenado en el framework fairseq2 dentro del proyecto OmniLingual ASR de Meta, y posteriormente convertido al formato de Hugging Face `transformers` como `Wav2Vec2ForCTC`.

El modelo resuelve el problema de la transcripcion de voz en isiZulu, una lengua sudafricana con recursos limitados en comparacion con el ingles u otras lenguas europeas. Con 325.983.920 parametros (aproximadamente 326 millones) y una arquitectura wav2vec2 de 24 capas de encoder, hidden size de 1024 y 16 cabezas de atencion, se posiciona como una alternativa ligera y desplegable en infraestructura modesta.

Es relevante ahora porque demuestra la viabilidad de adaptar checkpoints multilingues de gran escala a lenguas de bajos recursos mediante fine-tuning sobre corpus especificos (en este caso, exclusivamente el corpus Lwazi isiZulu), manteniendo paridad numerica con el checkpoint original de fairseq2 (tolerancia `atol=1e-4`). Su licencia Apache 2.0 facilita el uso comercial y la investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (encoder transformer convolucional + 24 capas transformer, CTC) |
| Parametros totales | 325.983.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente del preprocesador) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | isiZulu (zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2 para ASR con salida CTC. Consta de un extractor de caracteristicas convolucional seguido de un encoder de 24 capas transformer con hidden size 1024, 16 cabezas de atencion y FFN intermedio de 4096. La cabeza de salida produce logits CTC sobre un vocabulario SentencePiece de 10.288 tokens. El checkpoint original proviene de fairseq2 (`omniASR_CTC_300M_v2`) y fue convertido a `transformers`, verificandose la paridad numerica frente al original con una tolerancia de `atol=1e-4` sobre una muestra de audio reservada.

El entrenamiento consistio en un ajuste fino desde facebook/omniASR-CTC-300M exclusivamente sobre el corpus Lwazi isiZulu. El mejor WER de validacion reportado es de 25,93 en el paso 80.000. No se detalla en la informacion disponible el numero de horas de audio, la composicion exacta del corpus ni si se aplicaron tecnicas de aumento de datos o regularizacion adicionales.

## Capacidades

- Reconocimiento automatico del habla en isiZulu con salida de transcripcion en texto.
- Salida de logits CTC sobre vocabulario SentencePiece, lo que permite decodificacion greedy o con beam search y modelos de lenguaje externos.
- Procesamiento de audio a 16 kHz (requiere remuestreo si la entrada tiene otra frecuencia de muestreo).
- Integracion nativa con `transformers` mediante `Wav2Vec2ForCTC` y `AutoProcessor`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, vision ni audio generativo; es un modelo puramente discriminativo de voz a texto.
- Capacidad multilingue limitada al isiZulu; no se documenta transferencia a otras lenguas sudafricanas en esta ficha.

## Casos de uso

- Transcripcion de reuniones y actas en isiZulu: el modelo convierte grabaciones de voz en texto para documentacion institucional, aprovechando su entrenamiento especifico en el corpus Lwazi y su tamano contenido para ejecucion en servidor.
- Subtitulado automatico de contenido audiovisual en isiZulu: integrable en pipelines de postproduccion para generar subtitulos preliminares que un revisor humano corrige, reduciendo el coste frente a la transcripcion manual.
- Atencion al cliente en centros de contacto sudafricanos: transcripcion de llamadas en isiZulu para analitica de calidad, busqueda de texto completo y cumplimiento normativo, con despliegue en GPU de gama media.
- Investigacion linguistica y corpus: generacion de transcripciones a gran escala del Lwazi u otros corpus de isiZulu para estudios foneticos y lexicos, dado que la salida CTC permite alinear a nivel de caracter.
- Accesibilidad: conversion de voz a texto en isiZulu para personas con discapacidad auditiva en aplicaciones moviles o web, con inferencia en CPU o GPU consumer segun latencia requerida.
- Sistemas de dictado y asistentes de voz locales: integracion en aplicaciones de toma de notas en isiZulu, con la ventaja de una licencia Apache 2.0 que permite redistribucion y modificacion.
- Evaluacion comparativa de ASR de bajos recursos: uso como baseline reproducible para medir mejoras en modelos de isiZulu, gracias a la paridad verificada con el checkpoint fairseq2 original.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| WER de validacion | 25,93 | Mejor checkpoint, paso 80.000, corpus Lwazi isiZulu |
| Paridad numerica | `atol=1e-4` | Frente al checkpoint fairseq2 original en muestra reservada |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos ASR de isiZulu) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB para los pesos (325,98 M de parametros), mas memoria para activaciones y buffers de audio, tipicamente 2-4 GB en total para audios de duracion moderada.
- En fp16 o bf16, la huella de pesos se reduce a unos 0,65 GB, permitiendo inferencia en GPUs consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) para uso individual; A100 o H100 no son necesarias salvo para procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en la mayoria de modelos con 4 GB o mas; tambien es viable en CPU para audios cortos.
- Opciones de despliegue: `transformers` con PyTorch, `torchaudio` para carga y remuestreo, y servidores compatibles con la pipeline `automatic-speech-recognition` (por ejemplo, endpoints de Hugging Face). No se documenta soporte especifico para vLLM, llama.cpp u Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER isiZulu | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uctnlp/omniASR-CTC-300M-v2-Zulu-Lwazi | 325,98 M | audio a 16 kHz | 25,93 (validacion Lwazi) | Apache 2.0 | Hugging Face |
| facebook/omniASR-CTC-300M | no disponible | audio a 16 kHz | no disponible | no disponible | Hugging Face |
| Wav2Vec2 base multilingue (por ejemplo, XLSR) | ~300 M | audio a 16 kHz | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- El WER de validacion de 25,93 es relativamente alto para produccion sin revision humana; conviene evaluar en el dominio objetivo antes de desplegar.
- Entrenado exclusivamente con el corpus Lwazi isiZulu, por lo que el rendimiento puede degradarse con acentos, ruido ambiental o dominios distintos a los del corpus.
- No se documentan sesgos especificos, pero al estar entrenado en un unico corpus, puede reflejar las caracteristicas demograficas y de grabacion de dicho corpus.
- Riesgo de alucinacion en ASR: la decodificacion CTC puede producir transcripciones plausibles pero incorrectas en segmentos de audio ruidoso o ininteligible.
- Soporte limitado a isiZulu; no se garantiza funcionamiento en otras lenguas sudafricanas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del corpus Lwazi y del checkpoint base facebook/omniASR-CTC-300M.
- Requiere audio a 16 kHz; la falta de remuestreo puede degradar la calidad de la transcripcion.
- No se documentan tecnicas de decodificacion con modelo de lenguaje, que podrian reducir el WER en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uctnlp/omniASR-CTC-300M-v2-Zulu-Lwazi
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- Repositorio OmniLingual ASR: https://github.com/facebookresearch/omnilingual-asr
