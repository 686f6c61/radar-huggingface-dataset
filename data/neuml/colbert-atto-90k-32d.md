# NeuML/colbert-atto-90k-32d

## Resumen

ColBERT Atto es un modelo de recuperación de información basado en interacción tardía (late interaction) de estilo ColBERT, desarrollado por NeuML. Se construye mediante fine-tuning del modelo base NeuML/atto-90k-32d con la librería PyLate, y su propósito es generar representaciones multi-vector para búsqueda semántica y reranking. Con tan solo 90.304 parámetros totales, es una pieza extrema dentro de la familia Atto, orientada a entornos con recursos muy limitados.

La familia Atto, según la model card, se define como un conjunto de modelos contextuales compactos diseñados para aprendizaje de representaciones lingüísticas con eficiencia de parámetros. Este modelo concreto produce embeddings de 32 dimensiones sobre un vocabulario de 4.000 tokens, lo que lo sitúa en un punto intermedio de la familia (entre las variantes de 9K y 950K parámetros).

Su relevancia radica en demostrar que es posible obtener puntuaciones competitivas en BEIR con un modelo de menos de 100K parámetros, lo que abre la puerta a despliegues en dispositivos edge, sistemas embebidos o pipelines de recuperación con presupuestos de cómputo mínimos. Está pensado para usarse con txtai 9.0+ o con Sentence Transformers v6.0.0 a través de `MultiVectorEncoder`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (AttoModel) con cabeza ColBERT de interacción tardía; max_seq_length 399 |
| Parametros totales | 90.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 399 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible (modelo ya en precisión reducida por tamaño; safetensors fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimensiones de embedding | 32 |
| Vocabulario | 4.000 tokens |
| Modelo base | NeuML/atto-90k-32d |
| Librería | sentence-transformers, PyLate, txtai |
| Tarea | sentence-similarity / feature-extraction / reranking |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ColBERT de interacción tardía: un encoder transformer (AttoModel) que genera representaciones por token, y una función de scoring MaxSim que compara los embeddings de query y documento token a token. La arquitectura completa declarada en la model card es `ColBERT((0): Transformer({'max_seq_length': 399, 'do_lower_case': False, 'architecture': 'AttoModel'}))`, con embeddings de 32 dimensiones y vocabulario de 4.000 tokens.

El fine-tuning se realizó con PyLate sobre el modelo base NeuML/atto-90k-32d. Los hiperparámetros de entrenamiento publicados son: batch size por dispositivo de 32, 1 época, learning rate 0.01, warmup del 5%, fp16 activado, evaluación por pasos y 20 workers de dataloader. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. La innovación principal es la extrema compacidad: 90K parámetros y 32 dimensiones por token, lo que reduce drásticamente el coste de almacenamiento y cómputo del índice frente a modelos ColBERT convencionales.

## Capacidades

- Generación de embeddings multi-vector de estilo ColBERT para búsqueda semántica y similitud de frases.
- Scoring de interacción tardía mediante MaxSim, adecuado para reranking de resultados.
- Recuperación de documentos en inglés (único idioma declarado).
- Integración con txtai 9.0+ para construir bases de embeddings y pipelines RAG.
- Integración con Sentence Transformers v6.0.0 mediante `MultiVectorEncoder` (`encode_query`, `encode_document`, `similarity`).
- Uso como reranker en pipelines de dos etapas (retrieval + reranking).
- No soporta tool calling, agentes, visión, audio ni modo thinking: es un modelo puramente de representación/recuperación.

## Casos de uso

- Búsqueda semántica en dispositivos edge: con 90K parámetros y 32 dimensiones, el índice completo cabe en memoria de microcontroladores o sistemas embebidos, permitiendo búsqueda local sin conectividad.
- Reranking de bajo coste en pipelines RAG: se usa como segunda etapa tras un retriever denso o BM25, reordenando los top-k candidatos con MaxSim sin añadir latencia significativa.
- Filtrado previo en sistemas de recomendación de documentos: al ser tan ligero, puede puntuar miles de pares query-documento por segundo en CPU.
- Deduplicación y clustering de textos cortos: los embeddings de 32 dimensiones permiten agrupar documentos por similitud con un coste de almacenamiento mínimo.
- Búsqueda en corpus especializados de pequeño vocabulario: el vocabulario de 4K tokens lo hace adecuado para dominios con terminología acotada (logs, tickets, catálogos).
- Prototipado rápido de sistemas de recuperación: sirve como baseline reproducible antes de escalar a variantes mayores de la familia Atto (950K, 4M, 14M, 25M parámetros).
- Clasificación zero-shot por similitud: comparar embeddings de consulta con descripciones de categorías para etiquetado ligero.

## Benchmarks y rendimiento

Resultados publicados en la model card (nDCG@10 sobre subconjunto de BEIR, script de benchmarks de txtai):

| Modelo | Params | Dims | Vocab | ArguAna | NFCorpus | SciFact | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| colbert-atto-840-8d | 840 | 8 | 250 | 0.2143 | 0.2585 | 0.4688 | 0.3139 |
| colbert-atto-9k-16d | 9K | 16 | 1K | 0.2459 | 0.2902 | 0.5604 | 0.3655 |
| **colbert-atto-90k-32d** | **90K** | **32** | **4K** | **0.3435** | **0.3263** | **0.6663** | **0.4454** |
| colbert-atto-950k-128d | 950K | 128 | 4K | 0.4149 | 0.3352 | 0.6946 | 0.4816 |
| colbert-atto-4m-384d | 4M | 384 | 30K | 0.4157 | 0.3349 | 0.6949 | 0.4818 |
| colbert-atto-14m-384d | 14M | 384 | 30K | 0.4248 | 0.3483 | 0.7057 | 0.4929 |
| colbert-atto-25m-384d | 25M | 384 | 30K | 0.4395 | 0.3461 | 0.7130 | 0.4995 |
| LateOn | 110M | 768 | 50K | 0.4979 | 0.3802 | 0.7609 | 0.5463 |

El modelo mejora claramente a las variantes inferiores de la familia y se queda a unos 4 puntos de media de la variante de 950K parámetros, con un coste 10 veces menor.

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 MB en fp16 para los pesos (90.304 parámetros), por lo que cabe en cualquier GPU, CPU o incluso en memoria de un microcontrolador.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Cualquier GPU (incluso integrada) es suficiente.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y en dispositivos sin GPU.
- Opciones de despliegue: txtai 9.0+, Sentence Transformers v6.0.0 con `MultiVectorEncoder`, PyLate. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera un throughput muy alto en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Params | Dims | Contexto | Media BEIR (nDCG@10) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| colbert-atto-90k-32d | 90K | 32 | 399 | 0.4454 | apache-2.0 | Hugging Face |
| colbert-atto-950k-128d | 950K | 128 | no disponible | 0.4816 | apache-2.0 | Hugging Face |
| colbert-atto-25m-384d | 25M | 384 | no disponible | 0.4995 | apache-2.0 | Hugging Face |
| LateOn (lightonai) | 110M | 768 | no disponible | 0.5463 | no disponible | Hugging Face |

La comparativa muestra el compromiso entre tamaño y calidad: el modelo de 90K ofrece un 89% del rendimiento medio de LateOn (110M parámetros) con 1.200 veces menos parámetros.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Longitud de contexto limitada a 399 tokens, insuficiente para documentos largos sin troceado previo.
- Vocabulario de solo 4.000 tokens: puede tener problemas con terminología fuera de dominio o palabras poco frecuentes.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de falsos positivos en recuperación por la baja dimensionalidad de los embeddings.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre datos no especificados, puede heredar sesgos del corpus.
- Licencia apache-2.0 permite uso comercial sin restricciones adicionales, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento (no detallados).
- Para producción en dominios especializados, se recomienda evaluar contra las variantes mayores de la familia antes de adoptarlo.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuML/colbert-atto-90k-32d
- Modelo base: https://huggingface.co/NeuML/atto-90k-32d
- Artículo "Introducing Atto": https://hf.co/blog/neuml/introducing-atto
- Repositorio PyLate: https://github.com/lightonai/pylate
- Repositorio txtai: https://github.com/neuml/txtai
- Script de benchmarks de txtai: https://github.com/neuml/txtai/blob/master/examples/benchmarks.py
- Sentence Transformers: https://www.sbert.net/
- Variante colbert-atto-840-8d: https://hf.co/neuml/colbert-atto-840-8d
- Variante colbert-atto-9k-16d: https://hf.co/neuml/colbert-atto-9k-16d
- Variante colbert-atto-950k-128d: https://hf.co/neuml/colbert-atto-950k-128d
- Variante colbert-atto-4m-384d: https://hf.co/neuml/colbert-atto-4m-384d
- Variante colbert-atto-14m-384d: https://hf.co/neuml/colbert-atto-14m-384d
- Variante colbert-atto-25m-384d: https://hf.co/neuml/colbert-atto-25m-384d
- Modelo LateOn: https://hf.co/lightonai/lateon
