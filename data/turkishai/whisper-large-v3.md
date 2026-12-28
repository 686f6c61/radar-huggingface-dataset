# turkishai/whisper-large-v3

## Resumen

`turkishai/whisper-large-v3` es una réplica publicada en Hugging Face del modelo Whisper large-v3 de OpenAI, orientada al reconocimiento automático del habla (ASR) y a la traducción de voz. El autor, la cuenta turkishai, conserva los pesos originales de `openai/whisper-large-v3` y aporta una model card propia en turco con ejemplos de alineación temporal a nivel de palabra y material didáctico. El repositorio se publicó el 24 de diciembre de 2026 y se actualizó el 27 de diciembre de 2026; acumula 47 descargas y 0 «likes».

Whisper es un modelo encoder-decoder basado en transformer que transcribe audio en más de 90 idiomas y traduce al inglés, con capacidad demostrada de generalización zero-shot gracias a un entrenamiento con más de 5 millones de horas de audio etiquetado de forma débil. La versión large-v3 mantiene la arquitectura de large y large-v2, con dos cambios: el espectrograma de entrada usa 128 bins Mel en lugar de 80 y se añade un token de idioma para el cantonés. Según la model card, reduce los errores entre un 10 % y un 20 % frente a large-v2 en una amplia variedad de idiomas.

Su relevancia práctica radica en que es un checkpoint de referencia para transcripción multilingüe y subtitulado, disponible con licencia Apache 2.0 y compatible con los pipelines de ASR de Transformers. Al tratarse de una copia de pesos sin cambios, cualquier evaluación de rendimiento debe remitirse al modelo original de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | 99 idiomas listados, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, JAX |

## Arquitectura y entrenamiento

Whisper large-v3 es un transformer encoder-decoder que recibe espectrogramas log-Mel y genera tokens de texto, incluyendo tokens especiales de idioma, tarea (transcripción o traducción) y marcas temporales. Frente a large y large-v2, la entrada pasa de 80 a 128 bins Mel y se incorpora un token de idioma específico para el cantonés; el resto de la arquitectura se mantiene idéntica.

El entrenamiento original descrito en la model card combina 1 millón de horas de audio etiquetado de forma débil y 4 millones de horas de audio pseudo-etiquetado generado con Whisper large-v2, durante 2,0 épocas sobre esa mezcla. El trabajo de referencia es «Robust Speech Recognition via Large-Scale Weak Supervision» (Radford et al., OpenAI, arXiv:2212.04356). La model card no menciona fases de RLHF, DPO ni ajuste por preferencias. Esta copia de turkishai no introduce cambios en los pesos: reproduce el checkpoint `openai/whisper-large-v3` en la revisión `06f233fe06e710322aca913c1bc4249a0d71fce1`.

## Capacidades

- Reconocimiento automático del habla multilingüe en aproximadamente 99 idiomas, con detección automática del idioma de origen.
- Traducción de voz a texto en inglés desde los idiomas soportados.
- Marcas temporales a nivel de segmento y alineación temporal a nivel de palabra, que la model card de turkishai ilustra con ejemplos de subtitulado en turco.
- Procesamiento de audio de longitud arbitraria mediante segmentación en ventanas de 30 s en el pipeline `automatic-speech-recognition` de Transformers.
- Robustez zero-shot en dominios y conjuntos de datos no vistos, según el artículo de OpenAI.
- No dispone de tool calling, function calling, modo agente ni capacidades de visión; es un modelo exclusivamente de audio a texto.

## Casos de uso

