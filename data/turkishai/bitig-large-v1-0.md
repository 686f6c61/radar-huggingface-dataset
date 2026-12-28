# turkishai/bitig-large-v1.0

## Resumen

Bitig Large 1.0 es un modelo de reconocimiento automático del habla (ASR) especializado en turco, desarrollado por Çağan Oflazoğlu y distribuido bajo el espacio `turkishai`. Se trata de un fine-tuning de `openai/whisper-large-v3` (1.543.490.560 parámetros, codificador y decodificador de 32+32 capas) entrenado exclusivamente con datos de voz en turco cuyas licencias permiten uso comercial.

El modelo resuelve la transcripción de turco para casos de producción (llamadas, reuniones y medios), devolviendo texto con mayúsculas correctas y puntuación inferida, algo poco habitual en fine-tunes de Whisper. Su relevancia actual reside en que ofrece una alternativa Apache-2.0 de alta precisión para ASR en turco, con formatos tanto de `transformers` como de CTranslate2 para `faster-whisper`.

El repositorio `turkishai/bitig-large-v1.0` es una copia de `turkish-sa-asr/bitig-large-v1.0` que conserva los pesos originales y añade materiales de ejemplo y gráficos. Fecha de creación: 2026-12-24; 38 descargas registradas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (codificador de 32 capas + decodificador de 32 capas) |
| Parametros totales | 1.543.490.560 (1,54 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio típica de Whisper large-v3: 30 s) |
| Tipos de cuantizacion | float16 (formato transformers); CTranslate2 para faster-whisper (cuantización concreta no disponible) |
| Idiomas soportados | Turco (`tr`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`transformers`) y CTranslate2 |
| Modelo base | openai/whisper-large-v3 |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |
| Tamano del repositorio | 8.9 GB |
| Version | 1.0 (tag `c1.0`, noviembre de 2026) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura estándar de Whisper large-v3: un codificador y un decodificador de tipo transformer con 32 capas cada uno y 1,54 mil millones de parámetros en total. Al ser un fine-tuning, la arquitectura base no se modifica; los cambios se concentran en el ajuste de los pesos sobre datos en turco.

El autor indica que el fine-tuning se realizó únicamente sobre voz turca con licencias que permiten uso comercial. Menciona el uso de `google/fleurs` y `mozilla-foundation/common_voice_17_0` como fuentes de evaluación y datasets asociados; no se detalla el número de tokens ni la composición completa del conjunto de entrenamiento, ni si hubo etapas de RLHF o DPO (no disponible en la información proporcionada). Una innovación destacable es que el modelo produce texto con mayúsculas y puntuación explícitas (por ejemplo, distinguir la «I» sin punto turca de la «İ» con punto y añadir el signo de interrogación), lo que se orienta directamente a la salida de producto. Existe también un modelo hermano de investigación, `kashgari-large-v1.0`, entrenado con más datos y restringido a uso de investigación.

## Capacidades

- Reconocimiento automático del habla en turco (ASR), tarea principal del modelo.
- Transcripción con mayúsculas correctas y puntuación inferida (puntuación, signos de interrogación y distinción de caracteres turcos como «I»/«İ»).
- Evaluación y uso notable en grabaciones de reuniones, llamadas y medios.
- Compatible con `transformers` (float16) y con `faster-whisper`/CTranslate2, lo que permite despliegues en producción con menor latencia.
- Evaluado sobre múltiples dominios: FLEURS, Common Voice 17.0, WorldSpeech (sesiones parlamentarias) y MediaSpeech.
- Capacidades de traducción, visión, audio aparte del ASR, tool calling o razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- **Transcripción de reuniones corporativas:** el modelo genera actas de reuniones en turco con puntuación y mayúsculas ya resueltas, lo que reduce el postprocesado respecto a fine-tunes que devuelven texto sin formato. Es adecuado porque su WER en dominios de conversación evaluados (idiomas comunes) ronda el 5–6 %.
- **Atención al cliente y llamadas telefónicas:** ofrece una transcripción comercialmente usable bajo Apache-2.0, permitiendo integrar el ASR en plataformas de voz sin restricciones de licencia. El formato CTranslate2 facilita el despliegue junto a `faster-whisper`.
- **Indexación y búsqueda de medios en turco:** transcripciones de podcasts, noticias y vídeos con puntuación mejoran la segmentación en frases y la búsqueda semántica posterior. El WER evaluado en MediaSpeech (10,16 %) da una referencia para contenido mediático.
- **Subtitulado y accesibilidad:** la inferencia de puntuación y mayúsculas reduce el trabajo manual en la creación de subtítulos en turco para vídeo.
- **Análisis de sesiones parlamentarias o legales:** evaluado en WorldSpeech con sesiones parlamentarias (WER de 8,57 % en dev y 9,48 % en test), sirve para transcribir discursos formales con vocabulario específico.
- **Pipelines de ASR en investigación lingüística:** al estar basado en Whisper large-v3 y mantener el formato `transformers`, es fácilmente comparable con otros modelos y reutilizable en scripts existentes de evaluación.

