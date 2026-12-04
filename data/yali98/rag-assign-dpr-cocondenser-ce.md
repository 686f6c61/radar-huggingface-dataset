# yali98/rag-assign-dpr-cocondenser-ce

## Resumen

`yali98/rag-assign-dpr-cocondenser-ce` es un modelo de recuperación densa (dense retrieval) basado en la arquitectura DPR (Dense Passage Retrieval) en configuración bi-encoder, desarrollado por el usuario `yali98` en el contexto de un proyecto académico de RAG (Retrieval-Augmented Generation) fechado en 2026. El modelo parte del checkpoint `yali98/rag-assign-dpr-cocondenser` y se afina adicionalmente con hard negatives seleccionados mediante un cross-encoder, siguiendo la misma metodología que el modelo hermano `yali98/rag-assign-dpr-ce` pero arrancando desde la variante coCondenser.

La relevancia de este checkpoint reside en su pipeline de minado de negativos: en lugar de usar negativos aleatorios o solo BM25, emplea un cross-encoder para puntuar candidatos y descarta los que superan la puntuación del documento gold, reteniendo los 8 mejores como hard negatives. Este enfoque de destilación de ranking cruzado hacia un bi-encoder es una técnica consolidada para mejorar el recall en sistemas de recuperación de pasajes.

