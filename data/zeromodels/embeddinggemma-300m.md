# zeromodels/embeddinggemma-300m

## Resumen
`zeromodels/embeddinggemma-300m` es una conversión a Keras 3 del modelo de embeddings `google/embeddinggemma-300m`, orientada a la librería ZeroModels. No es un modelo nuevo ni un reentrenamiento: reproduce la receta de embeddings del checkpoint original (backbone `gemma3_text`, pooling mean, proyección densa y normalización L2) para poder ejecutarlo íntegramente en Keras 3 con backend Torch. Genera vectores de 768 dimensiones con similitud coseno como función de scoring.

El modelo resuelve tareas de similitud semántica y recuperación de información multilingüe (document search, question answering, fact checking, code retrieval, clasificación y clustering) mediante prefijos de tarea que el usuario debe anteponer manualmente a cada texto. Su relevancia práctica radica en que permite integrar un encoder de calidad en stacks basados en Keras sin depender de PyTorch directamente, manteniendo la paridad de embeddings con el checkpoint de Google.

Al tratarse de una conversión con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto experimental de la colección ZeroModels, no un modelo con validación comunitaria extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con backbone `gemma3_text` |
| Parametros totales | 300M (según el nombre del checkpoint base; no se detalla desglose) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud máxima de entrada) |
| Tipos de cuantizacion | No disponible (carga en float32; soporta `load_dtype="bfloat16"`) |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Gemma |
| Formato de pesos | Pesos Keras 3 (repo de 1.3 GB); no se indica GGUF ni safetensors |
| Dimension de embedding | 768 |
| Pooling | Mean |
| Proyeccion densa | Dos capas lineales (768 → 3072 → 768) |
| Normalizacion | L2 (embeddings unitarios) |
| Funcion de scoring | Similitud coseno |
| Checkpoint original | `google/embeddinggemma-300m` (revisión `57c266a740f537b4dc058e1b0cda161fd15afa75`) |

## Arquitectura y entrenamiento
La arquitectura es un encoder transformer derivado de `gemma3_text` con pooling por media sobre las representaciones de token, seguido de una proyección densa de dos capas (768 → 3072 → 768) y normalización L2. La salida son vectores de 768 dimensiones listos para compararse por similitud coseno. La longitud máxima de entrada es de 2048 tokens, y el tokenizador del mismo repositorio preserva esa truncación.

No se ha realizado ningún entrenamiento nuevo en esta conversión: el autor indica explícitamente que se preserva la receta de embeddings del modelo fuente y que no se introduce un run de entrenamiento adicional. Por tanto, los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) corresponden al checkpoint original de Google y no están detallados en la información disponible. La innovación técnica de esta ficha es de implementación: portar el modelo a Keras 3 con paridad de embeddings verificada en el backend Torch (no se reclama paridad en otros backends).

## Capacidades
- Generación de embeddings de texto de 768 dimensiones con normalización L2 y scoring por similitud coseno.
- Recuperación semántica y búsqueda documental mediante prefijos de tarea (`task: search result | query: ` para consultas y `title: <titulo> | text: ` para documentos).
- Question answering sobre corpus (prefijo `task: question answering | query: `).
- Fact checking y verificación de afirmaciones (`task: fact checking | query: `).
- Búsqueda de código (`task: code retrieval | query: `).
- Clasificación de textos por similitud a etiquetas o prototipos (`task: classification | query: `).
- Clustering de documentos o frases (`task: clustering | query: `).
- Similitud entre frases (`task: sentence similarity | query: `).
- Soporte multilingüe según la etiqueta `multilingual` del modelo base.
- Reducción de dimensionalidad truncando los primeros 512, 256 o 128 componentes y renormalizando L2.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso
- Búsqueda semántica en base documental: indexar documentos con el prefijo `title: <titulo> | text: ` y consultar con `task: search result | query: `; la similitud coseno sobre vectores de 768 dimensiones permite recuperar pasajes relevantes sin coincidencia léxica.
- Sistema de preguntas y respuestas sobre corpus (RAG): usar el prefijo `task: question answering | query: ` para la pregunta y el prefijo de documento para los fragmentos, aprovechando la ventana de 2048 tokens para chunks de contexto amplios.
- Deduplicación y clustering de noticias o tickets: agrupar textos por similitud coseno con el prefijo `task: clustering | query: `, útil para detectar duplicados en pipelines de ingesta.
- Moderación y clasificación zero-shot: comparar cada texto contra descripciones de categorías usando `task: classification | query: ` y asignar la etiqueta con mayor similitud.
- Búsqueda de código en repositorios internos: indexar funciones y docstrings con `task: code retrieval | query: ` para localizar implementaciones por descripción en lenguaje natural.
- Verificación de afirmaciones en pipelines editoriales: contrastar una afirmación contra un corpus de hechos con `task: fact checking | query: ` y revisar los pasajes con mayor similitud.
- Integración en stacks Keras: al cargarse como `ZMSentenceTransformer` con backend Torch, puede embeberse en servicios ya escritos en Keras 3 sin añadir una dependencia de PyTorch directa en la capa de aplicación.
- Reducción de coste de almacenamiento vectorial: truncar a 256 o 128 dimensiones y renormalizar para bases vectoriales con presupuesto de memoria ajustado, a costa de cierta pérdida de precisión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas (MTEB, MMLU ni similares); solo indica que se verificó la paridad de embeddings con el checkpoint original en el backend Torch.

