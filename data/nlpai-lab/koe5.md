# nlpai-lab/KoE5

## Resumen

KoE5 es un modelo de embeddings de texto especializado en recuperación de información (retrieval) en coreano, desarrollado por el NLP&AI Lab de la Universidad de Corea (nlpai-lab). Se obtiene mediante fine-tuning del modelo multilingüe intfloat/multilingual-e5-large sobre el dataset nlpai-lab/ko-triplet-v1.0, compuesto por pares query-documento con hard negatives en coreano. Su propósito es generar representaciones densas de 1024 dimensiones optimizadas para búsqueda semántica en coreano, superando al modelo base del que parte en los benchmarks de recuperación evaluados.

El modelo se publica bajo licencia MIT, con 559,89 millones de parámetros y una longitud máxima de secuencia de 512 tokens. Forma parte de la familia KURE del mismo laboratorio, en la que KURE-v1 (basado en BAAI/bge-m3 y con contexto de 8192 tokens) es la variante de mayor rendimiento, mientras que KoE5 se posiciona como una alternativa más ligera en contexto pero igualmente competitiva en recuperación coreana.

Su relevancia actual radica en que cubre un nicho específico: pipelines RAG y motores de búsqueda semántica en coreano, donde los modelos multilingües genéricos rinden por debajo de los ajustados específicamente. KoE5 se integra directamente con sentence-transformers y con Text Embeddings Inference, lo que facilita su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base de intfloat/multilingual-e5-large) |
| Parametros totales | 559.890.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion estandar via herramientas externas) |
| Idiomas soportados | Coreano, ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

KoE5 es un encoder transformer basado en la arquitectura XLM-RoBERTa que hereda intfloat/multilingual-e5-large. Produce embeddings densos de 1024 dimensiones y sigue el esquema de prefijos de E5 (`query:` y `passage:`) para distinguir consultas de documentos en el momento de la codificación.

El fine-tuning se realizó sobre el dataset nlpai-lab/ko-triplet-v1.0, formado por pares query-documento con hard negatives en coreano provenientes de datos abiertos, con más de 700.000 ejemplos en total. Se empleó la función de pérdida CachedMultipleNegativesRankingLoss de sentence-transformers, con batch size de 512, learning rate de 1e-05 y una sola época de entrenamiento. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación densa (dense retrieval).
- Codificación de consultas y documentos con prefijos `query:` y `passage:` para tareas asimétricas de recuperación.
- Similitud semántica entre textos mediante producto escalar o similitud coseno sobre los embeddings.
- Recuperación en coreano optimizada, con soporte secundario de inglés heredado del modelo base multilingüe.
- Integración con sentence-transformers y con Text Embeddings Inference (endpoints compatibles).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en coreano: indexar un corpus documental y recuperar los pasajes más relevantes para una consulta codificando ambos con los prefijos correspondientes; adecuado por su ajuste específico sobre pares query-documento coreanos.
- Pipelines RAG sobre documentación coreana: usar KoE5 como retriever en un sistema de generación aumentada, alimentando un LLM generador con los pasajes recuperados; su ventana de 512 tokens encaja con fragmentos de chunking habituales.
- Atención al cliente con base de conocimiento: recuperar artículos de ayuda o FAQ en coreano a partir de la consulta del usuario, con embeddings de 1024 dimensiones que permiten umbrales de similitud fiables.
- Búsqueda en dominios especializados (legal, financiero, sanitario): los benchmarks de evaluación incluyen datasets de estos dominios, por lo que el modelo está ajustado para vocabulario técnico coreano.
- Deduplicación y agrupación de documentos: calcular similitudes entre embeddings para detectar contenido duplicado o casi duplicado en corpus coreanos.
- Clasificación y clustering por similitud: usar los embeddings como características para tareas downstream de categorización de textos coreanos.
- Filtrado de recuperación en motores de búsqueda híbridos: combinar KoE5 con búsqueda léxica (BM25) para re-ranking semántico en coreano.

## Benchmarks y rendimiento

