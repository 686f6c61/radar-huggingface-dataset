# Nibjorg/thewhisper-large-v3-turbo-ct2

## Resumen

TheWhisper large-v3 turbo en formato CTranslate2 es una conversion del checkpoint TheStageAI/thewhisper-large-v3-turbo, un reentrenamiento del Whisper large-v3 turbo de OpenAI, para que pueda cargarse con la libreria faster-whisper. El modelo base lo desarrolla TheStage AI y esta version la publica el usuario Nibjorg con el unico proposito de cambiar el formato de los pesos y anadir los ficheros auxiliares necesarios (tokenizer y preprocessor_config), sin reentrenar nada.

La relevancia de esta ficha es practica: se trata de un ASR multilingue (40 idiomas) que mantiene el rendimiento del checkpoint original de TheStage AI pero en un formato optimizado para inferencia en CPU y GPU mediante CTranslate2, con peso de 1,6 GB en el repositorio y cuantizacion float16 en disco (int8 en carga sobre CPU). Sirve como alternativa a mobiuslabsgmbh/faster-whisper-large-v3-turbo con una mejora medida de WER en el benchmark AMI (24,0 % frente a 28,1 %).

No es un modelo de lenguaje generativo: es un modelo de reconocimiento automatico del habla (pipeline automatic-speech-recognition) con soporte de marcas de tiempo por palabra, pensado para integrarse en aplicaciones de transcripcion locales como Hesper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), sin datos adicionales sobre modificaciones de TheStage AI |
| Parametros totales | no disponible (el repositorio ocupa 1,6 GB en float16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, sin cifra explicita en la informacion proporcionada) |
| Tipos de cuantizacion | float16 en disco; int8 al cargar en CPU con CTranslate2 |
| Idiomas soportados | en, ar, bg, bn, cs, da, de, el, es, et, fa, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, ms, mt, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tl, tr, uk, vi, zh (40) |
| Licencia | cc-by-4.0 |
| Formato de pesos | CTranslate2 (model.bin, float16) |

## Arquitectura y entrenamiento

El modelo es un Whisper large-v3 turbo convertido con `ct2-transformers-converter` (ctranslate2 4.9.4, transformers 5.27.1, torch 2.16.0) a partir de la revision `6990767a4b1c15bd7d3a77ba6953236bc8acdb1d` de TheStageAI/thewhisper-large-v3-turbo. La model card indica de forma explicita que solo se ha cambiado el formato de los ficheros: los pesos son los de TheStage AI, almacenados en float16, y no se ha reentrenado nada. En CPU, CTranslate2 convierte los pesos a int8 en el momento de la carga, como sucede con cualquier modelo de faster-whisper.

Los detalles concretos del reentrenamiento de TheStage AI (datos de entrenamiento, numero de tokens, composicion del dataset, si hubo RLHF o DPO) no se describen en la informacion disponible. Lo unico que se indica es que TheWhisper es un reentrenamiento del large-v3 turbo de OpenAI. Las marcas de tiempo por palabra utilizan las propias cabeceras de alineacion del checkpoint, tomadas de su `generation_config.json`.

## Capacidades

- Reconocimiento automatico del habla en 40 idiomas.
- Transcripcion de ficheros de audio con `faster_whisper.WhisperModel` y el metodo `transcribe`.
- Marcas de tiempo a nivel de palabra (`word_timestamps=True`) mediante las cabeceras de alineacion del checkpoint.
- Ejecucion en CPU (con cuantizacion int8) y en GPU a traves de CTranslate2.
- Compatible con los mecanismos de faster-whisper para eliminacion de silencios, prompt de vocabulario y filtros de alucinacion, tal como los usa Hesper.
- No soporta tool calling, agentes, generacion de texto general ni vision: es exclusivamente un modelo ASR.

## Casos de uso

- Aplicaciones de actas de reunion locales: Hesper, la app de notas de reunion de codigo abierto que motiva la conversion, transcribe reuniones (el benchmark usa reuniones AMI) en Windows y Linux sin salir del ordenador del usuario.
- Transcripcion de audio sobre CPU: gracias a la cuantizacion int8 en carga, el modelo puede ejecutarse en un portatil sin GPU; el tiempo medido en un Apple M2 de 8 GB es de 25,7 minutos por hora de audio.
- Subtitulacion y localizacion: las marcas de tiempo por palabra permiten generar subtitulos sincronizados; los 40 idiomas cubren la mayoria de mercados europeos y asiaticos.
- Pipelines de analisis de llamadas o soporte: transcripcion en servidores sin GPU (por ejemplo, contenedores modestos) con CTranslate2, integrable en procesos batch.
- Extraccion de texto para indexado y busqueda: conversion de grabaciones o podcasts en texto para alimentar motores de busqueda o RAG, con soporte de prompt de vocabulario para nombres propios y jerga.
- Transcripcion corporativa multilingue: un unico modelo cubre el arabe, chino, hindi, europa del este y occidentales, lo que simplifica despliegues que antes requeririan varios modelos.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos con la ruta de transcripcion de Hesper (faster-whisper, silencio eliminado, prompt de vocabulario, filtros de alucinacion) sobre la CPU de un Apple M2 (8 GB, int8), comparando con mobiuslabsgmbh/faster-whisper-large-v3-turbo:

