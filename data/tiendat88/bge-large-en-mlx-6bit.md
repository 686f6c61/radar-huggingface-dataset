# Tiendat88/bge-large-en-mlx-6bit

## Resumen

`Tiendat88/bge-large-en-mlx-6bit` es una conversión comunitaria a 6 bits en formato MLX del modelo de embeddings `BAAI/bge-large-en`, desarrollado originalmente por BAAI (Beijing Academy of Artificial Intelligence). Su propósito es la búsqueda semántica y la similitud de frases en inglés sobre chips de Apple (Apple silicon), ejecutándose mediante la librería `mlx-embeddings`.

El modelo empaqueta una versión cuantizada de un transformer tipo BERT en un repositorio de aproximadamente 0,3 GB (273 MB según la model card). No es un modelo generativo: produce vectores de representación (embeddings) normalizados a partir del token CLS, pensados para indexar y recuperar pasajes por significado. Es relevante ahora porque permite llevar un modelo de embeddings de referencia en recuperación de información a portátiles y equipos Mac sin GPU dedicada, con una pérdida de calidad mínima frente al original.

La conversión no está afiliada a los autores originales y se distribuye bajo licencia MIT, la misma que el modelo base. La documentación del autor indica que solo se ha medido en inglés y que la evaluación se hizo sobre corpus muestreados, por lo que sus cifras no son comparables con tablas de ranking públicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), modelo base `BAAI/bge-large-en` |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado indicado en el ejemplo de uso) |
| Tipos de cuantizacion | 6 bits en formato MLX; existe una variante hermana de 8 bits (`Tiendat88/bge-large-en-mlx-8bit`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `mlx`, repositorio de 0,3 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base `BAAI/bge-large-en`, un encoder transformer tipo BERT orientado a generar embeddings de frases y pasajes. Esta versión concreta no ha sido reentrenada: es una cuantización a 6 bits del modelo original, realizada por un tercero y publicada en formato MLX para su ejecución en Apple silicon.

Los detalles de entrenamiento del modelo original (número de tokens, composición del corpus, uso de datos de pares y ajuste fino contrastivo) no se reproducen en esta model card; el autor remite explícitamente a la ficha de `BAAI/bge-large-en` para esa información. La innovación técnica de esta versión es exclusivamente la cuantización a 6 bits en MLX, que reduce el tamaño de 1,34 GB (original) a 273 MB. La model card advierte de un detalle de implementación importante: el modelo utiliza el vector del primer token (CLS), no `text_embeds` de la librería, porque este último aplica mean-pooling sobre una arquitectura que no lo espera.

## Capacidades

- Generación de embeddings de frases y pasajes en inglés para similitud semántica y recuperación de información.
- Búsqueda semántica de pasajes mediante similitud coseno entre consultas y documentos.
- Recuperación densa (dense retrieval) con consultas prefijadas según la convención de BGE ("Represent this sentence for searching relevant passages: ").
- Normalización L2 de los vectores de salida, tal como se muestra en el ejemplo de uso.
- Ejecución en Apple silicon mediante `mlx-embeddings`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes ni capacidades multilingües más allá del inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica local en Mac: indexar documentación o notas personales y recuperar pasajes por significado usando similitud coseno sobre los embeddings CLS normalizados, aprovechando que el modelo cabe en 273 MB y se ejecuta en Apple silicon.
- Recuperación aumentada (RAG) en aplicaciones de escritorio: generar embeddings de chunks de hasta 512 tokens para alimentar un almacén vectorial local y recuperar contexto relevante antes de pasarlo a un modelo generativo.
- Deduplicación y agrupación de textos: calcular la similitud entre frases o documentos para detectar duplicados, agrupar tickets de soporte o clasificar consultas por cercanía semántica.
- Motor de búsqueda de preguntas frecuentes: comparar la consulta del usuario con una base de preguntas y respuestas precalculadas, devolviendo la entrada más cercana en el espacio de embeddings.
- Filtrado de candidatos en pipelines de anotación: ordenar pasajes candidatos por relevancia semántica antes de una revisión manual, reduciendo el volumen a revisar.
- Evaluación de calidad de recuperación en prototipos: reproducir las métricas nDCG@10 del autor sobre XQuAD en y SciFact con corpus propios para comparar configuraciones de indexado.
- Clasificación zero-shot mediante prototipos: construir embeddings de etiquetas descriptivas y asignar cada texto a la etiqueta con mayor similitud coseno, sin entrenamiento adicional.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor. La propia ficha advierte de que los corpus están muestreados (XQuAD en: 600 consultas sobre 240 documentos; SciFact: 300 consultas sobre 2.000 documentos de un total de 5.183), que los textos se truncan a 512 tokens y que solo se midió en inglés, por lo que los resultados no son comparables con tablas de ranking públicas.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| BAAI/bge-large-en (original) | 1,34 GB | 96,9 | 80,3 | – |
| Tiendat88/bge-large-en-mlx-8bit | 356 MB | 96,9 | 80,3 | 1,0000 |
| Tiendat88/bge-large-en-mlx-6bit | 273 MB | 96,9 | 80,5 | 0,9994 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB (273 MB según la model card), de modo que la huella de pesos es inferior a 300 MB en formato MLX de 6 bits.
- VRAM/unified memory estimada: no disponible de forma oficial; por el tamaño del repositorio, el modelo cabe holgadamente en la memoria unificada de cualquier Mac con Apple silicon.
- GPU recomendadas: chips de Apple (Apple silicon) con soporte de MLX; no hay datos de rendimiento publicados para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en equipos con Apple silicon; no se proporcionan cifras para GPU de consumo NVIDIA porque el formato MLX está orientado a Apple.
- Opciones de despliegue: `mlx-embeddings` (librería indicada por el autor); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (nDCG@10, según autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-large-en-mlx-6bit | No disponible (base tipo BERT large) | 512 tokens | XQuAD en 96,9 / SciFact 80,5 | MIT | Hugging Face, formato MLX |
| BAAI/bge-large-en (original) | No disponible (modelo large) | 512 tokens | XQuAD en 96,9 / SciFact 80,3 | MIT | Hugging Face |
| Tiendat88/bge-large-en-mlx-8bit | No disponible | 512 tokens | XQuAD en 96,9 / SciFact 80,3 | MIT | Hugging Face, formato MLX |
| Otros modelos de embeddings comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las tres variantes documentadas por el autor de la cuantización; no se dispone de datos de otros modelos de embeddings de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card indica explícitamente que únicamente se midió en inglés y el campo de idioma del repositorio es `en`.
- Ventana de contexto limitada a 512 tokens: el ejemplo de uso trunca a esa longitud, por lo que documentos más largos deben trocearse.
- Alucinación: al ser un modelo de embeddings, no genera texto; el riesgo relevante es la recuperación de pasajes semánticamente cercanos pero incorrectos, no la invención de contenido.
- Sesgos: no se documentan sesgos concretos en la información disponible; los sesgos del modelo base deben consultarse en la ficha de `BAAI/bge-large-en`.
- Restricciones de licencia: MIT, sin restricciones de uso comercial conocidas, pero la model card remite a la ficha del modelo original para los términos completos.
- Conversión comunitaria no afiliada a los autores originales: conviene verificar la integridad de los pesos antes de usarla en producción.
- Detalle de implementación crítico: debe usarse el vector del token CLS, no `text_embeds` de la librería, que aplica mean-pooling y degradaría la calidad.
- Los resultados de benchmarks proceden de corpus muestreados y no son comparables con tablas de ranking públicas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria extendida.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/bge-large-en-mlx-6bit
- Modelo base original: https://huggingface.co/BAAI/bge-large-en
- Variante de 8 bits: https://huggingface.co/Tiendat88/bge-large-en-mlx-8bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
