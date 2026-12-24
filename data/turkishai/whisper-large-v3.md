# turkishai/whisper-large-v3

## Resumen

`turkishai/whisper-large-v3` es un espejo comunitario (mirror) del modelo `openai/whisper-large-v3` de OpenAI, publicado por la organizacion Turkish AI. No se han modificado los pesos: el repositorio anade unicamente la documentacion de atribucion y la licencia Apache 2.0 del trabajo original, y pide citar a los autores originales.

Whisper large-v3 es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz a texto, presentado en el articulo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., OpenAI, 2022). Es un modelo encoder-decoder de tipo transformer (secuencia a secuencia) entrenado con mas de 5 millones de horas de audio etiquetado, con capacidad demostrada de generalizar en zero-shot a multiples dominios y conjuntos de datos.

Respecto a large y large-v2, large-v3 mantiene la misma arquitectura pero introduce dos cambios: el espectrograma de entrada usa 128 bins Mel en lugar de 80 y se anade un token de idioma para el cantonés. Segun la model card, large-v3 reduce entre un 10 % y un 20 % los errores respecto a large-v2 en una amplia variedad de idiomas. Es relevante porque combina una ventana de contexto de audio de 30 segundos, soporte de mas de 90 idiomas y una licencia permisiva (Apache 2.0), lo que facilita su integracion en pipelines de transcripcion y subtitulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), 128 bins Mel a la entrada |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 30 segundos de audio por ventana por defecto; 448 tokens de salida maxima por ventana (segun configuración de generacion de la model card) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | mas de 90 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien descrito con tags pytorch y jax) |

## Arquitectura y entrenamiento

Whisper large-v3 sigue la arquitectura encoder-decoder de la familia Whisper: un encoder consume espectrogramas log-Mel y un decoder autoregresivo genera tokens de texto, con tokens especiales para tarea (transcribir o traducir) e idioma. La unica diferencia arquitectonica reseñable frente a large y large-v2 es el uso de 128 bins Mel en lugar de 80 y la inclusion de un token de idioma para el cantonés.

Segun la model card, el modelo se entreno con 1 millon de horas de audio debilmente etiquetado y 4 millones de horas de audio pseudo-etiquetado generado con Whisper large-v2, durante 2.0 epocas sobre esa mezcla. La model card no menciona el uso de RLHF ni DPO. La publicacion original describe la supervision a gran escala con datos debiles como la clave de su capacidad de generalizacion zero-shot. En la API de transformadores se soportan estrategias de decodificacion como temperature fallback, condition_on_prev_tokens, num_beams, logprob_threshold y no_speech_threshold, asi como la devolucion de timestamps.

## Capacidades

- Reconocimiento automatico del habla (ASR) en mas de 90 idiomas, con deteccion automatica del idioma de origen o especificacion manual mediante el parametro `language`.
- Traduccion de voz a texto en ingles (tarea `translate`) para audio en cualquier idioma soportado.
- Transcripcion de audio de longitud arbitraria mediante el pipeline de Transformers, que segmenta en ventanas de 30 segundos.
- Generacion de timestamps a nivel de palabra o segmento mediante `return_timestamps`.
- Procesamiento por lotes de multiples audios (`batch_size`) para throughput en produccion.
- Heuristicas de decodificacion robustas: umbral de compresion zlib, umbral de log-probabilidad, umbral de no-speech y decodificacion fallback con distintas temperaturas.
- Ejemplos de uso con audio de LibriSpeech y soporte en Hugging Face Transformers con PyTorch; tambien etiquetado como compatible con JAX.
- No es un modelo de texto generativo general ni de vision; su uso esta orientado a audio (transcripcion y traduccion).

## Casos de uso

