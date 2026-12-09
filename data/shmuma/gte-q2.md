# Shmuma/gte-q2

## Resumen

gte-q2 es un modelo de embeddings de texto publicado por el usuario Shmuma en Hugging Face, construido sobre la arquitectura Qwen2 y empaquetado con sentence-transformers. Con 1.543.271.936 parametros totales segun los pesos en safetensors, esta pensado para tareas de similitud semantica y recuperacion de informacion (retrieval), y aparece evaluado en el marco MTEB con resultados de clasificacion, clustering, reranking y STS. La model card lo referencia internamente como "gte-qwen2-7B-instruct", aunque el repositorio publicado declara un tamano de parametros inferior y un tamano de repo de 13,3 GB.

El modelo se distribuye bajo licencia Apache 2.0 y es compatible con text-embeddings-inference y con endpoints de Hugging Face, lo que facilita su despliegue como servicio de embeddings. La informacion disponible no detalla el proceso de entrenamiento, la composicion del dataset ni la longitud de contexto, por lo que buena parte de las especificaciones tecnicas deben considerarse no disponibles a partir de los datos proporcionados.

Su relevancia actual radica en el uso de un backbone tipo Qwen2 para generar representaciones densas de alta calidad en tareas de recuperacion y similitud, un enfoque habitual en la familia GTE (General Text Embeddings). No obstante, el repositorio presenta cero descargas y cero likes en el momento de la consulta, y la model card no documenta instrucciones de uso propias, por lo que debe evaluarse con cautela antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en Qwen2, adaptado como modelo de embeddings (sentence-transformers) |
| Parametros totales | 1.543.271.936 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone Qwen2, una arquitectura transformer decoder, reutilizada como encoder de frases dentro del ecosistema sentence-transformers. La presencia de la etiqueta custom_code y del pipeline sentence-similarity indica que la capa de pooling y el flujo de inferencia requieren codigo personalizado del repositorio para producir embeddings normalizados. El tamano declarado en safetensors (aproximadamente 1,54 mil millones de parametros) no coincide con la denominacion "gte-qwen2-7B-instruct" que aparece en el model-index, lo que sugiere que el autor reutilizo la estructura de evaluacion de un modelo mayor o que la model card esta parcialmente sin actualizar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas como atencion lineal o decodificacion especulativa. La unica referencia tecnica explicita es el paper arXiv:2308.03281, asociado habitualmente a la familia GTE, pero la informacion proporcionada no confirma que los detalles de entrenamiento de este repositorio concreto coincidan con dicho paper.

## Capacidades