## Benchmarks y rendimiento

Resultados declarados por el autor (métricas con el normalizador `tr-norm-v1`: minúsculas, sin puntuación y números escritos en palabras). Todos los valores figuran como no verificados (`verified: false`) en el model-index.

| Dataset | Config / split | Métrica | Valor |
|---|---|---|---|
| google/fleurs | tr_tr / validation | WER (tr-norm-v1) | 5,94 % |
| google/fleurs | tr_tr / test | WER (tr-norm-v1) | 4,69 % |
| mozilla-foundation/common_voice_17_0 | tr / validation | WER (tr-norm-v1) | 5,15 % |
| mozilla-foundation/common_voice_17_0 | tr / test | WER (tr-norm-v1) | 6,09 % |
| disco-eth/WorldSpeech (5 sesiones parlamentarias held-out) | tr_tr / dev | WER (tr-norm-v1) | 8,57 % |
| disco-eth/WorldSpeech (10 sesiones parlamentarias held-out) | tr_tr / test | WER (tr-norm-v1) | 9,48 % |
| ymoslem/MediaSpeech | tr / train | WER (tr-norm-v1) | 10,16 % |

No se han publicado en la información proporcionada resultados comparativos con otros modelos (el informe completo se remite al repositorio de GitHub del autor).

## Requisitos de hardware

- **VRAM estimada para inferencia:** en float16, el peso del modelo ocupa aproximadamente 3,1 GB (1,54 B parámetros), por lo que se recomienda un mínimo de ~4–6 GB de VRAM para inferencia con margen de caché y procesamiento de audio. Las versiones CTranslate2/cuantizadas pueden reducir este requisito, aunque los tamaños concretos no están disponibles.
- **GPU recomendadas:** para producción de alto throughput, tarjetas con 16 GB o más (A10G, L4, A100 o H100). Para uso puntual, cualquier RTX con 6 GB o más puede ejecutarlo en float16.
- **¿Cabe en consumer GPU?:** sí; en tarjetas como RTX 3060 (6 GB), RTX 4080 o RTX 4090, habitualmente en float16. Los requisitos exactos según cuantización no se especifican.
- **Opciones de despliegue:** `transformers` (float16) y CTranslate2 / `faster-whisper`, según indican los tags del modelo. vLLM, Ollama o TGI no se mencionan para este modelo (al ser ASR, es habitual usar scripts de Whisper o faster-whisper).
- **Latencia y throughput estimados:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento turco (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bitig Large 1.0 | 1,54 B | 30 s (estándar Whisper) | 4,69–10,16 % según dataset (tr-norm-v1) | Apache-2.0 | Hugging Face (turkishai y turkish-sa-asr) |
| openai/whisper-large-v3 | 1,55 B | 30 s | no disponible para turco en esta ficha | Apache-2.0 | Hugging Face |
| Kashgari Large 1.0 | no disponible | no disponible | no disponible (modelo hermano de investigación, más datos) | no disponible (uso solo de investigación) | Hugging Face (turkish-sa-asr) |

No hay más comparaciones publicadas en la información proporcionada.

## Limitaciones y advertencias

- **Solo turco:** el modelo está entrenado y evaluado únicamente en `tr`; no se han documentado capacidades multilingües.
- **Métricas no verificadas:** todos los resultados del model-index tienen `verified: false`; deben tratarse como declaraciones del autor.
- **Riesgo de alucinación y errores en dominios:** aunque mejora en mayúsculas y puntuación, el WER en medios (10,16 %) y sesiones parlamentarias (8,57–9,48 %) es mayor que en corpus limpios; en audio ruidoso o vocabulario muy específico pueden aparecer sustituciones y puntuación incorrecta.
- **Licencia Apache-2.0 con atribución:** el repositorio de `turkishai` es una copia; el autor indica que para citación debe usarse la versión original `turkish-sa-asr/bitig-large-v1.0` y conservar `LICENSE` y `NOTICE`.
- **Modelo hermano no comercial:** `kashgari-large-v1.0` es solo para investigación; no debe confundirse con Bitig para uso en producción.
- **Uso en producción:** precisión y latencia dependen del motor de despliegue; los requisitos de cuantización y rendimiento exactos no están documentados.
- **Sesgos:** no se proporciona información sobre sesgos demográficos o dialectales del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/bitig-large-v1.0
- Versión original del modelo: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Informe y código en GitHub: https://github.com/Coflazo/turkish-sa-asr
- Modelo hermano de investigación: https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Tarjeta de demostración: https://turkishai-blog.static.hf.space/kartlar/bitig-large-v1-0.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Otros modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
