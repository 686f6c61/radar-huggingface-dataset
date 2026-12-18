# Tentomushi/plainsight-reranker-v1

## Resumen

Plainsight reranker v1 es un cross-encoder de reordenamiento (reranker) desarrollado por Tentomushi como segunda etapa del sistema de recuperacion aumentada Plainsight. Se trata de un fine-tune de BAAI/bge-reranker-base, un modelo basado en arquitectura XLM-RoBERTa con 278 millones de parametros, especializado en puntuar la relevancia de pasajes extraidos de articulos de astrofisica (arXiv astro-ph.EP, desde 2024) respecto a preguntas de estilo aprendiz sobre exoplanetas y ciencia planetaria.

El modelo resuelve un problema concreto: tras una primera recuperacion hibrida (BM25 mas el embedder Plainsight) que devuelve los 50 mejores pasajes, este cross-encoder reordena esos candidatos y proporciona un logit de relevancia que el sistema utiliza tambien para abstenerse cuando la pregunta queda fuera del dominio. Su relevancia actual radica en que demuestra una mejora medible de nDCG@10 (+0.072 con intervalos de confianza del 95% de +0.040 a +0.105) sobre el pipeline sin reranker, con especial ganancia en preguntas que comparten pocas palabras con el pasaje relevante.

El modelo se publica bajo licencia MIT, con pesos en formato safetensors, una longitud maxima de entrada de 512 tokens y soporte exclusivo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (fine-tune de BAAI/bge-reranker-base) |
| Parametros totales | 278.044.417 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado por la derecha del pasaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, pero no se documentan variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Text classification (scoring de relevancia pregunta-pasaje) |
| Entrada | Par (pregunta, texto del pasaje), sin titulo ni prefijo de seccion |
| Salida | Un logit crudo (mayor valor implica mayor relevancia) |
| Umbral de abstencion | Logit 4.957 (por debajo responde "not covered") |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa, inicializado desde BAAI/bge-reranker-base. Recibe conjuntamente la pregunta y el pasaje como una unica secuencia (truncando primero el pasaje, con `max_length=512`) y produce un unico logit de relevancia mediante una cabeza de clasificacion de secuencia. Al procesar pregunta y pasaje de forma conjunta, captura interacciones token a token que un bi-encoder no puede modelar.

El entrenamiento utilizo 69.317 preguntas sinteticas de estilo aprendiz generadas con Claude Haiku 5.5 (tres voces de aprendiz) sobre 30.815 pasajes del split de entrenamiento. Cada grupo de entrenamiento contiene el pasaje fuente como positivo y hasta 7 negativos muestreados por epoca entre los negativos duros de esa pregunta (rangos hibridos 10 a 50, solo articulos de entrenamiento, con logit del reranker base igual o inferior a -6). El 7% de las preguntas no tiene negativo y no contribuye al gradiente. La funcion de perdida es entropia cruzada softmax sobre cada grupo (positivo primero), con AdamW, tasa de aprendizaje 2e-5, weight decay 0.01, 5% de warmup seguido de decaimiento lineal, 8 grupos por paso, autocast fp16 y 3 epocas. Se selecciono la epoca 1 por el mayor nDCG@10 en un conjunto de desarrollo de preguntas sinteticas sobre articulos del split de validacion. Las preguntas de evaluacion nunca se usaron para seleccion o ajuste.

Los datos de entrenamiento (preguntas, negativos duros y benchmark de evaluacion) se publican en el dataset plainsight-queries, con texto de pregunta e IDs de pasaje, sin el texto de los pasajes.

## Capacidades

- Puntuacion de relevancia pregunta-pasaje mediante un unico logit (scoring cross-encoder).
- Reordenamiento de los 50 mejores candidatos devueltos por un retriever hibrido (BM25 + embedder Plainsight).
- Mecanismo de abstencion basado en umbral de logit (4.957) para preguntas fuera de dominio.
- Manejo de preguntas de estilo aprendiz sobre exoplanetas y ciencia planetaria en ingles.
- Mayor ganancia en preguntas con bajo solapamiento lexico con el pasaje relevante (+0.118 frente a +0.021 en preguntas de alto solapamiento).
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de clasificacion/scoring.

## Casos de uso

