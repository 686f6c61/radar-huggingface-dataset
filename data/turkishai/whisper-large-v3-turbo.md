# turkishai/whisper-large-v3-turbo

## Resumen

Whisper large-v3-turbo es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz desarrollado por OpenAI, publicado originalmente bajo el identificador `openai/whisper-large-v3-turbo`. La ficha que nos ocupa, `turkishai/whisper-large-v3-turbo`, es un espejo comunitario del repositorio original mantenido por Turkish AI: los pesos no se han modificado y solo se han anadido la atribucion correspondiente y la documentacion de licencia MIT.

Tecnicamente es una version podada de Whisper large-v3 en la que el decoder pasa de 32 a 4 capas, lo que reduce drasticamente la latencia de inferencia a cambio de una degradacion menor de calidad. El modelo tiene 808,878,080 parametros (unos 809 millones) y conserva la capacidad multilingue del original, con transcripcion en mas de 90 idiomas, deteccion automatica de idioma, marcas de tiempo a nivel de frase y de palabra, y traduccion de voz a texto en ingles.

Su relevancia actual radica en que ofrece el comportamiento de Whisper large-v3 con un coste computacional muy inferior, lo que lo convierte en una opcion practica para transcripcion en tiempo real, procesamiento por lotes a gran escala y despliegue en GPUs de consumo. La disponibilidad bajo licencia MIT y el formato safetensors compatible con `transformers` facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, encoder-decoder de tipo seq2seq para audio) |
| Parametros totales | 808.878.080 (aprox. 809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana de tokens; ventana de audio de 30 segundos por segmento, con procesamiento de audio de longitud arbitraria mediante chunking en el pipeline |
| Tipos de cuantizacion | No especificados en la informacion disponible; los pesos se distribuyen en safetensors (el repo ocupa 1,6 GB, compatible con cuantizacion posterior a fp16/int8 en herramientas externas) |
| Idiomas soportados | Mas de 90 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Whisper large-v3-turbo es una version finetuneada de un Whisper large-v3 podado. Mantiene la arquitectura encoder-decoder caracteristica de Whisper: un encoder que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de texto. La diferencia clave respecto a large-v3 es que el numero de capas del decoder se reduce de 32 a 4, lo que explica el menor numero de parametros (809 M frente a los 1.550 M de large-v3) y la mayor velocidad de decodificacion.

El entrenamiento original de Whisper se describe en el articulo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022), con mas de 5 millones de horas de datos etiquetados y una fuerte capacidad de generalizacion zero-shot a dominios y conjuntos de datos no vistos. La variante turbo parte de large-v3, que a su vez amplia los datos de entrenamiento y los idiomas respecto a versiones anteriores. En la informacion disponible no se detallan el numero exacto de tokens de audio, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; Whisper se entrena de forma supervisada sobre pares audio-texto.

Como innovaciones practicas destacables, el modelo soporta todas las estrategias de decodificacion de Whisper en `transformers`: temperature fallback, condicionamiento sobre tokens previos, umbrales de compresion y de log-probabilidad, y marcas de tiempo. El repositorio `turkishai` es un espejo sin cambios en los pesos.

## Capacidades

- Reconocimiento automatico del habla (ASR) en mas de 90 idiomas, con deteccion automatica del idioma de origen o especificacion manual.
- Traduccion de voz a texto en ingles (tarea `translate`) ademas de transcripcion literal (tarea por defecto).
- Generacion de marcas de tiempo a nivel de frase (`return_timestamps=True`) y a nivel de palabra (`return_timestamps="word"`).
- Procesamiento de audio de longitud arbitraria mediante el pipeline de `transformers`, que segmenta y concatena resultados.
- Inferencia por lotes (`batch_size`) para transcribir varios ficheros en paralelo.
- Estrategias de decodificacion configurables: `num_beams`, `temperature` con fallback, `compression_ratio_threshold`, `logprob_threshold`, `no_speech_threshold` y `condition_on_prev_tokens`.
- No es un modelo de chat ni soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de audio a texto.
- No dispone de capacidades de vision ni de generacion de audio.

## Casos de uso

