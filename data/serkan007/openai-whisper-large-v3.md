# Serkan007/openai-whisper-large-v3

## Resumen

Whisper large-v3 es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz desarrollado por OpenAI, publicado originalmente en el articulo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Esta ficha corresponde a la copia alojada por el usuario Serkan007 en Hugging Face bajo el identificador `Serkan007/openai-whisper-large-v3`, que reproduce el checkpoint oficial `openai/whisper-large-v3` con pesos en safetensors y compatibilidad con PyTorch y JAX.

El modelo resuelve dos tareas principales: transcripcion de audio a texto en el mismo idioma de origen y traduccion de voz a texto en ingles. Su principal virtud es la generalizacion zero-shot: fue entrenado con mas de 5 millones de horas de audio debilmente supervisado y muestra un comportamiento robusto en dominios y datasets no vistos durante el entrenamiento, sin necesidad de fine-tuning.

La arquitectura es un transformer encoder-decoder de tipo secuencia a secuencia con 1.543 millones de parametros. Respecto a large-v2 incorpora dos cambios: el espectrograma de entrada usa 128 bins Mel en lugar de 80 y se anade un token de idioma para cantonés. Segun la model card, large-v3 reduce la tasa de error entre un 10 % y un 20 % frente a large-v2 en una amplia variedad de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) para audio, con espectrograma Mel de 128 bins |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento; `max_new_tokens` de 448 en decodificacion |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (soporta float32 y float16 via Transformers) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien compatible con PyTorch y JAX) |

## Arquitectura y entrenamiento

Whisper large-v3 sigue la arquitectura encoder-decoder transformer original de la familia Whisper. El encoder procesa espectrogramas log-Mel de 128 bins (frente a los 80 de versiones anteriores) sobre ventanas de 30 segundos, y el decoder genera tokens de texto de forma autoregresiva con un vocabulario multitarea que incluye tokens especiales de idioma, de tarea (transcribir o traducir) y de marcas temporales. El modelo incorpora ademas un token de idioma nuevo para cantonés.

El entrenamiento combino 1 millon de horas de audio debilmente etiquetado con 4 millones de horas de audio pseudo-etiquetado generado por Whisper large-v2, y se ejecuto durante 2.0 epocas sobre esa mezcla. No se menciona en la informacion disponible el uso de RLHF ni DPO; el entrenamiento es de tipo supervisado sobre pares audio-texto. La innovacion principal de la familia Whisper es el enfoque de supervision debil a gran escala, que prioriza la robustez zero-shot sobre la optimizacion en un unico benchmark. El pipeline de Transformers permite heuristicas de decodificacion como temperature fallback, condition on previous tokens, umbral de compresion zlib y umbral de no-speech.

## Capacidades