- Busqueda semantica sobre literatura de exoplanetas: tras una recuperacion hibrida inicial, reordenar los 50 mejores pasajes para presentar al usuario los mas relevantes a su pregunta, mejorando el nDCG@10 en +0.072 respecto al pipeline sin reranker.
- Sistemas de preguntas y respuestas con abstención: usar el logit de salida y el umbral 4.957 para decidir cuando responder "not covered" y evitar respuestas fuera de dominio, util en asistentes de investigacion cientifica.
- Asistentes de estudio para estudiantes de astrofisica: puntuar pasajes de articulos arXiv astro-ph.EP frente a preguntas formuladas en lenguaje natural de aprendiz, aprovechando que el entrenamiento uso preguntas sinteticas de tres voces de aprendiz.
- Integracion en pipelines RAG cientificos: como segunda etapa de reordenamiento dentro de un sistema RAG que alimente a un LLM generador, reduciendo el ruido en el contexto recuperado.
- Evaluacion de la calidad de un retriever: usar la puntuacion del cross-encoder como metrica auxiliar para comparar configuraciones de retrieval en dominios de ciencia planetaria.
- Filtrado de corpus en revision sistematica: puntuar y priorizar pasajes de articulos recientes (2024 en adelante) segun su pertinencia a preguntas de investigacion concretas.
- Despliegue con text-embeddings-inference: servir el modelo como servicio de reranking compatible con endpoints estandar, integrarlo en una arquitectura de busqueda existente.

## Benchmarks y rendimiento

Evaluacion sobre un benchmark manual de preguntas de aprendiz (111 preguntas con al menos un pasaje totalmente relevante), con etiquetas de relevancia de un evaluador LLM revisadas por un humano (kappa de Cohen 0.604). nDCG@10 con intervalos de confianza bootstrap del 95%:

| Sistema | nDCG@10 |
|---|---|
| BM25 + embedder Plainsight, sin reranker | 0.585 (0.554 a 0.616) |
| BM25 + embedder Plainsight + este reranker | 0.657 (0.626 a 0.687) |
| Pipeline base con bge-reranker-base | 0.607 (0.571 a 0.643) |

La adicion de este reranker aporta +0.072 (IC +0.040 a +0.105). El pipeline completo fine-tuneado supera al pipeline base en +0.050 (IC +0.014 a +0.085, p corregida por Holm 0.024), con la mayor ganancia en preguntas que comparten pocas palabras con el pasaje relevante (+0.118 frente a +0.021 en preguntas de alto solapamiento).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.1 GB en fp32 (278M parametros), unos 0.55 GB en fp16/bf16; con cuantizacion a 8 bits, alrededor de 0.3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; A100, H100, RTX 4090 o RTX 3090 son mas que suficientes y permiten alto throughput por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6GB, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (ejemplo oficial en la model card), text-embeddings-inference, endpoints compatibles del Hub; tambien es viable exportar a ONNX o cuantizar con herramientas estandar, aunque no se documentan variantes GGUF oficiales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (benchmark Plainsight) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tentomushi/plainsight-reranker-v1 | 278M | 512 tokens | 0.657 (0.626 a 0.687) | MIT | Hugging Face |
| BAAI/bge-reranker-base (pipeline base) | 278M | 512 tokens | 0.607 (0.571 a 0.643) | MIT | Hugging Face |
| Pipeline sin reranker (BM25 + embedder Plainsight) | No aplica (retriever) | No disponible | 0.585 (0.554 a 0.616) | MIT (embedder) | Hugging Face |

La comparativa se limita al benchmark propio del autor; no se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) al tratarse de un modelo de reranking especifico de dominio.

## Limitaciones y advertencias

- Los negativos duros se seleccionaron usando las puntuaciones bajas del propio reranker base, por lo que son mas faciles que negativos duros reales.
- Las preguntas de entrenamiento son sinteticas y provienen de un unico generador; el conjunto de desarrollo comparte ese generador y sobreestima el ajuste.
- El benchmark tiene un unico autor de preguntas y solo 111 preguntas puntuadas.
- El logit satura cerca de 10.9, por lo que preguntas de astronomia fuera de ciencia planetaria puntuan a menudo como si estuvieran dentro del dominio; el umbral de abstencion solo detecta 4 de 30 de esas preguntas.
- El texto de los pasajes no se distribuye: los IDs de pasaje se resuelven reconstruyendo el corpus desde arXiv con el repositorio de Plainsight.
- Soporte exclusivo de ingles; no se documenta rendimiento en otros idiomas.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el modelo esta disenado y evaluado solo para el dominio de ciencia planetaria.
- No es un modelo generativo: no debe usarse para generar respuestas, solo para puntuar relevancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tentomushi/plainsight-reranker-v1
- Modelo base: https://huggingface.co/BAAI/bge-reranker-base
- Embedder Plainsight: https://huggingface.co/Tentomushi/plainsight-embedder-v1
- Dataset de entrenamiento y benchmark: https://huggingface.co/datasets/Tentomushi/plainsight-queries
- Repositorio Plainsight: https://github.com/Roh-Patel/plainsight