- Subtitulado automático de vídeo en turco y otros idiomas: el modelo genera transcripciones con marcas temporales que se convierten directamente en ficheros SRT, y la alineación por palabra permite ajustar el inicio de cada subtítulo al primer fonema audible.
- Traducción de contenido audiovisual al inglés: el modo de traducción de Whisper permite obtener versiones en inglés de pódcast, entrevistas o clases sin pasar por un sistema de traducción textual intermedio.
- Atención al cliente con análisis de llamadas: transcripción masiva de grabaciones para extraer motivos de contacto, cumplimiento y palabras clave, aprovechando la cobertura de casi un centenar de idiomas.
- Generación de actas y resúmenes de reuniones: la transcripción con marcas temporales se pasa a un LLM posterior para segmentar por hablante aproximado y resumir acuerdos.
- Accesibilidad y documentación de aulas: la model card de turkishai propone usar el dataset `ysdede/khanacademy-turkish` para marcar términos concretos y comparar los tiempos predichos por el modelo con la escucha manual.
- Indexación de archivos de audio para búsqueda: transcripción de un archivo histórico de grabaciones para construir un índice de texto recuperable por búsqueda semántica.
- Etiquetado de datos de entrenamiento ASR: uso del modelo como generador de pseudo-etiquetas para corpus de idiomas con poca cobertura, el mismo procedimiento empleado en el entrenamiento de large-v3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta copia no incluye tablas de WER por idioma ni comparativas numéricas; solo cita la mejora del 10 % al 20 % en reducción de errores frente a Whisper large-v2 reportada por OpenAI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamaño del repositorio es de 24,7 GB, lo que incluye pesos en varios formatos (PyTorch, safetensors y JAX) y no permite derivar una cifra fiable de memoria por copia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: el pipeline `automatic-speech-recognition` de Hugging Face Transformers con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, con `torch_dtype` en float16 cuando hay CUDA disponible y uso de `safetensors`. La model card no detalla compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkishai/whisper-large-v3 | no disponible | 30 s por segmento | 99 | Apache 2.0 | Hugging Face (47 descargas) |
| openai/whisper-large-v3 | no disponible | 30 s por segmento | 99 | Apache 2.0 | Hugging Face (checkpoint de referencia) |
| openai/whisper-large-v2 | no disponible | 30 s por segmento | mismo conjunto sin token de cantonés | Apache 2.0 | Hugging Face |

La diferencia sustantiva entre esta copia y el modelo original radica en la model card y el material didáctico en turco, no en los pesos. Frente a large-v2, la model card reporta una reducción de errores del 10 % al 20 % y un espectrograma de 128 bins Mel. No hay datos de benchmarks de esta copia que permitan una comparación cuantitativa independiente; para cifras de WER por idioma conviene consultar el artículo original y el leaderboard `hf-asr-leaderboard`.

## Limitaciones y advertencias

- Los pesos son idénticos a los de `openai/whisper-large-v3`; no hay evidencia de ajuste específico para turco ni de validación adicional por parte de turkishai.
- Riesgo de alucinación reconocido en modelos Whisper: en audio con silencio, ruido o música pueden aparecer transcripciones inventadas o bucles repetitivos.
- La model card no documenta sesgos demográficos, acento, dialecto ni calidad de micrófono; el rendimiento varía notablemente entre idiomas de altos y bajos recursos.
- El repositorio ocupa 24,7 GB y contiene copias redundantes de pesos en varios formatos; debe descargarse solo el fichero necesario para el framework elegido.
- La licencia Apache 2.0 permite uso comercial, pero la copia no añade ninguna garantía sobre precisión ni idoneidad en producción.
- La información de la model card procede en parte de la ficha original de OpenAI y Hugging Face, según reconoce el propio autor.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/whisper-large-v3
- Modelo original: https://huggingface.co/openai/whisper-large-v3
- Revisión exacta de los pesos: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Artículo de referencia: https://huggingface.co/papers/2212.04356 (arXiv:2212.04356)
- Ficha ilustrada de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/whisper-large-v3.html
- Artículo relacionado sobre datos de audio en turco: https://turkishai-blog.static.hf.space/posts/turkce-ses-verisi.html
- Índice de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Dataset de ejemplo: https://huggingface.co/datasets/ysdede/khanacademy-turkish
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
