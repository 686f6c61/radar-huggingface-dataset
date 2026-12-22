# Releneo/tinyEM-text

## Resumen

tinyEM-text es un modelo de embeddings de texto en ingles desarrollado por Releneo, disenado para generar representaciones vectoriales densas de hasta 1.024 tokens de entrada. Con 9,8 millones de parametros y un fichero de pesos de 39,5 MB en float32, el modelo produce vectores unitarios de 256 dimensiones y esta pensado para busqueda semantica, RAG, clustering, clasificacion y similitud de texto en entornos con recursos limitados, incluyendo portatiles y dispositivos edge.

Su relevancia radica en la relacion rendimiento-tamano: segun la documentacion del autor, alcanza una media de 64,69 en las 41 tareas de MTEB (eng, v2), lo que lo situa como el mejor modelo zero-shot por debajo de 50 millones de parametros en el momento del lanzamiento, superando a alternativas entre 3 y 34 veces mas grandes como bge-small-en-v1.5, e5-large-v2 o all-MiniLM-L6-v2. Es sucesor de Releneo/TinyEM-preview (8,9M de parametros, 62,1 de media).

El modelo se distribuye bajo licencia MIT, con libreria sentence-transformers y codigo personalizado (`trust_remote_code`), y soporta cinco modos de tarea en un unico juego de pesos: query, document, similarity, classification y clustering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla el tipo de transformer; usa atencion de producto escalar escalado en PyTorch) |
| Parametros totales | 9.878.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 39,5 MB en float32) |
| Dimension del embedding | 256 |
| Pipeline | sentence-similarity / feature-extraction |
| Libreria | sentence-transformers (con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de transformer, numero de capas, dimension oculta ni mecanismo de pooling exacto). La model card unicamente indica que emplea atencion de producto escalar escalado en PyTorch en precision float32 y que el pooler devuelve vectores de 256 dimensiones via `pooler_output`. El modelo expone cinco modos de tarea (`query`, `document`, `similarity`, `classification`, `clustering`) seleccionables mediante el parametro `task`, lo que sugiere cabeceras o proyecciones especificas por tarea dentro del mismo fichero de pesos.

No se han publicado en la informacion proporcionada datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas mas alla de la mencion a un diseno orientado a edge y on-device. El modelo es sucesor de TinyEM-preview (8,9M de parametros, 62,1 de media en MTEB eng v2) y mejora esa cifra en 2,6 puntos manteniendose por debajo de 10M de parametros.

## Capacidades

- Generacion de embeddings de texto en ingles de hasta 1.024 tokens de entrada, con salida de vectores unitarios de 256 dimensiones.
- Cinco modos de tarea integrados: `query` y `document` para recuperacion asimetrica, `similarity` para similitud semantica, `classification` para alimentar clasificadores y `clustering` para agrupar por tema.
- Busqueda semantica y recuperacion de informacion (retrieval) mediante `encode_query` y `encode_document`.
- Soporte para RAG (retrieval-augmented generation) como componente de indexacion y recuperacion.
- Clasificacion de texto por similitud o como extractor de caracteristicas para modelos posteriores.
- Clustering de textos por tema.
- Ejecucion en edge y on-device: el modelo esta disenado para funcionar en portatiles y dispositivos con recursos limitados.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni capacidades de agente: es exclusivamente un modelo de embeddings.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en aplicaciones locales: el modelo indexa documentos en ingles de hasta 1.024 tokens y responde consultas mediante `encode_query`/`encode_document`; su tamano de 39,5 MB permite ejecutarlo en un portatil sin GPU dedicada y con indices vectoriales de 256 dimensiones que ocupan un tercio de lo que ocuparia un indice de 768 dimensiones.
- RAG en dispositivos edge: como recuperador en pipelines de generacion aumentada, el modelo permite seleccionar fragmentos relevantes de una base documental local antes de invocar a un LLM, con un coste de memoria minimo y sin llamadas a API externas.
- Clasificacion de textos en produccion: usando el modo `classification`, los embeddings de 256 dimensiones alimentan un clasificador ligero (regresion logistica, SVM) para tareas como analisis de sentimiento o enrutado de tickets; la model card muestra un ejemplo con resenas de productos.
- Agrupacion y exploracion de corpus: con el modo `clustering`, el modelo agrupa grandes volumenes de documentos o resenas por tema, util para analisis exploratorio de datos en entornos con poca memoria.
- Deduplicacion y similitud de documentos: el modo `similarity` permite detectar duplicados o medir similitud entre pares de textos, con un rendimiento de 82,6 en la familia STS de MTEB.
- Sistemas de recomendacion basados en contenido: los embeddings de descripciones de productos o articulos permiten calcular similitud entre items para recomendaciones en tiempo real sobre CPU.
- Filtrado y preprocesado en pipelines de datos: al procesar unas 14.300 frases cortas por segundo en GPU Apple M4 Max y unas 5.500 en CPU, el modelo puede etiquetar o agrupar grandes lotes de texto en fases de preparacion de datos.

## Benchmarks y rendimiento

Resultados en MTEB (eng, v2), 41 tareas, segun la model card del autor (mayor es mejor):

