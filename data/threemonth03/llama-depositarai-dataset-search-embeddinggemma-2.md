# threemonth03/Llama-depositarai-dataset-search-embeddinggemma-2

## Resumen

Llama-depositarai-dataset-search-embeddinggemma-2 es un modelo de embeddings de 270 millones de parámetros derivado de google/embeddinggemma-2 mediante fine-tuning supervisado. Está especializado en una única tarea: la búsqueda semántica sobre descripciones de datasets en catálogos de datos abiertos (concretamente CKAN, el software que usa el portal depositar). Convierte preguntas y descripciones en vectores de 768 dimensiones cuya similitud coseno indica la relevancia del dataset para la consulta.

El modelo lo publica el proyecto depositar AI, desarrollado por un único ingeniero asistido por agentes de IA, y no cuenta con el aval del portal depositar. Se entrenó con 14.514 pares de consulta y texto procedentes de datasets públicos como NTCIR Data Search, Mr. TyDi, MKQA y Natural Questions. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache-2.0) para motores de búsqueda vectorial sobre catálogos de datos, con soporte para chino, inglés, japonés y neerlandés.

El nombre "Llama" es una exigencia de la licencia de Llama 3.2, ya que un modelo derivado de Llama 3.2 se usó para filtrar los datos de entrenamiento; no contiene pesos de Llama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (embedding_gemma2, derivado de google/embeddinggemma-2) |
| Parámetros totales | 271.002.648 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en pruebas del autor; entrenamiento con máximo 384 tokens de texto y 96 de consulta |
| Tipos de cuantización | FP32 (safetensors completo, ~1,1 GB), 8 bits (GGUF Q8_0, ~0,3 GB), FP16/BF16 |
| Idiomas soportados | Chino, inglés, japonés y neerlandés (entrenamiento); probados chino, inglés y japonés |
| Licencia | Apache-2.0 (uso comercial permitido) |
| Formato de pesos | safetensors y GGUF |
| Dimensión de embedding | 768 |
| Librería | sentence-transformers 6.3.0, transformers 5.27.1, torch 2.15.0 |

## Arquitectura y entrenamiento

El modelo parte del encoder de texto de google/embeddinggemma-2, un transformer de tipo encoder con 270 millones de parámetros que produce embeddings de 768 dimensiones. Sobre esa base se realizó un fine-tuning con 14.514 pares de consulta y texto orientados a la búsqueda de datasets, con un formato de entrada específico: las consultas se prefijan con `task: search result | query: ` y los documentos con `title: <título> | text: <descripción>`.

El entrenamiento leyó como máximo 384 tokens por texto y 96 por consulta, aunque el modelo admite entradas de hasta 2.048 tokens en inferencia. Los datos de entrenamiento provienen de los conjuntos mpkato/ntcir_data_search, castorini/mr-tydi, apple/mkqa y sentence-transformers/natural-questions, y fueron filtrados con ayuda de un modelo derivado de Llama 3.2. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de embeddings.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para similitud semántica y búsqueda vectorial.
- Búsqueda semántica sobre descripciones de datasets en catálogos CKAN, con recuperación por significado y no solo por coincidencia léxica.
- Soporte multilingüe en chino, inglés, japonés y neerlandés, con pruebas específicas en chino tradicional y japonés.
- Prefijos de tarea diferenciados para consultas (`query:`) y documentos (`title: ... | text: ...`), que mejoran la separación entre ambos tipos de entrada.
- Ejecución en CPU sin GPU: el archivo de 8 bits ocupó 0,5 GB de memoria y un núcleo de procesador antiguo tardó 0,2 s por consulta y 2,6 s por texto de 180 tokens.
- Compatibilidad con sentence-transformers y con llama.cpp mediante `llama-server --embedding --pooling mean`.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en portales de datos abiertos: indexar las descripciones de un catálogo CKAN y recuperar datasets relevantes para consultas en chino o japonés, aprovechando que el modelo supera a la base en esas lenguas según las pruebas del autor.
- Recomendación de datasets en asistentes de análisis de datos: dado un problema de investigación descrito en lenguaje natural, devolver los conjuntos de datos más afines mediante similitud coseno sobre los embeddings.
- Deduplicación y agrupación de descripciones de datasets: usar los vectores para detectar registros redundantes o mal etiquetados en catálogos grandes.
- Búsqueda multilingüe en catálogos con registros en varios idiomas: el modelo cubre chino, inglés, japonés y neerlandés en un único espacio vectorial.
- Despliegue en entornos sin GPU: servicios de búsqueda en CPU con llama.cpp y cuantización Q8_0, adecuado para portales pequeños o prototipos con recursos limitados.
- Integración en pipelines de recuperación aumentada (RAG) sobre documentación de datos: recuperar descripciones de tablas o datasets antes de pasar la consulta a un LLM generador.
- Filtrado previo en buscadores híbridos: combinar la búsqueda vectorial con búsqueda léxica, aunque el autor advierte de que en su propio sitio el modelo fue ligeramente peor que la base en ese escenario.

## Benchmarks y rendimiento

El autor publica resultados propios y de conjuntos públicos, aunque advierte de que muchas preguntas fueron generadas y puntuadas por modelos de lenguaje y de que no se realizaron pruebas de significación estadística en varios casos.

