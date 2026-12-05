# NeuML/atto-1m-4096d-embeddings

## Resumen

Atto 1m 4096d embeddings es un modelo de representación de frases (sentence embeddings) desarrollado por NeuML, perteneciente a la familia Atto de modelos contextuales compactos diseñados para el aprendizaje de representaciones lingüísticas con eficiencia de parámetros. Se trata de un fine-tuning con sentence-transformers del modelo base NeuML/atto-1m-4096d, orientado a tareas de similitud semántica, búsqueda semántica y recuperación aumentada por generación (RAG).

El modelo resuelve el problema de generar embeddings de alta dimensionalidad (4096 dimensiones) con un coste computacional y de almacenamiento muy reducido: apenas 1,59 millones de parámetros totales. Esto lo hace especialmente atractivo para entornos con recursos limitados, despliegues en CPU o escenarios donde se necesita indexar grandes volúmenes de documentos sin incurrir en los costes de modelos densos de cientos de millones de parámetros.

Su relevancia radica en la relación entre rendimiento y tamaño: con un vocabulario de 4K tokens y 4096 dimensiones de salida, alcanza puntuaciones medias de ndcg@10 de 0,4561 en el subconjunto de BEIR evaluado, superando a alternativas de tamaño similar y acercándose a modelos mucho más grandes. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AttoModel (transformer contextual compacto) con capa de pooling max |
| Parametros totales | 1.590.912 (aproximadamente 1,59 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp16 durante entrenamiento) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embeddings | 4096 |
| Vocabulario | 4K tokens |
| Pooling | max, con include_prompt=True |
| Prompts | query: / document: |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura SentenceTransformer compuesta por dos módulos: un transformer de extracción de características (AttoModel) que produce el last_hidden_state, y una capa de pooling de tipo max que proyecta a un vector de 4096 dimensiones. El vocabulario es de 4K tokens, deliberadamente reducido para minimizar el tamaño del modelo y el coste de tokenización. La arquitectura Atto está pensada para el aprendizaje de representaciones con eficiencia de parámetros, priorizando la dimensionalidad de salida sobre el número de parámetros internos.

El entrenamiento se realizó con sentence-transformers durante 25 épocas, con un batch size de 128 por dispositivo, learning rate de 0,003, weight decay de 0,01, 1000 pasos de warmup y precisión fp16. Se emplearon prompts diferenciados para consultas (`query: `) y documentos (`document: `), lo que permite optimizar la asimetría entre la representación de la consulta y la del documento en tareas de recuperación. No se dispone de información sobre la composición exacta del dataset de entrenamiento ni sobre el número de tokens utilizados.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda semántica.
- Extracción de características (feature-extraction) a partir de texto en inglés.
- Recuperación de información densa (dense retrieval) para pipelines de RAG.
- Indexación de documentos en bases de datos vectoriales mediante txtai.
- Integración con sentence-transformers para codificación por lotes.
- Soporte de prompts asimétricos query/document para mejorar la recuperación.
- No soporta tool calling, agentes, visión, audio ni generación de texto.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica en corpus documentales: el modelo permite indexar documentos y ejecutar consultas en lenguaje natural, devolviendo los pasajes más relevantes gracias a sus embeddings de 4096 dimensiones y su pooling max, con un coste de almacenamiento muy bajo por vector.
- Recuperación aumentada por generación (RAG): se puede usar como recuperador en pipelines RAG, alimentando a un LLM generador con los documentos más relevantes recuperados por similitud semántica, gracias a su integración nativa con txtai.
- Deduplicación y clustering de textos: los embeddings permiten agrupar documentos o frases similares mediante distancia coseno, útil para limpieza de datasets o organización de contenidos.
- Sistemas de recomendación de contenido: al codificar ítems y perfiles de usuario en el mismo espacio vectorial, se pueden generar recomendaciones por similitud semántica con un modelo de apenas 1,59 M de parámetros.
- Clasificación de textos por similitud: comparar la representación de un texto con representaciones de referencia de cada categoría permite clasificar sin entrenar un clasificador dedicado.
- Despliegue en entornos con recursos limitados: al caber en CPU y ocupar menos de 1 GB en disco, es adecuado para edge computing, funciones serverless o contenedores ligeros donde modelos de 100 M o más parámetros no son viables.
- Moderación de contenido o filtrado por similitud: comparar mensajes entrantes con un conjunto de ejemplos de referencia para detectar contenido similar a patrones conocidos.

## Benchmarks y rendimiento

Resultados de ndcg@10 en el subconjunto de BEIR (ArguAna, NFCorpus, SciFact) según la model card:

| Modelo | Parametros | Dimensiones | Vocab | ArguAna | NFCorpus | SciFact | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| atto-36k-384d | 36K | 384 | 1K | 0,3249 | 0,2286 | 0,4920 | 0,3485 |
| atto-50k-768d | 50K | 768 | 1K | 0,3264 | 0,2430 | 0,5334 | 0,3676 |
| atto-90k-2048d | 90K | 2048 | 1K | 0,4021 | 0,2676 | 0,6074 | 0,4257 |
| bert-hash-femto | 243K | 128 | 30K | 0,1964 | 0,1402 | 0,2830 | 0,2065 |
| bert-hash-pico | 442K | 128 | 30K | 0,2853 | 0,2075 | 0,3912 | 0,2947 |
| bert-hash-nano | 953K | 128 | 30K | 0,3828 | 0,2562 | 0,5032 | 0,3807 |
| atto-1m-2048d | 1M | 2048 | 4K | 0,4189 | 0,2941 | 0,6229 | 0,4453 |
| **atto-1m-4096d** | **1M** | **4096** | **4K** | **0,4223** | **0,3044** | **0,6417** | **0,4561** |
| atto-2m-8192d | 2M | 8192 | 4K | 0,4343 | 0,3125 | 0,6653 | 0,4707 |
| atto-14m-384d | 14M | 384 | 30K | 0,4874 | 0,3329 | 0,6472 | 0,4892 |
| atto-17m-8192d | 17M | 8192 | 30K | 0,4963 | 0,3455 | 0,6909 | 0,5109 |
| all-MiniLM-L6-v2 | 23M | 384 | 30K | 0,4789 | 0,3089 | 0,6527 | 0,4802 |
| atto-25m-384d | 25M | 384 | 30K | 0,4879 | 0,3426 | 0,6600 | 0,4968 |
| atto-28m-8192d | 28M | 8192 | 30K | 0,5111 | 0,3461 | 0,6843 | 0,5138 |
| DenseOn | 110M | 768 | 50K | 0,5408 | 0,3915 | 0,7591 | 0,5638 |

El modelo evaluado obtiene una media de 0,4561, superando a atto-1m-2048d (0,4453) y a los modelos bert-hash, pero por debajo de all-MiniLM-L6-v2 (0,4802) y de las variantes atto de mayor tamaño con vocabulario de 30K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB incluso en fp32; en fp16 alrededor de 3,2 MB solo para pesos (1,59 M de parámetros), más overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere GPU dedicada. Funciona correctamente en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: sentence-transformers, txtai, Hugging Face Transformers con trust_remote_code=True (requiere código personalizado por la arquitectura AttoModel), y potencialmente ONNX si se exporta.
- Latencia y throughput: no se han publicado datos específicos; dado el tamaño, se espera un throughput muy alto y latencia de milisegundos en CPU para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Media BEIR (ndcg@10) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| **atto-1m-4096d** | 1,59M | 4096 | no disponible | 0,4561 | Apache 2.0 | Hugging Face |
| atto-2m-8192d | 2M | 8192 | no disponible | 0,4707 | Apache 2.0 | Hugging Face |
| all-MiniLM-L6-v2 | 23M | 384 | 256 tokens (aprox.) | 0,4802 | Apache 2.0 | Hugging Face |
| atto-28m-8192d | 28M | 8192 | no disponible | 0,5138 | Apache 2.0 | Hugging Face |
| DenseOn | 110M | 768 | no disponible | 0,5638 | no disponible | Hugging Face |

El modelo destaca por ofrecer un rendimiento competitivo con un tamaño dos órdenes de magnitud menor que all-MiniLM-L6-v2, aunque este último sigue siendo superior en la media de BEIR. Frente a atto-2m-8192d, el modelo evaluado es ligeramente inferior en rendimiento pero más compacto. DenseOn, con 110 M de parámetros, supera claramente a todos los Atto en las métricas reportadas.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas, por lo que su uso en castellano u otras lenguas producirá representaciones de baja calidad.
- Vocabulario muy reducido (4K tokens), lo que puede degradar la tokenización de términos poco frecuentes, nombres propios, jerga técnica o palabras fuera del vocabulario.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero sí puede producir similitudes engañosas en dominios alejados de los datos de entrenamiento.
- No se dispone de información sobre la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos potenciales.
- La longitud máxima de contexto no está documentada; se desconoce si trunca secuencias largas.
- Requiere `trust_remote_code=True` para cargarse, ya que la arquitectura AttoModel es código personalizado; esto implica ejecutar código del autor del modelo.
- El rendimiento en BEIR es inferior al de modelos más grandes como DenseOn o all-MiniLM-L6-v2, por lo que en aplicaciones de alta exigencia puede no ser suficiente.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las dependencias de código personalizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuML/atto-1m-4096d-embeddings
- Modelo base: https://huggingface.co/NeuML/atto-1m-4096d
- Artículo "Introducing Atto": https://hf.co/blog/neuml/introducing-atto
- Repositorio txtai: https://github.com/neuml/txtai
- Script de benchmarks de txtai: https://github.com/neuml/txtai/blob/master/examples/benchmarks.py
- all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- DenseOn: https://huggingface.co/lightonai/denseon
- Variante atto-1m-2048d: https://hf.co/neuml/atto-1m-2048d-embeddings
- Variante atto-2m-8192d: https://hf.co/neuml/atto-2m-8192d-embeddings
- Variante atto-28m-8192d: https://hf.co/neuml/atto-28m-8192d-embeddings
