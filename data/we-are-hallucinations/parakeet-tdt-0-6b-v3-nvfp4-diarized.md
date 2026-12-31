# we-are-hallucinations/parakeet-tdt-0.6b-v3-NVFP4-diarized

## Resumen

`parakeet-tdt-0.6b-v3-NVFP4-diarized` es un paquete de reconocimiento automático del habla (ASR) multilingüe con diarización de hablantes, publicado por el usuario `we-are-hallucinations` sobre el modelo base `nvidia/parakeet-tdt-0.6b-v3` (600 M de parámetros, decoder TDT, FastConformer). La aportación no es un entrenamiento nuevo, sino una cuantización post-entrenamiento a NVFP4 (W4A16) realizada con NVIDIA ModelOpt y acoplada a `nvidia/diar_streaming_sortformer_4spk-v2.1` para etiquetar cada segmento con el hablante que lo emite.

El objetivo declarado es minimizar el consumo de VRAM: el autor reporta un incremento medido de 1334 MiB (aproximadamente 1,3 GB) en el perfil de chunks de 120 s, lo que permite mantener un servidor de transcripción con diarización conviviendo con otras cargas en la misma GPU. El repositorio es a la vez modelo y receta: incluye `server.py` y `Dockerfile` para levantar una API compatible con OpenAI Whisper (`/v1/audio/transcriptions`), de modo que cualquier SDK de Whisper puede apuntar a `http://localhost:5092/v1` sin cambios de código.

