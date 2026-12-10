# sil-ai/wav2vec2-bloom-speech-myk

## Resumen

wav2vec2-bloom-speech-myk es un modelo de reconocimiento automatico del habla (ASR) desarrollado por SIL International (organizacion sil-ai) dentro del proyecto Bloom Speech. Se trata de un ajuste fino de la arquitectura wav2vec2 de Meta AI sobre el subconjunto de idioma myk del corpus bloom_speech. El codigo de idioma myk corresponde al maasai (tambien conocido como masai), una lengua nilotica hablada principalmente en Kenia y Tanzania. El modelo resuelve la transcripcion de audio a texto para una lengua de bajos recursos, un caso donde los sistemas ASR comerciales suelen fallar por falta de datos.

El modelo se publico originalmente en junio de 2022 y se actualizo en diciembre de 2026. Tiene un tamano de repositorio de 2,5 GB, coherente con los pesos de un wav2vec2 de base o large en formato PyTorch. Esta entrenado con la libreria transformers y expone la pipeline automatic-speech-recognition. Su relevancia actual radica en el soporte de lenguas minoritarias y en la infraestructura abierta de SIL para documentacion linguistica y preservacion de idiomas.

El acceso esta restringido (gated) en Hugging Face: es necesario aceptar las condiciones del autor antes de descargar los pesos. La licencia figura como "other", por lo que conviene revisar los terminos especificos del repositorio antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer, preentrenamiento auto-supervisado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de entrada tipica de wav2vec2, del orden de decenas de segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | myk (maasai) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | PyTorch (compatible con transformers); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura wav2vec2, que combina un extractor de caracteristicas convolucional sobre la forma de onda cruda con un encoder transformer que procesa las representaciones latentes. El preentrenamiento original de wav2vec2 es auto-supervisado (contrastive learning sobre audio sin etiquetar) y este checkpoint corresponde a un ajuste fino supervisado con pares audio-transcripcion del corpus bloom_speech en idioma myk. La model card indica que el modelo se genero con la clase Trainer de transformers (tag generated_from_trainer).

No se detalla en la informacion disponible el numero de horas de audio de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de aumento de datos o decodificacion con modelo de lenguaje. Tampoco se especifican hiperparametros de entrenamiento ni innovaciones tecnicas adicionales mas alla del ajuste fino estandar de wav2vec2.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) en idioma myk (maasai).
- Generacion de transcripciones a nivel de caracter y de palabra a partir de audio.
- Evaluacion mediante WER (word error rate) y CER (character error rate).
- Uso directo a traves de la pipeline automatic-speech-recognition de transformers.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No se documentan capacidades de traduccion, diarizacion, deteccion de idioma ni tool calling.
- No se documentan capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Documentacion linguistica de campo: transcripcion automatica de grabaciones de hablantes de maasai para agilizar la anotacion manual en proyectos de preservacion de lenguas de SIL.
- Subtitulado de material audiovisual en maasai: generacion de transcripciones para videos educativos o comunitarios en zonas de Kenia y Tanzania.
- Investigacion en linguistica computacional de bajos recursos: punto de partida para experimentos de ASR en lenguas niloticas y comparacion de tecnicas de adaptacion.
- Herramientas de accesibilidad: conversion de voz a texto para hablantes de maasai en entornos donde no existen soluciones comerciales.
- Archivado y busqueda de audio: indexacion de archivos de audio etnograficos mediante transcripciones para permitir busqueda por texto.
- Evaluacion comparativa de ASR multilingue: uso como referencia para medir la brecha de rendimiento entre lenguas mayoritarias y minoritarias en pipelines de SIL.
- Prototipos de asistentes de voz locales: integracion en aplicaciones comunitarias de bajo consumo que necesiten entrada por voz en maasai.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Test WER | 22,00 | Bloom Speech myk (split test) |
| Test CER | 5,56 | Bloom Speech myk (split test) |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni desgloses adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (2,5 GB) los pesos en precision completa ocupan del orden de 1-2 GB, por lo que la inferencia cabe en GPU consumer con margen.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en precision completa; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: pipeline de transformers, Hugging Face Inference Endpoints (tag endpoints_compatible); no se confirma soporte de llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wav2vec2-bloom-speech-myk | wav2vec2 | myk | no disponible | other (gated) | Hugging Face, acceso restringido |
| wav2vec2-base-960h | wav2vec2 | en | no disponible | Apache 2.0 | Hugging Face, abierto |
| whisper-small | Whisper (encoder-decoder) | multilingue | 30 s de audio | MIT | Hugging Face, abierto |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- El modelo solo cubre el idioma myk; no es multilingue y fallara o producira salidas degeneradas con otros idiomas.
- WER de 22,00 en el conjunto de test: una de cada cinco palabras aproximadamente puede ser incorrecta, lo que limita su uso en produccion sin revision humana.
- Los resultados de benchmarks no estan verificados (verified: false en el model-index).
- Riesgo de alucinacion y de transcripciones incorrectas en audio con ruido, acentos no representados en el corpus o solapamiento de hablantes.
- Sesgos potenciales derivados de la composicion del corpus bloom_speech, no documentada en la informacion disponible.
- Licencia "other" y acceso gated: es obligatorio aceptar las condiciones del autor y revisar los terminos de uso comercial antes de desplegar el modelo.
- No se documentan limitaciones de longitud de audio ni estrategias de chunking; el modelo hereda las restricciones tipicas de wav2vec2.
- Fecha de creacion en 2022 y actualizacion en 2026: conviene verificar si el checkpoint actual difiere del original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sil-ai/wav2vec2-bloom-speech-myk
- Dataset bloom_speech: https://huggingface.co/datasets/sil-ai/bloom-speech
- Organizacion SIL AI en Hugging Face: https://huggingface.co/sil-ai
- Paper de wav2vec2 (referencia de arquitectura): https://arxiv.org/abs/2006.11477
