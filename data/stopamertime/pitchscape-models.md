# stopamertime/pitchscape-models

## Resumen

`stopamertime/pitchscape-models` es un repositorio de modelos en formato ONNX que constituyen el conjunto de inferencia del proyecto Pitchscape, una aplicacion de analisis y separacion de audio musical que se ejecuta tanto en navegador (ONNX Runtime Web sobre WebGPU) como en servidor. No es un modelo unico ni entrenado por el autor: es un empaquetado de 16 ficheros ONNX que reune modelos de terceros ya existentes (Whisper medium, Demucs, CREPE, Basic Pitch, Silero VAD, wav2vec 2.0, MMS, Mel-Band RoFormer y ADTOF) convertidos a ONNX o copiados sin cambios desde sus distribuciones originales.

El repositorio ocupa 13,5 GB y esta orientado a tareas de procesamiento de audio: deteccion de actividad vocal, transcripcion de voz, separacion de fuentes (vocales, bateria y seis pistas en Demucs), transcripcion de notas polifonicas, estimacion de tono, transcripcion automatica de bateria y alineamiento forzado multilingue. Cada fichero conserva la licencia de su autor original, que el propio autor documenta de forma explicita en la model card.

Su relevancia es practica: ofrece un punto de descarga unico con manifiesto de tamanos y hashes SHA-256 para desplegar un pipeline completo de analisis musical en local o en navegador, evitando la conversion manual a ONNX de cada componente. No incluye pesos en safetensors ni GGUF, ni parametros, contexto o idiomas propios, porque agrega modelos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agregado de modelos ONNX de terceros (transformer encoder-decoder, Hybrid Transformer Demucs, CNN, RNN, wav2vec 2.0, Mel-Band RoFormer) |
| Parametros totales | No disponible (agregado de 16 ficheros; no se publica el recuento por modelo) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (depende de cada componente; Whisper medium usa ventanas de 30 s de audio) |
| Tipos de cuantizacion | float32 y float16 en los ficheros ONNX; no se documentan cuantizaciones int8/int4 |
| Idiomas soportados | No disponible como conjunto; Whisper medium es multilingue, `align_en` solo ingles y `align_mms` cubre mas de 1000 idiomas |
| Licencia | Mixta por fichero: MIT, Apache-2.0, CC BY-NC-SA 4.0 y CC BY-NC 4.0 (ver tabla de componentes) |
| Formato de pesos | ONNX (`.onnx`) y un `whisper_medium.json` con tokenizer y tokens suprimidos |

Componentes incluidos y licencia de cada uno:

| Fichero | Componente | Licencia | Tamano |
|---|---|---|---|
| `silero_vad_v6.onnx` | Silero VAD v6 | MIT | 1,2 MB |
| `whisper_medium_encoder_f32.onnx` | Whisper medium encoder (float32) | MIT | 1430,4 MB |
| `whisper_medium_decoder_f32.onnx` | Whisper medium decoder (float32) | MIT | 1625,3 MB |
| `whisper_medium_encoder.onnx` | Whisper medium encoder (float16) | MIT | 715,3 MB |
| `whisper_medium_decoder.onnx` | Whisper medium decoder (float16) | MIT | 812,7 MB |
| `whisper_medium.json` | Tokenizer y tokens suprimidos | MIT | 0,8 MB |
| `htdemucs_6s.onnx` | Demucs htdemucs_6s (6 fuentes) | MIT | 114,6 MB |
| `adtof_frame_rnn.onnx` | ADTOF Frame_RNN (transcripcion de bateria) | CC BY-NC-SA 4.0 | 2,2 MB |
| `crepe_full.onnx` | CREPE pitch tracker "full" | MIT | 89,0 MB |
| `basic_pitch.onnx` | Basic Pitch (transcripcion polifonica) | Apache-2.0 | 0,2 MB |
| `align_en.onnx` | wav2vec 2.0 base LibriSpeech 960h (float16) | MIT | 189,0 MB |
| `align_en_f32.onnx` | wav2vec 2.0 base LibriSpeech 960h (float32) | MIT | 377,8 MB |
| `align_mms.onnx` | MMS forced aligner (float16) | CC BY-NC 4.0 | 631,4 MB |
| `align_mms_f32.onnx` | MMS forced aligner (float32) | CC BY-NC 4.0 | 1262,3 MB |
| `vocals_mbr.onnx` | Mel-Band RoFormer vocal separation (float16) | MIT | 462,3 MB |
| `vocals_mbr_f32.onnx` | Mel-Band RoFormer vocal separation (float32) | MIT | 918,6 MB |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: agrega y exporta a ONNX modelos de terceros. La conversion se realiza con scripts del repositorio Pitchscape (`tools/export_models.py`, `tools/export_whisper.py`, `tools/export_align.py`, `tools/export_vocals.py`). Algunos ficheros se copian sin modificar desde sus paquetes originales (Silero VAD desde faster-whisper 1.2.1, Basic Pitch desde el paquete `basic-pitch` 0.4.0, ADTOF desde `thebluescreen/adtof-drums-onnx`).

Las arquitecturas subyacentes abarcan varios tipos: Whisper medium es un transformer encoder-decoder con ventanas de audio de 30 segundos; Demucs htdemucs_6s es un Hybrid Transformer Demucs exportado sin su STFT e iSTFT; CREPE es una red convolucional que devuelve 360 probabilidades de bins de tono; Basic Pitch es una CNN ligera agnostica al instrumento; wav2vec 2.0 base es un modelo de representacion de voz fine-tuned en LibriSpeech 960h; MMS es un alineador forzado multilingue; Mel-Band RoFormer es una arquitectura transformer para separacion vocal; ADTOF Frame_RNN es una RNN para transcripcion de bateria. No se documentan datos de entrenamiento propios, numero de tokens, ni procesos de RLHF o DPO, porque no hubo entrenamiento en este repositorio.

## Capacidades

- Deteccion de actividad vocal (VAD) mediante Silero VAD v6.
- Transcripcion automatica de voz multilingue con Whisper medium, con soporte de filtrado por VAD y supresion de tokens configurable via `whisper_medium.json`.
- Separacion de fuentes musicales en seis pistas con Demucs htdemucs_6s.
- Separacion vocal especifica con Mel-Band RoFormer.
- Transcripcion de notas polifonicas e independiente del instrumento con Basic Pitch.
- Estimacion de tono (pitch tracking) con CREPE en 360 bins.
- Transcripcion automatica de bateria con ADTOF Frame_RNN.
- Alineamiento forzado en ingles (wav2vec 2.0) y multilingue (MMS, mas de 1000 idiomas).
- Ejecucion en navegador mediante ONNX Runtime Web sobre WebGPU, y en servidor con los proveedores CPU, CUDA y WebGPU de ONNX Runtime.
- No soporta generacion de texto, codigo, razonamiento, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Transcripcion de voz en el navegador: Whisper medium en ONNX con proveedor WebGPU permite transcribir audio del usuario sin enviar datos a un servidor, usando Silero VAD para segmentar y `whisper_medium.json` para la configuracion de tokens.
- Separacion de pistas para produccion musical: Demucs htdemucs_6s separa una mezcla en seis fuentes (voces, bateria, bajo y otros) en local, util para remezclas, karaoke o practica instrumental.
- Extraccion de voz para pipelines de ASR: Mel-Band RoFormer aisla la voz antes de pasar el audio por Whisper, mejorando la transcripcion en grabaciones con musica de fondo.
- Transcripcion de partituras aproximadas: Basic Pitch convierte audio polifonico en notas MIDI, util para musicos que quieren digitalizar ideas rapidamente.
- Analisis de afinacion y entonacion: CREPE estima el tono por frame, aplicable a herramientas de correccion vocal o analisis de interpretacion.
- Transcripcion de bateria para educacion musical: ADTOF Frame_RNN genera eventos de bateria a partir de audio, util en plataformas de aprendizaje o analisis ritmico.
- Sincronizacion de letras o subtitulos: los alineadores wav2vec 2.0 (ingles) y MMS (multilingue) permiten alinear transcripciones con marcas temporales en audio.
- Deteccion de silencios previa a procesado: Silero VAD v6 filtra segmentos sin voz antes de invocar modelos mas costosos como Whisper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta metricas de WER, SDR, precision de transcripcion ni latencias; solo lista ficheros, tamanos y licencias.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del componente. Whisper medium en float16 ronda 1,5-2 GB de pesos mas activaciones; en float32 aproximadamente 3-4 GB. Demucs htdemucs_6s (114,6 MB de pesos) es ligero. Mel-Band RoFormer en float16 ocupa unos 462 MB de pesos. Los alineadores MMS en float32 alcanzan 1,26 GB de pesos.
- GPU recomendadas: cualquier GPU con soporte WebGPU o CUDA para los ficheros float16; los ficheros `_f32` estan pensados para el proveedor CPU de ONNX Runtime y para CUDA.
- Cabe en GPU de consumo: si, los componentes individuales caben en GPUs de 4-8 GB (RTX 3060, RTX 4060, RTX 4090) siempre que se carguen de uno en uno; el conjunto completo de 13,5 GB no cabe simultaneamente en GPUs de consumo.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU) y ONNX Runtime Web sobre WebGPU en navegador; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos modelos.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones.

