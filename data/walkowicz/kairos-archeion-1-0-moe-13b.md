# Walkowicz/kairos-archeion-1.0-moe-13b

## Resumen

Kairos Archeion 1.0 · MoE 13B es un modelo de generacion de texto especializado en bases de datos (SQL, PostgreSQL, NoSQL y pgvector) desarrollado por Walkowicz. Se construye mediante "upcycling" del modelo base IFM/K2-Horizon-7B, transformandolo en una arquitectura Mixture-of-Experts (MoE) con 13,08B de parametros totales y 9,00B activos, con una ventana de contexto nativa de 512K tokens.

El modelo es bilingue (50/50 ingles y portugues de Brasil) y se distribuye exclusivamente en formato GGUF con cuantizacion imatrix protegida, orientado a su despliegue con llama.cpp y Ollama. Su entrenamiento se realizo sobre un corpus de 7.242 ejemplos sin destilacion, combinando SFT conjunto con GRPO RLVR verificado por ejecucion con 6 verificadores.

Su relevancia radica en ser un modelo pequeno y especializado, capaz de ejecutarse en GPUs de consumo (RTX 3060 12GB a ~48-54 tok/s), con un enfoque muy concreto en tareas de generacion y validacion de consultas de bases de datos, lo que lo hace interesante para pipelines de datos y agentes SQL en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "Trailing-18L" (L0-L17 densas, L18-L35 con 1 compartido + 4 enrutados) |
| Parametros totales | 13,08B (13.076.336.712) |
| Parametros activos | 9,00B |
| Longitud de contexto | 512K tokens (nativa) |
| Tipos de cuantizacion | GGUF: IQ4_XS (7,50 GiB), Q5_K_M (8,73 GiB), UD-Q3_K_XL (7,04 GiB); cuantizacion imatrix de 48 chunks |
| Idiomas soportados | Ingles y portugues de Brasil (50/50) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |
| Modelo base | IFM/K2-Horizon-7B |
| Tamano del repositorio | 51,1 GB |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-7B y aplica una tecnica de upcycling para convertir las ultimas 18 capas (L18-L35) en capas MoE con un experto compartido y cuatro expertos enrutados, manteniendo las 18 primeras capas (L0-L17) densas. Esta configuracion "Trailing-18L" da como resultado 13,08B de parametros totales con 9,00B activos por token. La divergencia KL en el paso 0 es de 0,000623, lo que indica una inicializacion muy cercana al modelo base.

El entrenamiento se realizo sobre un corpus de 7.242 ejemplos sin destilacion, mediante SFT conjunto de las capas MoE seguido de GRPO RLVR con verificacion por ejecucion usando 6 verificadores. La cuantizacion GGUF emplea una matriz de importancia (imatrix) de 48 chunks bilingues, lo que permite mantener calidad en cuantizaciones agresivas como IQ4_XS.

## Capacidades

- Generacion de texto bilingue ingles / portugues de Brasil con reparto 50/50.
- Generacion y depuracion de consultas SQL para PostgreSQL.
- Trabajo con bases de datos NoSQL y con pgvector (busqueda vectorial en PostgreSQL).
- Razonamiento multi-paso orientado a tareas de datos y esquemas.
- Modo conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Ajuste fino con Unsloth (etiqueta `unsloth` en los metadatos).
- Compatibilidad con endpoints y despliegue en llama.cpp y Ollama.
- No se documentan capacidades de vision, audio, tool calling explicito ni agentes en la informacion disponible.

## Casos de uso

