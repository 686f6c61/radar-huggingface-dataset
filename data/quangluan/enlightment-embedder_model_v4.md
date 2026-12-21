# quangluan/enlightment-embedder_model_v4

## Resumen

Enlightment Embedder Model v4 es un modelo de embeddings de frases (sentence-transformers) publicado por el usuario quangluan en Hugging Face, afinado a partir del modelo base AITeamVN/Vietnamese_Embedding. Su propósito es la extracción de características densas y la similitud semántica entre frases, orientado a tareas de recuperación de información en vietnamita, como se deduce de los ejemplos de la model card (textos budistas en vietnamita).

El modelo se entrenó con 1.727 ejemplos usando las funciones de pérdida CachedMultipleNegativesRankingLoss y MultipleNegativesRankingLoss, técnicas habituales en el ajuste de modelos de embeddings para mejorar la discriminación entre pares positivos y negativos. Su arquitectura subyacente es XLM-RoBERTa, con 567.754.752 parámetros totales y un tamaño de repositorio de 2,3 GB.

Es relevante porque representa un ejemplo de ajuste fino ligero de un modelo multilingüe para un dominio especializado (recuperación semántica en vietnamita) con un conjunto de datos pequeño, lo que permite evaluar la viabilidad de afinar embeddings con pocos datos. No obstante, la ausencia de licencia declarada, de idiomas explícitos y de verificación de benchmarks limita su uso en producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (los ejemplos de la model card estan en vietnamita) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un transformer encoder multilingüe, y se presenta como un SentenceTransformer afinado desde AITeamVN/Vietnamese_Embedding. La tarea principal es la similitud de frases y la extracción de características densas, con salida de embeddings normalizados aptos para búsqueda por similitud coseno.

El entrenamiento se realizó con 1.727 ejemplos y dos funciones de pérdida de ranking por múltiples negativos: CachedMultipleNegativesRankingLoss y MultipleNegativesRankingLoss. Estas pérdidas contrastivas mejoran la separación entre consultas y documentos relevantes frente a negativos, y son habituales en modelos de recuperación densa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Los tags del repositorio apuntan a los artículos arXiv 1908.10084 (Sentence-BERT), 2101.06983 y 1807.03748 como referencias metodológicas.

## Capacidades

- Generación de embeddings densos de frases para similitud semántica.
- Recuperación de información (information retrieval) mediante búsqueda por similitud coseno.
- Extracción de características (feature-extraction) a partir de texto.
- Clasificación y agrupamiento implícito de textos por cercanía semántica en el espacio de embeddings.
- Soporte multilingüe potencial heredado de XLM-RoBERTa, aunque no se declaran idiomas oficialmente.
- Integración con la librería sentence-transformers y con text-embeddings-inference.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en corpus vietnamitas: el modelo puede indexar documentos y recuperar los más relevantes ante una consulta, gracias a su entrenamiento en recuperación de información con métricas de accuracy@k.
- Sistemas de preguntas y respuestas sobre documentación: se usaría para seleccionar los pasajes candidatos antes de pasarlos a un modelo generativo, aprovechando su capacidad de ranking denso.
- Deduplicación y agrupamiento de textos: los embeddings permiten detectar documentos casi idénticos o agrupar contenido temáticamente similar mediante clustering.
- Filtrado de contenido en pipelines de datos: se puede emplear para descartar duplicados o clasificar documentos por similitud con prototipos.
- Recomendación de contenido textual: calcular similitud entre el historial de un usuario y artículos candidatos para sugerir lecturas relacionadas.
- Evaluación de calidad de traducciones o paráfrasis: comparar embeddings de frases originales y candidatas para medir cercanía semántica.
- Integración en motores de búsqueda vectorial (FAISS, Qdrant, Milvus): el modelo produce vectores densos compatibles con índices ANN para recuperación a escala.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,7608 |
| Cosine Accuracy@3 | 0,8875 |
| Cosine Accuracy@5 | 0,9175 |
| Cosine Accuracy@10 | 0,9467 |
| Cosine Precision@1 | 0,7608 |
| Cosine Precision@3 | 0,2958 |
| Cosine Precision@5 | 0,1835 |
| Cosine Precision@10 | 0,0947 |
| Cosine Recall@1 | 0,7608 |
| Cosine Recall@3 | 0,8875 |
| Cosine Recall@5 | 0,9175 |
| Cosine Recall@10 | 0,9467 |

Dataset declarado: "phat hoc ir val" (tarea information-retrieval). El resto de métricas del model-index (incluida cosine_ndcg@1 y posteriores) no está completo en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB de pesos, más overhead de activaciones; en fp16/bf16 alrededor de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4070 o superiores con cuantización o fp16.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (el repositorio está marcado como endpoints_compatible), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| quangluan/enlightment-embedder_model_v4 | 567,7 M | no disponible | no disponible | Afinado sobre AITeamVN/Vietnamese_Embedding, 1.727 ejemplos |
| AITeamVN/Vietnamese_Embedding | no disponible | no disponible | no disponible | Modelo base del que deriva |
| Sentence-BERT multilingüe (paraphrase-multilingual-MiniLM) | ~118 M | 128-512 tokens | Apache 2.0 (segun version) | Referencia general multilingüe, menor tamaño |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas; los datos de los modelos comparables no están en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados oficialmente; los ejemplos sugieren uso en vietnamita, pero no hay garantía de cobertura multilingüe.
- Benchmarks no verificados (verified: false) y sobre un dataset propio de dominio muy específico (textos budistas), por lo que la generalización a otros dominios es incierta.
- Conjunto de entrenamiento pequeño (1.727 ejemplos), lo que puede provocar sobreajuste al dominio y baja transferencia.
- Riesgo de sesgos heredados del modelo base y del corpus de entrenamiento.
- Sin información sobre longitud máxima de contexto, lo que dificulta planificar el truncado de documentos largos.
- No apto para generación de texto: es un modelo de embeddings, no un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/quangluan/enlightment-embedder_model_v4
- Modelo base: https://huggingface.co/AITeamVN/Vietnamese_Embedding
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
- Paper arXiv 2101.06983: https://arxiv.org/abs/2101.06983
- Paper arXiv 1807.03748: https://arxiv.org/abs/1807.03748