Es relevante ahora porque propone una alternativa práctica al problema de coste de memoria en ASR con diarización: cuantizar el encoder a 4 bits con activaciones de 16 bits, mantener decoder y embeddings en bf16, y usar atención local en ventana de 256×256 para que el consumo de activaciones no crezca de forma cuadrática con la duración del audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) con atencion local `rel_pos_local_attn` (ventana 256x256) y decoder TDT |
| Parametros totales | 600 M (0.6B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Audio en chunks; perfil verificado con chunks de 120 s (2h26m35s en 74 chunks de 120 s) |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos en 4 bits y activaciones en 16 bits en el encoder; embeddings de entrada y decoder TDT en bf16 |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | `parakeet-tdt-0.6b-v3-nvfp4.pt` (cache de estado cuantizado); tamano del repo 0.5 GB |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un FastConformer de 600 M de parametros con sesion de decodificacion TDT (Token-and-Duration Transducer). Sobre ese checkpoint se aplica cuantizacion post-entrenamiento a NVFP4 mediante NVIDIA ModelOpt con la configuracion `NVFP4_DEFAULT_CFG`: se cuantizan las capas lineales del encoder excluyendo las capas `pre_encode` y `conv`, mientras que los embeddings de entrada y el decoder TDT permanecen en bf16. No hay fine-tuning ni datos adicionales en los pesos; el autor lo describe explicitamente como cuantizacion post-entrenamiento del checkpoint preentrenado de NVIDIA.

La segunda pieza es la diarizacion por peticion mediante `nvidia/diar_streaming_sortformer_4spk-v2.1`, que asigna un identificador de hablante a cada segmento. El servidor expone `verbose_json` con identificadores de hablante por segmento, marcas temporales a nivel de palabra y el idioma detectado. El encoder usa atencion local con ventana de 256×256, lo que limita el consumo de activaciones a aproximadamente 3,3 MB por segundo de audio sin crecimiento cuadratico respecto a la longitud del chunk.

En el plano del despliegue, el arranque en frio cuantiza en memoria (unos 53 s segun el autor) y escribe el state dict a un fichero `.pt` en el directorio de modelos montado; los arranques posteriores reconstruyen el arbol de modulos cuantizado y cargan esa cache directamente sin recalibrar. El servidor libera los modelos tras 5 minutos de inactividad (configurable). No se han publicado datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset del modelo base en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla con deteccion automatica del idioma.
- Diarizacion de hablantes por segmento (hasta 4 hablantes con el componente Sortformer indicado en el nombre).
- Marcas temporales a nivel de palabra en la respuesta `verbose_json`.
- Formatos de salida `json`, `text`, `srt`, `vtt` y `verbose_json`.
- API compatible con OpenAI Whisper (`/v1/audio/transcriptions`), consumible desde los SDK de Whisper.
- Endpoint de streaming SSE que emite los resultados de cada chunk a medida que se completan.
- Cobertura de 25 idiomas europeos (heredada del modelo base).
- Descarga automatica de modelos por inactividad para devolver la GPU a estado libre.
- No incluye reconocimiento de emociones, eventos de audio ni traduccion.

## Casos de uso

- Transcripcion de audiolibros y contenido largo: el autor verifico un audiolibro de 2h26m35s en 74 chunks de 120 s con un 2,50% de WER (2,72% en una unica peticion), lo que lo hace adecuado para pipelines de transcripcion por lotes.
- Actas de reuniones y entrevistas con separacion de interlocutores: la diarizacion por peticion permite etiquetar que hablante pronuncia cada intervencion, y `verbose_json` devuelve los IDs de hablante junto a las marcas temporales a nivel de palabra.
- Subtitulado automatico: la salida directa en `srt` y `vtt`, con timestamps por palabra, encaja en flujos de generacion de subtitulos sin postprocesado de conversiones intermedias.
- Sustitucion directa de endpoints Whisper: al ser compatible con la API de Whisper (`/v1/audio/transcriptions`), cualquier aplicacion existente que use un SDK de Whisper puede apuntar a `http://localhost:5092/v1` sin modificar el codigo cliente.
- Despliegue en GPU compartida: el perfil de 1,3 GB de VRAM permite alojar el servicio en paralelo con otro modelo (por ejemplo, un LLM) sobre una GPU Blackwell de 16 GB, con descarga automatica tras 5 minutos de inactividad.
- Procesado multilingue de llamadas o soporte: el modelo detecta el idioma y transcribe en 25 idiomas europeos, util para grabaciones de atencion al cliente con interlocutores de distintos idiomas.
- Analisis forense y revision de grabaciones largas: la combinacion de salida JSON estructurada, etiquetas de hablante y timestamps por palabra facilita indexar y buscar fragmentos concretos de grabaciones extensas.

## Benchmarks y rendimiento

Los unicos datos proporcionados son los del autor en su model card; no se incluyen comparaciones con modelos similares.

| Metrica | Valor reportado |
|---|---|
| WER audiolibro 2h26m35s (74 chunks de 120 s) | 2,50% |
| WER audiolibro 2h26m35s (peticion unica) | 2,72% |
| Velocidad de transcripcion | ~74x tiempo real |
| Incremento de VRAM (perfil chunks 120 s) | 1334 MiB (~1,3 GB) |
| Memoria de activaciones | ~3,3 MB por segundo de audio |
| Tiempo de cuantizacion en frio | ~53 s |
| Descarga inicial de pesos | ~1,4 GB |
| Tamano del repo | 0,5 GB |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible, por tratarse de un modelo de ASR; tampoco se reportan cifras de WER en los conjuntos publicos tipo FLEURS para cada idioma.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en el perfil verificado de chunks de 120 s; una subida de fichero completo requiere alrededor de 1 GB adicional durante su diarizacion en una sola pasada.
- GPU recomendadas: verificada en una GPU Blackwell de 16 GB (sm_120), requisito derivado del uso de NVFP4.
- Cabida en GPU consumer: si, en tarjetas Blackwell consumer de 16 GB; la cuantizacion NVFP4 es especifica de esa arquitectura, por lo que en generaciones anteriores no aplica sin re-cuantizar.
- Opciones de despliegue: imagen Docker preconstruida `wearehallucinations/parakeet-nvfp4-diar` en Docker Hub, o compilacion desde el `Dockerfile` y `server.py` incluidos en el repo; la exposicion es mediante FastAPI compatible con OpenAI Whisper.
- Latencia y rendimiento: aproximadamente 74x tiempo real en la prueba del audiolibro; el arranque en frio tarda unos 53 s en cuantizar (evitable colocando el fichero `.pt` en el directorio `models/`).
- Entorno: el servidor requiere el arbol de dependencias fijado de CUDA, NeMo y ModelOpt que aporta la imagen; no existe una ruta de ejecucion usando solo el `.pt`.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. La model card no publica comparaciones con alternativas de la misma categoria (por ejemplo, otros modelos Parakeet, Whisper o Canary), por lo que no es posible construir una tabla con parametros, contexto, rendimiento, licencia y disponibilidad de modelos comparables.

| Modelo | Parametros | Contexto de audio | Licencia | Datos comparativos |
|---|---|---|---|---|
| parakeet-tdt-0.6b-v3-NVFP4-diarized | 600 M | chunks de 120 s verificados | cc-by-4.0 | ~74x tiempo real, 2,50% WER en audiolibro |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo ingles y espanol estan verificados (el ingles con el audiolibro completo, el espanol con una muestra de FLEURS y comprobaciones puntuales en frances y aleman). Los 25 idiomas del base se heredan, pero no se han probado en este build.
- Streaming: no es streaming en tiempo real. El endpoint SSE envia resultados de chunks ya transcritos, no una senal de microfono en vivo.
- Parametros ignorados: `language`, `prompt` y `temperature` se aceptan para no romper a los clientes SDK, pero no tienen efecto; el modelo detecta el idioma automaticamente. El campo `model` tampoco enruta, solo se refleja en `verbose_json`.
- Seguridad: no hay autenticacion ni limitacion de tasa. El puerto debe permanecer en localhost o detras de un proxy inverso autenticado antes de exponerlo fuera de la red local.
- Memoria en ficheros largos: una subida de fichero completo retiene aproximadamente 1 GB adicional de VRAM durante su diarizacion de una sola pasada.
- Dependencia de hardware: NVFP4 exige GPU Blackwell (sm_120); no se ha verificado en otras arquitecturas.
- Entorno cerrado: la ejecucion depende de la imagen Docker con el arbol CUDA/NeMo/ModelOpt fijado, lo que anade acoplamiento a la version del entorno.
- Licencia: cc-by-4.0 permite uso comercial con atribucion, pero conviene verificar las obligaciones de las licencias de los modelos base y del componente de diarizacion antes de un despliegue productivo.
- Riesgo de alucinacion y sesgos: la model card no documenta evaluaciones de sesgo ni tasas de alucinacion especificas para este build; las cifras de WER reportadas corresponden a una unica grabacion y un conjunto reducido de comprobaciones.
- Tamano del componente de diarizacion: no se especifica el numero de parametros ni el coste de memoria de `diar_streaming_sortformer_4spk-v2.1` en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/we-are-hallucinations/parakeet-tdt-0.6b-v3-NVFP4-diarized
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Imagen Docker: https://hub.docker.com/r/wearehallucinations/parakeet-nvfp4-diar
- Guia de configuracion (en el repositorio): parakeet-nvfp4-diarization-setup.md
- Papers referenciados en los tags: arxiv:2509.14128, arxiv:2507.18446, arxiv:2304.06795 (https://arxiv.org/abs/2509.14128, https://arxiv.org/abs/2507.18446, https://arxiv.org/abs/2304.06795)