- Generacion de consultas SQL para PostgreSQL: el modelo puede traducir preguntas en lenguaje natural a SQL valido, aprovechando su entrenamiento especifico en PostgreSQL y su contexto de 512K tokens para incluir esquemas completos de tablas en el prompt.
- Asistente de migracion de esquemas: con 512K tokens de contexto puede cargar definiciones DDL extensas y proponer transformaciones, indices o vistas materializadas coherentes con el esquema existente.
- Busqueda vectorial con pgvector: el modelo esta etiquetado para pgvector, por lo que resulta adecuado para generar consultas de similitud coseno, configurar indices HNSW/IVF y redactar pipelines de embeddings sobre PostgreSQL.
- Depuracion de consultas lentas: a partir de un plan de ejecucion (EXPLAIN ANALYZE) y el esquema, el modelo puede proponer indices, reescrituras o particiones, tarea en la que el entrenamiento con verificadores de ejecucion aporta consistencia.
- Generacion de consultas NoSQL: soporta bases de datos NoSQL (etiqueta `nosql`), por lo que puede generar filtros, agregaciones y pipelines para motores documentales.
- Atencion tecnica en portugues de Brasil: al estar entrenado 50/50 en EN/PT-BR, puede atender consultas tecnicas de bases de datos en portugues sin degradacion apreciable, algo poco comun en modelos de este tamano.
- Despliegue en entornos con recursos limitados: al ejecutarse en una RTX 3060 12GB a ~48-54 tok/s con IQ4_XS, es viable como asistente local de DBA en estaciones de trabajo sin GPU de datacenter.
- Integracion en pipelines de CI/CD de datos: mediante llama.cpp u Ollama se puede invocar desde scripts para validar sintaxis SQL o generar migraciones antes de aplicar cambios.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Real-World 40 (IQ4_XS) | 88,9% | +24,1% frente al modelo piloto; PT-BR 91,8% |
| Real-World 40 (Q5_K_M) | 82,1% | — |
| Real-World 40 (UD-Q3_K_XL) | 80,2% | 7,04 GiB |
| Divergencia KL paso 0 (upcycling) | 0,000623 | 70/72 expertos |
| Velocidad en RTX 3060 12GB | ~48-54 tok/s | IQ4_XS 7,50 GiB; Q5_K_M 8,73 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores provienen del propio autor y se refieren a un conjunto "Real-World 40" no descrito en detalle en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: ~7,5 GiB para IQ4_XS, ~8,7 GiB para Q5_K_M y ~7,0 GiB para UD-Q3_K_XL; el modelo completo en precision original ocuparia aproximadamente 26 GB (13,08B parametros).
- GPU recomendadas: RTX 3060 12GB es la referencia reportada por el autor (~48-54 tok/s); GPUs con 12 GB o mas (RTX 4070, RTX 4080, RTX 4090, A100, H100) permiten cuantizaciones mayores y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8-12 GB usando cuantizaciones GGUF IQ4_XS o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama (incluye Modelfile), y cualquier runtime compatible con GGUF; el repo declara `endpoints_compatible`.
- Latencia y throughput: ~48-54 tok/s en RTX 3060 12GB segun el autor; no se reportan datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Archeion 1.0 MoE 13B | 13,08B (9,00B activos) | 512K | SQL / bases de datos, EN+PT-BR | Apache 2.0 | GGUF en Hugging Face |
| IFM/K2-Horizon-7B (modelo base) | 7B | no disponible | Generalista | no disponible | Hugging Face |
| Modelos SQL especializados de 7-13B | no disponible | no disponible | SQL | variable | no disponible |

No se dispone en la informacion proporcionada de benchmarks comparativos frente a alternativas concretas; la unica referencia cuantitativa es la mejora del +24,1% frente al "modelo piloto" del propio autor en el conjunto Real-World 40.

## Limitaciones y advertencias

- Modelo muy reciente y con cero descargas y cero likes en el momento de la consulta: no hay validacion independiente de la comunidad.
- Los benchmarks reportados (Real-World 40) son internos del autor y no se detalla su composicion ni el protocolo de evaluacion.
- Cobertura linguistica limitada a ingles y portugues de Brasil; no hay soporte declarado de castellano.
- Especializacion estrecha en bases de datos: su rendimiento en tareas generales puede ser inferior al de modelos generalistas del mismo tamano.
- Al ser un modelo derivado por upcycling de un base de 7B, existe riesgo de alucinacion en esquemas o sintaxis SQL no vistas durante el entrenamiento; conviene validar las consultas generadas antes de ejecutarlas en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base IFM/K2-Horizon-7B tiene licencia no disponible en la informacion proporcionada, lo que conviene verificar antes de un despliegue comercial.
- El repositorio ocupa 51,1 GB, por lo que la descarga completa requiere espacio considerable aunque solo se use una cuantizacion.
- No se documentan capacidades de tool calling, agentes ni vision; si se necesitan, habra que implementarlas externamente.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b
- BENCHMARK.md: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/BENCHMARK.md
- DATASET_CARD.md: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/DATASET_CARD.md
- Modelfile (Ollama): https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/Modelfile
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
