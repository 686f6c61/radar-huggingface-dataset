# telosnex/fonnx

## Resumen

`telosnex/fonnx` es un repositorio de artefactos ONNX que da soporte al proyecto fonnx, una librería que ejecuta modelos ONNX en Flutter en todas las plataformas (móvil, escritorio y web). No es un modelo único entrenado por el autor, sino una colección curada de pesos ONNX de terceros, exportados o convertidos a formatos cuantizados (int8, uint8, 4-bit) y fijados por commit y SHA-256 para que las aplicaciones publicadas puedan descargarlos de forma reproducible.

El repositorio agrupa modelos de varias categorías: reconocimiento de voz (Cohere Transcribe 2.0 en variantes large y nano, Parakeet TDT 0.6B v3, SenseVoiceSmall, FastConformer multilingüe, Whisper tiny/base/small), detección de actividad de voz (Silero VAD v6.2.1), segmentación de hablante (pyannote segmentation 3.0), síntesis de voz (Kokoro-82M con voces y diccionarios de pronunciación), embeddings de texto (all-MiniLM-L6-v2, msmarco-MiniLM-L-6-v3, potion-base-8M y 32M), detección de inyección de prompt (Wolf Defender Edge), identificación de tipo de fichero (Google Magika) y un keyword spotter Zipformer de 3M parámetros.

Su relevancia es práctica: permite a desarrolladores Flutter integrar inferencia local de audio, texto y seguridad sin depender de servicios en la nube, con un tamaño total de repositorio de 10,3 GB y licencias heterogéneas (Apache-2.0, MIT, CC-BY-4.0, FUTO Model Weights License 1.0, FunASR Model License y per-file).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion heterogenea de modelos ONNX: encoder-decoder (Whisper, Cohere Transcribe), CTC/TDT (FastConformer, Parakeet, SenseVoice), TTS (Kokoro-82M), VAD (Silero), segmentacion (pyannote), embeddings (MiniLM, potion), clasificacion (Wolf Defender, Magika), keyword spotting (Zipformer) |
| Parametros totales | No disponible (depende del fichero; el keyword spotter Zipformer es de 3M, potion-base-8M y 32M, Kokoro-82M, Parakeet 0.6B; el resto no disponible) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8, uint8, 4-bit, int8/int4 embeddings, weight-only x86; tambien pesos sin cuantizar en algunos ficheros |
| Idiomas soportados | No disponible de forma agregada; Kokoro incluye 28 voces en ingles (US/GB); FastConformer y SenseVoice son multilingues; Cohere Transcribe 2.0 segun su model card original |
| Licencia | per-file (Apache-2.0, MIT, CC-BY-4.0, FUTO Model Weights License 1.0, FunASR Model License) |
| Formato de pesos | ONNX (.onnx), JSON de diccionarios y manifiestos, BIN de voces y tokenizers |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: actúa como capa de empaquetado y fijado de versiones. Cada fichero proviene de un modelo fuente identificado por su repositorio y commit exacto, y en varios casos ha sido exportado a ONNX por terceros (sherpa-onnx, onnx-community) o por el propio equipo de fonnx. Las modificaciones de fonnx son mínimas y documentadas: renombrado de ficheros, división del export de Kokoro-82M en un modelo de prosodia y un decoder, y conversión de tokenizers y reglas de tokenización.

La arquitectura concreta depende de cada artefacto. Cohere Transcribe 2.0 large se distribuye como export ONNX de encoder en 8 bits y la variante nano en 4 bits. Parakeet TDT 0.6B v3 y SenseVoiceSmall se exportan en int8 con encoder, decoder y joiner separados. Kokoro-82M se exporta en uint8. Wolf Defender Edge se ofrece en int8/int4 con embeddings cuantizados y variante weight-only para x86. No se documentan en la información disponible detalles de datasets de entrenamiento, número de tokens, ni procesos de RLHF o DPO, ya que corresponden a los modelos originales y no al repositorio de empaquetado.

## Capacidades

