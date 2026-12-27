# supermanai6666/cohere-transcribe-2.0

## Resumen
Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) de código abierto y pesos abiertos, desarrollado por Cohere y Cohere Labs, con 2.147 millones de parámetros (aproximadamente 2B) y sucesor de `cohere-transcribe-03-2026`. Resuelve la transcripción multilingüe de audio en 14 idiomas con detección automática del idioma hablado, marcas de tiempo a nivel de palabra (resolución de 10 ms) y modo de transcripción literal (verbatim) o limpio, además de funcionar como alineador forzado.

Su arquitectura es un encoder-decoder basado en Conformer: un encoder FastConformer con embeddings posicionales rotatorios (RoPE), normalización QK, SwiGLU y RMSNorm, acoplado a un decodificador Transformer ligero con atención de grupo de consultas (GQA), junto con dos cabezas pequeñas sobre el encoder para la temporización de palabras.

Es relevante ahora porque su licencia Apache 2.0 permite uso comercial sin restricciones, se integra de forma nativa en Transformers (a partir de la v5.27.0), incluye un hermano pequeño Nano de 450M parámetros y cubre 14 idiomas europeos, APAC y MENA. La instancia de Hugging Face aquí citada (`supermanai6666/cohere-transcribe-2.0`) es una réplica comunitaria del modelo original de CohereLabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder basado en Conformer (FastConformer + decodificador Transformer con GQA) |
| Parametros totales | 2.147.302.279 (aproximadamente 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible (audio segmentado automáticamente en ventanas de 35 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada | Forma de onda de audio a log-Mel; remuestreo a 16 kHz, mezcla mono |
| Salida | Texto transcrito con marcas de tiempo de palabra opcionales |
| Objetivo de entrenamiento | Entropía cruzada supervisada; Bayes-risk CTC y BCE para las cabezas de tiempo |

## Arquitectura y entrenamiento
El modelo emplea un encoder FastConformer con embeddings posicionales rotatorios, normalización QK, activaciones SwiGLU y RMSNorm para extraer representaciones acústicas. El decodificador es un Transformer ligero con atención de grupo de consultas (GQA) que genera los tokens de texto. Dos cabezas pequeñas añadidas sobre el encoder se encargan de temporizar las palabras, permitiendo tanto marcas de tiempo como alineación forzada con una resolución de 10 ms a partir de la misma pasada del encoder.

El entrenamiento se realizó desde cero con entropía cruzada sobre los tokens de salida, complementada con Bayes-risk CTC y entropía cruzada binaria para las dos cabezas de marcas de tiempo. La entrada es una forma de onda convertida a espectrograma log-Mel, con remuestreo a 16 kHz y conversión a mono. No se han detallado en la información disponible el número total de tokens de audio, la composición exacta del dataset ni si se empleó RLHF o DPO.

## Capacidades
- Transcripción automática del habla en 14 idiomas (europeos, APAC y árabe).
- Detección automática del idioma hablado o selección manual del mismo.
- Modo verbatim (conserva muletillas y repeticiones) y modo clean (transcripción depurada).
- Marcas de tiempo a nivel de palabra con resolución de 10 ms.
- Alineación forzada (forced alignment) de transcripciones a audio.
- Procesamiento automático de audio largo: segmentación en ventanas de 35 s reensambladas mediante `audio_chunk_index`.
- Decodificación greedy o búsqueda por haces (`num_beams`).
- Integración nativa con Transformers (`AutoModelForSpeechSeq2Seq` y `AutoProcessor`), apto para servicio en línea y lote de alto rendimiento.

## Casos de uso
- Transcripción de reuniones y llamadas multiplataforma: el modelo gestiona audio largo mediante segmentación automática en ventanas de 35 s y reensamblaje, ideal para generar actas en español, inglés o francés con marcas de tiempo por palabra.
- Subtitulado y edición de vídeo: las marcas de tiempo a 10 ms facilitan la creación de archivos SRT/WebVTT con alineación precisa de cada palabra, reduciendo el trabajo manual de sincronización.
- Atención al cliente y centros de contacto: transcripción automática de llamadas en varios idiomas con detección de idioma, útil para analítica de calidad y búsqueda en grabaciones.
- Higiene de datos y datasets de entrenamiento: el modo clean produce transcripciones depuradas para alimentar modelos de lenguaje, mientras que el modo verbatim sirve para análisis lingüístico y estudio de disfluencias.
- Accesibilidad y transcripción de contenido: generación de transcripciones precisas para vídeos, pódcast o cursos, con soporte multilingüe que cubre mercados europeos, APAC y árabe.
- Alineación forzada en producción: dado un texto y un audio, el modelo produce marcas de tiempo por palabra, útil para karaoke, subtitulado dinámico y evaluación de pronunciación.
- Pipelines de ASR de alto rendimiento: su integración nativa en Transformers (v5.27.0) permite batching y despliegue en servidores con la API de `generate`, adecuado para procesar grandes volúmenes de audio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; con 2.147M parámetros, en precisión completa ronda los 8-9 GB, y en cuantizaciones agresivas (si las hubiera) podría reducirse.
- GPU recomendadas: no disponible en la información; por tamaño, tarjetas con 8-24 GB de VRAM (RTX 4090, A100, H100) deberían ser suficientes en función de la precisión y el batch.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño de 2B permite albergar el modelo en GPU consumer modernas de gama alta, aunque la cuantización no está documentada.
- Opciones de despliegue: integración nativa en Transformers (v5.27.0, Python 3.11+); para servicio en línea y lote de alto rendimiento, la model card remite a la sección "Serving and high-throughput inference" sin detallar herramientas concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 | 2B | Segmentación 35 s | 14 | Apache 2.0 | Marca de tiempo por palabra, alineador forzado |
| Cohere Transcribe 2.0 Nano | 450M | no disponible | 14 | Apache 2.0 | Mismas características, menor tamaño |
| Cohere Transcribe 03-2026 | no disponible | no disponible | no disponible | no disponible | Predecesor del modelo |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | No se disponen datos comparables |

## Limitaciones y advertencias
- Lenguaje y cobertura: el modelo está entrenado para 14 idiomas concretos; no se documenta cobertura de otros idiomas o dialectos.
- Ventana de audio: el audio se segmenta en ventanas de 35 s, lo que puede afectar a la coherencia en grabaciones con pausas o cambios de hablante.
- Marcas de tiempo: la resolución de 10 ms depende de las cabezas del encoder y puede presentar desviaciones en audio ruidoso o con solapamiento de hablantes; no se describen métricas de precisión.
- Alucinación y errores de transcripción: no se documentan evaluaciones de WER ni tasas de error por idioma; el riesgo de alucinación en audio ruidoso o de baja calidad no está cuantificado.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero la instancia aquí citada es una réplica comunitaria (`supermanai6666`) y no la publicación oficial de CohereLabs; verificar el origen antes de producción.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; no se ha verificado la integridad de los pesos frente al original.
- Restricciones de despliegue: requiere Transformers v5.27.0+ y Python 3.11+, lo que puede limitar entornos legados.
- Sesgos: no se han documentado sesgos conocidos en la información disponible.

## Enlaces
- Hugging Face (instancia citada): https://huggingface.co/supermanai6666/cohere-transcribe-2.0
- Cohere Transcribe 2.0 oficial (referenciada): https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo Nano (referenciado): https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Predecesor (referenciado): https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Demo en Spaces: https://huggingface.co/spaces/CohereLabs/cohere-transcribe-2.0
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
