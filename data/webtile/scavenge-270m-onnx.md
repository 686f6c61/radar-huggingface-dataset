# webtile/scavenge-270m-ONNX

## Resumen

`webtile/scavenge-270m-ONNX` es la exportación a formato ONNX Runtime del modelo de embeddings `webtile/scavenge-270m`, un encoder de texto derivado de `google/embeddinggemma-2` especializado en recuperación de código (*code retrieval*) y búsqueda semántica en general. Lo publica el usuario `webtile` bajo licencia Apache 2.0 y está pensado para ejecutarse sin PyTorch, directamente con `onnxruntime` en CPU o GPU.

El modelo cuenta con 271 millones de parámetros, dimensión de salida de 768 con soporte Matryoshka (MRL) en `[768, 512, 256, 128]`, y una ventana de contexto de 8.192 tokens. El repositorio incluye tres variantes de precisión: FP32 (1.042 MiB), Q8 recomendada (235 MiB) y Q4 (169 MiB), cada una acompañada de su fichero de pesos externo `.data`.

Su relevancia actual radica en que permite desplegar un recuperador semántico de código de calidad con requisitos de memoria muy reducidos (235 MiB en Q8 con una similitud coseno de 0,998 frente al original FP32), lo que facilita su integración en pipelines de búsqueda, RAG o indexación de repositorios en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de `google/embeddinggemma-2`) |
| Parametros totales | 271 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32; Q8 lineal + Q4 embeddings (bloque 32); Q4 lineal + Q4 embeddings (bloque 32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx` + `.data`, `model_q8.onnx` + `.data`, `model_q4.onnx` + `.data`) |

## Arquitectura y entrenamiento

El modelo base `webtile/scavenge-270m` es una revisión v2 derivada de `google/embeddinggemma-2`, un encoder tipo transformer orientado a generación de embeddings de texto. La exportación ONNX mantiene la arquitectura del original: cada grafo acepta `input_ids` y `attention_mask` dinámicos y devuelve `last_hidden_state` de forma `[B, T, 768]` junto con un `sentence_embedding` de forma `[B, 768]` obtenido mediante *mean pooling* y normalización L2.

El modelo soporta Matryoshka Representation Learning con dimensiones truncables a 768, 512, 256 y 128, lo que permite reducir el coste de almacenamiento e indexación sacrificando precisión de forma controlada. La cuantización aplicada en las variantes Q8 y Q4 es *weight-only blockwise* con bloques de 32 elementos, combinando precisión Q8 o Q4 en capas lineales con Q4 en la matriz de embeddings.

No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, número de tokens, composición, ni uso de RLHF o DPO. Para dichos datos el autor remite a la model card del modelo base `webtile/scavenge-270m`.

## Capacidades

- Generación de embeddings de texto y código con dimensión configurable vía Matryoshka (768, 512, 256, 128).
- Recuperación de código (*code retrieval*): búsqueda de fragmentos de código relevantes a partir de consultas en lenguaje natural o en código.
- Feature extraction genérica para tareas de similitud semántica, clustering y clasificación por vecino más cercano.
- Soporte de *mean pooling* y normalización L2 integrados en el grafo ONNX (salida `sentence_embedding`).
- Inferencia con `onnxruntime` en CPU o GPU sin dependencia de PyTorch.
- Procesamiento de secuencias de hasta 8.192 tokens con `attention_mask` dinámico.
- No dispone de *tool calling*, modo de razonamiento, capacidades multimodales ni generación autoregresiva: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en repositorios de código: indexar funciones y ficheros con `sentence_embedding` y recuperar los fragmentos más relevantes ante una consulta en lenguaje natural. El contexto de 8.192 tokens permite indexar funciones completas sin trocear.
- RAG sobre documentación técnica y código: usar el modelo como recuperador en pipelines de generación aumentada, alimentando a un LLM con los fragmentos más similares a la pregunta del usuario.
- Detección de código duplicado o casi duplicado: comparar embeddings de funciones entre repositorios para identificar clones semánticos, útil en auditorías de licencias o refactorizaciones.
- Asistente de autocompletado consciente de contexto: recuperar implementaciones previas del propio proyecto ante una descripción de tarea y mostrarlas como sugerencia al desarrollador.
- Enrutado de issues y pull requests: clasificar incidencias o cambios por similitud con issues históricos mediante k-NN sobre los embeddings generados.
- Búsqueda en bases de conocimiento internas en entornos con recursos limitados: la variante Q8 (235 MiB) permite ejecutar el modelo en CPU en servidores sin GPU, integrado con `onnxruntime`.
- Indexación de código para agentes: servir como capa de recuperación en un agente de programación que necesite localizar definiciones y usos dentro de un repositorio grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización frente al modelo PyTorch FP32, medidas como similitud coseno de los embeddings:

| Variante | Precision | Tamano | Coseno vs FP32 (corto) | Coseno vs FP32 (2.554 tokens) |
|---|---|---:|---:|---:|
| `model.onnx` | FP32 | 1.042 MiB | 1,00000 | 1,00000 |
| `model_q8.onnx` | Q8 lineal + Q4 emb. | 235 MiB | 0,99792 | 0,99870 |
| `model_q4.onnx` | Q4 lineal + Q4 emb. | 169 MiB | 0,96773 | 0,94854 |

La variante Q8 está marcada como recomendada por el autor: reduce el tamaño 4,4 veces manteniendo una similitud coseno superior a 0,997 en ambos regímenes de longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB con la variante FP32; unos 250-300 MB con Q8; unos 180-220 MB con Q4, sin contar el coste de activaciones (que depende del tamaño de batch y de la longitud de secuencia).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32 y prácticamente cualquier GPU moderna para Q8/Q4. Modelos como RTX 4090, A100 o H100 están sobradamente dimensionados; el modelo es pequeño incluso para GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer reciente (RTX 30/40, e incluso iGPU con soporte ONNX Runtime).
- Opciones de despliegue: `onnxruntime` (CPUExecutionProvider, CUDAExecutionProvider u otros EPs) es la vía principal. No se han publicado instrucciones para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de embeddings y no de generación.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La ejecución en CPU con Q8 es viable por tamaño, pero no se han publicado cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|---|
| `webtile/scavenge-270m-ONNX` | 271 M | 8.192 | 768 (MRL 768/512/256/128) | Apache 2.0 | ONNX cuantizado | Derivado de `google/embeddinggemma-2`, orientado a code retrieval |
| `google/embeddinggemma-2` | No disponible en la informacion | No disponible | No disponible | No disponible | PyTorch/Transformers | Modelo original del que deriva |
| `webtile/scavenge-270m` (PyTorch) | 271 M | 8.192 | 768 (MRL 768/512/256/128) | Apache 2.0 | Safetensors/PyTorch (segun model card del base) | Modelo base sin cuantizar |
| Otros modelos de embeddings de codigo | No disponible | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas concretas en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al derivar de `google/embeddinggemma-2`, hereda los sesgos del modelo original, que no se documentan en esta model card.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de recuperar fragmentos semánticamente próximos pero incorrectos; conviene validar los resultados en pipelines críticos.
- Idiomas soportados: no disponibles. No se ha confirmado si el modelo cubre múltiples idiomas ni cuáles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución. La model card exige mantener los ficheros `LICENSE` y `NOTICE`, ya que es una obra derivada modificada de `google/embeddinggemma-2`.
- Caveats para producción: la variante Q4 pierde bastante fidelidad en secuencias largas (coseno 0,948 frente a casi 0,999 de Q8); para contextos de 2.500 tokens o más se recomienda Q8 o FP32. La cuantización es *weight-only*, por lo que las activaciones siguen en FP32 durante la inferencia, con el coste de memoria que ello implica. No se han publicado datos de entrenamiento, evaluaciones de recuperación (recall@k, nDCG) ni pruebas multilingües; conviene evaluar el modelo en el dominio concreto antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/webtile/scavenge-270m-ONNX
- Modelo base: https://huggingface.co/webtile/scavenge-270m
- Modelo original del que deriva: `google/embeddinggemma-2` (no se ha facilitado URL directa en la información disponible)
