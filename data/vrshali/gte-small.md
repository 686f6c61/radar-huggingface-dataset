# vrshali/gte-small

## Resumen

vrshali/gte-small es una réplica (mirror) del modelo de embeddings de texto GTE-small, publicada por el usuario vrshali bajo el identificador `vrshali/gte-small` el 31 de diciembre de 2026. Se trata de un modelo de tipo sentence-similarity basado en arquitectura BERT con unas 33,36 millones de parámetros (33.360.000 segun los metadatos del Hub), disenado para generar representaciones vectoriales densas de frases y pasajes en ingles.

El modelo resuelve el problema de obtener embeddings de alta calidad para tareas de recuperacion de informacion, similitud semantica, clasificacion y clustering, con un coste computacional muy reducido. Su relevancia actual radica en que, pese a su tamano compacto (repo de aproximadamente 0,1 GB), obtiene resultados competitivos en el benchmark MTEB, lo que lo hace apto para despliegues en produccion con latencia baja y requisitos de hardware minimos.

El propietario del repositorio es un usuario individual que replica un modelo originalmente desarrollado como parte de la familia GTE (General Text Embeddings) de Alibaba DAMO Academy, referenciada en el paper arXiv:2308.03281. La model card incluye los resultados completos de MTEB declarados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | 33.360.000 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura BERT de tipo encoder, con 33,36 millones de parametros totales. Esta pensado para producir embeddings de frases y pasajes mediante pooling sobre las representaciones del encoder, y se distribuye a traves de la libreria sentence-transformers, lo que permite cargarlo directamente con la clase `SentenceTransformer`.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card referencia el paper arXiv:2308.03281 (familia GTE), que documenta el enfoque de entrenamiento multi-etapa con datos contrastivos, pero la informacion concreta de este repositorio no detalla esos extremos. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings de frases y pasajes en ingles para similitud semantica.
- Recuperacion de informacion densa (dense retrieval) y busqueda semantica.
- Clasificacion de texto mediante representaciones vectoriales (sentiment analysis, topic classification, intent classification).
- Clustering y agrupamiento de documentos o frases por similitud.
- Reranking de candidatos en pipelines de busqueda.
- Evaluacion de similitud semantica entre pares de frases (STS).
- Integracion con pipelines de `sentence-transformers` y `text-embeddings-inference`.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling, al tratarse de un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en documentacion tecnica: el modelo vectoriza consultas y fragmentos de documentacion en ingles, permitiendo recuperar los articulos mas relevantes por similitud coseno en lugar de coincidencia exacta de palabras.
- Clasificacion de tickets de soporte: los embeddings del modelo alimentan un clasificador ligero (regresion logistica o kNN) para asignar categorias a incidencias en ingles; su bajo coste permite procesar miles de tickets por minuto.
- Deduplicacion de contenido: calcular la similitud entre frases de un corpus para detectar publicaciones o registros duplicados o casi duplicados, aprovechando su rendimiento en tareas de STS.
- Motor de recomendacion de articulos: vectorizar el historial de lectura del usuario y comparar con el catalogo de contenido para sugerir piezas relacionadas semanticamente.
- Reranking en pipelines RAG: actuar como reranker ligero sobre los candidatos devueltos por un retriever inicial, reordenandolos por similitud con la consulta antes de pasarlos a un LLM generador.
- Agrupamiento de resenas de producto: generar embeddings de resenas y aplicar clustering (k-means o HDBSCAN) para descubrir temas recurrentes o problemas de producto, con el modelo puntuando en MTEB AmazonReviews.
- Clasificacion de intenciones en chatbots: identificar la intencion del usuario comparando el embedding de la frase con prototipos de cada intencion, sin necesidad de un modelo generativo.
- Filtrado de contenido en bases de datos: indexar embeddings en una base vectorial (FAISS, Qdrant, Milvus) para busqueda de similitud a escala con recursos modestos.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados en el model-index de la model card (no verificados por el propietario del Hub):

