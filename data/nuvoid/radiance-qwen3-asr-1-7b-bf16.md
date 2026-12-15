# nuvoid/radiance-qwen3-asr-1.7b-bf16

## Resumen

`nuvoid/radiance-qwen3-asr-1.7b-bf16` es un contenedor en formato Radiance (RAD2) del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B, publicado originalmente por Qwen bajo licencia Apache-2.0. El repositorio no contiene pesos en safetensors ni GGUF, sino un unico fichero `qwen3-asr-1.7b-bf16.rad` de 4,38 GiB (4.705.308.672 bytes) con arquitectura declarada `qwen3asr_bf16`, convertido con la herramienta `rad-convert` de la imagen `stilldeadcode/radiance:2.6.0` a partir de `Qwen/Qwen3-ASR-1.7B-hf` (revision `bcd2b5b7`).

Su relevancia es operativa: permite servir el modelo de ASR dentro del motor Radiance exponiendo endpoints compatibles con la API de OpenAI, en concreto `POST /v1/audio/transcriptions` (multipart) y `WS /v1/realtime` para transcripcion en tiempo real. El autor reporta metricas medidas en su propia infraestructura: aproximadamente 0,22 s de p50 por clip corto, transcripcion de una grabacion de 280 s en unos 3 s y un 3,7 % de WER sobre un conjunto de prueba tipo LibriSpeech.

