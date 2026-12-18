# Tentomushi/plainsight-embedder-v1

## Resumen

Plainsight embedder v1 es un modelo de embeddings de frases (sentence-transformers) desarrollado por Tentomushi, obtenido mediante ajuste fino de BAAI/bge-base-en-v1.5. Su proposito es la recuperacion densa de pasajes de articulos cientificos sobre exoplanetas y ciencia planetaria (arXiv astro-ph.EP, 2024 en adelante) a partir de preguntas formuladas con un estilo de aprendiz: desde un aficionado curioso hasta un estudiante de grado confundido o alguien que recuerda a medias un termino tecnico.

El modelo actua como recuperador de primera etapa dentro del sistema Plainsight, combinado con BM25 mediante reciprocal rank fusion y con el reranker Plainsight reranker v1. Se distribuye con licencia MIT, en formato safetensors, con 109,48 millones de parametros, una ventana maxima de 512 tokens y soporte exclusivo para ingles. Su relevancia radica en que demuestra un ajuste fino orientado a dominio cientifico muy especifico, con datos de entrenamiento y benchmark publicados, y con resultados medidos de forma honesta: la mejora individual sobre el modelo base es pequena, pero la mejora del pipeline completo es sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base), ajuste fino de BAAI/bge-base-en-v1.5 |
| Parametros totales | 109.482.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max sequence length en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp16/fp32; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamano del repo: 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base (12 capas, 768 dimensiones ocultas, 109,48 M de parametros) inicializado desde BAAI/bge-base-en-v1.5 y entrenado como modelo de embeddings de oraciones. Las consultas deben llevar el prefijo de consulta de bge ("Represent this sentence for searching relevant passages: "), mientras que los pasajes no llevan prefijo y se embeben como concatenacion de titulo del articulo, titulo de seccion y texto del pasaje. Los embeddings se normalizan antes de calcular la similitud coseno.

El entrenamiento se realizo sobre 69.317 preguntas sinteticas de estilo aprendiz generadas por Claude Haiku 5.5 sobre 30.815 pasajes de 2.106 articulos del split de entrenamiento (particion a nivel de articulo 70/10/20, semilla 0). Se generaron tres preguntas por pasaje, una por cada voz de aprendiz, con filtros de forma, duplicados y solapamiento con el conjunto de evaluacion. Se incluyo un negativo duro por consulta cuando estaba disponible, extraido de los rangos 10 a 50 de BM25 mas el recuperador denso base y filtrado con el reranker base. La funcion de perdida fue cached multiple-negatives ranking loss (escala 50), con batch 256, tasa de aprendizaje 2e-5 con decaimiento lineal, 3 epocas (810 pasos), fp16, semilla 42 y longitud maxima de 512 tokens. El checkpoint publicado es el de mejor nDCG@10 sobre un conjunto de desarrollo con preguntas sinteticas de articulos del split de validacion.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (pipeline sentence-similarity).
- Recuperacion de pasajes cientificos sobre exoplanetas y ciencia planetaria en ingles.
- Manejo de consultas informales o incompletas (estilo aprendiz) gracias al entrenamiento con voces diversas.
- Integracion en arquitecturas hibridas de recuperacion (BM25 + denso con reciprocal rank fusion).
- Compatibilidad con text-embeddings-inference y endpoints compatibles del Hub.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un encoder de embeddings.

## Casos de uso

- Buscador semantico de literatura cientifica: indexar pasajes de articulos de arXiv astro-ph.EP y recuperar los fragmentos relevantes ante preguntas en lenguaje natural, usando el prefijo de consulta y la concatenacion titulo-seccion-texto para los pasajes.
- Asistente de estudio para estudiantes de astrofisica: responder preguntas de tipo "por que algunos planetas orbitan tan cerca de su estrella" recuperando pasajes relevantes antes de que un LLM redacte la respuesta, gracias al ajuste a voces de aprendiz.
- Pipeline RAG de dominio cientifico: primera etapa densa dentro de un sistema de generacion aumentada por recuperacion, combinada con BM25 y un reranker para mejorar la precision final.
- Exploracion de corpus de exoplanetas: agrupar o buscar articulos por similitud semantica de pasajes, util para revisiones bibliograficas y descubrimiento de trabajos relacionados.
- Clasificacion y deduplicacion de pasajes: usar los embeddings como representacion para detectar pasajes duplicados o casi identicos en un corpus de articulos.
- Evaluacion de sistemas de recuperacion: servir como referencia reproducible en experimentos de retrieval cientifico, dado que el benchmark y los datos de entrenamiento estan publicados.
- Busqueda dentro de una base documental interna de un grupo de investigacion: indexar notas, preprints y secciones de articulos propios para consultas informales del equipo.

