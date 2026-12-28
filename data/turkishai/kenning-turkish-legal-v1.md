# turkishai/kenning-turkish-legal-v1

## Resumen

Kenning Turkish Legal v1 es un modelo de embeddings especializado en texto jurídico en turco, desarrollado por RuneLab y redistribuido en el Hub por turkishai. Está afinado a partir de google/embeddinggemma-2 y su función es la de codificador bi-encoder para similitud semántica y recuperación de información: dado un enunciado o pregunta, devuelve el vector más cercano entre fragmentos de contratos, jurisprudencia (içtihat) y normativa (mevzuat).

El problema que resuelve es la recuperación semántica en un dominio donde el léxico es muy específico y las diferencias entre artículos cercanos son mínimas (por ejemplo, distinguir qué órgano "prepara" frente a qué órgano "aprueba" un calendario). El modelo cuenta con 271.002.648 parámetros y pesos en safetensors, con un repositorio de 1,1 GB, y se distribuye con licencia Apache 2.0, lo que permite uso comercial.

Su relevancia actual radica en que habilita pipelines RAG sobre corpus jurídicos turcos sin depender de APIs propietarias, e incluye soporte de representaciones Matryoshka, de modo que pueden truncarse las dimensiones del embedding (los benchmarks declarados corresponden a 768 dimensiones) para ajustar coste de almacenamiento y latencia en la búsqueda vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder de la familia EmbeddingGemma (embedding_gemma2), con representaciones Matryoshka |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un codificador de frases de tipo bi-encoder derivado de google/embeddinggemma-2, orientado a las tareas declaradas en el pipeline sentence-similarity y feature-extraction. La model card lo etiqueta como embedding_gemma2 y matryoshka, lo que implica que las representaciones pueden truncarse a dimensiones menores conservando la estructura del espacio vectorial; los resultados publicados se miden a 768 dimensiones.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del corpus de ajuste fino ni si se emplearon técnicas de alineación como RLHF o DPO. La model card tampoco documenta hiperparámetros de entrenamiento, estrategia de negativos duros ni funciones de pérdida. La evaluación declarada se apoya en el conjunto Mizan Legal, compuesto por tres subconjuntos de recuperación: contratos, jurisprudencia y normativa.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y extracción de características.
- Recuperación de información (retrieval) y búsqueda semántica sobre textos jurídicos en turco.
- Soporte de RAG: el vector del modelo puede indexarse en bases vectoriales y consultarse con preguntas en lenguaje natural.
- Representaciones Matryoshka: truncado de dimensiones para equilibirar precisión frente a tamaño de índice y latencia.
- Capacidad multilingüe limitada a turco e inglés.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es un modelo exclusivamente de representación.

## Casos de uso

- Búsqueda semántica en normativa turca (mevzuat): indexar el articulado de reglamentos y leyes y recuperar los artículos relevantes para una consulta en lenguaje natural, aprovechando que el modelo está ajustado al registro administrativo turco.
- Recuperación de jurisprudencia (içtihat): localizar sentencias y decisiones con razonamientos similares a un caso planteado, útil en herramientas de investigación legal interna para despachos.
- Revisión y comparación de cláusulas contractuales: detectar en un corpus de contratos las cláusulas equivalentes a una redacción de referencia o identificar duplicados y variantes.
- Pipeline RAG para asistentes jurídicos: usar el modelo como recuperador en primera fase y un LLM generativo como segunda fase, de modo que las respuestas queden ancladas en artículos y decisiones concretos.
- Búsqueda interna en despachos y departamentos legales: construir un índice vectorial sobre expedientes y notas internas para localizar antecedentes similares a un nuevo asunto.
- Deduplicación y agrupación de documentos: detectar procedimientos, circulares o cláusulas casi idénticas mediante similitud coseno, reduciendo el volumen de revisión manual.
- Reutilización en tareas de clasificación: los embeddings sirven como entrada a clasificadores ligeros para etiquetar tipos de documento o materias jurídicas, congelando los pesos del codificador.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (métricas nDCG@10 con embeddings de 768 dimensiones, sin verificación independiente):

| Conjunto de evaluacion | Tarea | Metrica | Valor |
|---|---|---|---|
| Mizan Legal (media de Contracts, Caselaw y Regulation) | Retrieval | nDCG@10 | 50.94 |
| Mizan Contracts | Retrieval | nDCG@10 | 81.27 |
| Mizan Caselaw | Retrieval | nDCG@10 | 30.51 |
| Mizan Regulation | Retrieval | nDCG@10 | 41.04 |