## Requisitos de hardware
- VRAM estimada en float32: aproximadamente 1,2 GB para los pesos de 300M parámetros, más activaciones; el repo ocupa 1,3 GB.
- VRAM estimada en bfloat16: aproximadamente 0,6 GB para los pesos, más activaciones.
- No usar float16: la model card advierte de desbordamiento de activaciones que produce NaN o embeddings degradados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en float32; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas. Cabe en GPU de consumo.
- Despliegue: la librería `zeromodels` con Keras 3 y backend Torch es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF ni safetensors estándar, esas rutas no están soportadas según la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zeromodels/embeddinggemma-300m` | 300M | 2048 tokens | 768 | Gemma | Keras 3 (ZeroModels), 0 descargas |
| `google/embeddinggemma-300m` | 300M | 2048 tokens | 768 | Gemma | Checkpoint original en HF |
| `zeromodels/embeddinggemma-2` | No disponible | No disponible | No disponible | Gemma | Conversión ZeroModels (Gemma 4, solo texto) |
| `zeromodels/all-MiniLM-L6-v2` | No disponible | No disponible | No disponible | No disponible | Conversión ZeroModels (BERT, mean + normalize) |

La comparación más directa es con el checkpoint original de Google: misma arquitectura, mismos parámetros, mismo contexto y misma dimensión de embedding; la diferencia es el formato (Keras 3 frente a PyTorch/safetensors) y que la conversión no añade entrenamiento. Frente a los otros encoders de la colección ZeroModels, `embeddinggemma-300m` es el de mayor tamaño y el único con backbone Gemma 3 y proyección densa de dos capas.

## Limitaciones y advertencias
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso.
- Requiere prefijos de tarea obligatorios; `encode()` no los añade automáticamente, y omitirlos degrada la calidad de los embeddings.
- La paridad de embeddings solo se verificó en el backend Torch de Keras 3; no se reclama paridad en otros backends.
- float16 provoca NaN o embeddings degradados por desbordamiento de activaciones; usar float32 o bfloat16.
- La longitud máxima de entrada es de 2048 tokens; textos más largos se truncan.
- Licencia Gemma: existen restricciones de uso comercial y obligaciones de atribución según los términos de la licencia de Google; deben revisarse antes de producción.
- Riesgo de sesgo y alucinación propio del modelo base: no se documentan evaluaciones de sesgo en esta conversión.
- Artefacto con 0 descargas y 0 likes: sin validación comunitaria ni benchmarks publicados en esta ficha.
- El modelo base es de Google; cualquier uso debe cumplir también los términos del checkpoint original.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/zeromodels/embeddinggemma-300m
- Checkpoint original: https://huggingface.co/google/embeddinggemma-300m
- Revisión del checkpoint original: https://huggingface.co/google/embeddinggemma-300m/tree/57c266a740f537b4dc058e1b0cda161fd15afa75
- Repositorio ZeroModels en GitHub: https://github.com/IMvision12/ZeroModels
- Documentación de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
- Variante `embeddinggemma-2`: https://huggingface.co/zeromodels/embeddinggemma-2
