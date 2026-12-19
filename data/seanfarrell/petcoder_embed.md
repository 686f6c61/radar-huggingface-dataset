# seanfarrell/petcoder_embed

## Resumen

`seanfarrell/petcoder_embed` es un modelo de embeddings de frases (sentence transformer) afinado a partir de `abhinand/MedEmbed-small-v0.1`, que a su vez deriva de una arquitectura BERT small. Lo publica el usuario `seanfarrell` en Hugging Face y su tarea principal es la similitud semántica y la recuperación de información sobre terminología clínica: el widget de la model card muestra consultas como "corn of toe", "verruca plana" o "atrophic acne scars" emparejadas con términos médicos y códigos ICD-11.

El modelo proyecta cualquier texto a un vector denso de 384 dimensiones normalizado, con similitud coseno como función de comparación. Su interés práctico está en pipelines de normalización de terminología médica y mapeo de descripciones libres a catálogos codificados (ICD-11), donde el autor reporta un Accuracy@1 de 0,7497 y un Accuracy@10 de 0,8538 sobre el conjunto de validación ICD-11.

Se trata de un modelo pequeño (33,36 M de parámetros, repositorio de 0,1 GB), pensado para desplegarse como servicio de embeddings con Sentence Transformers o Text Embeddings Inference, no como modelo generativo. La información pública disponible es escasa: no consta licencia, idiomas declarados ni detalles del dataset de entrenamiento más allá del tamaño (8.089.600 ejemplos) y la función de pérdida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SentenceTransformer con BertModel (feature-extraction) + pooling CLS + normalización L2 |
| Parametros totales | 33.360.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 tokens (máxima secuencia declarada en la model card) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (fp32/fp16 según el checkpoint) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería sentence-transformers) |
| Dimension de salida | 384 dimensiones, normalizadas |
| Funcion de similitud | similitud coseno |
| Funcion de perdida en entrenamiento | MultipleNegativesRankingLoss |
| Tamano del dataset de entrenamiento | 8.089.600 ejemplos |
| Modelo base | abhinand/MedEmbed-small-v0.1 (revisión 40a5850d046cfdb56154e332b4d7099b63e8d50e) |
| Modalidad | texto |

## Arquitectura y entrenamiento

El modelo es un sentence transformer construido sobre un `BertModel` en modo `feature-extraction` (salida `last_hidden_state`). Sobre ese encoder se aplica un pooling por token CLS (`pooling_mode: cls`, `include_prompt: true`) que produce un vector de 384 dimensiones, seguido de una capa de normalización L2. El resultado es un embedding denso unitario apto para búsqueda por similitud coseno.

El ajuste fino se realizó con la pérdida `MultipleNegativesRankingLoss` (MNRL), típica en recuperación contrastiva de pares consulta-documento, sobre un conjunto de 8.089.600 ejemplos. La model card no detalla la composición del dataset, el número de épocas, la tasa de aprendizaje ni si hubo etapas adicionales de entrenamiento. Tampoco se documenta el uso de técnicas como decodificación especulativa o atención lineal, que no aplican a este tipo de modelo. El límite de 30 tokens de secuencia es una restricción relevante: el modelo está pensado para términos y frases cortas (nombres de patologías, descripciones breves), no para párrafos.

## Capacidades

- Generación de embeddings de texto de 384 dimensiones normalizadas para similitud semántica.
- Recuperación de información (information retrieval) y búsqueda semántica sobre catálogos de términos médicos.
- Similitud textual semántica entre consultas y descripciones clínicas.
- Agrupamiento (clustering) y minería de paráfrasis sobre vocabulario médico.
- Clasificación downstream mediante embeddings congelados o fine-tuning ligero.
- Extracción de características (`feature-extraction`) a partir del encoder BERT.
- Soporte de codificación asimétrica consulta/documento (`encode_query` / `encode_document`).
- No es un modelo generativo: no produce texto, no soporta tool calling, ni razonamiento multi-paso, ni capacidades multimodales o de audio.

## Casos de uso

