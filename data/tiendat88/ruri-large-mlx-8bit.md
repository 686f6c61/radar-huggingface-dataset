# Tiendat88/ruri-large-mlx-8bit

## Resumen

`ruri-large-mlx-8bit` es una cuantización a 8 bits en formato MLX del modelo de embeddings `cl-nagoya/ruri-large`, publicada por el usuario de la comunidad Tiendat88. Su propósito es ejecutar búsqueda semántica en japonés sobre hardware Apple Silicon (Mac con chip M) mediante la librería `mlx-embeddings`. El repositorio ocupa 0,4 GB y el autor indica un tamaño de 359 MB para los pesos cuantizados, frente a los 675 MB de la versión original.

Se trata de una conversión comunitaria, no afiliada a los autores originales de `cl-nagoya/ruri-large`, y mantiene la licencia Apache 2.0 del modelo base. El modelo está pensado exclusivamente para generar representaciones vectoriales de texto en japonés (pipeline `sentence-similarity`), no para generación de texto ni para tareas generativas.

La relevancia práctica radica en que reduce aproximadamente a la mitad el espacio en disco y la memoria necesaria para inferencia en Apple Silicon, con una pérdida de calidad mínima según las métricas declaradas por el autor (73,7 frente a 73,8 de nDCG@10 en JaQuAD). No obstante, la ficha del repositorio no documenta la arquitectura del modelo base ni los detalles de entrenamiento, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (según etiquetas del repositorio); detalles del modelo base no disponibles en la información proporcionada |
| Parametros totales | no disponible (el recuento de parámetros no está verificado en la ficha) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (longitud de truncado usada en el ejemplo de uso y en la evaluación reportada) |
| Tipos de cuantizacion | 8 bits en formato MLX; el autor publica también una variante de 6 bits |
| Idiomas soportados | japonés (`ja`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx); tamaño del repo 0,4 GB, pesos cuantizados de 359 MB según el autor |

## Arquitectura y entrenamiento

El repositorio se etiqueta como `bert` y se define como una cuantización de `cl-nagoya/ruri-large`, un modelo de embeddings de frases. La conversión aplica cuantización de 8 bits con la librería MLX y produce un modelo destinado a pooling por media de los tokens (mean pooling) seguido de normalización L2, tal como muestra el código de ejemplo de la model card. El modelo base original tenía unos 675 MB de pesos; la versión cuantizada ocupa 359 MB.

La model card no proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas del modelo base; remite a la ficha de `cl-nagoya/ruri-large` para esos detalles. Tampoco se documenta ningún mecanismo de decodificación especulativa ni de atención lineal. La única información de entrenamiento implícita es que se trata de una conversión post-entrenamiento (cuantización) realizada por la comunidad, sin reentrenamiento adicional documentado.

## Capacidades

- Generación de embeddings de texto en japonés para similitud semántica y búsqueda semántica.
- Recuperación de documentos por significado: el ejemplo de la model card calcula la similitud coseno entre una consulta (prefijada con `クエリ: `) y documentos (prefijados con `文章: `).
- Pooling por media de tokens y normalización L2, según el código de ejemplo.
- Ejecución nativa en Apple Silicon mediante MLX y `mlx-embeddings`.
- Tokenización para japonés con `fugashi` y `unidic-lite`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido; el pipeline es exclusivamente `sentence-similarity`.
- El multilingüismo no está soportado: la única lengua declarada es el japonés.

## Casos de uso

- Búsqueda semántica en japonés sobre un Mac con chip Apple: indexar un corpus de documentos japoneses, generar embeddings con el modelo en 8 bits y recuperar los pasajes más relevantes mediante similitud coseno, aprovechando que el modelo cabe en 359 MB y se ejecuta sin GPU dedicada.
- Sistemas de preguntas y respuestas sobre documentación interna (FAQ, manuales) en japonés: usar el modelo como recuperador en un pipeline RAG, con consultas prefijadas con `クエリ: ` y documentos con `文章: `, tal como muestra la model card.
- Clasificación y deduplicación de documentos japoneses: calcular embeddings de cada documento y agrupar por similitud para detectar duplicados o categorizar contenido sin entrenar un clasificador específico.
- Motores de recomendación de contenido en japonés: representar artículos o productos como vectores y recomendar elementos cercanos en el espacio de embeddings a partir de un ítem de referencia.
- Filtrado de contenido y detección de temas: comparar la similitud de textos entrantes con un conjunto de ejemplos etiquetados para enrutar o moderar contenido en japonés.
- Prototipado local de aplicaciones de NLP en japonés: desarrollar y validar un sistema de recuperación en un portátil Apple sin depender de servicios en la nube, gracias a la cuantización de 8 bits y la integración con MLX.
- Evaluación comparativa de cuantizaciones: usar la variante de 8 bits como referencia de calidad (coseno 1,0000 con la original según el autor) frente a la de 6 bits (coseno 0,9995) para decidir el equilibrio entre tamaño y fidelidad.

## Benchmarks y rendimiento

La model card incluye una comparación del autor entre la versión original y las cuantizaciones de 8 y 6 bits. Las métricas se midieron sobre corpus muestreados (JaQuAD: 400 consultas sobre 2.000 documentos de un total de 3.014; JaGovFaqs: 400 consultas sobre 2.000 documentos de un total de 22.794), con textos truncados a 512 tokens y solo en japonés. El propio autor advierte de que los resultados no son comparables con las tablas de clasificación al usar corpus reducidos.

| Modelo | Tamaño | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Coseno con la original |
|---|---|---|---|---|
| Original (cl-nagoya/ruri-large) | 675 MB | 73,8 | 90,8 | – |
| MLX 8-bit (este modelo) | 359 MB | 73,7 | 90,5 | 1,0000 |
| MLX 6-bit | 275 MB | 73,6 | 90,5 | 0,9995 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings) en la información disponible.

## Requisitos de hardware

- Memoria: el autor indica 359 MB para los pesos cuantizados en 8 bits; el repositorio completo ocupa 0,4 GB. La memoria total en inferencia depende del tamaño de lote y de la longitud de los textos (truncados a 512 tokens en el ejemplo).
- Hardware objetivo: chips Apple Silicon (Mac con chip M), ya que el modelo usa la librería MLX y no está pensado para GPU NVIDIA ni CPU convencional sin conversión adicional.
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma directa; el formato MLX está orientado a Apple Silicon. No se dispone de datos de despliegue en esas GPU.
- Cabe en equipos de consumo: sí, en cualquier Mac con chip Apple Silicon, dado el reducido tamaño de los pesos.
- Opciones de despliegue: `mlx-embeddings` (librería declarada en el repositorio), junto con `transformers` para el tokenizador, `fugashi` y `unidic-lite`. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato / tamaño | Contexto | Licencia | Notas |
|---|---|---|---|---|
| cl-nagoya/ruri-large (original) | Pesos originales, 675 MB | 512 tokens (truncado en la evaluación) | apache-2.0 | Modelo base; nDCG@10 de 73,8 en JaQuAD y 90,8 en JaGovFaqs |
| Tiendat88/ruri-large-mlx-8bit (este modelo) | MLX 8-bit, 359 MB | 512 tokens | apache-2.0 | Pérdida mínima: 73,7 y 90,5; coseno 1,0000 con la original |
| Tiendat88/ruri-large-mlx-6bit | MLX 6-bit, 275 MB | 512 tokens | apache-2.0 | 73,6 y 90,5; coseno 0,9995 con la original |

No se dispone en la información proporcionada de otros modelos de embeddings en japonés comparables (por ejemplo, de otros autores o tamaños), por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Solo japonés: la única lengua declarada es `ja`; no se ha evaluado ni documentado su comportamiento en otros idiomas.
- Longitud limitada: los textos se truncan a 512 tokens en el ejemplo de uso y en la evaluación; documentos más largos requieren troceado previo.
- Evaluación sobre corpus muestreados: el autor advierte de que los corpus reducidos producen puntuaciones más altas que la búsqueda sobre el corpus completo y no son comparables con las tablas de clasificación.
- Conversión comunitaria: no está afiliada a los autores originales de `cl-nagoya/ruri-large`; la fidelidad de la cuantización se basa únicamente en las métricas declaradas por el autor.
- Arquitectura y entrenamiento no documentados en este repositorio: el número de parámetros, los datos de entrenamiento y las limitaciones del modelo base no figuran en la ficha; hay que consultar la ficha de `cl-nagoya/ruri-large`.
- No es un modelo generativo: no debe usarse para generación de texto, razonamiento, código ni tool calling; solo produce embeddings.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación semántica puede devolver documentos poco relevantes si los umbrales de similitud no se calibran; no se documentan sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los términos y la información de citación del modelo base en `cl-nagoya/ruri-large`.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; en otros entornos sería necesario usar el modelo original u otra conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/ruri-large-mlx-8bit
- Modelo base: https://huggingface.co/cl-nagoya/ruri-large
- Variante 6-bit: https://huggingface.co/Tiendat88/ruri-large-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
