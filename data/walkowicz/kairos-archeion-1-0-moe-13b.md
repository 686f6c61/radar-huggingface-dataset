# Walkowicz/kairos-archeion-1.0-moe-13b

## Resumen

Kairos Archeion 1.0 MoE 13B es un modelo de lenguaje especializado en bases de datos (SQL, PostgreSQL, NoSQL, pgvector) desarrollado por Walkowicz. Se construye mediante "upcycling" del modelo denso IFM/K2-Horizon-7B (7B parámetros) hasta una arquitectura MoE de 13,08B parámetros totales con 9,00B activos: las capas L0-L17 permanecen densas y las capas L18-L35 usan un esquema 1+4 (un experto compartido más cuatro enrutados).

El modelo se distribuye exclusivamente en formato GGUF para llama.cpp y Ollama, con cuantización imatrix bilingüe de 48 chunks, y está entrenado sobre un corpus sin destilación de 7.242 ejemplos mediante SFT conjunto de MoE y RLVR con GRPO verificado por ejecución con 6 verificadores. Su relevancia radica en combinar una ventana de contexto nativa de 512K tokens con especialización en generación y depuración de consultas de bases de datos, algo poco habitual en modelos de este tamaño.

Es un modelo bilingüe inglés/portugués de Brasil (50/50) bajo licencia Apache 2.0, orientado a despliegue local en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (L0-L17 densas, L18-L35 MoE 1+4 shared+routed) |
| Parámetros totales | 13,08B (13.076.336.712) |
| Parámetros activos | 9,00B |
| Longitud de contexto | 512K tokens nativos |
| Tipos de cuantización | GGUF: IQ4_XS (7,50 GiB), Q5_K_M (8,73 GiB), UD-Q3_K_XL (7,04 GiB), entre otras variantes del repo (51,1 GB totales) |
| Idiomas soportados | Inglés y portugués (PT-BR), reparto 50/50 |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); versión MLX separada para Apple Silicon |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-7B y aplica upcycling a MoE: las 18 primeras capas (L0-L17) mantienen atención y FFN densos, mientras que las capas L18-L35 incorporan un bloque MoE con un experto compartido y cuatro expertos enrutados por token. El resultado son 13,08B parámetros totales con 9,00B activos por token, lo que reduce el coste de inferencia respecto a un denso equivalente. La model card reporta una divergencia KL en el paso 0 de 0,000623 y 70/72 expertos activados, métricas de fidelidad del upcycling.

El entrenamiento se realizó sobre un corpus de 7.242 ejemplos "zero-distillation" (sin datos generados por otro modelo) mediante SFT conjunto de la parte MoE y RLVR con GRPO y 6 verificadores de ejecución, es decir, recompensas basadas en la ejecución real de las consultas generadas. La cuantización GGUF usa una matriz de importancia (imatrix) calculada con 48 chunks bilingües para preservar el rendimiento en ambos idiomas.

## Capacidades

- Generación de texto conversacional en inglés y portugués de Brasil.
- Generación, revisión y depuración de SQL, con especial énfasis en PostgreSQL.
- Manejo de esquemas NoSQL y consultas con pgvector (búsqueda vectorial sobre PostgreSQL).
- Razonamiento de varios pasos orientado a tareas de bases de datos (planificación de consultas, joins, agregaciones).
- Ventana de contexto de 512K tokens, adecuada para esquemas extensos, migraciones y documentación de bases de datos.
- Capacidad de ejecución verificada: el entrenamiento con RLVR por ejecución busca que las consultas generadas sean sintácticamente y semánticamente válidas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito con etiquetas think: no se menciona en la model card.

## Casos de uso

