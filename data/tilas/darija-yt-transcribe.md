# Tilas/darija-yt-transcribe

## Resumen

darija-yt-transcribe es un pipeline de reconocimiento automatico del habla (ASR) empaquetado como repositorio de Hugging Face por el usuario Tilas, orientado especificamente al darija marroqui con code-switching hacia frances, ingles y arabe estandar moderno (MSA). No se trata de un modelo de pesos unicos, sino de una orquestacion de varias etapas (descarga, preprocesado, segmentacion por VAD, transcripcion, identificacion de idioma, puntuacion de calidad y deteccion de solapamiento) que se ejecuta sobre la plataforma Modal y publica el resultado como dataset Parquet en Hugging Face.

La etapa de transcripcion delega en dos modelos intercambiables: por defecto `mistralai/Voxtral-Mini-4B-Realtime-Arabic` (Apache-2.0, transformers, bf16, decodificacion greedy con 480 ms de retardo) y, como alternativa, `fihriaLab/fihrIA-ASR-1.7B` (un fine-tune de Qwen3-ASR-1.7B, Apache-2.0). El pipeline esta pensado como paso de extraccion de un corpus ASR de darija, y su valor practico es convertir videos de YouTube en clips de 2 a 20 segundos con transcripcion, marcas temporales y metadatos de calidad.

Es relevante ahora porque el darija marroqui es un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales, y este repositorio ofrece una receta reproducible y economica (el autor reporta aproximadamente 0,13 USD por un clip de noticias de 289 segundos procesado en Modal) para construir datos de entrenamiento o transcripciones con trazabilidad de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline multi-etapa; transcripcion con Voxtral-Mini-4B-Realtime-Arabic (transformer) o fihrIA-ASR-1.7B (Qwen3-ASR) |
| Parametros totales | 4B (Voxtral, por defecto) o 1.7B (fihrIA, alternativo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (procesa clips de 2 a 20 s) |
| Tipos de cuantizacion | bf16 en ambos modelos de transcripcion; no se documentan otras |
| Idiomas soportados | ar (darija marroqui), fr, en; code-switching con MSA |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repos de Voxtral y fihrIA); salida en Parquet + FLAC |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: es codigo de orquestacion. La etapa de descarga usa `yt-dlp` en la maquina local (porque YouTube bloquea las IPs de datacenter de Modal) y sube el audio a un Volume. El preprocesado convierte a WAV mono de 16 kHz con normalizacion de sonoridad EBU R128 (`loudnorm=I=-23`). La segmentacion emplea Silero VAD y fusiona regiones de habla en clips de 2 a 20 segundos con unos 200 ms de padding, identificando cada clip como `{video_id}_{start_ms}_{end_ms}`.

La transcripcion se ejecuta en GPU L4 de Modal. Con Voxtral se usa transformers en bf16, decodificacion greedy, 480 ms de retardo y batching por longitud de clip, almacenando log-probabilidades por token, las cinco alternativas principales y tiempos de palabra a nivel de chunk (un paso de decoder equivale a 80 ms). Con fihrIA se usa qwen-asr 0.0.6 en bf16 y greedy, guardando log-probabilidades por token y confianza por palabra, sin tiempos internos al clip. Despues se aplica identificacion de idioma con SpeechBrain VoxLingua107, puntuacion de calidad por clip (solo Voxtral) y deteccion de habla solapada con pyannote `segmentation-3.0`. Cada etapa es idempotente y cachea por `video_id` mas un hash de la configuracion.

## Capacidades

- Transcripcion de audio a texto en darija marroqui con mezcla de frances, ingles y MSA.
- Segmentacion automatica por actividad de voz (Silero VAD) con clips de 2 a 20 s.
- Marcas temporales en segundos respecto al video original (`start`/`end`).
- Identificacion de idioma por clip mediante SpeechBrain VoxLingua107.
- Puntuacion de calidad por clip y marcado de habla solapada (pyannote).
- Generacion del transcript completo del video en orden temporal (`full_transcript.py`), en `.txt` y `.json`.
- Publicacion de resultados como dataset Parquet con audio FLAC en Hugging Face, privado por defecto.
- Soporte de dos backends ASR intercambiables (`--model voxtral|fihria`).
- Control de solapamiento configurable (`--overlap off|flag|drop`).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un pipeline ASR, no un modelo generativo de proposito general.

