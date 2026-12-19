# papr-ai/papr-embed-code-1-4b

## Resumen

papr-embed-code-1-4b es un modelo de embeddings de texto de código abierto desarrollado por papr-ai, afinado específicamente para recuperación de código (code retrieval). Se trata de un fine-tune de Qwen/Qwen3-Embedding-4B, un transformer denso de 4.021.774.336 parámetros que produce un vector de dimensión 2560 por cada entrada, con una longitud máxima de secuencia de 8192 tokens. La librería de referencia es sentence-transformers y la licencia es Apache 2.0.

El modelo resuelve el problema de recuperar fragmentos de código relevantes a partir de consultas en lenguaje natural, búsquedas código-a-código y consultas SQL. Su relevancia actual radica en que ofrece un rendimiento fuerte en tareas CoIR (media de 80,13 nDCG@10 en 10 tareas) manteniendo pesos abiertos y un tamaño (4B) que cabe en una GPU de 80 GB en precisión fp32, lo que facilita su despliegue en pipelines de búsqueda semántica sobre repositorios.

Es importante señalar que no es una mejora generalista: en recuperación de texto no-código rinde igual o peor que el modelo base Qwen3-Embedding-4B, con una caída notable en TREC-COVID (-5,96 puntos). Está pensado para cargas de trabajo centradas en código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (fine-tune de Qwen/Qwen3-Embedding-4B) |
| Parametros totales | 4.021.774.336 (4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible (referencia en fp32; se menciona que fp16 cuesta ~0,8 puntos) |
| Idiomas soportados | Inglés y código; no evaluado en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 2560 |
| Pooling / normalizacion | last-token, L2 |
| Libreria | sentence-transformers |
| Tamano del repo | 16,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen/Qwen3-Embedding-4B, con 4B parámetros y una dimensión de embedding de 2560. Utiliza pooling de last-token con normalización L2 y admite secuencias de hasta 8192 tokens. La inferencia de referencia se ejecuta en fp32.

El fine-tuning se realizó sobre datos de recuperación de código. Según la model card, no se utilizó ningún split de test en el entrenamiento: solo splits de train. El modelo vio los splits de train de 8 de las 10 tareas CoIR (CodeFeedback-ST y CodeTransOcean-Contest nunca se entrenaron), además del split de train de SciFact. Esto implica que los resultados de CoIR son mayoritariamente in-domain y no zero-shot. La model card declara estos datos como training data en los metadatos de MTEB. No se detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO; esa información no está disponible.

## Capacidades

- Generación de embeddings densos de texto y código (feature-extraction, sentence-similarity).
- Recuperación de código: lenguaje natural a código, código a código y SQL.
- Soporte de instrucciones en la consulta con el formato `Instruct: {instruction}\nQuery:{query}`; los documentos se embeben sin prefijo.
- Uso con `prompt_name="code_query"` en sentence-transformers para búsqueda sobre repositorios.
- Normalización L2 de embeddings para similitud coseno.
- Contexto de hasta 8192 tokens.
- Capacidad multilingüe: no disponible (solo inglés y código, no evaluado en otros idiomas).
- Tool calling / function calling: no disponible (es un modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Búsqueda semántica sobre repositorios de código: indexar los ficheros fuente sin prefijo y consultar con `model.encode(questions, prompt_name="code_query", normalize_embeddings=True)` para localizar funciones o fragmentos relevantes. Adecuado por su rendimiento en CodeSearchNet (89,84 nDCG@10 en CoIR) y su contexto de 8192 tokens.
- Asistentes de desarrollo con contexto de código: integrar el modelo en un hook local o servidor MCP de solo lectura (como Papr Code Context) para recuperar el código más relevante ante una pregunta del desarrollador, usando un índice separado por modelo y revisión.
- Recuperación texto-a-SQL: dado un esquema y una pregunta en lenguaje natural, recuperar consultas SQL relacionadas. El modelo obtiene 72,27 nDCG@10 en SyntheticText2SQL, aunque la model card advierte que las diferencias de pocos puntos en esa tarea son ruido por empates en coma flotante.
- Búsqueda código-a-código: localizar implementaciones similares a un fragmento dado, útil para deduplicación, detección de clones o sugerencia de alternativas. Adecuado por el entrenamiento en tareas CodeTransOcean y CodeFeedback.
- Preguntas y respuestas sobre Stack Overflow: recuperar respuestas de código relevantes para preguntas técnicas. El modelo alcanza 96,72 nDCG@10 en StackOverflowQA dentro de CoIR.
- Edición y localización de código: recuperar el fragmento de código que debe editarse ante una instrucción de cambio. En el conjunto held-out CodeEditSearch obtiene 80,15 frente a 76,21 del modelo base (+3,94), aunque la model card indica que este resultado es indicativo.
- Indexación de documentación técnica y fragmentos de código en un pipeline RAG: usar el endpoint alojado `POST https://memory.papr.ai/v1/embeddings` con `"model": "papr-embed-code-1-4b"` para generar embeddings en producción sin gestionar infraestructura propia.

## Benchmarks y rendimiento

Resultados CoIR (nDCG@10), media sobre 10 tareas: **80,13**. Ejecutado con mteb 2.10.0, fp32, longitud máxima 8192, en 8x H100 80GB.

| Tarea | nDCG@10 | Batch size |
|---|---|---|
| Apps | 92,55 | 16 |
| CodeSearchNet | 89,84 | 16 |
| CodeFeedback-MT | 95,65 | 16 |
| CodeFeedback-ST | 90,10 | 16 |
| CodeSearchNet-CC | 95,72 | 16 |
| CodeTransOcean-Contest | 93,02 | 32 |
| CodeTransOcean-DL | 35,14 | 32 |
| CosQA | 40,29 | 32 |
| StackOverflowQA | 96,72 | 16 |
| SyntheticText2SQL | 72,27 | 32 |

Resultados held-out (nDCG@10, fp32) frente a Qwen3-Embedding-4B:

| Tarea | papr-embed-code-1-4b | Qwen3-Embedding-4B | Δ |
|---|---|---|---|
| ArguAna | 72,54 | 75,05 | -2,51 |
| NFCorpus | 42,09 | 41,02 | +1,07 |
| SciDocs | 28,74 | 31,61 | -2,87 |
| FiQA2018 | 60,01 | 62,14 | -2,13 |
| TRECCOVID | 87,04 | 93,00 | -5,96 |
| CodeEditSearch | 80,15 | 76,21 | +3,94 |
| CodeSearchNet | 92,34 | 92,26 | +0,08 |

SciFact: 86,79 frente a 78,33 del base (resultado in-domain, se entrenó con el split de train). En SyntheticText2SQL, Qwen3-Embedding-4B obtiene 68,44 en el mismo entorno (su entrada de leaderboard, de un mteb más antiguo, es 78,21).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, los pesos de 4B ocupan aproximadamente 16 GB; el repo completo pesa 16,1 GB. En fp16/bf16 se reduce a unos 8 GB, con un coste documentado de ~0,8 puntos de rendimiento.
- GPU recomendadas: la evaluación de referencia se ejecutó en 8x H100 80GB en fp32, con batch 32 por defecto y batch 16 en las tareas que agotaban memoria (Apps, StackOverflowQA, CodeFeedback y ambas tareas CodeSearchNet).
- Cabe en GPU consumer: con fp16/bf16 (~8 GB) es viable en GPUs de 12-16 GB o superiores (por ejemplo, RTX 4090 de 24 GB); en fp32 requiere al menos 16-24 GB.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (etiqueta `text-embeddings-inference`), endpoints compatibles (`endpoints_compatible`), y endpoint alojado en `https://memory.papr.ai/v1/embeddings`.
- Latencia y throughput estimados: no disponibles. La model card indica que el tamaño de batch apenas afecta a las puntuaciones en la mayoría de tareas, salvo en SyntheticText2SQL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| papr-embed-code-1-4b | 4B | 8192 tokens | CoIR medio 80,13; CodeSearchNet 89,84; StackOverflowQA 96,72 | Apache 2.0 | Hugging Face y endpoint alojado |
| Qwen/Qwen3-Embedding-4B (base) | 4B | no disponible en la información | CodeSearchNet 92,26 (held-out); SyntheticText2SQL 68,44; TRECCOVID 93,00 | Apache 2.0 (según la información disponible) | Hugging Face |
| papr-embed-schema-1 | no disponible | no disponible | no disponible | no disponible | Mencionado en la model card como alternativa para embeddings condicionados por esquema |

El modelo base Qwen3-Embedding-4B es mejor en recuperación de texto general (ArguAna, SciDocs, FiQA2018, TRECCOVID) y peor en tareas específicas de código como CodeEditSearch y SyntheticText2SQL. No se han proporcionado datos de otros modelos comparables (por ejemplo, otros embeddings de código de 4B); esa información no está disponible.

## Limitaciones y advertencias

- Regresa en recuperación de texto no-código respecto al modelo base, con una caída de 5,96 puntos en TRECCOVID y de 2-3 puntos en ArguAna, SciDocs y FiQA2018. Si la carga de trabajo es mayoritariamente prosa, se recomienda usar el modelo base.
- Riesgo de alucinación: no aplica directamente por ser un modelo de embeddings, pero los resultados de recuperación pueden ser imprecisos en dominios no entrenados (por ejemplo, CodeTransOcean-DL con 35,14 nDCG@10 y CosQA con 40,29).
- Limitación de idioma: solo inglés y código; no evaluado en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos de la licencia.
- Contaminación y resultados in-domain: CoIR es mayoritariamente in-domain (8 de 10 tareas vistas en entrenamiento); CodeSearchNet held-out comparte fuente con la tarea CoIR entrenada y debe leerse como near-domain; CodeEditSearch no se confirmó ausente del mix de entrenamiento y es indicativo.
- Precisión: ejecutar en fp16 cuesta aproximadamente 0,8 puntos.
- Ruido en SyntheticText2SQL: las diferencias de pocos puntos pueden ser ruido por empates en coma flotante (el mismo modelo puntuó entre 65 y 72 según batching y hardware).
- Requisito de índice separado: usar un índice por modelo y revisión; no mezclar embeddings de distintas revisiones.
- El modelo no acepta un esquema como entrada; para embeddings condicionados por esquema existe papr-embed-schema-1.
- La demo pública usa 0.6B INT8, no este modelo; el perfil de 4B es experimental y requiere un snapshot aprovisionado por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/papr-ai/papr-embed-code-1-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Demo de búsquedas guardadas: https://huggingface.co/spaces/papr-ai/papr-code-context
- Repositorio Papr Code Context: https://github.com/Papr-ai/papr-code-context
- Endpoint alojado de embeddings: https://memory.papr.ai/v1/embeddings
- Resultados de búsqueda web no relacionados con el modelo (PAPR como respirador purificador de aire): https://www.3m.com/3M/en_US/respiratory-protection-us/products/papr/ y https://www.draeger.com/en-us_us/Productfinder/Respiratory-Protection/Powered-Air-Purifying-Respirators
