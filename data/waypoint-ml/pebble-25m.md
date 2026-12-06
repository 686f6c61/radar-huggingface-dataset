# waypoint-ML/pebble-25m

## Resumen

`pebble-25m` es un modelo de embeddings estáticos en inglés desarrollado por waypoint-ML, destilado del modelo neuronal `MongoDB/voyage-4-nano` mediante la técnica Tokenlearn. A diferencia de los modelos de embeddings convencionales, no ejecuta ninguna pasada forward de red neuronal en inferencia: la codificación consiste en una búsqueda pura en vocabulario, un mean pooling y una normalización L2. Esto le permite alcanzar 43.878 documentos por segundo en CPU.

El modelo cuenta con 24,6 millones de parámetros (vocabulario de 48.000 tokens por dimensión de embedding de 512), con dimensiones Matryoshka truncables a 256 y 128 sin reentrenamiento. Está pensado para pipelines de recuperación de alta throughput en CPU y búsqueda híbrida BM25 + densa, donde el coste computacional del encoder neuronal es el cuello de botella.

Su relevancia actual radica en que iguala o supera en el benchmark NanoBEIR-en de 13 tareas a modelos estáticos mucho mayores: obtiene 52,62 nDCG@10 frente a los 53,10 de `bekko-static-embedding-v1` (204,8M de parámetros, 8,3 veces más grande) y supera a `blink-8M` y `potion-base-32M`. Todo ello con un checkpoint de 93,8 MB en FP32 y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Static Token Embedding Lookup (model2vec / StaticEmbedding) |
| Parametros totales | 24.576.000 (48.000 × 512) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | FP32 en safetensors; al ser una tabla de embeddings estática admite cuantización a FP16/INT8 sin cambios de arquitectura (no documentada en la model card) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (93,8 MB, FP32); librería model2vec |
| Vocabulario | WordPiece en minúsculas de 48.000 tokens, `[PAD]` con ID 0 |
| Dimensión de embedding | 512, truncable (Matryoshka) a 256 o 128 |
| Modelo profesor | MongoDB/voyage-4-nano (etapa 1) + scores de mxbai-rerank-large-v2 (etapa 2b, KL) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La arquitectura es un embedding estático: una única matriz de 48.000 × 512 que asigna un vector a cada token del vocabulario. En inferencia no hay capas transformer ni atención; el pipeline es tokenización WordPiece, lookup de vectores por token, mean pooling y normalización L2. La dimensión Matryoshka permite truncar el vector a 256 o 128 dimensiones recortando las componentes finales, lo que habilita índices vectoriales de menor tamaño con pérdida controlada de calidad.

El entrenamiento se realizó en dos fases. La etapa 1 (Tokenlearn) destiló 500.000 documentos de FineWeb-Edu desde `voyage-4-nano`, reduciendo de 1024 a 512 dimensiones mediante PCA y aplicando SIF. La etapa 2a aplicó InfoNCE MRL multi-dominio sobre un slice de preentrenamiento de LightOn decontaminado. La etapa 2b combinó InfoNCE MRL con hard negatives y destilación KL desde los scores del cross-encoder `mxbai-rerank-large-v2` (mezcla 0,8/0,2), seguida de una variante v2 con 9 splits sin cap y finalmente model souping con coincidencia de normas. La progresión medida en NanoBEIR-13 va de 43,55 nDCG@10 en la etapa 1 a 51,39 en la etapa 2b-v2. Los datasets empleados son `ccde/fineweb-edu-sample-500K`, `lightonai/embeddings-pre-training-curated` y `lightonai/embeddings-fine-tuning-filtered-en`.

## Capacidades

- Generación de embeddings de frases y documentos para recuperación densa (feature-extraction).
- Búsqueda semántica de alta throughput en CPU sin acelerador.
- Truncado Matryoshka a 256 y 128 dimensiones para índices vectoriales compactos.
- Integración con `sentence-transformers` y con la librería `model2vec`.
- Soporte de recuperación híbrida combinada con BM25 en pipelines de búsqueda.
- Contexto de hasta 16.384 tokens por entrada.
- Solo inglés: no soporta otros idiomas de forma fiable.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un encoder de embeddings puro sin generación de texto.