El modelo tiene 1,7 mil millones de parametros en precision bf16, lo que lo situa en la categoria de ASR compacto desplegable en una sola GPU. La ficha se limita a los datos publicados en el repositorio y en la model card; cualquier especificacion no documentada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3asr_bf16` (contenedor RAD2; arquitectura interna del modelo base no detallada) |
| Parametros totales | 1,7 B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la configuracion de ejemplo fija `max-model-len: 4096`) |
| Tipos de cuantizacion | bf16 (unico fichero publicado) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | Radiance RAD2 (`.rad`), 4,38 GiB; sha256 `97777c985c37ef888540580268fa1cfd9a54e17c239f2f4d73acd6a90856e179` |

## Arquitectura y entrenamiento

El repositorio es una conversion, no un entrenamiento. El autor indica que el proceso se ejecuto el 2026-12-09 con `rad-convert` desde la imagen `stilldeadcode/radiance:2.6.0`, tomando como origen `Qwen/Qwen3-ASR-1.7B-hf` en la revision `bcd2b5b7`, "converted as-is (no recipe, ~5 s, CPU)", es decir, sin receta de conversion personalizada y en unos 5 segundos sobre CPU. El resultado es un unico fichero RAD2 con arquitectura `qwen3asr_bf16` y un fichero `.sha256` asociado.

No se documentan en la informacion disponible los detalles de arquitectura interna del modelo base (tipo de encoder de audio, decoder, atencion, etc.), el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones tecnicas del modelo original. Lo unico especifico del contenedor es el soporte del motor Radiance para decodificacion de audio mediante ffmpeg integrado, con soporte de ogg/opus, webm, wav, mp3, m4a y flac.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en modo fichero, via `POST /v1/audio/transcriptions` con multipart compatible con OpenAI.
- Transcripcion en tiempo real mediante WebSocket en `WS /v1/realtime`.
- Decodificacion de audio integrada con ffmpeg: ogg/opus, webm, wav, mp3, m4a y flac.
- Procesamiento por lotes en el motor: la configuracion de ejemplo usa `max-num-seqs: 8` y `tp: 1`.
- No se documenta soporte de marcas de tiempo por palabra ("no word timestamps").
- La temperatura debe fijarse a 0 (`temperature` must be 0).
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling, agentes, vision ni audio understanding mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo procesa ficheros de audio en formatos habituales (wav, mp3, m4a, flac) a traves del endpoint multipart, con un rendimiento reportado de 280 s de audio transcritos en unos 3 s, adecuado para pipelines de actas automaticas.
- Subtitulado y archivado de contenido audiovisual: la decodificacion integrada de webm y ogg/opus permite alimentar directamente grabaciones de video o audio comprimido sin preprocesado externo.
- Atencion al cliente con transcripcion en tiempo real: el endpoint `WS /v1/realtime` habilita el envio de audio en streaming para agentes de voz o sistemas de analitica de llamadas en directo.
- Integracion en aplicaciones existentes compatibles con la API de OpenAI: al exponer `POST /v1/audio/transcriptions`, los clientes que ya usan el esquema multipart de OpenAI pueden redirigirse al motor Radiance sin cambios de codigo.
- Despliegue en flotas con multiples modelos: el ejemplo `fleet.yaml` con `priority: 50`, `tp: 1` y `max-num-seqs: 8` muestra que el modelo esta pensado para convivir con otros modelos en un mismo nodo de servicio.
- Evaluacion y benchmarking interno de ASR: el autor reporta un 3,7 % de WER sobre un conjunto tipo LibriSpeech, lo que permite usar el contenedor como referencia reproducible en pruebas de calidad de transcripcion.
- Procesado de notas de voz y mensajes cortos: la latencia reportada de aproximadamente 0,22 s de p50 por clip corto encaja en flujos interactivos donde el usuario espera la transcripcion casi inmediata.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| WER | 3,7 % | Conjunto de prueba tipo LibriSpeech ("dummy set"), segun el autor |
| Latencia p50 | ~0,22 s | Por clip corto |
| Throughput | 280 s de audio en ~3 s | Grabacion larga, aproximadamente 93x tiempo real |
| Conversion | ~5 s en CPU | `rad-convert`, sin receta |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son mediciones del autor de la conversion, no de una evaluacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 4,38 GiB en bf16, por lo que se necesita al menos esa cantidad mas el overhead de KV cache y buffers de audio; con `max-model-len: 4096` y `max-num-seqs: 8` el consumo real sera superior al tamano de los pesos.
- GPU recomendadas: no se especifican modelos concretos en la documentacion; por tamano, el modelo cabe en GPUs de 8 GB o superiores en bf16, y con holgura en A100, H100, L40S o RTX 4090.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090 (24 GB) y en tarjetas de 8-12 GB si el motor Radiance permite el reparto o la reduccion de `max-num-seqs`.
- Opciones de despliegue: motor Radiance (`stilldeadcode/radiance:2.6.0`), con configuracion via `fleet.yaml`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: ~0,22 s p50 por clip corto y ~3 s para 280 s de audio, segun mediciones del autor.
- Requisito especifico: `temperature` debe ser 0; no hay soporte de marcas de tiempo por palabra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nuvoid/radiance-qwen3-asr-1.7b-bf16` | 1,7 B | no disponible | Radiance RAD2 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen3-ASR-1.7B-hf` | 1,7 B | no disponible | safetensors (formato origen) | Apache-2.0 | Hugging Face (modelo base) |
| Whisper large-v3 (referencia de categoria) | ~1,55 B | 30 s de audio por ventana | safetensors / GGUF / CTranslate2 | MIT | Amplia, multiples runtimes |

La comparativa se limita al modelo base del que deriva y a Whisper large-v3 como referencia de la misma categoria de ASR compacto; no se dispone de datos de benchmarks comparativos en la informacion proporcionada. La diferencia clave frente al modelo base es el formato: este repositorio solo sirve para el motor Radiance, mientras que `Qwen/Qwen3-ASR-1.7B-hf` es el punto de partida en safetensors.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-15, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.
- Es una conversion de terceros (`nuvoid`), no publicada por Qwen; la calidad del contenedor depende de la herramienta `rad-convert` y de la revision `bcd2b5b7` del modelo origen.
- El formato `.rad` es propietario del motor Radiance: no es portable a vLLM, llama.cpp, Ollama, TGI ni a la libreria `transformers` sin reconvertir.
- Restriccion funcional: `temperature` debe ser 0 y no se soportan marcas de tiempo por palabra, lo que limita casos de uso que requieran alineacion temporal.
- No se documentan los idiomas soportados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- El WER del 3,7 % procede de un "dummy set" tipo LibriSpeech, no de una evaluacion independiente ni de audio real en condiciones de ruido, acentos o dominios especificos.
- Riesgo de alusiones incorrectas en nombres propios, cifras y terminos tecnicos inherente a todo sistema ASR; no se documentan mecanismos de mitigacion.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar la atribucion a Qwen y revisar los terminos del modelo base.
- No se detalla el consumo de VRAM real con `max-num-seqs: 8` y `max-model-len: 4096`; debe medirse antes de dimensionar infraestructura.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nuvoid/radiance-qwen3-asr-1.7b-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Organizacion Qwen en Hugging Face: https://huggingface.co/Qwen
- Imagen del motor Radiance citada en la model card: `stilldeadcode/radiance:2.6.0` (no se proporciona URL)
- Fichero de checksum: `qwen3-asr-1.7b-bf16.rad.sha256` dentro del repositorio