- Reconocimiento de voz (ASR) multilingüe y en inglés mediante Cohere Transcribe 2.0 (large y nano), Parakeet TDT 0.6B v3, SenseVoiceSmall, FastConformer CTC multilingüe y Whisper tiny/base/small.
- Detección de actividad de voz con Silero VAD v6.2.1.
- Segmentación de hablante con pyannote segmentation 3.0 (diarización).
- Síntesis de voz (TTS) con Kokoro-82M, incluidas 28 voces en inglés (US y GB), diccionarios de pronunciación misaki y un modelo G2P de respaldo.
- Keyword spotting en streaming con Zipformer 3M (GigaSpeech).
- Embeddings de texto para búsqueda semántica y recuperación con all-MiniLM-L6-v2, msmarco-MiniLM-L-6-v3, potion-base-8M y potion-base-32M.
- Detección de inyección de prompt con Wolf Defender Edge (clasificador).
- Identificación de tipo de fichero con Google Magika.
- Ejecución multiplataforma en Flutter vía ONNX Runtime, con descarga de artefactos fijados por commit y SHA-256.
- No es un modelo generativo de texto ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Transcripción local en apps móviles Flutter: integrar Cohere Transcribe 2.0 nano (4-bit) o Whisper tiny para dictado y notas de voz sin enviar audio a servidores, aprovechando el tamaño reducido de los exports cuantizados.
- Subtitulado y transcripción de reuniones en escritorio: usar Parakeet TDT 0.6B v3 o FastConformer multilingüe en int8 junto con Silero VAD para segmentar turnos de habla y pyannote para separar hablantes.
- Asistentes de voz con TTS local: Kokoro-82M en uint8 con sus 28 voces y diccionarios misaki permite generar respuestas habladas en inglés dentro de la app, sin latencia de red.
- Búsqueda semántica offline en aplicaciones Flutter: potion-base-8M o 32M y MiniLM generan embeddings en dispositivo para indexar y recuperar documentos locales.
- Detección de comandos de voz (wake words): el keyword spotter Zipformer 3M es lo bastante pequeño para ejecutarse de forma continua en segundo plano en móvil.
- Protección frente a inyección de prompt en asistentes con LLM: Wolf Defender Edge clasifica entradas del usuario antes de pasarlas a un modelo generativo, en variantes int8/int4 para CPU x86 o ARM.
- Clasificación de ficheros subidos por el usuario: Magika identifica el tipo real de contenido antes de procesarlo, útil en apps de gestión documental.
- Pipeline de audio completo en una sola app: VAD (Silero) más ASR (Whisper o Parakeet) más diarización (pyannote) más TTS (Kokoro) cubre grabación, transcripción, atribución de hablantes y respuesta hablada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: depende del artefacto. Los modelos pequeños (Silero VAD, Magika, potion-8M, MiniLM, Zipformer 3M) caben en decenas o cientos de MB. Kokoro-82M en uint8 ronda unas decenas de MB. Parakeet 0.6B y SenseVoiceSmall en int8 requieren del orden de 1 GB. Cohere Transcribe 2.0 large en 8 bits y Whisper small son los artefactos más pesados del repositorio (el repo completo ocupa 10,3 GB).
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, los modelos pequeños funcionan en CPU; los ASR grandes se benefician de GPU (RTX 3060/4090, A100, H100) aunque no hay datos publicados de throughput.
- Compatibilidad con GPU de consumo: los modelos cuantizados int8/4-bit están pensados para ejecutarse en CPU y GPU de consumo; no hay cifras concretas publicadas.
- Opciones de despliegue: ONNX Runtime a través de fonnx en Flutter (Android, iOS, macOS, Windows, Linux y web). Los ficheros también son utilizables directamente con ONNX Runtime, sherpa-onnx (para los exports de ASR y KWS) y otras herramientas compatibles con ONNX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| telosnex/fonnx | Repositorio de artefactos ONNX (ASR, TTS, VAD, embeddings, clasificacion) | Variable (3M a 0.6B+ por fichero) | No aplica | per-file | Hugging Face, 10,3 GB |
| sherpa-onnx releases | Coleccion de exports ONNX para ASR/KWS/TTS | Variable | No aplica | Apache-2.0 en su mayoria | GitHub releases |
| onnx-community (Whisper, Kokoro) | Exports ONNX individuales | Variable | No aplica | MIT / Apache-2.0 | Hugging Face |
| whisper.cpp | Implementacion C/C++ de Whisper con GGML | 39M a 1.5B | No aplica | MIT | GitHub |