## Benchmarks y rendimiento

Evaluacion sobre un benchmark escrito a mano de 111 preguntas de aprendiz con al menos un pasaje plenamente relevante, etiquetas de relevancia de un evaluador LLM revisadas por una persona (kappa de Cohen 0,604). Indice de 116.356 pasajes de 3.008 articulos. nDCG@10 con intervalos de confianza bootstrap al 95 %:

| Sistema | nDCG@10 |
|---|---|
| bge-base-en-v1.5 solo | 0,538 (0,497 a 0,579) |
| Este modelo solo | 0,546 (0,510 a 0,581) |
| Pipeline base: BM25 + bge-base, bge-reranker-base | 0,607 (0,571 a 0,643) |
| Pipeline ajustado: BM25 + este modelo, Plainsight reranker | 0,657 (0,626 a 0,687) |

En solitario, el modelo no muestra una ganancia medible sobre el base (+0,008, IC -0,041 a +0,057). La mayor parte de la mejora del pipeline proviene del reranker. En preguntas con poco solapamiento lexico con el pasaje relevante, el modelo gana +0,078 sobre el base; en preguntas con alto solapamiento, pierde 0,051.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 a 1 GB en fp16 para los pesos (109,48 M de parametros, repo de 0,4 GB), mas memoria para el batch de embeddings; con batches grandes de indexacion puede requerir varios GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100, L4 o T4 para indexacion a gran escala.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas con suficiente memoria) y en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (compatible con endpoints del Hub), ONNX Runtime si se exporta, y servidores de embeddings estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en el benchmark |
|---|---|---|---|---|---|
| Tentomushi/plainsight-embedder-v1 | 109,48 M | 512 tokens | en | MIT | nDCG@10 0,546 en solitario; 0,657 en pipeline |
| BAAI/bge-base-en-v1.5 | 109,48 M | 512 tokens | en | MIT | nDCG@10 0,538 en solitario; 0,607 en pipeline base |
| BAAI/bge-reranker-base | no disponible | no disponible | en | MIT | usado como reranker en el pipeline base |
| Tentomushi/plainsight-reranker-v1 | no disponible | no disponible | en | no disponible | reranker del pipeline ajustado (0,657) |

La comparativa directa mas relevante es con su modelo base, BAAI/bge-base-en-v1.5: misma arquitectura y mismo numero de parametros, con una ganancia individual pequena pero positiva en el benchmark de dominio y una mejora mayor en preguntas de bajo solapamiento lexico. No se dispone de datos de otros modelos de embeddings de dominio cientifico en la informacion proporcionada.

## Limitaciones y advertencias

- Las preguntas de entrenamiento son sinteticas y provienen de un unico generador; la ganancia sobre preguntas sinteticas de desarrollo es mucho mayor que sobre preguntas reales de aprendices.
- El benchmark tiene un solo autor de preguntas y 111 preguntas puntuadas, por lo que los intervalos de confianza son amplios.
- En solitario no supera de forma medible al modelo base; su valor aparece principalmente al combinarse con BM25 y el reranker.
- En preguntas con alto solapamiento lexico con el pasaje relevante pierde 0,051 frente al modelo base.
- Disenado para texto en ingles de exoplanetas y ciencia planetaria; el comportamiento en otros dominios no se ha medido.
- El texto de los pasajes no se distribuye: los IDs de pasaje se resuelven reconstruyendo el corpus desde arXiv con el repositorio de Plainsight.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los datos de arXiv subyacentes si se redistribuye el corpus.
- Riesgo de alucinacion no aplica directamente al ser un encoder, pero los resultados de recuperacion dependen de la calidad del indice y del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tentomushi/plainsight-embedder-v1
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Reranker Plainsight: https://huggingface.co/Tentomushi/plainsight-reranker-v1
- Dataset de consultas: https://huggingface.co/datasets/Tentomushi/plainsight-queries
- Repositorio Plainsight: https://github.com/Roh-Patel/plainsight