- Asistente de consultas SQL en producción: el modelo traduce preguntas en lenguaje natural a SQL sobre esquemas PostgreSQL, aprovechando la ventana de 512K tokens para incluir el DDL completo de la base de datos en el prompt y el entrenamiento con verificación por ejecución para reducir errores de sintaxis.
- Revisión y optimización de consultas: dado un plan de ejecución o una consulta lenta, el modelo propone reescrituras con índices o joins alternativos, un escenario donde la especialización en PostgreSQL es directamente aplicable.
- Migraciones de esquema asistidas: con contexto largo puede procesar varios archivos de migración y generar scripts de transición, algo útil en equipos con bases de datos heredadas.
- Búsqueda semántica con pgvector: el modelo puede generar código de inserción de embeddings y consultas de vecinos más cercanos sobre PostgreSQL con la extensión pgvector, cubriendo la parte de código de un pipeline RAG.
- Soporte bilingüe para equipos en Brasil y mercados de habla inglesa: al estar entrenado 50/50 en EN y PT-BR, sirve para documentación técnica y atención a desarrolladores en ambos idiomas con un solo despliegue.
- Chatbot interno de documentación de bases de datos: integrado vía Ollama o llama.cpp, responde preguntas sobre tablas, relaciones y procedimientos almacenados usando el contexto largo para cargar el diccionario de datos.
- Generación de código de acceso a datos NoSQL: el modelo cubre también consultas NoSQL, útil para equipos que mantienen capas de persistencia mixtas (relacional y documental).

## Benchmarks y rendimiento

La model card reporta resultados de un conjunto propio denominado "Real-World 40", no benchmarks estándar como MMLU o HumanEval:

| Evaluación | Cuantización | Resultado |
|---|---|---|
| Real-World 40 | IQ4_XS | 88,9% (+24,1% frente al piloto; PT-BR 91,8%) |
| Real-World 40 | Q5_K_M | 82,1% |
| Real-World 40 | UD-Q3_K_XL | 80,2% (7,04 GiB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos de "Real-World 40" provienen del propio autor y no son comparables con suites públicas.

## Requisitos de hardware

- VRAM estimada: entre 7,04 GiB (UD-Q3_K_XL) y 8,73 GiB (Q5_K_M); IQ4_XS ocupa 7,50 GiB. Con overhead de contexto y KV cache, se recomienda al menos 10-12 GB de VRAM para uso cómodo.
- GPU recomendadas: RTX 3060 12 GB es el caso medido por el autor (~48-54 tok/s con IQ4_XS y Q5_K_M). Cabe en GPUs de consumo con 12 GB o más (RTX 4070, RTX 4080, RTX 4090); en A100/H100 se puede servir con mayor paralelismo.
- Despliegue: llama.cpp y Ollama (el repo incluye Modelfile); existe una versión MLX para Apple Silicon. No se menciona soporte de vLLM ni TGI en la información disponible.
- Throughput estimado: ~48-54 tokens/s en RTX 3060 12 GB según el autor. Latencia no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables ni de modelos de referencia en la información proporcionada. Como contexto cualitativo, la arquitectura MoE de 13B totales con 9B activos y contexto de 512K la sitúa en una categoría poco poblada de modelos especializados en bases de datos; no se identifican alternativas directas con datos verificables en la información disponible.

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| Kairos Archeion 1.0 MoE 13B | 13,08B (9,00B activos) | 512K | Bases de datos (SQL, NoSQL, pgvector) | Apache 2.0 |
| IFM/K2-Horizon-7B (base) | 7B densos | no disponible | Generalista | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado sobre 7.242 ejemplos, el corpus es pequeño y puede infrarrepresentar dialectos SQL distintos de PostgreSQL.
- Riesgo de alucinación: presente como en cualquier LLM; aunque el entrenamiento con verificadores de ejecución reduce errores de sintaxis, las consultas generadas deben validarse antes de ejecutarse en producción.
- Idiomas: solo inglés y portugués de Brasil; el español no está soportado explícitamente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base IFM/K2-Horizon-7B tiene licencia no disponible en la información, por lo que conviene verificar sus términos antes de uso comercial.
- El benchmark "Real-World 40" es propio del autor y de tamaño reducido (40 ejemplos), por lo que los porcentajes tienen alta varianza y no son comparables con suites públicas.
- La distribución es exclusivamente GGUF (y MLX); no hay pesos safetensors en el repo, lo que limita el fine-tuning directo con frameworks estándar sin reconvertir.
- El modelo está orientado a tareas de bases de datos; su rendimiento en tareas generales de razonamiento o código fuera de ese dominio no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b
- Versión MLX para Apple Silicon: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b-mlx
- Benchmark del autor: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/BENCHMARK.md
- Dataset card: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/DATASET_CARD.md
- Modelfile para Ollama: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/Modelfile
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