| Tarea | Dataset MTEB | Metrica | Valor |
|---|---|---|---|
| Classification | AmazonCounterfactualClassification (en) | accuracy | 73,22 |
| Classification | AmazonCounterfactualClassification (en) | f1 | 67,32 |
| Classification | AmazonCounterfactualClassification (en) | ap | 36,10 |
| Classification | AmazonPolarityClassification | accuracy | 91,82 |
| Classification | AmazonPolarityClassification | f1 | 91,80 |
| Classification | AmazonPolarityClassification | ap | 88,52 |
| Classification | AmazonReviewsClassification (en) | accuracy | 48,03 |
| Classification | AmazonReviewsClassification (en) | f1 | 47,45 |
| Classification | Banking77Classification | accuracy | 84,08 |
| Classification | Banking77Classification | f1 | 84,01 |
| Retrieval | ArguAna | ndcg_at_10 | 55,44 |
| Retrieval | ArguAna | map_at_10 | 46,60 |
| Retrieval | ArguAna | recall_at_10 | 83,64 |
| Retrieval | CQADupstackAndroidRetrieval | ndcg_at_10 | 49,35 |
| Retrieval | CQADupstackAndroidRetrieval | map_at_10 | 42,42 |
| Clustering | ArxivClusteringP2P | v_measure | 47,90 |
| Clustering | ArxivClusteringS2S | v_measure | 40,26 |
| Clustering | BiorxivClusteringP2P | v_measure | 38,37 |
| Clustering | BiorxivClusteringS2S | v_measure | 35,49 |
| Reranking | AskUbuntuDupQuestions | map | 61,72 |
| Reranking | AskUbuntuDupQuestions | mrr | 75,24 |
| STS | BIOSSES | cos_sim_spearman | 88,17 |
| STS | BIOSSES | cos_sim_pearson | 89,44 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo (33,36 M de parametros, repo de 0,1 GB) cabe holgadamente en RAM y puede ejecutarse en CPU con latencias de milisegundos por frase, apto para entornos sin GPU.
- VRAM estimada: inferior a 1 GB en precision fp32, por lo que cabe en cualquier GPU consumer, incluidas RTX 3060, RTX 4090 o incluso iGPU con suficiente memoria compartida.
- GPU recomendadas: no requiere GPU dedicada; para alto throughput se recomienda NVIDIA T4, L4, A10G o A100 con batching.
- Despliegue: soportado por `sentence-transformers`, `text-embeddings-inference` (tag del modelo), vLLM en modo embedding, y exportable a ONNX o llama.cpp/GGUF si se convierte, aunque no se documenta cuantizacion en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vrshali/gte-small | 33,36 M | no disponible | MIT | Hugging Face (mirror) |
| GTE-small (original, thenlper/gte-small) | 33 M aprox. | no disponible | MIT | Hugging Face |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Apache-2.0 | Hugging Face |
| bge-small-en-v1.5 | 33 M | 512 tokens | MIT | Hugging Face |

La comparativa detallada de rendimiento frente a estos alternativos no esta disponible en la informacion proporcionada; solo se dispone de los resultados MTEB del propio modelo.

## Limitaciones y advertencias

- El modelo solo soporta ingles (tag `en`); su uso con textos en castellano u otros idiomas degradara la calidad de los embeddings.
- La model card no documenta sesgos ni evaluaciones de robustez; al entrenarse presumiblemente con datos web y de resenas en ingles, puede heredar sesgos de genero, raza o dominio.
- Riesgo de alucinacion no aplica en sentido estricto al no generar texto, pero si puede producir similitudes erroneas en dominios fuera de distribucion (textos muy tecnicos, jerga o idiomas distintos del ingles).
- La longitud de contexto no esta documentada en la informacion disponible; textos mas largos que el maximo del encoder se truncaran, lo que afecta a la representacion de pasajes extensos.
- El repositorio es un mirror de un usuario individual (vrshali) con 0 descargas y 0 likes en el momento de la consulta; no es el repositorio canonico del autor original, por lo que se recomienda verificar la integridad de los pesos frente a la fuente oficial.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales conocidas.
- Para produccion, conviene fijar una revision concreta del repositorio y validar los pesos, dado el caracter no oficial del mirror.

## Enlaces

- Hugging Face: https://huggingface.co/vrshali/gte-small
- Paper de referencia (familia GTE): https://arxiv.org/abs/2308.03281
- Libreria sentence-transformers: https://www.sbert.net/
- Benchmark MTEB: https://huggingface.co/spaces/mteb/leaderboard
- Repositorio original de GTE (no enlazado en la informacion proporcionada): no disponible
