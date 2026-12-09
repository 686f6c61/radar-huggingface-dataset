# palli23/wav2vec2-base-samromur-300h

## Resumen

wav2vec2-base-samromur-300h es un modelo de reconocimiento automático del habla (ASR) en islandés desarrollado por Páll Rúnarsson en el HUMI Laboratory (Language and Voice Laboratory) de la Universidad de Reikiavik. Se trata de un ajuste fino del checkpoint base de wav2vec2 (94 millones de parámetros) sobre un subconjunto anidado de 300 horas del corpus Samrómur, que forma parte del pool de escalado principal Miljón/samromur-500h.

El modelo se publica como parte del conjunto de checkpoints de escalado del artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants", actualmente en revisión para ICASSP 2027. El objetivo del trabajo es evaluar si modelos ASR pequeños entrenados específicamente para un idioma de bajos recursos como el islandés pueden competir con modelos multilingües de gran tamaño.

Es relevante porque demuestra una estrategia de escalado controlado de datos para idiomas de bajos recursos, permitiendo entrenar modelos de 94M de parámetros con un coste computacional muy inferior al de los grandes modelos multilingües. La licencia CC-BY-SA-4.0 permite uso comercial con atribución y compartir-al-igual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2-base (transformer convolucional + encoder transformer) |
| Parámetros totales | 94.402.472 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización posible vía herramientas estándar) |
| Idiomas soportados | islandés (is) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura wav2vec2-base, un extractor de características convolucional seguido de un encoder transformer que procesa representaciones latentes del audio. Se ha ajustado fino sobre 300 horas de audio en islandés, extraídas como subconjunto anidado del pool de escalado Miljón/samromur-500h, lo que permite comparaciones controladas con otros checkpoints de la misma serie.

El entrenamiento forma parte de un estudio de escalado que evalúa el rendimiento de modelos ASR pequeños frente a modelos multilingües de gran tamaño en islandés. No se detallan en la model card el número total de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a ASR). No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático del habla (ASR) en islandés.
- Transcripción de audio a texto en un único idioma.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües más allá del islandés.
- No dispone de modo thinking, visión ni audio generativo.
- No se documentan capacidades especiales adicionales en la model card.

## Casos de uso

- Transcripción de reuniones y entrevistas en islandés: el modelo puede convertir grabaciones de audio en texto para documentación interna, aprovechando su ajuste específico al islandés.
- Subtitulado automático de vídeo en islandés: adecuado para generar subtítulos en plataformas de contenido local, con coste computacional bajo gracias a sus 94M de parámetros.
- Archivado y búsqueda de audio histórico: permite indexar grabaciones en islandés (radio, archivos orales) para búsqueda por texto.
- Asistentes de voz para atención al cliente en islandés: integrable en pipelines de ASR para transcribir consultas de usuarios antes de procesarlas con un LLM.
- Investigación lingüística y corpus: útil para generar transcripciones a gran escala de material oral islandés con fines académicos.
- Evaluación comparativa de ASR de bajos recursos: sirve como checkpoint de referencia en experimentos de escalado de datos para idiomas minoritarios.
- Accesibilidad: transcripción en tiempo real de conversaciones para personas con discapacidad auditiva en entornos islandeses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (en revisión para ICASSP 2027) para los resultados de WER/CER.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (94M parámetros), menos de 0,2 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para inferencia por lotes.
- Cabe en cualquier GPU consumer y en la mayoría de entornos integrados.
- Opciones de despliegue: Hugging Face Transformers, pipelines de ASR con PyTorch; compatible con exportación a ONNX y con herramientas de cuantización estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| palli23/wav2vec2-base-samromur-300h | 94M | no disponible | islandés | CC-BY-SA-4.0 | Hugging Face |
| wav2vec2-base (original) | 94M | no disponible | multilingüe (entrenado en inglés principalmente) | Apache-2.0 | Hugging Face |
| Modelos ASR multilingües grandes (p. ej. Whisper large) | cientos de millones a miles de millones | no disponible | multilingüe | varía | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a parámetros, licencia e idioma.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo con islandés, el rendimiento fuera de ese idioma será deficiente.
- Riesgo de alucinación: como todo modelo ASR, puede generar transcripciones incorrectas en audio con ruido, acentos no representados o vocabulario técnico.
- Limitaciones de contexto o idioma: exclusivamente islandés; no soporta otros idiomas.
- Restricciones de licencia: CC-BY-SA-4.0 permite uso comercial con atribución y obliga a compartir obras derivadas bajo la misma licencia.
- Caveats para producción: no se han publicado métricas de WER/CER en la información disponible; se recomienda validar con datos propios antes de desplegar.
- El modelo está vinculado a un artículo en revisión, por lo que la documentación puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/palli23/wav2vec2-base-samromur-300h
- Glóð: https://glod.ai
- Repositorio Samrómur (referencia del corpus): no disponible en la información proporcionada
- Artículo "Scaling Smaller ASR Models Against Multilingual ASR Giants" (ICASSP 2027, en revisión): no disponible en la información proporcionada