| Prueba | Este modelo | Base (embeddinggemma-2) | Notas |
|---|---|---|---|
| Búsqueda en chino tradicional (puntuación sobre 100) | 69,57 | 63,91 | Preguntas generadas y puntuadas por LLM; sin test público en chino |
| Búsqueda en japonés, 30 preguntas propias | 85,81 | 77,94 | Mismo caveat |
| Búsqueda en japonés, 61 preguntas públicas con anotación humana | 52,44 | 43,53 | Muestra pequeña, sin test de significación |
| Búsqueda en inglés, test propio | 76,92 | 79,22 | Empeora frente a la base |
| Búsqueda en inglés, test público | 49,81 | 40,49 | Mejora frente a la base |
| Registros cortos (hasta ~800 caracteres), media de tres entrenamientos | −0,25 puntos | — | 124 preguntas, sin test de significación |
| Búsqueda híbrida con reordenación en el sitio del autor | Ligeramente peor | — | Posiblemente por azar; el autor no lo usa en producción |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,1 GB en FP32, ~0,5 GB en FP16 y ~0,3 GB en Q8_0 GGUF.
- No requiere GPU: el autor ejecutó la inferencia en CPU con un núcleo de procesador antiguo.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es sobrada; también funciona en A100/H100 para despliegues de alto rendimiento, aunque no son necesarias.
- Cabe en cualquier GPU consumer e incluso en Raspberry Pi o entornos embebidos con la cuantización de 8 bits.
- Opciones de despliegue: sentence-transformers (Python), llama.cpp con `llama-server --embedding --pooling mean -c 2048 -ub 2048`, y cualquier runtime compatible con GGUF. No se menciona soporte para vLLM, TGI ni Ollama.
- Latencia y throughput: 0,2 s por consulta y 2,6 s por texto de 180 tokens en un núcleo de CPU antiguo con Q8_0; no se proporcionan cifras en GPU.
- Advertencia de despliegue: en llama.cpp es obligatorio mantener `-ub 2048` para no rechazar textos de más de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Llama-depositarai-dataset-search-embeddinggemma-2 | 271 M | 2.048 tokens | zh, en, ja, nl | Apache-2.0 | Fine-tuning específico para búsqueda de datasets; mejor en chino y japonés, mixto en inglés |
| google/embeddinggemma-2 | ~270 M (base) | 2.048 tokens | Multilingüe | No disponible en la información | Modelo base; el autor recomienda usarlo para inglés, búsqueda híbrida y registros cortos |
| Modelos de embeddings multilingües tipo BGE-M3 o multilingual-e5 | 300-560 M | 512-8.192 tokens | Multilingüe | MIT/Apache-2.0 (según variante) | No se han comparado en la información disponible; son alternativas generales sin especialización en datasets |

La comparativa directa más relevante es con su propio modelo base: el fine-tuning mejora la búsqueda en chino y japonés, empeora en el test propio de inglés y no aporta ganancia en registros cortos.

## Limitaciones y advertencias

- Especialización estrecha: solo se probó en búsqueda de datasets; el autor recomienda otro modelo para cualquier otra tarea o tipo de texto.
- En inglés el resultado es mixto: empeora en el test propio (76,92 frente a 79,22) y mejora en el público (49,81 frente a 40,49).
- Sin ganancia en registros cortos (hasta ~800 caracteres): −0,25 puntos de media, sin significación estadística.
- En búsqueda híbrida con reordenación fue ligeramente peor que la base; el propio autor no lo usa en producción para ese caso.
- Las pruebas en chino y japonés son pequeñas y, en parte, generadas y puntuadas por LLM; no hay test público en chino ni pruebas de significación estadística.
- `encode_document()` añade el prefijo `title: none | text: ` a todos los textos, lo que altera las puntuaciones respecto a las pruebas del autor (0,7483 y 0,4360 en el ejemplo) y no se ha medido su impacto en búsqueda real.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la similitud coseno puede recuperar datasets semánticamente cercanos que no satisfagan la consulta.
- La licencia Apache-2.0 permite uso comercial, pero el nombre "Llama" es una exigencia de la licencia de Llama 3.2 por el uso de un modelo derivado para filtrar datos; conviene revisar los términos si se redistribuye con ese nombre.
- El proyecto lo mantiene un único desarrollador con agentes de IA y no cuenta con el aval del portal depositar; el soporte y la evolución futura son inciertos.
- En llama.cpp, no mantener `-ub 2048` provoca el rechazo de textos de más de 512 tokens.
- Diferencias de hasta 0,0011 en las puntuaciones entre FP32, FP16 y llama.cpp en las pruebas del autor.

## Enlaces

- Hugging Face: https://huggingface.co/threemonth03/Llama-depositarai-dataset-search-embeddinggemma-2
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Proyecto depositar AI: https://github.com/ThreeMonth03/depositarAI
- Metodología y pruebas del autor: https://github.com/ThreeMonth03/depositarAI-research/blob/main/embedding/bv5/MODEL_CARD.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset NTCIR Data Search: https://huggingface.co/datasets/mpkato/ntcir_data_search
- Dataset Mr. TyDi: https://huggingface.co/datasets/castorini/mr-tydi
- Dataset MKQA: https://huggingface.co/datasets/apple/mkqa
- Dataset Natural Questions: https://huggingface.co/datasets/sentence-transformers/natural-questions
