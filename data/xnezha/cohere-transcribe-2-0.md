# xnezha/cohere-transcribe-2.0

## Resumen
Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 2.147 millones de parámetros (2B), desarrollado por Cohere y Cohere Labs. Es el sucesor de `cohere-transcribe-03-2026` y está orientado a transcripción multilingüe en 14 idiomas, con detección automática de idioma, marcas de tiempo a nivel de palabra y capacidad de actuar como alineador forzado (forced aligner).

El modelo emplea una arquitectura Conformer de tipo encoder-decoder: un codificador FastConformer con embeddings posicionales rotatorios, normalización QK, SwiGLU y RMSNorm, acoplado a un decodificador Transformer ligero con atención de grupo de consultas (GQA). Dos cabezas auxiliares sobre el codificador estiman los tiempos de cada palabra con una resolución de 10 ms en la misma pasada de encoding.

Su relevancia radica en combinar en un único checkpoint licenciado bajo Apache 2.0 tres funciones que habitualmente requieren modelos separados: transcripción, detección de idioma y alineación temporal. Además ofrece dos modos de salida (verbatim y clean) y un hermano menor, Cohere Transcribe 2 Nano, de 450M parámetros con las mismas capacidades.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer encoder-decoder (FastConformer + Transformer decoder con GQA) |
| Parametros totales | 2.147.302.279 (~2B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (audio segmentado automáticamente en fragmentos de 35 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, tipo cohere_asr_v2) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura Conformer encoder-decoder. La entrada es una forma de onda de audio convertida a espectrograma log-Mel; los ficheros y URLs se remuestrean a 16 kHz y el audio multicanal se promedia a mono. El codificador es un FastConformer con embeddings posicionales rotatorios, normalización QK, activación SwiGLU y RMSNorm, que extrae representaciones acústicas. El decodificador es un Transformer ligero con atención de grupo de consultas (GQA) que genera los tokens de texto.

El objetivo de entrenamiento principal es entropía cruzada supervisada sobre tokens de salida, entrenado desde cero. Las dos cabezas de marcas de tiempo se entrenan con Bayes-risk CTC y entropía cruzada binaria. El modelo admite detección automática de idioma o fijación explícita mediante código de idioma, y produce transcripciones en modo verbatim (conservando muletillas y repeticiones) o clean. La decodificación es greedy por defecto salvo que se pase `num_beams` a `generate`. Los audios de más de 35 s se dividen automáticamente en puntos silenciosos y se reensamblan mediante `audio_chunk_index`. No se han detallado cifras de tokens de entrenamiento ni la composición del dataset en la información disponible.

## Capacidades
- Transcripción automática del habla en 14 idiomas (europeos, APAC y MENA).
- Detección automática del idioma hablado o fijación manual del código de idioma.
- Marcas de tiempo a nivel de palabra con resolución de 10 ms, extraídas del mismo pase de encoder.
- Alineación forzada (forced alignment) para ajustar transcripciones existentes a un audio.
- Dos modos de transcripción: verbatim (muletillas y repeticiones incluidas) y clean.
- Segmentación automática de audios largos (>35 s) en puntos silenciosos con reensamblaje.
- Decodificación greedy o por búsqueda por haces (`num_beams`).
- Compatibilidad nativa con `transformers` (v5.27.0+, Python 3.11+).
- No se documenta soporte de tool calling, agentes, visión ni audio-generation.

## Casos de uso
- Subtitulado y transcripción de vídeo: el modelo aporta marcas de tiempo por palabra a 10 ms, lo que permite generar subtítulos SRT o VTT alineados sin pasar por un alineador externo.
- Actas y reuniones en entornos multilingües: con detección automática de idioma y soporte para 14 lenguas, se pueden transcribir llamadas o reuniones internacionales en un solo pipeline.
- Atención al cliente y análisis de llamadas: el modo verbatim conserva muletillas y repeticiones para estudios de calidad y cumplimiento, mientras que el modo clean produce texto listo para indexar o resumir.
- Generación de datos de entrenamiento para ASR: la alineación forzada y las marcas de tiempo permiten etiquetar corpus de audio masivos de forma automática.
- Accesibilidad (subtítulos y transcripciones para personas con discapacidad auditiva): el procesado por lotes y la división automática de audios largos facilitan el tratamiento de catálogos de contenido.
- Búsqueda y archivado de audio periodístico o legal: transcripción en 14 idiomas más timestamps a nivel de palabra facultad búsqueda precisa y citas verificables.
- Herramientas de nota de voz y dictado en movilidad: el hermano Nano (450M) cubre despliegues ligeros con las mismas capacidades en dispositivos con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El modelo indica etiquetas `hf-asr-leaderboard` y `endpoints_compatible`, pero la model card no incluye cifras de WER, MMLU ni otros conjuntos de evaluación.

## Requisitos de hardware
- VRAM estimada en inferencia: con 2.147 millones de parámetros y pesos en fp16/bf16, aproximadamente 4,3 GB de VRAM (coincide con el tamaño del repositorio); en fp32 rondaría 8,6 GB. No se documentan formatos cuantizados oficiales.
- GPU recomendadas: H100, A100 o A10G para cargas de producción; RTX 4090 o RTX 3090 para desarrollo y pruebas. Una RTX 4080 de 16 GB sería suficiente para inferencia de un único clip en fp16.
- Cabida en GPU de consumo: sí en RTX 4090/3090/4080 en fp16; no se recomienda en GPUs de menos de 8 GB sin cuantización adicional.
- Opciones de despliegue: `transformers` >= 5.27.0 con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`; la model card menciona una sección de "Serving and high-throughput inference" no detallada. Compatible con el campo `endpoints_compatible` del Hub.
- Latencia y throughput: no disponibles.
- Restricciones de software: Python 3.11+ y `transformers[torch,audio]>=5.27.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 | ~2,15B | Segmentos de 35 s | 14 | Apache 2.0 | Hugging Face |
| Cohere Transcribe 2 Nano | ~450M | No disponible | 14 (según model card del hermano) | Apache 2.0 | Hugging Face |
| Cohere Transcribe 03-2026 | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se proporcionan cifras comparativas de rendimiento entre estos modelos en la información disponible.

## Limitaciones y advertencias
- Los datos publicados no detallan sesgos por idioma, acento o variedad dialectal; conviene evaluar WER por segmento de población antes de usar en producción.
- Como modelo generativo, puede alucinar texto en fragmentos de silencio o ruido; no se documentan mecanismos de filtrado de alucinaciones.
- Segmentación en fragmentos de 35 s: la calidad en audios muy largos depende de la detección de puntos silenciosos; audios sin pausas claras pueden verse degradados.
- Cobertura lingüística limitada a 14 idiomas; otros idiomas (hindi, ruso, turco, etc.) no están soportados.
- No se documentan cuantizaciones oficiales ni pesos GGUF; en entornos sin `transformers >= 5.27.0` no se puede ejecutar sin soporte adicional.
- Requiere Python 3.11 o superior, lo que puede complicar integraciones en entornos legados.
- La licencia Apache 2.0 permite uso comercial, pero la model card no documenta análisis legal específico sobre datos de entrenamiento.
- La ficha del Hub propiedad de `xnezha` apunta a `CohereLabs/cohere-transcribe-2.0`; para producción conviene referenciar el repositorio oficial.

## Enlaces
- Repositorio en Hugging Face (esta ficha): https://huggingface.co/xnezha/cohere-transcribe-2.0
- Repositorio oficial CohereLabs: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo anterior: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Web de Cohere: https://cohere.com
- Investigación de Cohere Labs: https://cohere.com/research