| Prueba | Whisper large-v3 turbo | Este modelo |
|---|---|---|
| 4 reuniones AMI, 1,8 h, palabras erroneas (WER) | 28,1 % | 24,0 % |
| Las 3 del conjunto de desarrollo de AMI | 23,4 % | 21,3 % |
| Tiempo (minutos por hora de audio) | 24,5 | 25,7 |
| Memoria (pico) | 4,76 GB | 4,78 GB |

Las reuniones AMI usadas son ES2011a, IS1008d y TS3004a (parte de desarrollo) y EN2009b (parte de entrenamiento: el modelo pudo haber aprendido de ella). Se evaluo sobre la parte anotada con el normalizador de ingles de Whisper. La misma conversion para MLX (Nibjorg/thewhisper-large-v3-turbo-mlx) obtiene 22,1 % frente a 27,2 % sobre 10 reuniones AMI.

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible, ni datos de WER en idiomas distintos del ingles.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 1,6 GB en float16 y el pico de memoria medido en CPU (M2, 8 GB, int8) es de 4,78 GB.
- GPU recomendadas: no disponible; CTranslate2 permite ejecucion en GPU pero la informacion proporcionada solo documenta rendimiento en CPU.
- Consumer GPU: no se proporcionan datos de si cabe en GPU de consumo concretas (por ejemplo, RTX 4090); el modelo corre en una CPU Apple M2 de 8 GB con int8.
- Despliegue: faster-whisper con backend CTranslate2 (la libreria declarada es `ctranslate2`); por el formato, tambien puedes usarlo donde cargues CTranslate2 directamente. No se mencionan vLLM, Ollama ni TGI, que no aplican a un modelo ASR en este formato.
- Latencia y throughput: 25,7 minutos de CPU por hora de audio en Apple M2 con int8 (pico de 4,78 GB). El modelo comparable tarda 24,5 minutos en las mismas condiciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (AMI, 4 reuniones) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nibjorg/thewhisper-large-v3-turbo-ct2 | no disponible (1,6 GB en repo) | no disponible | 24,0 % (21,3 % en parte de desarrollo) | CC BY 4.0 | Hugging Face, formato CTranslate2 |
| mobiuslabsgmbh/faster-whisper-large-v3-turbo | no disponible | no disponible | 28,1 % (23,4 % en parte de desarrollo) | no disponible en la informacion | Hugging Face, formato faster-whisper |
| Nibjorg/thewhisper-large-v3-turbo-mlx | no disponible | no disponible | 22,1 % sobre 10 reuniones AMI (comparado con 27,2 % del base) | no disponible en la informacion | Hugging Face, formato MLX |
| TheStageAI/thewhisper-large-v3-turbo | no disponible | no disponible | no disponible | CC BY 4.0 | Hugging Face, checkpoint original |

## Limitaciones y advertencias

- No es un modelo de proposito general: solo transcribe audio; no genera texto, no hace razonamiento ni tool calling.
- Los resultados de WER publicados son exclusivamente en ingles (reuniones AMI); no hay datos de calidad en los otros 39 idiomas.
- Una de las cuatro reuniones del benchmark (EN2009b) pertenece a la parte de entrenamiento, por lo que el modelo pudo haber aprendido de ella; la comparativa mas limpia es la de las tres reuniones de desarrollo (21,3 % frente a 23,4 %).
- Riesgo de alucinacion propio de Whisper: la model card menciona que la evaluacion usa filtros de alucinacion, lo que indica que el modelo puede generar texto no presente en el audio sin ellos.
- Licencia CC BY 4.0: uso comercial permitido con atribucion; hay que acreditar a TheStage AI y OpenAI Whisper (MIT) segun la model card.
- La conversion no introduce mejoras sobre el checkpoint de TheStage AI: cualquier limitacion del original se mantiene.
- El repositorio tiene 0 descargas y 0 likes en el momento de la informacion, por lo que su uso en produccion no esta contrastado por la comunidad.
- No hay informacion sobre sesgos, latencias en GPU ni requisitos de VRAM documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Nibjorg/thewhisper-large-v3-turbo-ct2
- Modelo base: https://huggingface.co/TheStageAI/thewhisper-large-v3-turbo
- Conversion MLX del mismo autor: https://huggingface.co/Nibjorg/thewhisper-large-v3-turbo-mlx
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Hesper (aplicacion de notas de reunion): https://github.com/Gbally/Hesper
- Herramientas de evaluacion ASR de Hesper: https://github.com/Gbally/Hesper/tree/main/eval/asr_bench
- Modelo comparado: https://huggingface.co/mobiuslabsgmbh/faster-whisper-large-v3-turbo
- OpenAI Whisper: https://github.com/openai/whisper
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
