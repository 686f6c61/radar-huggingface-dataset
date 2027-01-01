# Tiendat88/deepset-mxbai-embed-de-large-v1-mlx-8bit

## Resumen

`Tiendat88/deepset-mxbai-embed-de-large-v1-mlx-8bit` es una conversión comunitaria a 8 bits en formato MLX del modelo de embeddings `mixedbread-ai/deepset-mxbai-embed-de-large-v1`, pensada para ejecutar búsqueda semántica en equipos con chips Apple (Apple Silicon) mediante la librería `mlx-embeddings`. El modelo original está orientado a generación de representaciones vectoriales de frases y pasajes en alemán e inglés, con arquitectura XLM-RoBERTa de tipo encoder.

La conversión reduce el tamaño del repositorio a 518 MB (0,5 GB), frente a los 974 MB de la versión original, manteniendo un rendimiento prácticamente idéntico en las métricas publicadas por el autor de la conversión: 96,8 de nDCG@10 en XQuAD de y 94,4 en GermanQuAD, con una similitud coseno media de 0,9998 respecto a los embeddings del modelo original.

Es relevante para desarrolladores que necesitan desplegar recuperación semántica y RAG en local sobre macOS sin GPU dedicada, aprovechando la aceleración de MLX en Apple Silicon con una huella de memoria reducida. No es un modelo generativo: su salida son vectores normalizados con pooling por media de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), según tag `xlm-roberta` |
| Parametros totales | no disponible (el recuento no está verificado; el repo ocupa 0,5 GB en 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; los ejemplos de uso y la evaluación truncan a 512 tokens |
| Tipos de cuantizacion | 8 bits (MLX); existe también una versión 6 bits del mismo autor |
| Idiomas soportados | alemán (de) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La conversión parte del modelo base `mixedbread-ai/deepset-mxbai-embed-de-large-v1`, un encoder XLM-RoBERTa entrenado para similitud de frases y recuperación semántica. El autor de la conversión no aporta detalles propios de entrenamiento: la model card remite a la del modelo original para información sobre datos de entrenamiento, límites y citación. No se dispone de datos sobre número de tokens, composición del dataset ni si hubo RLHF/DPO en el modelo base.

La innovación técnica de esta versión es la cuantización a 8 bits en MLX, que reduce el peso en disco de 974 MB a 518 MB con una pérdida mínima de calidad (coseno medio 0,9998 frente al original). El uso previsto es `mlx-embeddings`; el ejemplo de la model card aplica pooling por media de tokens sobre `last_hidden_state` en `float32` y normaliza L2. Además, el formato de entrada espera prefijos `query:` y `passage:` para las consultas y los documentos respectivamente.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación de información.
- Búsqueda semántica multilingüe limitada al par alemán-inglés.
- Soporte de consultas con prefijo `query:` y pasajes con prefijo `passage:`, tal como se muestra en el ejemplo de la model card.
- Pooling por media de tokens y normalización L2 en el pipeline de ejemplo.
- Ejecución local en Apple Silicon mediante MLX (`mlx-embeddings`).
- No soporta generación de texto, tool calling, agentes ni visión: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica local en macOS: indexar documentos alemanes o ingleses y recuperar los pasajes más relevantes mediante similitud coseno, con 518 MB de peso y aceleración MLX en Apple Silicon.
- RAG en local para asistentes de documentación técnica: usar los embeddings como fase de recuperación antes de pasar los pasajes a un modelo generativo, aprovechando el prefijo `passage:` para los fragmentos indexados.
- Búsqueda en bases de conocimiento internas en alemán: el modelo reporta 96,8 de nDCG@10 en XQuAD de y 94,4 en GermanQuAD en las pruebas del autor de la conversión, lo que lo hace adecuado para corpus alemanes.
- Deduplicación y agrupación de documentos: calcular embeddings de clústeres de textos y detectar duplicados por umbral de similitud coseno.
- Sistemas de preguntas y respuestas sobre FAQ: emparejar preguntas de usuarios en alemán o inglés con respuestas predefinidas usando similitud de embeddings.
- Filtrado de contenido y recomendación de artículos: generar vectores de ítems y consultas para ordenar resultados por afinidad semántica en aplicaciones de escritorio o prototipos en Mac.

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD de nDCG@10 | GermanQuAD nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 974 MB | 96,8 | 94,3 | – |
| 8 bits (este modelo) | 518 MB | 96,8 | 94,4 | 0,9998 |
| 6 bits (mismo autor) | 396 MB | 96,8 | 94,3 | 0,9974 |

Notas de la evaluación publicada: XQuAD de con 600 consultas sobre 240 documentos; GermanQuAD con 400 consultas sobre 474 documentos; textos truncados a 512 tokens; solo se midió alemán. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 518 MB en 8 bits; la inferencia en MLX requiere además memoria para activaciones y tokenizador, no cuantificada en la model card.
- GPU recomendadas: chips Apple Silicon (series M) mediante MLX; no hay datos de rendimiento para GPU NVIDIA o AMD en esta conversión.
- Cabe en equipos consumer Apple Silicon por su tamaño reducido; no hay datos de compatibilidad con GPU consumer de otras marcas.
- Opciones de despliegue: `mlx-embeddings` (librería indicada por el autor); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (8 bits MLX) | 518 MB | truncado a 512 tokens en evaluación | XQuAD de 96,8 / GermanQuAD 94,4 | Apache 2.0 | Hugging Face |
| Original `deepset-mxbai-embed-de-large-v1` | 974 MB | no disponible | XQuAD de 96,8 / GermanQuAD 94,3 | Apache 2.0 | Hugging Face |
| Versión 6 bits del mismo autor | 396 MB | truncado a 512 tokens en evaluación | XQuAD de 96,8 / GermanQuAD 94,3 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria y no está afiliada a los autores originales; la calidad y el mantenimiento dependen del autor de la conversión.
- Solo se han publicado métricas en alemán; el rendimiento en inglés no está medido en esta conversión.
- Los textos se truncan a 512 tokens en la evaluación; no hay datos de comportamiento con entradas más largas.
- Es un modelo de embeddings: no genera texto ni responde preguntas directamente.
- La model card remite al modelo original para sesgos y limitaciones; no se detallan sesgos específicos en la información disponible.
- Licencia Apache 2.0 heredada del original; no se indican restricciones adicionales de uso comercial.
- El recuento de parámetros no está verificado y no debe inferirse a partir del tamaño del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/deepset-mxbai-embed-de-large-v1-mlx-8bit
- Modelo base: https://huggingface.co/mixedbread-ai/deepset-mxbai-embed-de-large-v1
- Versión 6 bits: https://huggingface.co/Tiendat88/deepset-mxbai-embed-de-large-v1-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
