# ZannCudo/parakeet-unified-en-0.6b-gguf

## Resumen

`ZannCudo/parakeet-unified-en-0.6b-gguf` es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) `nvidia/parakeet-unified-en-0.6b`, publicada por el usuario ZannCudo para su uso con el runtime transcribe.cpp. El modelo original lo desarrolla NVIDIA y está basado en una arquitectura transducer (RNN-T) con encoder FastConformer, entrenado como modelo "unificado" que sirve tanto para inferencia offline como para streaming con una latencia mínima de 160 ms.

El modelo transcribe voz en inglés a texto con puntuación y capitalización, y cuenta con 618.309.121 parámetros (~0,6 B). Su relevancia radica en que un único modelo cubre ambos regímenes de inferencia (offline y streaming) con tamaños de chunk ajustables entre 2080 ms y 160 ms en pasos de 80 ms, lo que simplifica los pipelines de ASR en producción. Esta conversión GGUF permite ejecutar el modelo en CPU, Metal y Vulkan mediante transcribe.cpp, sin depender del stack NeMo de NVIDIA.

La ficha se centra en la conversión GGUF publicada por ZannCudo, que hereda la licencia NVIDIA Open Model License del modelo base. El repositorio incluye cuantizaciones desde F32 (2,47 GB) hasta Q4_K_M (477 MB), con métricas de WER y de factor de tiempo real (RTF) reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + RNN-T transducer decoder (unificado offline/streaming) |
| Parametros totales | 618.309.121 (~0,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana de audio y chunk de streaming configurables) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | NVIDIA Open Model License (heredada del modelo base) |
| Formato de pesos | GGUF (para transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transducer RNN-T con encoder FastConformer, diseñado para ASR en inglés. Según la model card original de NVIDIA, se entrenó principalmente con la parte en inglés del dataset Granary, que contiene aproximadamente 250.000 horas de voz en inglés estadounidense (en-US) en condiciones acústicas diversas. El modelo produce texto en alfabeto inglés, espacios y apóstrofes, con soporte de puntuación y capitalización.

La innovación principal es su carácter "unificado": un solo conjunto de pesos sirve para inferencia offline y para streaming, con latencia mínima de 160 ms y flexibilidad en el tamaño de chunk (chunk + contexto derecho) entre 2080 ms y 160 ms en pasos de 80 ms. La conversión GGUF fue portada desde el commit `d4ac992` del modelo upstream (fijado el 2026-05-10) y validada frente a la referencia NeMo en el commit `42528dd` de transcribe.cpp el 2026-05-10. El decodificado es RNN-T greedy sin modelo de lenguaje externo.

## Capacidades

- Transcripción de voz a texto en inglés (speech-to-text) con puntuación y capitalización.
- Inferencia offline y streaming con el mismo modelo; latencia mínima de 160 ms en streaming.
- Tamaño de chunk de streaming ajustable entre 2080 ms y 160 ms en pasos de 80 ms.
- Timestamps a nivel de token (`timestamps: token` según metadatos de transcribe.cpp).
- Soporte de streaming habilitado (`streaming: true`).
- No soporta traducción (`translate: false`).
- No soporta detección de idioma (`lang_detect: false`).
- No es un modelo de texto generativo: no hace tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo convierte audio en inglés a texto con puntuación y capitalización, y su modo offline permite procesar grabaciones completas con WER de ~1,6 % en LibriSpeech test-clean.
- Subtitulado y transcripción en tiempo real: el modo streaming con latencia mínima de 160 ms y timestamps a nivel de token lo hace adecuado para generar subtítulos sincronizados en directo.
- Asistentes de voz y dictado: al ejecutarse en CPU, Metal o Vulkan vía transcribe.cpp, puede integrarse en aplicaciones de escritorio y móviles sin GPU dedicada.
- Pipelines de atención al cliente: transcripción de llamadas grabadas para análisis de calidad, búsqueda y cumplimiento, aprovechando el modo offline y el bajo coste de cómputo del modelo de 0,6 B.
- Indexación y búsqueda de archivos de audio: conversión masiva de audio a texto para alimentar sistemas de búsqueda o resúmenes posteriores con modelos de lenguaje.
- Transcripción en dispositivos con recursos limitados: la cuantización Q4_K_M (477 MB) permite desplegar el modelo en equipos modestos con WER de 1,62 % en LibriSpeech test-clean, prácticamente idéntico al F32 (1,59 %).
- Evaluación y benchmarking de ASR: útil como referencia ligera y reproducible para comparar runtimes (transcribe.cpp, NeMo) y cuantizaciones.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (split completo, 2.620 enunciados, batch size 1, sin timestamps, decodificado RNN-T greedy sin LM externo):

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 2,47 GB | 1,59 % |
| F16 | 1,24 GB | 1,59 % |
| Q8_0 | 731 MB | 1,60 % |
| Q6_K | 602 MB | 1,61 % |
| Q5_K_M | 541 MB | 1,58 % |
| Q4_K_M | 477 MB | 1,62 % |

Otras métricas reportadas:

| Metrica | Valor |
|---|---|
| WER FLEURS en (Q8_0) | 3,99 % |
| WER LibriSpeech test-clean reportado por NVIDIA (misma partición) | 1,63 % |
| RTF en M4 Max (CPU) | 37,32 |
| RTF en M4 Max (Metal) | 208,06 |
| RTF en Ryzen 4750U (CPU) | 13,96 |
| RTF en Ryzen 4750U (Vulkan) | 25,28 |

Nota: los valores de RTF se presentan tal como los publica la model card; el autor no detalla la definición exacta de la métrica en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde ~477 MB (Q4_K_M) hasta ~2,47 GB (F32) de pesos; el consumo total de memoria es algo mayor por los buffers de inferencia.
- Cabe en GPUs de consumo: sí, incluso en GPUs integradas y en CPU, dado el tamaño del modelo (0,6 B).
- GPUs recomendadas: no se especifican GPU concretas; el autor reporta métricas en Apple M4 Max (CPU y Metal) y AMD Ryzen 4750U (CPU y Vulkan).
- Opciones de despliegue: transcribe.cpp (runtime para el que está empaquetado el GGUF), con backend CPU, Metal y Vulkan. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 37,32 (CPU) y 208,06 (Metal) en M4 Max; RTF de 13,96 (CPU) y 25,28 (Vulkan) en Ryzen 4750U. En streaming, latencia mínima de 160 ms.
- Requisito de entrada: audio en WAV mono a 16 kHz (el autor recomienda convertir con ffmpeg si es necesario).

## Comparativa con modelos similares

No se han publicado en la información disponible datos comparativos con modelos alternativos de la misma categoría (ASR en inglés de ~0,6 B). La model card original de NVIDIA menciona comparaciones de WER promedio en los datasets del HF ASR Leaderboard frente a modelos transducer anteriores de NVIDIA (offline y streaming por separado), pero no se incluyen cifras concretas de esos modelos en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-unified-en-0.6b (GGUF, esta ficha) | 618 M | No disponible | WER 1,59 % LibriSpeech test-clean (F32) | NVIDIA Open Model License | Hugging Face (GGUF) |
| Modelos transducer previos de NVIDIA (offline/streaming) | No disponible | No disponible | Mejorado según NVIDIA, sin cifras en la información | No disponible | No disponible |
| Alternativas ASR de ~0,6 B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés (en); no detecta idioma ni traduce.
- No es un modelo de lenguaje: no genera texto libre, no hace razonamiento ni tool calling.
- Riesgo de errores de transcripción en audio con ruido, acentos no estadounidenses o vocabulario especializado; el WER reportado (1,58–1,62 % en LibriSpeech test-clean) corresponde a audio limpio de lectura.
- El modelo base se entrenó principalmente con inglés estadounidense (en-US), lo que puede introducir sesgo hacia esa variedad.
- Licencia NVIDIA Open Model License: es necesario revisar los términos completos antes de uso comercial; no es una licencia permisiva estándar tipo Apache 2.0 o MIT.
- Esta conversión GGUF está pensada para transcribe.cpp; no se garantiza compatibilidad con otros runtimes GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-28), por lo que su madurez y validación comunitaria son limitadas.
- Las cifras de WER sin commit de procedencia fueron publicadas antes de que se registrara la trazabilidad, según indica el autor.
- Requiere audio de entrada en WAV mono a 16 kHz; audio en otros formatos debe convertirse previamente.

## Enlaces

- Repositorio Hugging Face (esta conversión): https://huggingface.co/ZannCudo/parakeet-unified-en-0.6b-gguf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Commit del modelo base usado como referencia: https://huggingface.co/nvidia/parakeet-unified-en-0.6b/commit/d4ac992
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de transcribe.cpp usado para validación: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-unified-en-0.6b.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Repositorio de referencia de la conversión (handy-computer): https://huggingface.co/handy-computer/parakeet-unified-en-0.6b-gguf
- Papers citados en los tags: arXiv:2604.19079, arXiv:2305.05084, arXiv:2304.09325
