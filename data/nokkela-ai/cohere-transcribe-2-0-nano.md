# nokkela-ai/cohere-transcribe-2.0-nano

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con unos 450M de parámetros, desarrollado por Cohere y Cohere Labs. La ficha de Hugging Face analizada corresponde a un fork independiente publicado por nokkela-ai, que mantiene la licencia Apache 2.0 del modelo base `CohereLabs/cohere-transcribe-2.0-nano`. El modelo transcribe audio en 14 idiomas, detecta el idioma hablado, genera marcas de tiempo por palabra y funciona como alineador forzado.

Su arquitectura es un encoder-decoder basado en Conformer (FastConformer con embeddings posicionales rotatorios, normalización QK, SwiGLU y RMSNorm) junto a un decoder Transformer ligero con atención de grupos de consultas. La entrada es forma de onda convertida a espectrograma log-Mel a 16 kHz mono. Destaca por ofrecer las mismas funciones que su hermano mayor Cohere Transcribe 2 con una cuarta parte de los parámetros, y por superar en media a la versión anterior `cohere-transcribe-03-2026` en los 14 idiomas según la model card. Su reducido tamaño lo hace adecuado para transcripción de alto volumen y despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (FastConformer + decoder Transformer con GQA) |
| Parametros totales | 456.018.823 (aprox. 450M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card indica que el audio superior a 35 s se divide automáticamente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 14: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino mandarin |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0.9 GB) |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer que extrae representaciones acústicas con embeddings posicionales rotatorios, normalización QK, SwiGLU y RMSNorm, y un decoder Transformer ligero con atención de grupos de consultas (GQA). Dos cabezas pequeñas sobre el encoder se encargan de temporizar las palabras (marcas de tiempo a nivel de palabra). La entrada pasa de forma de onda a espectrograma log-Mel; los ficheros y URL se remuestrean a 16 kHz y el audio multicanal se promedia a mono.

Según la model card, el entrenamiento se realizó desde cero con objetivo de entropía cruzada supervisada sobre los tokens de salida, y con riesgo bayesiano CTC y entropía cruzada binaria para las dos cabezas de marcas de tiempo. No se detallan el volumen ni la composición del conjunto de datos de entrenamiento, ni si hubo etapas de RLHF o DPO. El modelo está integrado de forma nativa en Transformers a partir de la versión 5.27.0 (Python 3.11+), mediante `CohereAsrV2ForConditionalGeneration` y `AutoProcessor`.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma o selección manual.
- Marcas de tiempo a nivel de palabra (word timestamps) mediante dos cabezas dedicadas sobre el encoder.
- Alineación forzada (forced alignment) de transcripciones sobre audio.
- Dos modos de transcripción: literal (conserva muletillas y repeticiones) o limpio.
- Procesamiento por lotes: admite rutas, URL o arrays de 16 kHz mono, incluidos múltiples audios.
- División automática de audios superiores a 35 segundos.
- No dispone de capacidades de audio-visión, razonamiento ni tool calling (tareas de ASR exclusivamente).

## Casos de uso

- Subtitulado y transcripción de vídeo en producción: las marcas de tiempo por palabra permiten generar subtítulos sincronizados (formatos SRT/VTT) sin necesitar un pipeline de alineación externo.
- Plataformas de reuniones y transcripción de llamadas: el modo literal con muletillas es útil para actas fieles, mientras el modo limpio sirve para resúmenes posteriores; la detección automática de idioma simplifica llamadas multilingües.
- Atención al cliente con voz: transcripción de llamadas en 14 idiomas para análisis de calidad, búsqueda de palabras clave o alimentación de sistemas posteriores; los 450M permiten alto volumen en GPU de gama media.
- Datasets y corpus de entrenamiento: conversión masiva de audio a texto con marcas de tiempo para construir datasets de ASR o TTS, aprovechando la licencia Apache 2.0.
- Alineación forzada de guiones: verificación de locuciones en doblaje o contenidos audiovisuales, ajustando texto ya conocido a marcas de tiempo de audio.
- Accesibilidad: generación de transcripciones en vivo o diferidas para contenidos formativos y administrativos en Europa (español, francés, alemán, italiano, neerlandés, polaco, griego, portugués).
- Investigación ASR: el tag `hf-asr-leaderboard` sugiere su uso para evaluación comparativa en la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que, de media, supera a `cohere-transcribe-03-2026` en los 14 idiomas con una cuarta parte de los parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32/FP16 un modelo de ~456M parámetros ocupa en torno a 0,9-2 GB de VRAM, más activaciones y audio procesado; en cuantizaciones de 8 o 4 bits el consumo bajaría por debajo de 1 GB (los tipos de cuantización no están documentados).
- GPUs recomendadas: cualquier GPU moderna con >=4 GB VRAM es suficiente; para lotes grandes o alta concurrencia se recomienda A100, H100 o L40S.
- GPU de consumidor: cabe con holgura en RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: Transformers (v5.27.0+ con Python 3.11+), vLLM y TGI (los tags incluyen `endpoints-compatible`); no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (este) | ~450M | No disponible | Supera en media a `cohere-transcribe-03-2026` en 14 idiomas (según model card) | Apache 2.0 | Hugging Face (fork nokkela-ai y base CohereLabs) |
| Cohere Transcribe 2 | No disponible | No disponible | Misma familia, tamaño superior | Apache 2.0 | Hugging Face (CohereLabs) |
| cohere-transcribe-03-2026 | No disponible (aproximadamente 4 veces Nano según la card) | No disponible | Inferior en media al Nano en 14 idiomas | Apache 2.0 | Hugging Face (CohereLabs) |

No se dispone de datos de benchmarks de terceros para una comparativa numérica con modelos de ASR de tamaño similar (Whisper, Canary, etc.); no disponible.

## Limitaciones y advertencias

- Es un ASR, no un modelo generativo general: no debe usarse para tareas fuera de transcripción, alineación o detección de idioma.
- La model card no documenta sesgos por acento, dialecto, ruido de fondo o calidad del audio; en producción conviene validar con muestras propias.
- Riesgo de alucinación típico de ASR en silencios, música o solapamiento de hablantes; el modo literal conserva muletillas, el modo limpio puede normalizar contenido.
- Limitación a 14 idiomas; no cubre el resto (por ejemplo, catalán, gallego, euskera, hindi o rusas) y no hay datos sobre su comportamiento en ellos.
- Longitud de contexto no especificada; los audios >35 s se trocean automáticamente, lo que puede degradar la coherencia entre fragmentos.
- El repositorio corresponde a un fork de nokkela-ai con 0 descargas y 0 likes, creado en diciembre de 2026; para producción es más prudente referenciar el modelo base `CohereLabs/cohere-transcribe-2.0-nano` y verificar la integridad del fork.
- La licencia Apache 2.0 permite uso comercial y modificación sin restricciones relevantes, pero exige mantener avisos de atribución.
- Requiere Transformers >=5.27.0 y Python >=3.11: verificar compatibilidad de entornos antes de desplegar.

## Enlaces

- Fork en Hugging Face: https://huggingface.co/nokkela-ai/cohere-transcribe-2.0-nano
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Hermano mayor: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Versión anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere Labs: https://cohere.com/research