El modelo está pensado exclusivamente para la tarea de retrieval: codifica preguntas y pasajes en un espacio vectorial compartido para búsqueda por similitud. No es un modelo generativo ni un cross-encoder, sino el componente de indexación y búsqueda de un pipeline RAG. Su tamaño de repositorio (0,9 GB) es coherente con un par de encoders BERT-base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DPR bi-encoder (par question encoder + context encoder, base tipo BERT) |
| Parametros totales | no disponible (repo de 0,9 GB, coherente con dos encoders base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | max_q_len 64 tokens (pregunta), max_p_len 256 tokens (pasaje), segun configuracion de entrenamiento |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (la model card esta en coreano; el dataset de entrenamiento no se especifica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (subcarpetas `question_encoder` y `ctx_encoder`) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder DPR con dos torres independientes: un `DPRQuestionEncoder` para codificar la consulta y un `DPRContextEncoder` para codificar los pasajes. Ambos se cargan desde subcarpetas separadas del repositorio y comparten tokenizador (el del question encoder). La inicialización parte del checkpoint coCondenser DPR `yali98/rag-assign-dpr-cocondenser`, que a su vez incorpora preentrenamiento estilo coCondenser sobre representaciones densas.

El entrenamiento sigue un esquema de minado de negativos en dos fases. Primero se generan candidatos con BM25 (top 100) y con el propio modelo base (top 30), más los `hard_neg` de qrels, excluyendo documentos gold, weak positives y documentos que contienen la cadena de respuesta. Sobre 2.192.815 candidatos se aplica un cross-encoder (`yali98/rag-assign-cross-encoder`) para puntuar cada par consulta-pasaje; se descartan los 22.949 que igualan o superan la puntuación del gold y se retienen los 8 mejores por consulta como hard negatives. El entrenamiento usa por cada pregunta un gold, un negativo aleatorio de esa lista e in-batch negatives, con pérdida cross-entropy. Hiperparámetros: 3 épocas, lr 1e-5, batch 64, warmup 0.1, weight decay 0, grad clip 2.0, seed 42 y gradient checkpointing. Se entrenó sobre 57.880 preguntas (excluyendo 1.000 muestreadas como validación) en una RTX 3080 con autocast bf16; el minado de negativos consumió 64 minutos y el entrenamiento 33 minutos. El mejor checkpoint se seleccionó por val gold MRR.

## Capacidades

- Recuperación densa de pasajes: codifica consultas y documentos en vectores para búsqueda por similitud (producto escalar o coseno).
- Ranking de pasajes mediante bi-encoder, adecuado para primera etapa de un pipeline RAG.
- Entrenado con hard negatives derivados de cross-encoder, lo que mejora la discriminación frente a negativos difíciles.
- Soporte de indexación masiva: el context encoder puede precomputar embeddings de corpus completos.
- No genera texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas; la model card está en coreano y no se especifica la composición lingüística del corpus.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Primera etapa de recuperación en un sistema RAG: indexar el corpus con el context encoder y recuperar los top-k pasajes por consulta antes de pasarlos a un generador. Es su función principal y para la que fue entrenado.
- Búsqueda semántica sobre documentación interna: precomputar embeddings de manuales o wikis y servir búsquedas por similitud donde BM25 falla por vocabulario no coincidente.
- Filtrado previo en pipelines de question answering: reducir de millones de pasajes a decenas antes de aplicar un cross-encoder de reranking, abaratando el coste computacional.
- Construcción de índices FAISS o similares: el context encoder permite generar embeddings offline y desplegar búsqueda aproximada de baja latencia.
- Evaluación de sistemas de recuperación: sirve como baseline DPR afinado con hard negatives para comparar contra BM25 u otros retrievers en experimentos académicos.
- Recuperación en dominios con jerga específica: al haberse afinado sobre un corpus concreto (el del proyecto RAG del autor), puede adaptarse mediante fine-tuning adicional a vocabulario técnico.

## Benchmarks y rendimiento

Resultados de validación reportados en la model card (val gold/weak@1, val gold/weak@5 y val gold MRR por época):

| Epoca | Loss | val gold/weak@1 | val gold/weak@5 | val gold MRR |
|---|---|---|---|---|
| 1 | 0.1434 | 0.493 | 0.729 | 0.476 |
| 2 | 0.1142 | 0.486 | 0.728 | 0.478 |
| 3 | 0.0914 | 0.497 | 0.722 | 0.487 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, BEIR, MS MARCO) en la información disponible. Los datos anteriores corresponden únicamente al conjunto de validación interno del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: el par de encoders en bf16 ocupa aproximadamente 0,9 GB; en fp32 alrededor de 1,8 GB. La indexación de corpus grandes depende del tamaño del índice, no solo del modelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia del par de encoders. Para indexación a gran escala, A100 o H100 reducen el tiempo de precomputación.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 3080, RTX 4090 y similares. El propio autor entrenó en una RTX 3080.
- Opciones de despliegue: `transformers` (carga directa con `DPRQuestionEncoder` y `DPRContextEncoder`), FAISS o similar para el índice vectorial. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un bi-encoder de retrieval.
- Latencia y throughput: no disponibles de forma oficial. El entrenamiento completo (minado más 3 épocas) consumió 97 minutos en una RTX 3080, lo que da una idea del coste de fine-tuning, no de la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| yali98/rag-assign-dpr-cocondenser-ce | DPR bi-encoder afinado con hard negatives de CE | 64/256 tokens | apache-2.0 | Hugging Face |
| yali98/rag-assign-dpr-ce | DPR bi-encoder con la misma metodología, partiendo de otro checkpoint base | 64/256 tokens | no disponible en la información | Hugging Face |
| yali98/rag-assign-dpr-cocondenser | DPR bi-encoder base coCondenser (sin el afinado con CE) | no disponible | no disponible en la información | Hugging Face |
| facebook/dpr-ctx_encoder-single-nq-base | DPR bi-encoder original sobre NQ | 512 tokens | no disponible en la información | Hugging Face |

No se dispone de comparativas cuantitativas con retrievers estándar (BM25, ColBERT, E5) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de retrieval, no generativo: no produce respuestas ni texto, solo representaciones vectoriales.
- La longitud de contexto está limitada a 64 tokens para consultas y 256 para pasajes; consultas o documentos más largos se truncan.
- No se documenta la composición lingüística del corpus de entrenamiento; el rendimiento fuera del dominio o idioma de entrenamiento es incierto.
- Riesgo de sesgo heredado del corpus y del checkpoint base coCondenser, no evaluado en la model card.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en producción ni validación externa.
- Los resultados de validación (gold MRR 0.487) son internos del proyecto y no comparables directamente con benchmarks públicos de retrieval.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base y del corpus de entrenamiento, no documentadas.
- El pipeline de minado de negativos depende de un cross-encoder concreto (`yali98/rag-assign-cross-encoder`); reproducir el entrenamiento requiere ese componente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yali98/rag-assign-dpr-cocondenser-ce
- Modelo base: https://huggingface.co/yali98/rag-assign-dpr-cocondenser
- Cross-encoder usado para minar negativos: https://huggingface.co/yali98/rag-assign-cross-encoder
- Modelo hermano con la misma metodología: https://huggingface.co/yali98/rag-assign-dpr-ce