La diferencia principal de fonnx frente a esas alternativas es que fija cada fichero por commit y SHA-256 para garantizar reproducibilidad en apps publicadas, y agrupa en un solo repositorio modelos de varias tareas orientados a Flutter. sherpa-onnx y onnx-community ofrecen exports equivalentes pero sin ese mecanismo de fijado por aplicación.

## Limitaciones y advertencias

- No es un modelo único: no se le puede asignar una licencia, idioma, tamaño o contexto únicos. Cada fichero hereda la licencia de su modelo fuente, y el uso comercial debe revisarse caso por caso (por ejemplo, FUTO Model Weights License 1.0 y FunASR Model License tienen condiciones propias).
- El historial del repositorio no debe reescribirse ni eliminarse ficheros: las apps publicadas descargan por commit, así que un squash o borrado rompe instalaciones existentes.
- Algunos ficheros son de versiones anteriores de fonnx y no forman parte de releases actuales; el autor advierte explícitamente sobre ello.
- Los modelos de ASR y TTS incluidos están optimizados principalmente para inglés (Kokoro solo ofrece voces en inglés; Whisper tiny/base/small son multilingües pero con menor precisión que variantes mayores).
- Los modelos cuantizados int8/4-bit introducen pérdida de precisión frente a los pesos originales; no se publican métricas de degradación en la información disponible.
- Riesgo de alucinación en transcripciones de audio con ruido o silencios largos, inherente a los modelos ASR incluidos.
- Wolf Defender Edge es un clasificador de inyección de prompt; no sustituye una política de seguridad completa y puede tener falsos positivos o negativos.
- No hay datos de benchmarks, latencia ni requisitos de hardware publicados en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/telosnex/fonnx
- Proyecto fonnx: https://github.com/Telosnex/fonnx
- CohereLabs/cohere-transcribe-2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- CohereLabs/cohere-transcribe-2.0-nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- whisperian/cohere-transcribe-2.0-onnx: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx
- whisperian/cohere-transcribe-2.0-nano-onnx: https://huggingface.co/whisperian/cohere-transcribe-2.0-nano-onnx
- sherpa-onnx (exports ASR y KWS): https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models y https://github.com/k2-fsa/sherpa-onnx/releases/tag/kws-models
- NVIDIA NeMo FastConformer multilingue: https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_multilingual_fastconformer_hybrid_large_pc
- nvidia/parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- FunAudioLLM/SenseVoiceSmall: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- hexgrad/Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- onnx-community/Kokoro-82M-v1.0-ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- hexgrad/misaki: https://github.com/hexgrad/misaki
- PeterReid/graphemes_to_phonemes_en_us: https://huggingface.co/PeterReid/graphemes_to_phonemes_en_us
- spaCy models: https://github.com/explosion/spacy-models
- Google Magika: https://github.com/google/magika
- sentence-transformers/all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- sentence-transformers/msmarco-MiniLM-L-6-v3: https://huggingface.co/sentence-transformers/msmarco-MiniLM-L-6-v3
- Minish Lab (potion): https://huggingface.co/minishlab
- pyannote/segmentation-3.0: https://huggingface.co/pyannote/segmentation-3.0
- Silero VAD v6.2.1: https://github.com/snakers4/silero-vad/releases/tag/v6.2.1
- onnx-community/whisper-tiny: https://huggingface.co/onnx-community/whisper-tiny
- patronus-studio/wolf-defender-prompt-injection-edge: https://huggingface.co/patronus-studio/wolf-defender-prompt-injection-edge
- FunASR Model License: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
