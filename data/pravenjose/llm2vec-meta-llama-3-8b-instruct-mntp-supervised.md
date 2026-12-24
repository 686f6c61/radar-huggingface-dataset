# PravenJose/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised

## Resumen

LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised es un modelo de embeddings de frases y documentos derivado de Meta-Llama-3-8B-Instruct, adaptado mediante la metodología LLM2Vec (arXiv:2404.05961) para convertir un modelo de lenguaje causal en un codificador de texto bidireccional utilizable en recuperación de información, clasificación, clustering, similitud semántica y reranking. Lo publica el usuario PravenJose en Hugging Face como adaptadores PEFT sobre el modelo base, con licencia MIT y soporte exclusivo para inglés.

La relevancia de esta variante radica en que aplica el entrenamiento supervisado (MNTP seguido de supervisión contrastiva y supervisión de tarea) descrito en LLM2Vec sobre Llama-3-8B-Instruct, de modo que el modelo resultante produce representaciones de 8B parámetros de la familia Llama 3 evaluadas en la suite MTEB, incluyendo tareas de recuperación como ArguAna y CQADupstack y tareas de clasificación como AmazonPolarity o Banking77.

El repositorio ocupa solo 0,2 GB porque almacena los adaptadores LoRA en formato safetensors, no los pesos completos del modelo base, que deben cargarse aparte. El pipeline declarado es `sentence-similarity` y la librería de referencia es `peft`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Meta-Llama-3-8B-Instruct) adaptado a codificador bidireccional mediante adaptadores LoRA (PEFT) según el método LLM2Vec; embeddings de última capa oculta con pooling mean |
| Parámetros totales | No disponible en la ficha del repositorio (el modelo base Llama-3-8B tiene aproximadamente 8 mil millones de parámetros; los adaptadores publicados ocupan 0,2 GB) |
| Parámetros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama-3-8B-Instruct tiene 8192 tokens de contexto) |
| Tipos de cuantización | No disponible en la información proporcionada; al ser adaptadores PEFT, la cuantización aplica al modelo base (posible carga en 4 y 8 bits con bitsandbytes, GGUF mediante conversión, no documentado por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Meta-Llama-3-8B-Instruct, un transformer decoder-only denso de 8B parámetros con atención causal y RoPE. La metodología LLM2Vec (arXiv:2404.05961) transforma el modelo en un codificador bidireccional en tres fases: primero habilita la atención bidireccional en todas las capas (masked next-token prediction, MNTP), después aplica aprendizaje contrastivo no supervisado sobre pares de texto y finalmente, en esta variante *supervised*, añade una fase de supervisión con datos etiquetados de tareas de similitud y recuperación. En lugar de reentrenar todos los pesos, se usan adaptadores LoRA (PEFT), lo que explica que el repositorio contenga únicamente 0,2 GB de safetensors.

No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset de la fase supervisada ni si se emplearon técnicas de RLHF o DPO adicionales (el modelo base Llama-3-8B-Instruct ya incorpora alineación por RLHF con preferencias, pero esta ficha no documenta ajustes posteriores específicos del autor). La innovación técnica clave es precisamente la conversión de un LLM generativo en un encoder de frases competitivo sin necesidad de una arquitectura BERT dedicada, manteniendo un único checkpoint para embeddings.

## Capacidades

- Generación de embeddings de frases, párrafos y documentos largos para similitud semántica, recuperación y clustering.
- Recuperación de información (dense retrieval) evaluada en MTEB con datasets como ArguAna y CQADupstackAndroid.
- Clasificación de texto zero-shot o con clasificador ligero sobre embeddings (AmazonCounterfactual, AmazonPolarity, AmazonReviews, Banking77).
- Reranking de resultados de búsqueda (AskUbuntuDupQuestions).
- Clustering de documentos y frases (ArxivClusteringP2P/S2S, BiorxivClusteringP2P/S2S).
- Evaluación de similitud semántica (BIOSSES, con correlación Spearman de 84,92).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la ficha; el modelo se publica como encoder de embeddings, no como modelo generativo.
- Capacidades multilingües: limitadas al inglés según la etiqueta `language: en`.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica en corpus técnicos en inglés: indexar documentos con los embeddings de 8B parámetros del modelo y usar similitud coseno para recuperar pasajes relevantes; su evaluación en ArguAna (ndcg_at_10 de 62,78) y CQADupstackAndroid (map_at_10 de 51,80) lo sitúa como encoder de alta calidad para dominios con vocabulario especializado.
- Reranking de resultados de un sistema híbrido BM25 + denso: usar el modelo como segunda etapa de ordenación sobre los top-k candidatos; la tarea AskUbuntuDupQuestions del model-index muestra map de 65,19 y mrr de 78,80, lo que indica buena capacidad discriminativa en pares (query, documento).
- Clasificación de tickets y consultas de soporte: generar embeddings de las consultas y entrenar un clasificador logístico ligero encima; la métrica de 88,05 de accuracy en Banking77 respalda su uso en intenciones de dominio financiero o de servicio al cliente.
- Deduplicación y clustering de documentos extensos: agrupar noticias, artículos científicos o patentes por temática con embeddings de párrafo, aprovechando los resultados de ArxivClusteringP2P (v-measure 44,27) y BiorxivClusteringP2P (v-measure 32,35).
- Detección de similitud semántica en pares de frases médicas o biomédicas: el resultado de 84,92 de correlación Spearman en BIOSSES lo hace adecuado para sistemas de matching de descripciones clínicas o terminología biomédica en inglés.
- Construcción de un RAG empresarial sobre documentación interna en inglés: usar el modelo como encoder del índice vectorial (con FAISS, Milvus o Qdrant) para que las consultas de usuarios recuperen los fragmentos más relevantes antes de pasarlos a un LLM generador.
- Filtrado de contenido y moderación temática: clasificar textos candidatos por afinidad semántica a una taxonomía predefinida mediante embeddings y prototipos, aprovechando la solidez del modelo base Llama-3 en comprensión de lenguaje natural.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (todos con `verified: false`):

| Tarea | Dataset (MTEB) | Métrica | Valor |
|---|---|---|---|
| Classification | AmazonCounterfactualClassification (en) | Accuracy | 79,94 |
| Classification | AmazonCounterfactualClassification (en) | F1 | 74,30 |
| Classification | AmazonCounterfactualClassification (en) | AP | 44,93 |
| Classification | AmazonPolarityClassification | Accuracy | 86,07 |
| Classification | AmazonPolarityClassification | F1 | 86,01 |
| Classification | AmazonPolarityClassification | AP | 81,97 |
| Classification | AmazonReviewsClassification (en) | Accuracy | 46,84 |
| Classification | AmazonReviewsClassification (en) | F1 | 46,05 |
| Classification | Banking77Classification | Accuracy | 88,05 |
| Classification | Banking77Classification | F1 | 88,01 |
| Retrieval | ArguAna | NDCG@10 | 62,78 |
| Retrieval | ArguAna | MAP@10 | 54,17 |
| Retrieval | ArguAna | Recall@10 | 90,11 |
| Retrieval | ArguAna | MRR@10 | 54,35 |
| Retrieval | ArguAna | Precision@1 | 37,98 |
| Retrieval | CQADupstackAndroidRetrieval | MAP@10 | 51,80 |
| Retrieval | CQADupstackAndroidRetrieval | MRR@10 | 57,86 |
| Retrieval | CQADupstackAndroidRetrieval | MAP@1 | 37,74 |
| Clustering | ArxivClusteringP2P | V-measure | 44,27 |
| Clustering | ArxivClusteringS2S | V-measure | 46,85 |
| Clustering | BiorxivClusteringP2P | V-measure | 32,35 |
| Clustering | BiorxivClusteringS2S | V-measure | 36,70 |
| Reranking | AskUbuntuDupQuestions | MAP | 65,19 |
| Reranking | AskUbuntuDupQuestions | MRR | 78,80 |
| STS | BIOSSES | Cosine Spearman | 84,92 |

No se han publicado en la información disponible resultados de benchmarks generales de LLM (MMLU, HumanEval, GSM8K), ya que el modelo se evalúa como encoder en MTEB. Tampoco hay una puntuación media agregada de MTEB en el model-index; los datos disponibles cubren un subconjunto de las tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser adaptadores LoRA sobre un modelo base de 8B parámetros, la memoria necesaria viene determinada por el modelo base. Aproximadamente 16-17 GB en FP16/BF16, 8-9 GB en cuantización 8-bit y 5-6 GB en 4-bit.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegues de producción con alto throughput. En consumer, RTX 4090 (24 GB) permite carga en BF16; RTX 3090 (24 GB) también. Para GPUs de 8-12 GB es necesario cuantizar a 4-bit.
- Cabe en consumer GPU: sí, en RTX 4090/3090 en BF16 y en tarjetas de 8 GB o superiores con cuantización de 4 bits, aunque esta última opción no está documentada por el autor.
- Opciones de despliegue: la librería de referencia es PEFT, por lo que la carga se hace con `transformers` + `peft`; para servir el encoder en producción son razonables vLLM (en modo embedding), TGI o un servidor personalizado con PyTorch. No se documenta soporte oficial para llama.cpp/Ollama con estos adaptadores.
- Latencia y throughput estimados: no disponible en la información proporcionada. Dado el tamaño de 8B parámetros, la generación de embeddings por documento será del orden de decenas de milisegundos por pasada en A100, pero no hay cifras medidas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised (este) | ~8B (adaptadores PEFT de 0,2 GB) | No disponible (base 8192) | MTEB ArguAna NDCG@10 62,78; Banking77 acc 88,05; BIOSSES Spearman 84,92 | MIT | Hugging Face (repo propio) |
| LLM2Vec-Meta-Llama-3-8B-Instruct-mntp (variante no supervisada de la misma familia) | ~8B | Igual que base | Sensiblemente inferior en tareas supervisadas de MTEB; valores concretos no disponibles en esta ficha | MIT (según autor) | Hugging Face |
| Llama-3-8B-Instruct (modelo base) | ~8B | 8192 | No es un encoder de embeddings; requiere técnicas de pooling para similitud, con rendimiento inferior a LLM2Vec | Llama 3 Community License | Hugging Face, Meta |
| E5-mistral-7b-instruct (encoder de embeddings alternativo basado en LLM) | ~7B | 4096 | Buenos resultados MTEB pero entrenado sobre Mistral; valores directos no disponibles en esta ficha | MIT | Hugging Face (intfloat) |

Nota: la comparativa con E5-mistral-7b-instruct se incluye por ser el referente más cercano en la categoría de "LLM convertido a encoder de embeddings", pero los números concretos de ese modelo no se aportan en la información proporcionada y no se inventan aquí.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés (`language: en`); su uso en castellano u otros idiomas puede degradar la calidad de los embeddings sin garantía de rendimiento.
- Depende del modelo base Meta-Llama-3-8B-Instruct: el usuario debe cargar el modelo base y aplicar los adaptadores PEFT, lo que implica cumplir la licencia Llama 3 Community License además de la licencia MIT declarada para los adaptadores.
- Los benchmarks del model-index tienen `verified: false`: son métricas autodeclaradas por el autor y no han sido auditadas por un tercero. Los resultados podrían variar con distintas configuraciones de pooling o tokenización.
- El autor tiene 0 descargas y 0 likes en el momento de la ficha; el repositorio no ha sido validado por la comunidad y no hay evidencia pública de su reproducibilidad.
- Como todo encoder de embeddings, no genera texto: no es adecuado para respuestas conversacionales, tool calling ni agentes, capacidades ausentes en esta variante.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí existe riesgo de recuperar documentos semánticamente cercanos pero factualmente irrelevantes, especialmente en dominios muy especializados.
- No se documentan sesgos específicos del autor, aunque hereda los sesgos conocidos de Llama-3-8B-Instruct en cuanto a representaciones culturales y de género.
- El repositorio no incluye instrucciones detalladas de uso ni scripts de evaluación; el despliegue en producción requiere que el equipo técnico construya el pipeline de carga (base + adaptador), pooling y normalización de embeddings.
- Longitud de contexto no disponible en la ficha; al depender del modelo base, se asume 8192 tokens, pero no se confirma en la documentación del repo.

## Enlaces

- Hugging Face: https://huggingface.co/PravenJose/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised
- Paper LLM2Vec: https://arxiv.org/abs/2404.05961
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Referencia PEFT: https://huggingface.co/docs/peft
- MTEB: https://github.com/embeddings-benchmark/mteb