## Comparativa con modelos similares

| Modelo / agregado | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stopamertime/pitchscape-models` | Agregado ONNX de 16 componentes de audio | 13,5 GB | Mixta (MIT, Apache-2.0, CC BY-NC-SA 4.0, CC BY-NC 4.0) | Hugging Face, ONNX |
| `openai/whisper-medium` | Modelo ASR individual | ~1,5 GB (float16) | MIT | Hugging Face, PyTorch |
| `Systran/faster-whisper-medium` | Whisper medium en CTranslate2 | ~1,5 GB | MIT | Hugging Face, CTranslate2 |
| `facebookresearch/demucs` (htdemucs_6s) | Separacion de fuentes | ~115 MB | MIT | GitHub, PyTorch |
| `KimberleyJSN/melbandroformer` | Separacion vocal | ~462 MB | MIT | Hugging Face, PyTorch |

La ventaja de Pitchscape frente a usar cada modelo por separado es la disponibilidad en ONNX y la ejecucion en navegador via WebGPU, ademas del manifiesto con hashes. La desventaja es la licencia mixta: dos componentes (`adtof_frame_rnn.onnx` y los `align_mms*`) tienen licencias no comerciales, lo que condiciona el uso comercial del agregado completo.

## Limitaciones y advertencias

- Licencia mixta: aunque la mayoria de componentes son MIT o Apache-2.0, `adtof_frame_rnn.onnx` es CC BY-NC-SA 4.0 y `align_mms.onnx` / `align_mms_f32.onnx` son CC BY-NC 4.0. Su uso comercial requiere sustituir o eliminar esos ficheros.
- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; no dispone de tool calling ni capacidades de agente.
- El repositorio no define parametros totales, contexto ni idiomas como conjunto; cada componente tiene sus propias caracteristicas y limites.
- `align_en` solo cubre ingles; para otros idiomas hay que usar MMS, con licencia no comercial.
- Whisper medium puede alucinar en audio con ruido o silencios largos; se recomienda combinarlo con Silero VAD y los tokens suprimidos de `whisper_medium.json`.
- Los ficheros `_f32` duplican el tamano de los float16 y estan pensados para CPU; cargarlos en GPU consume mas VRAM sin mejora garantizada de precision.
- No se publican benchmarks ni latencias, por lo que el rendimiento en produccion debe medirse en el entorno objetivo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria documentada.
- La fecha de creacion indicada (2026-10-16) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos; conviene verificar la integridad de los ficheros con `manifest.json`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stopamertime/pitchscape-models
- Proyecto Pitchscape: https://github.com/stop-amertime/pitchscape
- Whisper medium original: https://huggingface.co/openai/whisper-medium
- faster-whisper medium: https://huggingface.co/Systran/faster-whisper-medium
- Silero VAD: https://github.com/snakers4/silero-vad
- Demucs: https://github.com/facebookresearch/demucs
- ADTOF: https://github.com/MZehren/ADTOF
- ADTOF ONNX: https://huggingface.co/thebluescreen/adtof-drums-onnx
- torchcrepe: https://github.com/maxrmorrison/torchcrepe
- Basic Pitch: https://github.com/spotify/basic-pitch
- Mel-Band RoFormer (checkpoint): https://huggingface.co/KimberleyJSN/melbandroformer
- Mel-Band RoFormer (codigo): https://github.com/KimberleyJensen/Mel-Band-Roformer-Vocal-Model