- Transcripcion automatica del habla (ASR) en 99 idiomas, con deteccion automatica del idioma de origen.
- Traduccion de voz a texto en ingles desde cualquiera de los idiomas soportados mediante el modo `translate`.
- Prediccion de marcas temporales a nivel de frase (`return_timestamps=True`) y a nivel de palabra (`return_timestamps="word"`).
- Procesamiento de audio de longitud arbitraria mediante segmentacion interna en ventanas de 30 segundos.
- Transcripcion por lotes de multiples ficheros de audio con el parametro `batch_size`.
- Heuristicas de decodificacion configurables: temperature fallback, umbral de compresion, umbral de log-probabilidad y umbral de no-speech.
- Soporte de inferencia en CPU y GPU, con precision float32 y float16.
- No dispone de tool calling, function calling, modo thinking, vision ni audio generation; es un modelo exclusivamente de voz a texto.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar grabaciones de varias horas segmentandolas en ventanas de 30 segundos y devolviendo marcas temporales por frase, lo que facilita la generacion de resumenes y la busqueda dentro del texto.
- Subtitulado automatico de video: con `return_timestamps="word"` se obtienen alineaciones a nivel de palabra utiles para generar subtitulos SRT ajustados al habla, en cualquiera de los 99 idiomas soportados.
- Traduccion de contenido audiovisual al ingles: el modo `task="translate"` permite convertir directamente audio en otros idiomas a texto en ingles, util para catalogos internacionales o para accesibilidad.
- Atencion al cliente basada en voz: transcripcion de llamadas grabadas para su analisis posterior, con deteccion automatica de idioma que simplifica el enrutamiento en centros multilingues.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones a gran escala sobre grabaciones de campo en idiomas de bajos recursos, gracias a la cobertura de 99 idiomas y a la robustez zero-shot.
- Accesibilidad para personas con discapacidad auditiva: conversion en tiempo casi real de audio a texto en aplicaciones de asistencia, con soporte de CPU para despliegues sin GPU.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de un archivo historico de podcasts o grabaciones para habilitar busqueda semantica sobre el contenido hablado.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card unicamente indica que large-v3 reduce la tasa de error entre un 10 % y un 20 % frente a large-v2 en una amplia variedad de idiomas, sin desglosar cifras por dataset.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,1 GB solo para los pesos (1.543 millones de parametros a 2 bytes), mas overhead de activaciones y del pipeline; en la practica se recomienda reservar entre 4 y 6 GB.
- En float32 los pesos ocupan unos 6,2 GB, por lo que se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para transcripcion por lotes de alto throughput; RTX 4090, RTX 3090 o RTX A6000 para despliegues de produccion en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en float16 (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070). Tambien puede ejecutarse en CPU en float32, con latencia mucho mayor.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers, `openai-whisper` original, faster-whisper, WhisperX, vLLM (soporte ASR), TGI y llama.cpp no aplica por ser un modelo de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Whisper large-v3 (esta ficha) | 1.543 M | 99 | Apache 2.0 | 128 bins Mel, token de cantonés, reduccion de error del 10-20 % frente a large-v2 |
| Whisper large-v2 | 1.550 M | 99 | Apache 2.0 | 80 bins Mel, sin token de cantonés, base del pseudo-etiquetado de large-v3 |
| Whisper large | 1.550 M | 99 | Apache 2.0 | Version original de la familia large |
| Whisper medium | 769 M | 99 | Apache 2.0 | Menor coste computacional, precision inferior |

La informacion disponible no incluye comparativas con modelos ASR de otros fabricantes (por ejemplo, wav2vec 2.0 o Conformer), por lo que la comparativa se limita a la propia familia Whisper.

## Limitaciones y advertencias

- Riesgo de alucinacion: el modelo puede generar texto plausible que no corresponde al audio, especialmente en segmentos con silencio, ruido o musica; los umbrales `no_speech_threshold` y `compression_ratio_threshold` mitigan parcialmente este problema.
- Rendimiento desigual entre idiomas: aunque cubre 99 idiomas, la calidad es notablemente inferior en idiomas de bajos recursos frente a ingles, espanol, frances o aleman.
- Ventana de contexto limitada a 30 segundos por segmento: audios mas largos requieren segmentacion externa, lo que puede introducir errores en las fronteras.
- Sensibilidad al ruido de fondo y a la calidad de la grabacion; el rendimiento cae en entornos con reverberacion, solapamiento de hablantes o audio telefónico de baja calidad.
- No realiza diarizacion de hablantes de forma nativa; requiere herramientas externas como WhisperX o pyannote.
- La traduccion solo se ofrece hacia ingles; no traduce entre pares de idiomas distintos del ingles.
- Sesgos: al entrenarse con datos de internet, puede reproducir sesgos de genero, acento o procedencia presentes en el corpus.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el usuario es responsable del cumplimiento normativo en materia de privacidad y proteccion de datos al procesar audio de terceros.
- Esta copia concreta (`Serkan007/openai-whisper-large-v3`) tiene muy pocas descargas y likes, por lo que conviene verificar la integridad de los pesos frente al repositorio oficial `openai/whisper-large-v3` antes de usarla en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/openai-whisper-large-v3
- Repositorio oficial del modelo: https://huggingface.co/openai/whisper-large-v3
- Articulo original: https://huggingface.co/papers/2212.04356
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
- Documentacion de Transformers para ASR: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.AutomaticSpeechRecognitionPipeline
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- WhisperX: https://github.com/m-bain/whisperX