## Casos de uso

- Construccion de corpus ASR de darija: el pipeline extrae clips etiquetados con transcripcion, idioma y calidad, listos para entrenar o evaluar modelos de reconocimiento de voz en un idioma de bajos recursos.
- Transcripcion de contenido de YouTube en darija: dado un manifiesto CSV con URLs, se obtiene el transcript completo en orden temporal, util para subtitulado o indexacion de medios.
- Filtrado de datos de entrenamiento por calidad: la etapa de puntuacion y el marcado de solapamiento permiten descartar clips ruidosos o con hablantes superpuestos antes de incorporarlos a un dataset.
- Analisis de code-switching arabe-frances: la identificacion de idioma por clip y las alternativas top-5 por token permiten estudiar cambios de lengua dentro de un mismo video.
- Investigacion linguistica sobre darija: la salida con confianza por palabra y tiempos de chunk facilita el analisis de alineamientos y de incertidumbre del modelo.
- Prototipado rapido de servicios de transcripcion en Modal: el flujo completo cabe en una sola GPU L4 y el autor documenta un coste de aproximadamente 0,13 USD por 289 segundos de audio, lo que lo hace viable para pruebas de concepto.
- Generacion de datasets privados: la publicacion es privada por defecto y se organiza por `run_id`, lo que permite mantener corpus internos sin exponerlos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU L4 en Modal para la etapa de transcripcion (unica etapa que requiere GPU).
- Etapas de descarga, preprocesado, VAD, LID, puntuacion y solapamiento se ejecutan en CPU de Modal.
- Almacenamiento: el Volume de modelos requiere aproximadamente 18 GB para el repo completo de Voxtral-Arabic (contiene dos formatos de pesos) y unos 3,8 GB para fihrIA-ASR.
- Entorno local: Python 3.12 o superior, `yt-dlp` actualizado y, recomendado, un runtime JavaScript (deno) para que `yt-dlp` acceda a todos los formatos de YouTube.
- Despliegue: Modal (plataforma de ejecucion serverless); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta el coste aproximado por video de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| darija-yt-transcribe (Voxtral-Mini-4B-Realtime-Arabic) | 4B | no disponible | ar, fr, en | apache-2.0 | Hugging Face + Modal |
| fihrIA-ASR-1.7B (Qwen3-ASR fine-tune) | 1.7B | no disponible | ar, fr, en | apache-2.0 | Hugging Face |
| Whisper large-v3 | no disponible | no disponible | multilingue | MIT | amplia |

La comparativa con Whisper large-v3 se incluye como referencia de categoria ASR multilingue, pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada. No se documentan benchmarks que permitan situar este pipeline frente a alternativas.

## Limitaciones y advertencias

- No es un modelo unico: requiere Modal, una cuenta de Hugging Face con permisos de escritura y configuracion de secretos, lo que limita su uso a entornos con esas dependencias.
- La descarga debe ejecutarse en local porque YouTube bloquea las IPs de datacenter de Modal; esto impide un despliegue totalmente remoto sin maquina cliente.
- pyannote `segmentation-3.0` esta restringido (gated): hay que aceptar sus condiciones con la misma cuenta de Hugging Face o ejecutar con `--overlap off`.
- La cobertura linguistica se limita a darija, frances, ingles y MSA; no se documenta soporte para otros dialectos arabes.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de precision frente a alternativas.
- El autor advierte de que el codigo es la logica original del proyecto con partes especificas eliminadas; puede contener supuestos no documentados.
- Riesgo de alucinacion y sesgos del modelo subyacente: no documentado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias (pyannote, modelos de terceros) tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tilas/darija-yt-transcribe
- Modelo Voxtral-Mini-4B-Realtime-Arabic: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic
- Modelo fihrIA-ASR-1.7B: https://huggingface.co/fihriaLab/fihrIA-ASR-1.7B
- pyannote segmentation-3.0 (gated): https://huggingface.co/pyannote/segmentation-3.0
- Modal: https://modal.com
- deno (runtime JS para yt-dlp): https://deno.com
