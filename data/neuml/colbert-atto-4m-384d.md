# NeuML/colbert-atto-4m-384d

## Resumen

ColBERT Atto 4M es un modelo de recuperación de información basado en late interaction (estilo ColBERT), desarrollado por NeuML como parte de la familia Atto de modelos contextuales compactos. Se obtiene mediante fine-tuning del modelo base NeuML/atto-4m-384d con la librería PyLate, y su propósito es generar representaciones multi-vector por token que permitan puntuar la relevancia consulta-documento mediante MaxSim, en lugar de depender de un único vector denso por texto.

El modelo resuelve el problema de construir motores de búsqueda semántica y pipelines de reranking con un coste computacional y de almacenamiento muy reducido: apenas 4,37 millones de parámetros, 384 dimensiones de embedding y un vocabulario de 30.000 tokens. Frente a alternativas como LateOn (110M parámetros), ofrece una fracción mínima del tamaño a cambio de una pérdida moderada de calidad en BEIR (0,4818 de nDCG@10 medio frente a 0,5463).

Es relevante ahora porque demuestra que la recuperación por late interaction es viable en entornos con recursos muy limitados, integrable en txtai 9.0+ y en Sentence Transformers v6.0.0 mediante `MultiVectorEncoder`. Su licencia Apache 2.0 y su tamaño lo hacen adecuado para prototipado rápido, despliegue en CPU y sistemas embebidos de búsqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ColBERT (late interaction): transformer AttoModel + capa densa 384→128 sin bias |
| Parametros totales | 4.372.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 299 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; libreria sentence-transformers con custom_code |

## Arquitectura y entrenamiento

La arquitectura es un ColBERT clásico compuesto por dos módulos: un transformer `AttoModel` con longitud máxima de secuencia de 299 tokens y una capa densa que proyecta de 384 a 128 dimensiones sin bias ni función de activación (identidad). La salida es una matriz de embeddings por token (multi-vector), y la puntuación de relevancia se calcula con MaxSim sobre las interacciones tardías entre tokens de consulta y documento. El vocabulario es de 30.000 tokens.

El fine-tuning se realizó con PyLate sobre el modelo base NeuML/atto-4m-384d, con una época, batch size de 32 por dispositivo, learning rate de 3e-4, warmup del 5 % de los pasos, precisión fp16 y evaluación por pasos. La model card no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de un modelo de recuperación, el entrenamiento se orienta a objetivos de similitud consulta-documento, no a generación.

## Capacidades

- Extracción de features y generación de embeddings multi-vector por token (late interaction).
- Similitud semántica consulta-documento mediante scoring MaxSim.
- Recuperación de información y búsqueda semántica en corpus en inglés.
- Reranking de resultados dentro de pipelines de búsqueda.
- Integración como fuente de conocimiento para RAG (retrieval augmented generation).
- Compatibilidad con txtai 9.0+ y con `MultiVectorEncoder` de Sentence Transformers v6.0.0.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de representación.

## Casos de uso

- Búsqueda semántica en aplicaciones con recursos limitados: indexar documentos con txtai y recuperar por similitud con un modelo de 4M parámetros que puede ejecutarse en CPU sin GPU dedicada.
- Reranking de resultados de un retriever de primera fase: usar el modelo como segunda etapa dentro de un pipeline `Reranker` de txtai para reordenar candidatos con scoring MaxSim, aprovechando su bajo coste por consulta.
- RAG en entornos embebidos o edge: servir como recuperador en asistentes documentales desplegados en dispositivos con poca memoria, dado su tamaño de repo mínimo.
- Prototipado rápido de motores de búsqueda: validar la arquitectura de recuperación y el esquema de indexación antes de escalar a modelos mayores de la misma familia (14M, 25M) o a LateOn.
- Filtrado y deduplicación de documentos: calcular similitudes entre pares de textos para detectar contenido redundante en corpus en inglés.
- Clasificación y agrupamiento ligero por similitud: usar los embeddings para tareas de clustering o matching de pares pregunta-respuesta en inglés.

## Benchmarks y rendimiento

Resultados de un subconjunto de BEIR (nDCG@10) reportados en la model card:

| Modelo | Parametros | Dimensiones | Vocab | ArguAna | NFCorpus | SciFact | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| colbert-atto-840-8d | 840 | 8 | 250 | 0.2143 | 0.2585 | 0.4688 | 0.3139 |
| colbert-atto-9k-16d | 9K | 16 | 1K | 0.2459 | 0.2902 | 0.5604 | 0.3655 |
| colbert-atto-90k-32d | 90K | 32 | 4K | 0.3435 | 0.3263 | 0.6663 | 0.4454 |
| colbert-atto-950k-128d | 950K | 128 | 4K | 0.4149 | 0.3352 | 0.6946 | 0.4816 |
| **colbert-atto-4m-384d** | **4M** | **384** | **30K** | **0.4157** | **0.3349** | **0.6949** | **0.4818** |
| colbert-atto-14m-384d | 14M | 384 | 30K | 0.4248 | 0.3483 | 0.7057 | 0.4929 |
| colbert-atto-25m-384d | 25M | 384 | 30K | 0.4395 | 0.3461 | 0.7130 | 0.4995 |
| LateOn | 110M | 768 | 50K | 0.4979 | 0.3802 | 0.7609 | 0.5463 |

El modelo iguala prácticamente al de 950K parámetros en la media (0,4818 frente a 0,4816) y se queda a 0,011 por debajo del de 14M, con un coste de almacenamiento muy inferior.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 para los pesos (4,37M parámetros); el consumo real depende del tamaño de lote y de la longitud de secuencia (máximo 299 tokens).
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una RTX 3060, RTX 4090 o incluso en iGPU. También funciona en CPU.
- Cabe en GPU consumer: sí, sin restricciones prácticas de memoria.
- Opciones de despliegue: txtai 9.0+, Sentence Transformers v6.0.0 con `MultiVectorEncoder`, PyLate; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Media BEIR (nDCG@10) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| colbert-atto-4m-384d | 4M | 384 | 299 | 0.4818 | Apache 2.0 | Hugging Face |
| colbert-atto-14m-384d | 14M | 384 | no disponible | 0.4929 | no disponible | Hugging Face |
| colbert-atto-25m-384d | 25M | 384 | no disponible | 0.4995 | no disponible | Hugging Face |
| LateOn | 110M | 768 | no disponible | 0.5463 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su comportamiento en castellano ni en otros idiomas.
- Ventana de contexto de 299 tokens, insuficiente para documentos largos sin troceado previo.
- Rendimiento en BEIR claramente inferior a modelos de mayor tamaño (LateOn obtiene 0,5463 frente a 0,4818), por lo que no es adecuado para escenarios de alta exigencia de recuperación.
- Al ser un modelo de representación, no genera texto y no puede usarse para tareas generativas, tool calling ni razonamiento multi-paso.
- Requiere versiones específicas de las librerías (txtai 9.0+ o Sentence Transformers v6.0.0) y usa `custom_code`, lo que añade dependencia de la implementación del autor.
- No se documentan sesgos concretos ni evaluación de robustez fuera de los tres datasets de BEIR reportados.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base NeuML/atto-4m-384d y de los datos de entrenamiento, no detallados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuML/colbert-atto-4m-384d
- Modelo base: https://huggingface.co/NeuML/atto-4m-384d
- Artículo de presentación de Atto: https://hf.co/blog/neuml/introducing-atto
- Repositorio PyLate: https://github.com/lightonai/pylate
- Repositorio txtai: https://github.com/neuml/txtai
- Script de benchmarks de txtai: https://github.com/neuml/txtai/blob/master/examples/benchmarks.py
- Sentence Transformers: https://www.sbert.net/
- Modelo LateOn: https://hf.co/lightonai/lateon
- Modelos relacionados: https://hf.co/neuml/colbert-atto-840-8d, https://hf.co/neuml/colbert-atto-9k-16d, https://hf.co/neuml/colbert-atto-90k-32d, https://hf.co/neuml/colbert-atto-950k-128d, https://hf.co/neuml/colbert-atto-14m-384d, https://hf.co/neuml/colbert-atto-25m-384d
