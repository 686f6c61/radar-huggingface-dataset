# sachinyerrawar/Test_sbert_raw_investo-finmodern_pair_merged

## Resumen

El modelo `sachinyerrawar/Test_sbert_raw_investo-finmodern_pair_merged` es un modelo de embeddings de frases (sentence transformer) derivado de `sentence-transformers/bert-base-nli-mean-tokens` mediante fine-tuning supervisado. Lo desarrolla el usuario de Hugging Face sachinyerrawar y está orientado a la similitud semántica y la recuperación de información en el dominio financiero en inglés. Su propósito es transformar frases y pasajes en vectores densos que permitan comparar significados mediante similitud coseno, de modo que un sistema de búsqueda pueda localizar el pasaje relevante para una pregunta dada.

Arquitectura BERT base (12 capas, 768 dimensiones ocultas, 109.482.240 parámetros totales) con pooling por media de tokens, entrenada sobre el dataset `FinLang/investopedia-embedding-dataset` y con la función de pérdida `CachedMultipleNegativesRankingLoss`. El fine-tuning se realizó sobre un conjunto pequeño (dataset_size: 200), lo que lo convierte en un experimento de ajuste específico de dominio más que en un modelo de propósito general.

Es relevante ahora porque los embeddings especializados en finanzas permiten construir motores de búsqueda semántica y pipelines RAG sobre documentación financiera (Investopedia, informes, notas de prensa) con un coste computacional bajo: 109 millones de parámetros caben en cualquier GPU de consumo. No obstante, se trata de un modelo de prueba con 47 descargas y sin validación externa, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite 512 tokens; el autor no lo declara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | no disponible (el modelo base usa 768) |
| Funcion de pooling | mean pooling (heredado de bert-base-nli-mean-tokens) |
| Funcion de perdida | CachedMultipleNegativesRankingLoss |
| Tamano del dataset de entrenamiento | 200 ejemplos |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un sentence transformer construido sobre `sentence-transformers/bert-base-nli-mean-tokens`, un BERT base preentrenado con NLI y pooling por media. Sobre esa base se aplicó un fine-tuning con `CachedMultipleNegativesRankingLoss`, una pérdida de ranking por negativos en lote que optimiza la similitud coseno entre pares positivos (pregunta-pasaje) frente a los negativos del mismo lote. Este esquema es habitual en recuperación densa y permite entrenar con pares sin necesidad de muestrear negativos explícitos.