- Generacion de embeddings densos de frases y parrafos para similitud semantica.
- Recuperacion de informacion (retrieval) en colecciones documentales, segun las tareas MTEB declaradas.
- Clasificacion de texto por similitud (AmazonCounterfactual, AmazonPolarity, AmazonReviews, Banking77).
- Clustering de documentos y frases (ArxivClustering, BiorxivClustering).
- Reranking de candidatos (AskUbuntuDupQuestions).
- Evaluacion de similitud semantica textual (BIOSSES).
- Integracion con text-embeddings-inference y endpoints compatibles de Hugging Face.
- Soporte de tool calling, agentes, vision o audio: no disponible.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos con el modelo y recuperar los mas proximos a la consulta del usuario mediante similitud coseno, aprovechando su rendimiento declarado en tareas de retrieval como ArguAna.
- Reranking en pipelines RAG: usar el modelo como segunda etapa para reordenar los candidatos recuperados por un buscador lexico, apoyandose en los resultados de AskUbuntuDupQuestions.
- Deduplicacion de contenido: agrupar articulos o tickets casi identicos mediante clustering de embeddings, alineado con las tareas de clustering declaradas en MTEB.
- Clasificacion de tickets de soporte: asignar categorias comparando el embedding del ticket con embeddings de referencia de cada categoria, con resultados declarados en Banking77.
- Moderacion y analisis de sentimiento a escala: clasificar resenas y opiniones mediante similitud con prototipos, segun los resultados en AmazonPolarity y AmazonReviews.
- Motor de recomendacion de contenido: calcular similitud entre documentos o productos para sugerir elementos relacionados a partir de sus representaciones densas.
- Deteccion de similitud entre textos cientificos o biomedicos: comparar resumenes y articulos, respaldado por los resultados en BIOSSES y BiorxivClustering.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, "verified": false):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Classification | AmazonCounterfactualClassification (en) | accuracy | 83,99 |
| Classification | AmazonCounterfactualClassification (en) | f1 | 78,50 |
| Classification | AmazonPolarityClassification | accuracy | 96,61 |
| Classification | AmazonPolarityClassification | f1 | 96,61 |
| Classification | AmazonReviewsClassification (en) | accuracy | 55,61 |
| Classification | AmazonReviewsClassification (en) | f1 | 54,91 |
| Classification | Banking77Classification | accuracy | 87,31 |
| Classification | Banking77Classification | f1 | 87,25 |
| Retrieval | ArguAna | ndcg_at_10 | 69,72 |
| Retrieval | ArguAna | recall_at_10 | 95,45 |
| Retrieval | ArguAna | map_at_10 | 61,52 |
| Retrieval | CQADupstackAndroidRetrieval | map_at_10 | 47,20 |
| Retrieval | CQADupstackAndroidRetrieval | ndcg_at_10 | no disponible en el extracto |
| Clustering | ArxivClusteringP2P | v_measure | 50,51 |
| Clustering | ArxivClusteringS2S | v_measure | 45,01 |
| Clustering | BiorxivClusteringP2P | v_measure | 43,21 |
| Clustering | BiorxivClusteringS2S | v_measure | 38,82 |
| Reranking | AskUbuntuDupQuestions | map | 64,55 |
| Reranking | AskUbuntuDupQuestions | mrr | 77,66 |
| STS | BIOSSES | cos_sim_spearman | 82,11 |
| STS | BIOSSES | cos_sim_pearson | 85,65 |

El extracto de la model card no incluye el resto de tareas MTEB ni la media agregada, por lo que no es posible presentar una puntuacion global.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos (1,54 mil millones de parametros), mas overhead de activaciones y contexto; en la practica se recomienda reservar al menos 6-8 GB.
- En cuantizacion de 8 bits, los pesos ocuparian alrededor de 1,5 GB; en 4 bits, alrededor de 0,8 GB, aunque el repositorio no publica variantes cuantizadas.
- GPU recomendadas: A100 o H100 para alto throughput en produccion; RTX 4090, RTX 3090 o RTX 4080 para despliegues de menor volumen.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: text-embeddings-inference (declarado compatible), sentence-transformers, y servidores de inferencia compatibles con endpoints de Hugging Face. El soporte de vLLM, llama.cpp u Ollama no esta confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Shmuma/gte-q2 | 1,54 mil millones | no disponible | Apache 2.0 | Sin descargas ni likes; model card incompleta |
| gte-qwen2-7B-instruct (familia GTE) | 7 mil millones (segun denominacion) | no disponible | no disponible | Referenciado en el model-index del propio repositorio |
| Otros modelos de embeddings basados en Qwen2 | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La informacion disponible no permite establecer una comparativa cuantitativa fiable con alternativas concretas, ya que no se aportan resultados de otros modelos ni sus especificaciones completas.

## Limitaciones y advertencias

- La model card no documenta el proceso de entrenamiento, los datos utilizados ni la longitud de contexto, lo que dificulta evaluar su robustez.
- Los resultados de benchmarks estan marcados como no verificados por el autor.
- Existe una discrepancia entre el nombre "gte-qwen2-7B-instruct" del model-index y los 1,54 mil millones de parametros declarados en safetensors; conviene validar el modelo real antes de usarlo.
- El repositorio registra cero descargas y cero likes, sin senales de adopcion ni validacion por parte de la comunidad.
- No se especifican los idiomas soportados; los benchmarks disponibles son mayoritariamente en ingles.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentacion sobre datos de entrenamiento impide descartar riesgos de procedencia de datos.
- Requiere codigo personalizado (custom_code) para cargar el modelo, lo que puede complicar la integracion en pipelines estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shmuma/gte-q2
- Paper referenciado: https://arxiv.org/abs/2308.03281