Resultados medios sobre los ocho datasets de recuperación coreana evaluados (Ko-StrategyQA, AutoRAGRetrieval, MIRACLRetrieval, PublicHealthQA, BelebeleRetrieval, MrTidyRetrieval, MultiLongDocRetrieval y XPQARetrieval), con top-k 1:

| Modelo | Recall_top1 | Precision_top1 | NDCG_top1 | F1_top1 |
|---|---|---|---|---|
| nlpai-lab/KURE-v1 | 0,52640 | 0,60551 | 0,60551 | 0,55784 |
| dragonkue/BGE-m3-ko | 0,52361 | 0,60394 | 0,60394 | 0,55535 |
| BAAI/bge-m3 | 0,51778 | 0,59846 | 0,59846 | 0,54998 |
| Snowflake/snowflake-arctic-embed-l-v2.0 | 0,51246 | 0,59384 | 0,59384 | 0,54489 |
| nlpai-lab/KoE5 | 0,50157 | 0,57790 | 0,57790 | 0,53178 |
| intfloat/multilingual-e5-large | 0,50052 | 0,57727 | 0,57727 | 0,53122 |
| jinaai/jina-embeddings-v3 | 0,48287 | 0,56068 | 0,56068 | no disponible |

KoE5 supera ligeramente a su modelo base (multilingual-e5-large) y a jina-embeddings-v3, pero queda por debajo de KURE-v1, BGE-m3-ko, bge-m3 y snowflake-arctic-embed-l-v2.0 en esta métrica media.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp32 (tamaño del repo), alrededor de 1,1 GB en fp16 y menos de 600 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes, A100 o H100 mejoran el throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), y servidores de inferencia compatibles con transformers. El tag `endpoints_compatible` y `deploy:azure` indican compatibilidad con despliegue en Azure.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Recall_top1 (media) | Licencia | Idiomas |
|---|---|---|---|---|---|---|
| nlpai-lab/KoE5 | 559,9 M | 512 | 1024 | 0,50157 | MIT | ko, en |
| nlpai-lab/KURE-v1 | no disponible | 8192 | 1024 | 0,52640 | no disponible en la informacion | ko, en |
| BAAI/bge-m3 | no disponible | 8192 | 1024 | 0,51778 | MIT | multilingue |
| intfloat/multilingual-e5-large | 559,9 M | 512 | 1024 | 0,50052 | MIT | multilingue |
| jinaai/jina-embeddings-v3 | no disponible | 8192 | 1024 | 0,48287 | no disponible en la informacion | multilingue |

KoE5 comparte tamaño y contexto con multilingual-e5-large, del que parte, y mejora ligeramente sus métricas medias en recuperación coreana. Frente a KURE-v1 y bge-m3, ofrece menor contexto (512 frente a 8192 tokens) y menor rendimiento medio, pero mantiene una licencia permisiva (MIT) y un tamaño reducido.

## Limitaciones y advertencias

- Ventana de contexto limitada a 512 tokens: los documentos largos deben fragmentarse, lo que puede perder contexto en recuperación de pasajes extensos.
- Rendimiento medio por debajo de KURE-v1, bge-m3 y snowflake-arctic-embed-l-v2.0 en los benchmarks publicados; conviene evaluar por dataset antes de elegir.
- Especialización en coreano: el rendimiento en otros idiomas, incluido el inglés, no está evaluado de forma específica y puede degradarse respecto al modelo base.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento; solo genera embeddings.
- Riesgo de sesgos heredados del corpus de entrenamiento (datos abiertos coreanos) y del modelo base multilingüe; no se documentan análisis de sesgo.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero el modelo base y el dataset pueden tener sus propias condiciones que conviene revisar.
- No se documentan resultados de benchmarks fuera del conjunto coreano evaluado ni latencias de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nlpai-lab/KoE5
- Dataset de entrenamiento: https://huggingface.co/datasets/nlpai-lab/ko-triplet-v1.0
- Repositorio KURE (evaluación y resultados): https://github.com/nlpai-lab/KURE
- Resultados detallados de evaluación: https://github.com/nlpai-lab/KURE/tree/main/eval/results
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Modelo relacionado KURE-v1: https://huggingface.co/nlpai-lab/KURE-v1
- Laboratorio: http://nlp.korea.ac.kr/