- Subtitulado y transcripcion de video a escala: el modelo segmenta audio en ventanas de 30 segundos y devuelve timestamps, lo que permite generar archivos SRT/VTT para plataformas de video o archivos multimedia en lotes.
- Traduccion de reuniones y llamadas al ingles: usando la tarea `translate`, se puede convertir audio en cualquier idioma soportado a texto en ingles sin un modelo de traduccion separado, gracias a que la tarea esta incluida en el decoder.
- Atencion al cliente y analitica de llamadas: transcripcion de conversaciones telefonicas multi-idioma con deteccion automatica de idioma, util para generar resumenes posteriores o alimentar busquedas sobre el contenido.
- Accesibilidad y dictado: conversion de voz a texto para herramientas de accesibilidad, dictado por voz o generacion de transcripciones en aplicaciones de escritorio y moviles con una API de pipeline sencilla.
- Archivado y cumplimiento normativo: transcripcion de grabaciones legales, medicas o financieras con timestamps, donde la licencia Apache 2.0 permite uso comercial y despliegue on-premise sin restricciones de propietario.
- Investigacion en ASR y evaluacion de modelos: al ser un espejo exacto de openai/whisper-large-v3, sirve como referencia reproducible en el leaderboard de ASR de Hugging Face y para comparar variantes o fine-tunings.
- Pipelines de datos para entrenamiento: generacion de pseudo-etiquetas o transcripciones masivas de corpus de audio, aprovechando el procesamiento por lotes y la deteccion automatica de idioma.

## Benchmarks y rendimiento

La model card no incluye una tabla numerica de benchmarks. La unica afirmacion cuantitativa disponible es que large-v3 reduce entre un 10 % y un 20 % los errores (WER) respecto a Whisper large-v2 en una amplia variedad de idiomas.

| Modelo | Mejora de WER frente a large-v2 (segun model card) |
|---|---|
| Whisper large-v3 | Reduccion del 10 % al 20 % en varios idiomas |

No se han publicado resultados de benchmarks detallados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; para ASR se remite al hf-asr-leaderboard, referenciado en los tags del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio (24.7 GB) incluye multiples formatos de pesos y no debe usarse para inferir el tamano en memoria.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; la model card solo muestra el ejemplo de codigo con `cuda:0` y `torch.float16` cuando CUDA esta disponible, y CPU con `float32` en caso contrario.
- Opciones de despliegue: el ejemplo oficial usa `transformers` con `pipeline("automatic-speech-recognition")`, `AutoModelForSpeechSeq2Seq`, `AutoProcessor`, `datasets[audio]` y `accelerate` (opcional para reducir el tiempo de carga). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; la model card menciona la posibilidad de usar `batch_size` para procesar varios audios en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| `turkishai/whisper-large-v3` (espejo) | no disponible | 30 s por ventana | Apache 2.0 | Hugging Face, espejo comunitario con atribucion |
| `openai/whisper-large-v3` (original) | no disponible | 30 s por ventana | Apache 2.0 | Hugging Face, repositorio oficial de OpenAI |
| `openai/whisper-large-v2` | no disponible | 30 s por ventana | Apache 2.0 | Hugging Face; referencedo en la model card como base del pseudo-etiquetado y con errores un 10 %-20 % superiores segun la propia model card |

Comparativa con otros modelos (whisper-medium, distil-whisper, etc.): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es un espejo: no es un modelo propio de Turkish AI ni ha sido re-entrenado ni fine-tuneado; cualquier problema del modelo original se hereda tal cual.
- La model card advierte de que parte del contenido original fue escrito por el equipo de Hugging Face y copiado de la model card original; puede contener esa redaccion heredada.
- No hay datos de sesgos documentados en la informacion disponible; al estar entrenado con datos debilmente etiquetados y pseudo-etiquetados, es razonable esperar sesgos propios de esa supervision, pero no se cuantifican.
- Riesgo de alucinacion y repeticiones en audio ruidoso, silencioso o fuera de dominio; la propia API expone heuristicas (`no_speech_threshold`, `compression_ratio_threshold`, `logprob_threshold`) precisamente para mitigar estos casos.
- La ventana de procesamiento es de 30 segundos por segmento: audios muy largos requieren segmentacion, aunque el pipeline lo gestiona de forma automatica.
- La traduccion de voz solo tiene como destino el ingles; no se traduce a otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero se exige mantener la atribucion al trabajo original de OpenAI y citar a los autores; el propio README pide citar el articulo.
- El recuento de parametros y el tamano exacto de los pesos no estan verificados; no deben inferirse del tamano del repositorio (24.7 GB) ni extrapolarse requisitos de VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turkishai/whisper-large-v3
- Modelo original: https://huggingface.co/openai/whisper-large-v3
- Articulo original: https://huggingface.co/papers/2212.04356
- arXiv: arxiv:2212.04356
- Revision concreta del original citada en la model card: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Leaderboard de ASR: hf-asr-leaderboard (referenciado en los tags del repositorio)
- Whisper large-v2 (mencionado como base): https://huggingface.co/openai/whisper-large-v2