No se han publicado en la información disponible comparaciones con modelos alternativos ni resultados de otras métricas (Recall, MRR, MMLU, HumanEval, GSM8K). El rendimiento es claramente desigual entre subdominios: los contratos obtienen 81.27 mientras que la jurisprudencia se queda en 30.51, lo que sugiere que la recuperación de sentencias es el caso más exigente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; como referencia, un codificador de 271 millones de parámetros en precisión de 16 bits requiere alrededor de 0,55 GB solo para pesos, más el activado y la memoria del índice vectorial.
- El modelo cabe con holgura en GPU de consumo: RTX 4060, RTX 4070, RTX 4090 y cualquier GPU con 8 GB o más de VRAM pueden ejecutarlo en fp16.
- En CPU es viable para volúmenes moderados de codificación, aunque el throughput será menor.
- Opciones de despliegue: la librería oficial es sentence-transformers; también puede servirse con frameworks de inferencia compatibles con transformers y exportarse a ONNX u otros formatos, aunque no se documentan instrucciones ni formato cuantizado específicos.
- Latencia y throughput: no disponibles.
- Para búsqueda a escala, el cuello de botella real no será la GPU sino el índice vectorial; aquí el truncado Matryoshka permite reducir el tamaño de los vectores almacenados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenning Turkish Legal v1 (turkishai) | 271 M | no disponible | nDCG@10 50.94 en Mizan Legal | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| runelab-ai/kenning-turkish-legal-v1 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

El modelo base google/embeddinggemma-2 es el punto de partida del ajuste fino y la referencia obvia para medir la ganancia en dominio jurídico turco, pero no se publican en la información disponible sus resultados en los conjuntos Mizan. Las inclusión de runelab-ai/kenning-turkish-legal-v1 responde a que la model card indica que esta copia conserva los pesos de aquel modelo. No hay datos disponibles de otros codificadores jurídicos multilingües para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El rendimiento en jurisprudencia es bajo (nDCG@10 de 30.51) en comparación con contratos (81.27); no conviene asumir el mismo desempeño en todos los subdominios.
- Todos los resultados proceden del model-index del autor y figuran como no verificados; no consta validación independiente.
- Es un modelo solo de embeddings: no genera respuestas ni justifica recuperaciones, por lo que necesita un LLM o un sistema de citas para construir un asistente jurídico completo.
- El soporte lingüístico se limita a turco e inglés; el uso sobre otros idiomas (por ejemplo, castellano) no está documentado y no puede asumirse.
- No se documenta la estrategia de entrenamiento ni la composición del corpus, lo que dificulta auditar posibles sesgos en fuentes normativas o jurisprudenciales.
- La model card no especifica limitaciones de contexto ni instrucciones de formato de consulta (prefijos de tarea), que en modelos EmbeddingGemma suelen afectar al rendimiento: conviene validar el rendimiento local antes de producción.
- Aunque la licencia es Apache 2.0, se pide citar el trabajo original de RuneLab/Markov Labs como atribución en las publicaciones derivadas.
- Al ser un modelo ajustado para dominio jurídico turco, su uso fuera de ese contexto (texto general, inglés técnico) puede degradarse sin garantía.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/kenning-turkish-legal-v1
- Modelo original (mismos pesos): https://huggingface.co/runelab-ai/kenning-turkish-legal-v1
- Revisión exacta citada como fuente: https://huggingface.co/runelab-ai/kenning-turkish-legal-v1/tree/d318f869b1998f947c0058e215a6c8219ed156a0
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Página oficial del modelo (EN): https://runelab.ai/en/models/kenning-turkish-legal
- Página oficial del modelo (TR): https://runelab.ai/models/kenning-turkish-legal
- Explicador interactivo (EN): https://runelab.ai/en/blog/post/finding-the-right-clause
- Explicador interactivo (TR): https://runelab.ai/blog/post/dogru-maddeyi-bulmak
- Ficha y demo de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/kenning-turkish-legal-v1.html
- Artículo sobre evaluación con datos jurídicos: https://turkishai-blog.static.hf.space/posts/hukuk-verisinde-test.html
- Índice de modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Dataset Mizan Regulation: https://huggingface.co/datasets/newmindai/regulation-retrieval
- Dataset Mizan Contracts: https://huggingface.co/datasets/newmindai/contract-retrieval
- Dataset Mizan Caselaw: https://huggingface.co/datasets/newmindai/caselaw-retrieval
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