- Normalización de terminología clínica en historiales electrónicos: el modelo convierte descripciones libres de diagnósticos (por ejemplo, "corn of toe" o "verruca plana") en vectores y los empareja por similitud coseno con el catálogo ICD-11, aprovechando el Accuracy@10 de 0,8538 reportado sobre ICD-11 val.
- Búsqueda semántica en bases de conocimiento médico: indexar fichas de enfermedades o códigos y recuperar las más cercanas a una consulta en lenguaje natural, con un coste de inferencia muy bajo al tener 33 M de parámetros.
- Deduplicación y agrupamiento de registros clínicos: agrupar variantes ortográficas o sinónimos de una misma patología mediante clustering sobre los embeddings normalizados.
- Enrutamiento de peticiones en asistentes clínicos: clasificar una consulta corta hacia el especialista o el conjunto de documentos relevante antes de invocar un modelo generativo mayor.
- Minería de paráfrasis en corpus biomédicos: detectar pares de términos equivalentes en datasets de anotaciones para construir glosarios o ampliar ontologías.
- Filtrado previo en pipelines RAG sanitarios: recuperar los documentos candidatos más relevantes con un modelo pequeño y barato antes de pasar el contexto a un LLM, reduciendo el coste total.
- Clasificación de textos cortos: usar los embeddings como entrada de un clasificador ligero para tareas como asignación de código de especialidad o etiquetado de síntomas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto `icd11-val` con `InformationRetrievalEvaluator` (todos los valores figuran como no verificados en el model-index):

| Metrica | Valor |
|---|---|
| cosine_accuracy@1 | 0,7497 |
| cosine_accuracy@5 | 0,8304 |
| cosine_accuracy@10 | 0,8538 |
| cosine_precision@1 | 0,7497 |
| cosine_precision@3 | 0,6811 |
| cosine_precision@5 | 0,5869 |
| cosine_precision@10 | 0,4361 |
| cosine_recall@1 | 0,1616 |
| cosine_recall@3 | 0,4078 |
| cosine_recall@5 | 0,5237 |
| cosine_recall@10 | 0,6493 |
| cosine_ndcg@10 | 0,7271 |
| cosine_mrr@10 | 0,7845 |
| cosine_map@10 | 0,6783 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, MTEB u otros) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,36 M de parámetros, unos 133 MB de pesos) y del orden de 0,1 GB en fp16; con el overhead de la librería, cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencias de milisegundos por lote pequeño. En GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) o de datacenter (A100, H100) es sobrada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: `sentence-transformers` (Python), Text Embeddings Inference (el modelo está marcado como `text-embeddings-inference` y `endpoints_compatible`), exportación a ONNX, y servidores de embeddings compatibles con el Hub. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y adecuado en CPU para lotes pequeños.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Dimension de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seanfarrell/petcoder_embed | 33,36 M | 30 tokens | 384 | no disponible | Hugging Face (0 descargas) |
| abhinand/MedEmbed-small-v0.1 (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Modelos sentence-transformers tipo MiniLM (p. ej. all-MiniLM-L6-v2) | ~22,7 M | 256-512 tokens | 384 | Apache 2.0 (segun el modelo de referencia, no verificado aqui) | Hugging Face |

La diferencia clave frente a alternativas generalistas es el ajuste específico sobre terminología médica e ICD-11, a costa de un límite de secuencia muy corto (30 tokens) que restringe su uso a términos y frases breves.

## Limitaciones y advertencias

- Sin licencia declarada: no se especifica licencia en el Hub ni en la model card, lo que impide asumir derechos de uso comercial sin contactar con el autor.
- Idiomas no declarados: no consta qué idiomas cubre el entrenamiento; el vocabulario de ejemplo es en inglés y no hay garantía de comportamiento en castellano.
- Límite de 30 tokens: cualquier texto más largo se truncará, lo que degrada la calidad de los embeddings en documentos o párrafos.
- Sesgos desconocidos: no se documenta la composición del dataset de 8,09 M de ejemplos ni posibles sesgos demográficos o clínicos.
- Riesgo de falsos positivos en recuperación: los valores de recall@1 (0,1616) son bajos, por lo que conviene usar los resultados top-k (k≥5) en lugar de confiar en el primer resultado.
- Métricas no verificadas: los benchmarks del model-index figuran con `verified: false` y provienen únicamente del autor.
- Uso clínico: es un modelo de similitud semántica, no un sistema de diagnóstico; no debe usarse para decisiones clínicas sin supervisión humana.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de validación independiente.
- No apto para generación de texto, agentes, tool calling ni tareas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seanfarrell/petcoder_embed
- Modelo base: https://huggingface.co/abhinand/MedEmbed-small-v0.1
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Modelos con la librería sentence-transformers: https://huggingface.co/models?library=sentence-transformers
- Referencia de MultipleNegativesRankingLoss (paper): https://arxiv.org/abs/1908.10084
- Referencia de Sentence-BERT (paper): https://arxiv.org/abs/1807.03748
