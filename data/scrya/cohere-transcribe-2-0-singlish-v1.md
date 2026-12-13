# Scrya/cohere-transcribe-2.0-singlish-v1

## Resumen

Cohere Transcribe 2.0 Singlish v1 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Scrya, un ajuste fino del modelo base Cohere Transcribe 2.0 de Cohere Labs. Está especializado en inglés de Singapur (Singlish) en contextos de salas de reuniones, y se ha entrenado sobre 1.482 horas de audio del IMDA National Speech Corpus (NSC). El modelo resuelve el problema de la transcripción precisa de conversaciones coloquiales con acento y vocabulario local singapurense, un dominio donde los modelos ASR genéricos suelen degradarse notablemente.

El modelo tiene 2.147 millones de parámetros (aproximadamente 2B) y se distribuye en formato transformers con pesos safetensors en fp32 (8,59 GB). Es un ajuste fino supervisado del modelo base Cohere Transcribe 2.0, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Los pesos publicados son el promedio de dos ejecuciones de ajuste fino independientes.

Su relevancia actual radica en la combinación de un modelo base moderno con un corpus específico de dominio (reuniones, ruido de oficina, hablantes de fondo) y un vocabulario local (nombres, comidas, lugares y marcas de Singapur). El modelo produce texto en inglés con puntuación y mayúsculas, y conserva muletillas y partículas propias del Singlish como "lah" y "lor".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (transformer encoder-decoder para speech-to-text, `cohere_asr_v2`) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | en (ingles; especificamente ingles de Singapur) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32, 8,59 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `cohere_asr_v2` del modelo Cohere Transcribe 2.0 de Cohere Labs, un sistema speech-to-text de tipo encoder-decoder. Scrya realizó un ajuste fino supervisado sobre 1.482 horas de audio en inglés de Singapur extraídas de seis partes del IMDA National Speech Corpus (NSC): Partes 2, 3, 4, 5 y 6. La selección de datos y los hiperparámetros se orientaron a habla de salas de reuniones, por lo que la mayor parte del corpus son conversaciones, y el entrenamiento añadió ruido de oficina y hablantes de fondo al audio. También se incluyó la Parte 2 del NSC, donde los hablantes leen frases cargadas de nombres, comidas, lugares y marcas de Singapur.

Los pesos publicados son la media de dos ejecuciones de ajuste fino. El modelo se entrenó y evaluó únicamente con el prompt de idioma `en` y con el modo de transcripción `verbatim` por defecto; no se conoce el comportamiento en modo `clean` tras el ajuste fino. El modelo escribe números como palabras (por ejemplo, "twenty five" en lugar de "25"): ninguno de sus 85.545 transcriptos de test contiene un dígito. No se dispone de información sobre el número total de tokens de audio, la composición exacta del dataset más allá del NSC ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés de Singapur, con salida de texto punteado y con mayúsculas.
- Transcripción de conversaciones multi-hablante en entornos de reunión, con ruido de oficina y hablantes de fondo.
- Manejo de vocabulario local: nombres, comidas, lugares y marcas de Singapur.
- Conservación de muletillas ("uh", "um") y partículas del Singlish ("lah", "lor").
- Normalización de números a palabras ("twenty five" en lugar de "25").
- Soporte de peticiones de transcripción mediante `processor.apply_transcription_request` con `language="en"`.
- Compatible con `endpoints_compatible` según los tags del repositorio.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá de la propia transcripción.

## Casos de uso

- Transcripción de reuniones corporativas en Singapur: el modelo se entrenó específicamente con conversaciones de sala de reuniones y ruido de oficina, por lo que es adecuado para generar actas y resúmenes a partir de audio de reuniones con varios participantes.
- Subtitulado de contenido audiovisual local: permite transcribir entrevistas, debates y programas con hablantes de Singlish, conservando la puntuación y las partículas locales para subtítulos fieles.
- Atención al cliente telefónica: las llamadas a organismos como HDB, MOE y MSF (Parte 6.3 del NSC) forman parte del entrenamiento, lo que lo hace apto para transcribir grabaciones de centros de llamadas singapurenses.
- Documentación clínica y administrativa dictada: la Parte 2 del NSC incluye frases leídas con nombres y términos locales, útil para dictado con vocabulario singapurense.
- Análisis de encuestas y entrevistas de campo: transcripción de conversaciones grabadas con micrófonos de teléfono a unos 2 metros (Parte 4 del NSC), adecuada para investigación cualitativa.
- Indexación y búsqueda de archivos de audio: al producir texto punteado y consistente, facilita la generación de índices buscables sobre archivos de reuniones y llamadas.
- Sistemas de accesibilidad: transcripción en tiempo casi real de conversaciones presenciales para personas con discapacidad auditiva en entornos de habla singapurense.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el IMDA National Speech Corpus:

| Test | Descripcion | WER normalizado |
|---|---|---|
| Part 2 | Frases con nombres de Singapur, leidas en voz alta | 3,83% |
| Part 3 SDM | Conversaciones entre dos hablantes en salas separadas | 8,80% |
| Part 3 Same Room | Conversaciones en una sala, microfonos cercanos | 8,93% |
| Part 4 | Conversaciones en una sala, grabadas con telefonos a unos 2 m | 11,74% |
| Part 5 | Debates entre dos hablantes en una sala | 5,91% |
| Part 6.3 | Llamadas a HDB, MOE y MSF | 5,83% |
| Parts 3 a 6 | Agregado | 8,27% |

WER con formato (cuenta mayúsculas y puntuación): 14,25% en Parts 3 a 6 y 4,46% en Part 2. La prueba de Part 4 excluye 760 clips en los que el interlocutor habla pero no está en la etiqueta, por lo que sus puntuaciones son inferiores a las de la página de Parakeet-Singlish-v2. La model card menciona una comparación con Parakeet-Singlish-v2 (`Scrya/parakeet-tdt-0.6b-singlish-v2`, 0,6B parámetros), pero los datos completos de esa comparación no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 8,6 GB solo para los pesos, más memoria para activaciones y buffers de audio; se recomienda al menos 12-16 GB de VRAM en fp32.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para fp32; en GPUs consumer de gama alta (RTX 3090, RTX 4090) cabe en fp32 con margen ajustado.
- Cabe en GPU consumer: sí, en RTX 3090/4090 (24 GB) y potencialmente en GPUs de 16 GB si se aplica cuantización, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers 5.27.0 o superior con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (Parts 3-6) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scrya/cohere-transcribe-2.0-singlish-v1 | 2,147B | no disponible | 8,27% (normalizado) | apache-2.0 | Hugging Face |
| Scrya/parakeet-tdt-0.6b-singlish-v2 | 0,6B | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2B | no disponible | no disponible en la informacion | no disponible | Hugging Face |

La model card indica que se evaluaron otros tres modelos sobre los mismos clips y etiquetas, incluyendo Parakeet-Singlish-v2, pero los resultados completos de esa comparación no están incluidos en la información disponible. No se dispone de datos de benchmarks del modelo base en los test sets del NSC.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente con el prompt de idioma `en`; no se garantiza su funcionamiento con otros idiomas ni con el prompt en otro idioma.
- Solo se validó el modo de transcripción `verbatim`; el comportamiento en modo `clean` tras el ajuste fino es desconocido.
- Especializado en inglés de Singapur y en contextos de reunión; el rendimiento en otros acentos o dominios puede degradarse.
- El WER se incrementa notablemente en grabaciones con micrófonos lejanos (11,74% en Part 4), lo que indica sensibilidad a la calidad del audio.
- Escribe números como palabras, lo que puede requerir postprocesado para aplicaciones que esperen dígitos.
- Conserva muletillas y partículas del Singlish, lo que puede no ser deseable en transcripciones formales.
- Riesgo de alucinación inherente a los modelos ASR: posibles sustituciones de palabras en audio ruidoso o con solapamiento de hablantes.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- No se documentan sesgos específicos ni evaluación de equidad entre hablantes.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Cohere Transcribe 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scrya/cohere-transcribe-2.0-singlish-v1
- Modelo base Cohere Transcribe 2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Modelo comparado Parakeet-Singlish-v2: https://huggingface.co/Scrya/parakeet-tdt-0.6b-singlish-v2