Los datos de entrenamiento provienen de `FinLang/investopedia-embedding-dataset`, un conjunto de pares pregunta-pasaje extraídos de Investopedia, con un tamaño declarado de 200 ejemplos. No se documentan número de tokens, composición detallada del dataset ni si hubo una etapa de RLHF o DPO (no aplicable en un modelo de embeddings). Tampoco se describen innovaciones técnicas adicionales más allá del uso de la pérdida mencionada y del ajuste al dominio financiero.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica (pipeline `sentence-similarity`).
- Extracción de características (`feature-extraction`) para usar como encoder en pipelines posteriores.
- Recuperación de información densa en inglés sobre contenido financiero (preguntas y respuestas sobre Investopedia).
- Búsqueda semántica por similitud coseno entre una consulta y un corpus de pasajes.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica sobre documentación financiera: indexar pasajes de Investopedia o informes y recuperar los más relevantes para una consulta en lenguaje natural mediante similitud coseno, aprovechando el ajuste al dominio financiero.
- Pipeline RAG para asistentes financieros: usar el modelo como retriever que alimenta a un LLM generativo con los pasajes recuperados, reduciendo alucinaciones al anclar la respuesta en documentación.
- Deduplicación y agrupación de preguntas frecuentes: calcular embeddings de las preguntas de un corpus y agrupar las semánticamente equivalentes para consolidar bases de conocimiento.
- Clasificación zero-shot por similitud: comparar la representación de un texto con descripciones de categorías financieras (por ejemplo, "fusiones y adquisiciones", "criptomonedas", "política fiscal") para etiquetar documentos sin entrenamiento adicional.
- Enrutamiento de consultas en atención al cliente: detectar a qué sección de un banco o broker corresponde una consulta comparando su embedding con los de las secciones disponibles.
- Evaluación de relevancia en sistemas de QA: puntuar pares pregunta-respuesta candidatos y filtrar los de baja similitud antes de pasarlos a un modelo generativo, como paso de reranking ligero.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`) sobre el dataset "investo val" para la tarea de recuperación de información:

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,80 |
| Cosine Accuracy@3 | 0,88 |
| Cosine Accuracy@5 | 0,88 |
| Cosine Accuracy@10 | 0,88 |
| Cosine Precision@1 | 0,80 |
| Cosine Precision@3 | 0,2933 |
| Cosine Precision@5 | 0,176 |
| Cosine Precision@10 | 0,088 |
| Cosine Recall@1 | 0,80 |
| Cosine Recall@3 | 0,88 |
| Cosine Recall@5 | 0,88 |
| Cosine Recall@10 | 0,88 |
| Cosine NDCG@10 | 0,8479 |
| Cosine MRR@10 | 0,8367 |
| Cosine MAP@100 | 0,8435 |

El model-index incluye además una segunda entrada para un dataset "finmoder" que aparece truncada en la información disponible, por lo que no se presentan sus métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (109 millones de parámetros), alrededor de 0,25 GB en fp16 y menos de 0,15 GB en int8. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, T4, A10 o A100 son más que suficientes. También puede ejecutarse en CPU para cargas moderadas.
- Cabe en GPU de consumo: sí, en todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: `sentence-transformers`, `transformers`, `Text Embeddings Inference` (TEI, indicado por el tag `text-embeddings-inference`), `vLLM` (soporte de embeddings), `Ollama` (requiere conversión a GGUF) y `llama.cpp` (requiere conversión).
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un BERT base, el throughput esperado es alto en GPU (miles de frases por segundo por lote), pero no hay cifras declaradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sachinyerrawar/Test_sbert_raw_investo-finmodern_pair_merged | 109,5 M | no disponible | Finanzas (inglés) | apache-2.0 | Hugging Face |
| sentence-transformers/bert-base-nli-mean-tokens (base) | 109,5 M | 512 tokens (BERT) | General (inglés) | apache-2.0 | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | General (inglés) | MIT | Hugging Face |
| intfloat/e5-base-v2 | 109 M | 512 tokens | General (inglés) | MIT | Hugging Face |

La comparación se limita a la categoría (encoders BERT base para embeddings); no se dispone de resultados de benchmarks de este modelo frente a las alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Modelo de prueba: nombre con prefijo "Test", 47 descargas y 0 likes; no hay evidencia de validación externa ni de uso en producción.
- Entrenado con solo 200 ejemplos, lo que limita la generalización y aumenta el riesgo de sobreajuste al dataset de Investopedia.
- Solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Los benchmarks del model-index están marcados como no verificados (`verified: false`) y proceden del propio autor; deben tomarse con cautela.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; solo genera embeddings.
- Riesgo de sesgo heredado del corpus de Investopedia y del modelo base BERT, no documentado por el autor.
- La longitud máxima de contexto no está declarada; se asume la del BERT base (512 tokens), pero conviene verificarla antes de indexar pasajes largos.
- Licencia apache-2.0: permite uso comercial, pero al derivar de un modelo base conviene revisar también las condiciones del modelo original.
- No se documentan tipos de cuantización ni formatos GGUF/ONNX; para despliegue en llama.cpp u Ollama habría que convertir los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sachinyerrawar/Test_sbert_raw_investo-finmodern_pair_merged
- Modelo base: https://huggingface.co/sentence-transformers/bert-base-nli-mean-tokens
- Dataset de entrenamiento: https://huggingface.co/datasets/FinLang/investopedia-embedding-dataset
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Multiple Negatives Ranking (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
