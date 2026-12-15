# webtile/scavenge-270m-ONNX

## Resumen

webtile/scavenge-270m-ONNX es la exportación a ONNX Runtime de webtile/scavenge-270m, un modelo de embeddings de 271 millones de parámetros derivado de google/embeddinggemma-2 y orientado a recuperación de código (code retrieval). El modelo original es un encoder tipo Gemma 2 con dimensión de salida de 768 y soporte de Matryoshka Representation Learning (MRL) con dimensiones truncables de 768, 512, 256 y 128, además de una ventana de contexto de 8.192 tokens.

Esta versión ONNX proporciona tres grafos con precisión decreciente (FP32, Q8 y Q4) que aceptan `input_ids` y `attention_mask` dinámicos y devuelven tanto `last_hidden_state` como un `sentence_embedding` con mean pooling y normalización L2. La variante Q8 recomendada ocupa 245 MB frente a los 1.092 MB del FP32, con una similitud coseno de 0,998 frente al modelo de referencia.

El interés práctico reside en que permite desplegar un modelo de recuperación de código en CPU con ONNX Runtime, sin dependencias de PyTorch, manteniendo casi intacta la calidad del modelo original y con licencia Apache 2.0, lo que facilita su integración en pipelines de búsqueda semántica, indexación de repositorios y sistemas RAG sobre código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer derivado de google/embeddinggemma-2 (familia Gemma 2) con Matryoshka Representation Learning |
| Parametros totales | 271M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32; Q8 (linear Q8 + embedding Q4, block-32); Q4 (linear Q4 + embedding Q4, block-32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `.data`, `model_q8.onnx` + `.data`, `model_q4.onnx` + `.data`) |
| Dimension de embedding | 768 (MRL: 768, 512, 256, 128) |
| Pipeline | feature-extraction |
| Tamano del repo | 1,6 GB |

## Arquitectura y entrenamiento

El modelo base webtile/scavenge-270m es un encoder transformer de 271M de parámetros derivado de google/embeddinggemma-2, especializado en generar representaciones vectoriales para recuperación de código. Produce un vector de 768 dimensiones mediante mean pooling y normalización L2, y aplica Matryoshka Representation Learning, lo que permite truncar el embedding a 512, 256 o 128 dimensiones según el compromiso entre coste de almacenamiento y calidad de recuperación.

La exportación ONNX genera tres grafos con `input_ids` y `attention_mask` dinámicos, cada uno devolviendo `last_hidden_state` de forma `[B, T, 768]` y `sentence_embedding` de forma `[B, 768]`. Las cuantizaciones Q8 y Q4 usan cuantización weight-only por bloques de 32 elementos, con embeddings también cuantizados a Q4. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens vistos, la composición del corpus ni si hubo fases de ajuste con RLHF o DPO.

## Capacidades

- Generación de embeddings de texto y código con dimensión configurable mediante MRL (768, 512, 256, 128).
- Recuperación de código (code retrieval) a partir de consultas en lenguaje natural o fragmentos de código.
- Extracción de características (`feature-extraction`) para indexación semántica.
- Soporte de secuencias de hasta 8.192 tokens, adecuado para archivos de código de tamaño medio.
- Inferencia en CPU mediante ONNX Runtime sin dependencia de PyTorch.
- Compatibilidad con `transformers.AutoTokenizer` para la tokenización.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales: es un modelo exclusivamente de embeddings.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda semántica sobre repositorios de código: indexar funciones y ficheros con `model_q8.onnx` y recuperar fragmentos relevantes ante consultas en lenguaje natural, aprovechando la ventana de 8.192 tokens para documentos completos.
- Sistemas RAG para asistentes de programación: generar embeddings de contexto de código con dimensión truncada a 256 o 128 para reducir el coste de almacenamiento en bases vectoriales, manteniendo la calidad de recuperación gracias a MRL.
- Deduplicación y detección de código similar: comparar embeddings de funciones para identificar clones o fragmentos repetidos en grandes bases de código, con la variante Q4 (177 MB) suficiente para procesamiento masivo en CPU.
- Motor de búsqueda interna de documentación técnica: combinar el modelo con un índice vectorial para responder consultas sobre APIs y ejemplos de uso, desplegando en servidores sin GPU mediante ONNX Runtime.
- Clasificación y agrupación de issues o pull requests: generar embeddings de descripciones y código asociado para agrupar tickets similares o enrutarlos a equipos, usando la salida `sentence_embedding` directamente.
- Filtrado previo en pipelines de revisión de código: calcular similitud entre un cambio propuesto y fragmentos del repositorio para recuperar contexto relevante antes de pasar a un modelo generativo, reduciendo el coste total del sistema.
- Despliegue en entornos con recursos limitados: la variante Q8 de 245 MB cabe en contenedores pequeños y permite inferencia en CPU con latencias adecuadas para servicios de búsqueda interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al modelo PyTorch FP32:

| Variante | Precision | Tamano total | Coseno vs PyTorch FP32 (corto / 856 tokens) |
|---|---|---:|---:|
| `onnx/model.onnx` | FP32 | 1.092 MB | 1,00000 / 1,00000 |
| `onnx/model_q8.onnx` | Q8 linear + Q4 emb (block-32) | 245 MB | 0,99815 / 0,99822 |
| `onnx/model_q4.onnx` | Q4 linear + Q4 emb (block-32) | 177 MB | 0,97467 / 0,95586 |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, la variante Q8 requiere aproximadamente 0,5-1 GB de VRAM para lotes pequeños, y la FP32 alrededor de 2-3 GB.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT); no se requieren aceleradores de gama alta dado el tamaño de 271M de parámetros.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM para la variante Q8, y en GPUs integradas o CPU para lotes pequeños.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider), integrable en servidores Python, contenedores o servicios de inferencia propios; no se mencionan exportaciones a llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato |
|---|---|---|---|---|---|
| webtile/scavenge-270m-ONNX | 271M | 8.192 | 768 (MRL 128-768) | Apache 2.0 | ONNX (FP32/Q8/Q4) |
| google/embeddinggemma-2 (modelo base del que deriva) | No disponible | No disponible | No disponible | No disponible | No disponible |
| webtile/scavenge-270m (original) | 271M | 8.192 | 768 (MRL 128-768) | Apache 2.0 | PyTorch (safetensors) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto ni responde instrucciones, solo produce representaciones vectoriales.
- La cuantización Q4 reduce la fidelidad (coseno 0,97467 en textos cortos y 0,95586 en 856 tokens), por lo que puede degradar la calidad de recuperación en casos límite; la variante Q8 es la recomendada por el autor.
- No se han publicado datos sobre sesgos, idiomas soportados ni evaluación de alucinación; al ser un modelo de recuperación, el riesgo se traslada a la calidad del ranking devuelto.
- El modelo es un derivado modificado de google/embeddinggemma-2; la licencia Apache 2.0 se aplica según la model card, pero conviene revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- La información sobre el entrenamiento (dataset, tokens, ajustes) no está disponible en esta ficha; debe consultarse la model card del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webtile/scavenge-270m-ONNX
- Modelo base: https://huggingface.co/webtile/scavenge-270m
- Modelo original de referencia: google/embeddinggemma-2 (referenciado en la model card, sin enlace directo proporcionado)