| Modelo | Parametros | Media tareas (MoT) | Media familias (MoF) | Elo (BT) |
|---|---:|---:|---:|---:|
| Qwen3-Embedding-0.6B | 596M | 70,5 | 64,7 | 1335 |
| embeddinggemma-300m | 308M | 69,7 | 65,1 | 1294 |
| mxbai-embed-large-v1 | 335M | 66,3 | 62,0 | 1207 |
| bge-large-en-v1.5 | 335M | 65,9 | 61,9 | 1156 |
| bge-base-en-v1.5 | 109M | 65,1 | 60,8 | 1102 |
| tinyEM-text | 9,9M | 64,7 | 60,1 | 1074 |
| bge-small-en-v1.5 | 33M | 64,3 | 59,9 | 1043 |
| mdbr-leaf-mt | 23M | 64,0 | 60,0 | 1066 |
| e5-large-v2 | 335M | 62,8 | 59,4 | 993 |
| e5-base-v2 | 109M | 62,7 | 59,4 | 972 |
| e5-small-v2 | 33M | 61,3 | 58,2 | 894 |
| all-MiniLM-L6-v2 | 23M | 59,0 | 55,9 | 869 |
| potion-base-32M | 32M | 54,6 | 52,1 | 694 |
| potion-base-8M | 8,0M | 53,3 | 51,1 | 631 |

Desglose por familia de tareas (MTEB eng v2):

| Familia | Tareas | tinyEM-text (9,9M) | bge-small-en-v1.5 (33M) | all-MiniLM-L6-v2 (23M) |
|---|---:|---:|---:|---:|
| Classification | 8 | 80,9 | 76,6 | 69,3 |
| Clustering | 8 | 50,2 | 47,0 | 44,9 |
| Pair classification | 3 | 83,3 | 84,9 | 82,4 |
| Reranking | 2 | 45,8 | 46,9 | 47,1 |
| Retrieval | 10 | 49,0 | 53,9 | 42,9 |
| Similarity (STS) | 9 | 82,6 | 81,3 | 78,9 |
| Summarisation | 1 | 29,1 | 28,9 | 26,0 |

Ademas, la model card indica que, en las 36 tareas de MTEB (eng, v2) con puntuaciones publicas de OpenAI, tinyEM-text obtiene una media de 64,2 frente a 63,9 de `openai/text-embedding-3-small`, gana en 21 de 36 tareas y queda a 3 puntos de Elo (1074 frente a 1077), con vectores de 256 dimensiones frente a 1.536. El Elo se calcula con la formula oficial de MTEB sobre los 373 modelos activos en el leaderboard a 17 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra explicita; con 9,9M de parametros en float32 el fichero de pesos ocupa 39,5 MB, por lo que el modelo cabe holgadamente en cualquier GPU consumer y en memoria de CPU.
- GPU recomendadas: no se especifican modelos concretos; la model card cita mediciones en una GPU Apple M4 Max (aproximadamente 14.300 frases cortas por segundo) y en su CPU (aproximadamente 5.500 frases cortas por segundo), ambas con atencion de producto escalar escalado en float32.
- Cabe en cualquier GPU consumer: si, dado su tamano de 39,5 MB en float32; no se detallan modelos especificos (RTX 4090, etc.) en la informacion disponible.
- Opciones de despliegue: sentence-transformers (via `SentenceTransformer` con `trust_remote_code=True`) y transformers (`AutoModel` / `AutoTokenizer` con `trust_remote_code=True`). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput: aproximadamente 14.300 frases cortas por segundo en GPU Apple M4 Max y 5.500 en CPU, con atencion de producto escalar escalado en PyTorch float32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB eng v2 (MoT) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| tinyEM-text | 9,9M | 1.024 tokens | 64,7 | MIT | Hugging Face |
| bge-small-en-v1.5 | 33M | 512 tokens | 64,3 | no disponible en la informacion | Hugging Face |
| all-MiniLM-L6-v2 | 23M | 256 tokens (por defecto) | 59,0 | no disponible en la informacion | Hugging Face |
| e5-small-v2 | 33M | 512 tokens | 61,3 | no disponible en la informacion | Hugging Face |

Frente a estas alternativas, tinyEM-text combina el mayor contexto (1.024 tokens, el doble que bge-small-en-v1.5 y e5-small-v2 y cuatro veces el valor por defecto de all-MiniLM-L6-v2) con el menor numero de parametros y la mejor media en MTEB (eng, v2) entre los modelos de su rango. En retrieval, sin embargo, bge-small-en-v1.5 obtiene 53,9 frente a 49,0 de tinyEM-text, y en reranking all-MiniLM-L6-v2 obtiene 47,1 frente a 45,8.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Es un modelo de embeddings, no de generacion: no puede responder preguntas, razonar ni ejecutar herramientas por si mismo.
- En la familia de retrieval obtiene 49,0 frente a 53,9 de bge-small-en-v1.5, por lo que para cargas de recuperacion pura puede ser preferible una alternativa mayor.
- En reranking (45,8) y pair classification (83,3) queda ligeramente por detras de bge-small-en-v1.5 y all-MiniLM-L6-v2.
- La model card no detalla sesgos conocidos, datos de entrenamiento ni riesgos de alucinacion; al tratarse de un modelo de embeddings, el riesgo de alucinacion se traslada al sistema que consuma los vectores (por ejemplo, un LLM en un pipeline RAG).
- Requiere `trust_remote_code=True` tanto en sentence-transformers como en transformers, lo que implica ejecutar codigo personalizado del autor; conviene auditar dicho codigo antes de desplegarlo en produccion.
- La longitud de contexto esta limitada a 1.024 tokens; textos mas largos deben truncarse o dividirse en fragmentos.
- No se documentan variantes cuantizadas ni formatos GGUF, por lo que el despliegue en runtimes ligeros fuera de PyTorch no esta soportado de forma oficial.
- La licencia MIT permite uso comercial, pero no se han publicado datos sobre la procedencia de los datos de entrenamiento que permitan evaluar riesgos de sesgo o cumplimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Releneo/tinyEM-text
- Modelo predecesor (TinyEM-preview): https://huggingface.co/Releneo/TinyEM-preview
- Leaderboard MTEB (eng, v2): no disponible en la informacion proporcionada
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada
