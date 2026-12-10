# sil-ai/wav2vec2-bloom-speech-kjb

## Resumen

wav2vec2-bloom-speech-kjb es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL AI (Summer Institute of Linguistics) y ajustado a partir de la arquitectura wav2vec2. Forma parte de la familia Bloom Speech, una iniciativa orientada a cubrir lenguas de bajos recursos, en este caso el idioma kjb (q'eqchi', una lengua maya de Guatemala). El modelo resuelve la transcripcion de audio a texto para una lengua con escasisimos recursos digitales, un caso tipico de aplicacion de modelos auto-supervisados preentrenados y afinados con corpus pequenos.

El modelo se publica como un checkpoint de wav2vec2 afinado sobre el dataset bloom_speech en su variante kjb, con un tamano de repositorio de 3,8 GB (coherente con un modelo base de aproximadamente 300 millones de parametros en precision fp32). La licencia es Apache 2.0, aunque el acceso esta restringido y requiere aceptar condiciones en Hugging Face. Es relevante ahora porque demuestra el uso de arquitecturas ASR modernas para preservacion y documentacion de lenguas minorizadas, un nicho donde los modelos comerciales no ofrecen cobertura.

La ficha se basa unicamente en la informacion publicada en la model card y en el model-index oficial; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder Transformer, preentrenamiento auto-supervisado) |
| Parametros totales | no disponible (repo de 3,8 GB, compatible con checkpoint base wav2vec2 de ~300 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la configuracion de wav2vec2; no declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kjb (q'eqchi') |
| Licencia | apache-2.0 |
| Formato de pesos | pesos PyTorch (transformers), no se declara GGUF ni safetensors en la informacion disponible |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2: un extractor de caracteristicas convolucional que procesa la forma de onda de audio en bruto, seguido de un encoder Transformer que produce representaciones contextuales, y una cabeza de clasificacion CTC para la transcripcion. El preentrenamiento original de wav2vec2 es auto-supervisado sobre audio sin etiquetar; este checkpoint corresponde al ajuste fino supervisado sobre el corpus Bloom Speech en la variante kjb.

Los detalles de entrenamiento (numero de horas de audio, numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de decodificacion especulativa) no estan disponibles en la informacion proporcionada. El modelo se genero con la libreria `transformers` y el flujo `Trainer` (tag `generated_from_trainer`), y los registros de entrenamiento estan disponibles en TensorBoard segun los tags del repositorio.

## Capacidades

- Reconocimiento automatico del habla (audio a texto) para el idioma kjb.
- Transcripcion de audio en bruto mediante pipeline `automatic-speech-recognition`.
- Salida a nivel de caracteres y palabras compatible con metricas WER y CER.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al idioma kjb; no se declaran otros idiomas.
- No se declaran capacidades de vision, audio generativo ni modo thinking.

## Casos de uso

- Documentacion y preservacion linguistica: transcripcion de grabaciones de hablantes nativos de q'eqchi' para construir corpus escritos y materiales de referencia, aprovechando el ajuste especifico al idioma.
- Subtitulado de contenido audiovisual en q'eqchi': generacion de transcripciones para videos, entrevistas o material educativo en esta lengua, donde los modelos ASR generales no ofrecen cobertura.
- Investigacion en linguistica de campo: conversion rapida de grabaciones de elicitacion a texto para analisis fonologico y morfologico, reduciendo el trabajo manual de transcripcion.
- Educacion bilingue: apoyo a la produccion de materiales en q'eqchi' transcribiendo lecciones orales o audiolibros para su reutilizacion en formato texto.
- Archivo y catalogacion de patrimonio oral: indexacion de colecciones de audio en q'eqchi' mediante transcripciones que facilitan la busqueda y el acceso.
- Evaluacion comparativa de ASR de bajos recursos: uso del checkpoint como linea base para experimentar con aumentos de datos, adaptacion de dominio o decodificacion con modelos de lenguaje, dado su WER/CER publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Speech Recognition | Bloom Speech kjb | Test WER | 20,42 |
| Speech Recognition | Bloom Speech kjb | Test CER | 4,69 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni desgloses adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un checkpoint wav2vec2 de ~300 M de parametros en fp32 se requiere del orden de 1,2 GB solo de pesos, mas memoria para activaciones y audio.
- GPU recomendadas: no declaradas por el autor; por tamano, una GPU consumer de gama media-alta (por ejemplo RTX 3060/4090) seria suficiente para inferencia en fp32 o fp16.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del checkpoint, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: pipeline de `transformers` para `automatic-speech-recognition`; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (kjb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-kjb | no disponible (~300 M estimado) | no disponible | 20,42 | apache-2.0 | gated en Hugging Face |
| Alternativas ASR multilingues (p. ej. Whisper) | no disponible en esta ficha | no disponible | no disponible para kjb | no disponible | no disponible |
| Otros checkpoints Bloom Speech de SIL AI | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos comparables sobre el mismo dataset, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Cobertura linguistica limitada exclusivamente al idioma kjb; no debe esperarse un comportamiento correcto en otras lenguas.
- Metricas no verificadas: el WER de 20,42 y el CER de 4,69 son declaraciones del autor sin verificacion independiente.
- Riesgo de alucinacion y errores de transcripcion, especialmente en audio con ruido, acentos no representados en el corpus o vocabulario fuera del dominio de entrenamiento.
- Posibles sesgos derivados de la composicion del corpus Bloom Speech (hablantes, registros y condiciones de grabacion no documentados en la informacion disponible).
- No se documentan limitaciones de longitud de audio ni requisitos de muestreo; conviene validar la configuracion del extractor de caracteristicas antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones adicionales del acceso gated y los terminos del dataset de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-kjb
- Dataset Bloom Speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI en Hugging Face: https://huggingface.co/sil-ai