## Casos de uso

- Búsqueda semántica a gran escala en CPU: indexación de millones de documentos sin GPU, ya que el encoder procesa 43.878 documentos por segundo y el checkpoint ocupa menos de 100 MB en memoria.
- Recuperación híbrida BM25 + densa: el modelo puede generar los vectores densos de un pipeline que combine coincidencia léxica y semántica, con latencia de codificación despreciable frente al coste de la búsqueda.
- Deduplicación y clustering de documentos: al ser un lookup estático, se pueden vectorizar corpus completos en minutos para agrupar textos similares por similitud coseno.
- Filtrado previo en sistemas RAG: actuar como primera etapa de recuperación barata antes de un reranker neuronal como `mxbai-rerank-large-v2`, reduciendo el número de candidatos que pasan al modelo caro.
- Búsqueda en dispositivos con recursos limitados: el tamaño de 93,8 MB en FP32 y la ausencia de forward neuronal permiten desplegarlo en entornos edge o contenedores con poca memoria.
- Clasificación y moderación de contenido por similitud: comparar embeddings de textos contra prototipos de categorías para etiquetado rápido sin entrenar un clasificador dedicado.
- Índices vectoriales con presupuesto de memoria ajustado: el truncado a 128 dimensiones reduce el tamaño del índice a la cuarta parte manteniendo 47,84 nDCG@10 en NanoBEIR-13.

## Benchmarks y rendimiento

Resultados en NanoBEIR-en (13 tareas), embeddings L2-normalizados, evaluador `NanoBEIREvaluator` de sentence-transformers:

| Modelo | Params | Dim | Pesos | NanoBEIR-13 nDCG@10 | OOD-8 nDCG@10 | MRR@10 | Recall@10 | Recall@100 | docs/s CPU |
|---|---|---|---|---|---|---|---|---|---|
| pebble-25m | 24,6M | 512 | FP32 (93,8 MB) | 52,62 | 50,81 | 57,71 | 57,76 | 83,87 | 43.878 |
| minishlab/blink-8M | 7,7M | 256 | FP32 (29,3 MB) | 51,82 | 50,25 | 56,29 | 58,38 | 83,81 | 46.953 |
| minishlab/potion-base-32M | 32,3M | 512 | FP32 (123,2 MB) | 46,18 | 46,88 | 52,65 | 50,00 | 79,62 | 44.648 |
| hotchpotch/bekko-static-embedding-v1 | 204,8M | 1024 | FP16 (390,6 MB) | 53,10 | 52,64 | 58,42 | 58,79 | 85,08 | 34.292 |

Comparativa a dimensión truncada (Matryoshka):

| Dim | Modelo | NanoBEIR-13 nDCG@10 | OOD-8 nDCG@10 | MRR@10 | Recall@10 |
|---|---|---|---|---|---|
| 512d | pebble-25m | 52,62 | 50,81 | 57,71 | 57,76 |
| 512d | potion-base-32M | 46,18 | 46,88 | 52,65 | 50,00 |
| 512d | bekko-static-v1 | 52,17 | 52,10 | 57,69 | 57,55 |
| 256d | pebble-25m | 51,03 | 49,50 | 56,20 | 56,83 |
| 256d | blink-8M | 51,82 | 50,25 | 56,29 | 58,38 |
| 128d | pebble-25m | 47,84 | 47,04 | 52,70 | 54,28 |
| 128d | bekko-static-v1 | 47,52 | 47,83 | 52,96 | 52,90 |

Progresión de entrenamiento (NanoBEIR-13):

| Etapa | nDCG@10 | MRR@10 | Recall@10 |
|---|---|---|---|
| Stage 1 (Tokenlearn) | 43,55 | 49,02 | 48,79 |
| Stage 2a (Pretrain Pairs) | 47,00 | 51,85 | 52,99 |
| Stage 2b-v1 (KL Blend 0,8/0,2) | 49,81 | 55,60 | 54,94 |
| Stage 2b-v2 (S2a + InfoNCE Blend 0,8/0,2) | 51,39 | 56,70 | 57,37 |

