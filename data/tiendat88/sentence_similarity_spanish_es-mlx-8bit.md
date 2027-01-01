# Tiendat88/sentence_similarity_spanish_es-mlx-8bit

## Resumen

`Tiendat88/sentence_similarity_spanish_es-mlx-8bit` es una cuantización a 8 bits en formato MLX del modelo de embeddings de frases `hiiamsid/sentence_similarity_spanish_es`, orientado a similitud semántica y búsqueda de texto en español. Lo publica el usuario Tiendat88 como conversión comunitaria, no afiliada a los autores originales, y su propósito es reducir el peso del modelo de 439 MB a 117 MB para ejecutarlo en Apple silicon (Mac con chip Apple) mediante la librería `mlx-embeddings`.

El modelo hereda la arquitectura BERT del original y genera representaciones vectoriales normalizadas mediante mean pooling sobre los tokens. Su relevancia práctica está en que permite desplegar búsqueda semántica en español en portátiles Mac sin GPU dedicada, manteniendo según la model card prácticamente el mismo rendimiento que la versión original en los conjuntos evaluados (XQuAD es y SpanishPassage S2S).

Se trata de un modelo únicamente de codificación de texto (no generativo), con una ventana de trabajo de 512 tokens, licencia Apache 2.0 y distribución en safetensors con cuantización de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), cuantizado a 8 bits en MLX |
| Parametros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluación y en el ejemplo de uso) |
| Tipos de cuantizacion | 8 bits (existe también una variante de 6 bits publicada por el mismo autor) |
| Idiomas soportados | español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del BERT de similitud semántica `hiiamsid/sentence_similarity_spanish_es`. La cuantización a 8 bits se ha realizado con el formato MLX, pensado para ejecución en Apple silicon, y el pooling empleado es mean pooling: se promedian las representaciones de los tokens ponderadas por la máscara de atención y se normaliza el vector resultante a norma unitaria. La model card incluye un fragmento de código que implementa exactamente ese flujo con `mlx_embeddings` y `mlx.core`.

No se proporcionan en la información disponible datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo fases de ajuste con RLHF o DPO en el modelo original; la model card remite para esos detalles a la ficha de `hiiamsid/sentence_similarity_spanish_es`. La conversión comunitaria no aporta entrenamiento adicional, solo cuantización, y la similitud coseno entre los embeddings del modelo 8-bit y los del original se reporta en 0,9998.

## Capacidades

- Generación de embeddings de frases y párrafos en español para similitud semántica.
- Búsqueda semántica y recuperación de información por similitud coseno entre consultas y documentos.
- Agrupamiento y deduplicación de textos por cercanía vectorial.
- Clasificación de pares de frases (paráfrasis, equivalencia semántica) mediante umbrales de similitud.
- Codificación de consultas y corpus hasta 512 tokens por texto.
- No es un modelo generativo: no produce texto, no razona en varios pasos y no soporta tool calling ni function calling.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Soporte multilingüe limitado al español según la model card.

## Casos de uso

- Búsqueda semántica local en aplicaciones de escritorio para macOS: el modelo se carga con `mlx-embeddings` y permite indexar y consultar documentación en español sin salir del portátil, con un peso de 117 MB.
- Asistente de preguntas frecuentes en atención al cliente: se precalculan embeddings de las respuestas y se recupera la más cercana a la consulta del usuario mediante producto escalar, con latencia baja en Apple silicon.
- Deduplicación de tickets o incidencias: se vectorizan las descripciones y se agrupan por similitud para detectar duplicados antes de asignarlos a un equipo.
- Recomendación de contenidos editoriales: se compara el embedding del artículo en curso con el catálogo para sugerir piezas relacionadas en español.
- Construcción de un motor RAG ligero: el modelo actúa como recuperador en un pipeline con un LLM generativo, aprovechando que la ventana de 512 tokens cubre párrafos y fragmentos típicos de indexación.
- Clasificación de reseñas o comentarios por temas: se agrupan embeddings con k-means para descubrir tópicos sin etiquetas y sin GPU dedicada.
- Filtrado de paráfrasis en tareas de anotación: se marcan pares de frases con similitud alta para revisión humana, acelerando la curación de datasets en español.

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD es nDCG@10 | SpanishPassage S2S nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 439 MB | 84,1 | 53,8 | – |
| 8 bits (este modelo) | 117 MB | 84,1 | 53,8 | 0,9998 |
| 6 bits | 89 MB | 84,3 | 53,9 | 0,9976 |

Los conjuntos de evaluación son XQuAD es (600 consultas sobre 240 documentos) y SpanishPassage S2S (167 consultas sobre 265 documentos), con los textos truncados a 512 tokens y medidos solo en español. La degradación del modelo 8 bits frente al original es nula en nDCG@10 según estos datos.

## Requisitos de hardware

- El repositorio ocupa 0,1 GB (117 MB según la model card), por lo que la huella de memoria en inferencia es muy reducida frente a los 439 MB del original.
- Diseñado para Apple silicon (chips de la serie M de Apple) mediante MLX; no está pensado para GPUs NVIDIA ni para despliegue con vLLM, TGI o llama.cpp.
- Cabe sin problemas en cualquier Mac con chip Apple, incluso en configuraciones de 8 GB de memoria unificada.
- No se proporcionan datos de latencia ni throughput en la información disponible.
- La ejecución se realiza con `mlx-embeddings` y `transformers` (tokenizador); no se documentan otros backends de despliegue.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (8 bits MLX) | 117 MB | 512 tokens | XQuAD es 84,1; SpanishPassage 53,8 | Apache 2.0 | safetensors MLX |
| hiiamsid/sentence_similarity_spanish_es (original) | 439 MB | 512 tokens | XQuAD es 84,1; SpanishPassage 53,8 | Apache 2.0 | safetensors |
| Versión 6 bits del mismo autor | 89 MB | 512 tokens | XQuAD es 84,3; SpanishPassage 53,9 | Apache 2.0 | safetensors MLX |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria: no está afiliada a los autores originales y puede no reflejar futuras actualizaciones del modelo base.
- Solo se ha evaluado en español; el comportamiento en otros idiomas no está documentado.
- El truncado a 512 tokens implica pérdida de información en documentos largos; es necesario trocear el texto antes de indexar.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí existe riesgo de recuperaciones erróneas con umbrales de similitud mal calibrados.
- No se han publicado análisis de sesgos en la información disponible; conviene evaluar sesgos sobre el corpus propio antes de usar en producción.
- La licencia Apache 2.0 permite uso comercial, pero los detalles de entrenamiento y limitaciones deben consultarse en la ficha del modelo original.
- Dependencia de Apple silicon y de la librería MLX: no es portable a otros entornos sin reconvertir los pesos.
- El número de parámetros no está verificado oficialmente en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/sentence_similarity_spanish_es-mlx-8bit
- Modelo base: https://huggingface.co/hiiamsid/sentence_similarity_spanish_es
- Variante de 6 bits: https://huggingface.co/Tiendat88/sentence_similarity_spanish_es-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