- Transcripcion de reuniones y videollamadas: el modelo convierte audio de 30 segundos por segmento y el pipeline encadena segmentos para grabaciones largas, con marcas de tiempo por frase utiles para generar actas indexables.
- Subtitulado automatico de video: `return_timestamps="word"` y `"sentence"` permiten alinear el texto con la pista de audio para producir subtitulos SRT o VTT en multiples idiomas.
- Atencion al cliente y analitica de llamadas: transcripcion por lotes de grabaciones de call center con deteccion automatica de idioma, adecuada para alimentar busquedas y analisis de sentimiento posteriores.
- Traduccion de voz a ingles para contenido extranjero: la tarea `translate` convierte audio en idiomas como espanol, turco o arabe directamente a texto en ingles, sin pipeline de traduccion adicional.
- Accesibilidad en tiempo real: la reduccion del decoder a 4 capas disminuye la latencia, lo que hace viable la transcripcion casi en vivo para personas con discapacidad auditiva o para busqueda por voz.
- Archivado y busqueda de podcasts y emisiones de radio: transcripcion masiva de horas de audio con segmentacion automatica y marcas de tiempo para construir un indice de texto consultable.
- Generacion de datos para entrenamiento de modelos de lenguaje o de voz: transcripcion de corpus de audio etiquetados o no etiquetados con control de idioma y salida en safetensors integrable en scripts de `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica de forma cualitativa que la variante turbo es "mucho mas rapida" que large-v3 "a expensas de una degradacion menor de calidad", sin cifras concretas de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 809 M de parametros ocupan aproximadamente 1,6 GB; con overhead de activaciones y procesamiento de audio, se recomienda al menos 2-3 GB de VRAM en GPU.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM, como NVIDIA RTX 3060, RTX 4060, RTX 4090, A10, A100 o H100. El modelo no requiere GPUs de datacenter.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU NVIDIA moderna con 4 GB o mas; tambien puede ejecutarse en CPU con `torch_dtype=torch.float32`, con mayor latencia.
- Opciones de despliegue: `transformers` con `pipeline("automatic-speech-recognition")`, `AutoModelForSpeechSeq2Seq` y `torch_dtype=torch.float16` en CUDA; el repositorio declara compatibilidad con endpoints (`endpoints_compatible`). No se mencionan en la informacion disponible recetas concretas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no se proporcionan cifras numericas. La model card afirma que la reduccion del decoder de 32 a 4 capas hace el modelo "mucho mas rapido" que large-v3, y el ejemplo oficial recomienda `batch_size` para paralelizar varios audios.

## Comparativa con modelos similares

| Modelo | Parametros | Decoder | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Whisper large-v3-turbo (este) | 809 M | 4 capas | 30 s por segmento, audio arbitrario con chunking | Mas de 90 | MIT | Hugging Face, `transformers` |
| Whisper large-v3 | 1.550 M | 32 capas | 30 s por segmento, audio arbitrario con chunking | Mas de 90 | MIT | Hugging Face, `transformers` |
| Whisper medium | No disponible en la informacion | No disponible en la informacion | 30 s por segmento | Multilingue (Whisper) | MIT | Hugging Face, `transformers` |
| Whisper large-v2 | No disponible en la informacion | No disponible en la informacion | 30 s por segmento | Multilingue (Whisper) | MIT | Hugging Face, `transformers` |

La comparativa cuantitativa de WER y velocidad entre estas variantes no esta disponible en la informacion proporcionada; la unica afirmacion del autor es que turbo es mas rapido que large-v3 con una calidad ligeramente inferior.

## Limitaciones y advertencias

- Degradacion de calidad: al reducir el decoder de 32 a 4 capas, la precision de transcripcion es algo menor que en large-v3, especialmente en audio ruidoso o con acentos marcados.
- Riesgo de alucinacion: como todos los modelos Whisper, puede inventar texto en silencios, musica o ruido; los parametros `no_speech_threshold`, `logprob_threshold` y `compression_ratio_threshold` ayudan a mitigarlo pero no lo eliminan.
- Ventana de audio: cada segmento se procesa en ventanas de 30 segundos; audios mas largos requieren segmentacion (el pipeline la hace automaticamente, pero puede perder coherencia entre cortes).
- Idiomas: aunque se declaran mas de 90 idiomas, el rendimiento es desigual; los idiomas con menos datos de entrenamiento tienen mayor tasa de error y la model card no ofrece cifras por idioma.
- Traduccion: solo se traduce a ingles; no soporta traduccion a otros idiomas de destino.
- Licencia: MIT, permisiva para uso comercial, siempre que se mantenga la atribucion a OpenAI y a los autores originales; al ser un espejo comunitario, conviene citar tambien el repositorio `openai/whisper-large-v3-turbo`.
- Repositorio espejo: el mantenedor (Turkish AI) indica que los pesos no se han modificado y que solo se han anadido notas de atribucion y licencia; no hay validacion independiente del espejo publicada.
- Advertencia de produccion: el modelo no genera puntuacion ni formato de manera fiable en todos los idiomas y no realiza diarizacion de hablantes; para separar interlocutores hay que combinar con otro componente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/whisper-large-v3-turbo
- Modelo base original: https://huggingface.co/openai/whisper-large-v3-turbo
- Modelo large-v3: https://huggingface.co/openai/whisper-large-v3
- Articulo: https://huggingface.co/papers/2212.04356
- Discusion sobre la variante turbo: https://github.com/openai/whisper/discussions/2363
- Licencia MIT: https://opensource.org/license/mit
- Repositorio original de Whisper: https://github.com/openai/whisper