## Requisitos de hardware

- VRAM: no requiere GPU para inferencia; el checkpoint FP32 ocupa 93,8 MB y en memoria puede residir en unos 100 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU puede alojarlo pero no aporta ventaja significativa al no haber forward neuronal.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque el caso de uso óptimo es CPU.
- Despliegue: librería `model2vec`, `sentence-transformers`, y servidores de embeddings compatibles (por ejemplo, contenedores de inferencia que soporten model2vec); no requiere vLLM ni TGI.
- Throughput: 43.878 documentos por segundo en CPU con lotes de 64 frases (medido en una única máquina). La latencia por lote es del orden de milisegundos.
- Memoria RAM: mínima; el vocabulario y la matriz de embeddings caben en decenas de MB.

## Comparativa con modelos similares

| Criterio | pebble-25m | blink-8M | potion-base-32M | bekko-static-v1 |
|---|---|---|---|---|
| Parámetros | 24,6M | 7,7M | 32,3M | 204,8M |
| Dimensión | 512 (MRL 128/256) | 256 | 512 | 1024 |
| Contexto | 16.384 | no disponible | no disponible | no disponible |
| NanoBEIR-13 nDCG@10 | 52,62 | 51,82 | 46,18 | 53,10 |
| OOD-8 nDCG@10 | 50,81 | 50,25 | 46,88 | 52,64 |
| Throughput CPU (docs/s) | 43.878 | 46.953 | 44.648 | 34.292 |
| Licencia | Apache-2.0 | no disponible | no disponible | no disponible |
| Disponibilidad | Hugging Face | Hugging Face | Hugging Face | Hugging Face |

`pebble-25m` ofrece el mejor equilibrio calidad/tamaño de la comparativa: supera a `blink-8M` y `potion-base-32M` en nDCG@10 con un tamaño intermedio, y queda a 0,48 puntos de `bekko-static-v1` con 8,3 veces menos parámetros y mayor throughput en CPU.

## Limitaciones y advertencias

- Solo inglés: no está entrenado ni evaluado en otros idiomas; su uso multilingüe produciría resultados degradados.
- Al ser un embedding estático por token, pierde el orden y las interacciones contextuales que captura un transformer; el mean pooling no modela negaciones ni dependencias sintácticas complejas.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la recuperación puede devolver documentos semánticamente próximos pero incorrectos; conviene combinarlo con un reranker.
- El contexto de 16.384 tokens se refiere a la longitud máxima de entrada admitida, no a una ventana de atención; documentos muy largos se truncan o promedian.
- Licencia Apache-2.0 permite uso comercial, pero el modelo profesor (`voyage-4-nano`) tiene sus propias condiciones que conviene revisar si se redistribuye el modelo derivado.
- El modelo es muy reciente (creado en noviembre de 2026) y tiene pocas descargas (82) y un solo like; no hay validación independiente de los resultados más allá de la model card.
- La cuantización a FP16/INT8 no está documentada por el autor; requiere validación propia antes de usarla en producción.
- No soporta tool calling, agentes ni generación: no debe emplearse como sustituto de un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/waypoint-ML/pebble-25m
- Modelo profesor: https://huggingface.co/MongoDB/voyage-4-nano
- Modelo comparable blink-8M: https://huggingface.co/minishlab/blink-8M
- Modelo comparable potion-base-32M: https://huggingface.co/minishlab/potion-base-32M
- Modelo comparable bekko-static-embedding-v1: https://huggingface.co/hotchpotch/bekko-static-embedding-v1
- Dataset FineWeb-Edu sample: https://huggingface.co/datasets/ccde/fineweb-edu-sample-500K
- Dataset de preentrenamiento LightOn: https://huggingface.co/datasets/lightonai/embeddings-pre-training-curated
- Dataset de fine-tuning LightOn: https://huggingface.co/datasets/lightonai/embeddings-fine-tuning-filtered-en
- Librería model2vec: https://github.com/MinishLab/model2vec
- Librería sentence-transformers: https://github.com/UKPLab/sentence-transformers
