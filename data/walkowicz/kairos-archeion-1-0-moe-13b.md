# Walkowicz/kairos-archeion-1.0-moe-13b

## Resumen

Kairos Archeion 1.0 es un modelo de lenguaje especializado en bases de datos, desarrollado por Walkowicz y publicado en Hugging Face bajo licencia Apache 2.0. Se construye a partir del modelo base IFM/K2-Horizon-7B, al que se le aplica una transformacion de arquitectura para convertirlo en un Mixture of Experts (MoE) de 13,08 mil millones de parametros totales y 9,00 mil millones activos, con una ventana de contexto nativa de 512K tokens y soporte bilingue ingles / portugues de Brasil en proporcion 50/50.

El modelo esta orientado a tareas de gestion y consulta de bases de datos: genera SQL para PostgreSQL, trabaja con NoSQL y con pgvector, y ha sido entrenado sobre un corpus de 7.242 ejemplos sin destilacion, mediante SFT conjunto con la arquitectura MoE y RLVR con GRPO verificado por ejecucion con seis verificadores. Se distribuye en formato GGUF con cuantizacion imatrix bilingue de 48 chunks, pensado para ejecutarse con llama.cpp y Ollama, lo que lo hace relevante para equipos que necesitan un modelo local especializado en datos con requisitos moderados de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (L0-L17 densas, L18-L35 con 1 compartido + 4 enrutados) |
| Parametros totales | 13.076.336.712 (13,08B) |
| Parametros activos | 9,00B |
| Longitud de contexto | 512K tokens nativos |
| Tipos de cuantizacion | GGUF con imatrix (IQ4_XS, Q5_K_M, UD-Q3_K_XL, entre otros) |
| Idiomas soportados | Ingles y portugues de Brasil (50/50) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama); variante MLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-7B y se "recicla" (upcycle) en una arquitectura MoE con un patron de 18 capas densas iniciales (L0-L17) seguidas de 18 capas MoE (L18-L35) con un experto compartido y cuatro expertos enrutados por capa. El resultado son 13,08B parametros totales con 9,00B activos por token. La model card reporta una divergencia KL en el paso 0 de 0,000623 y una activacion de 70/72 expertos, lo que indica que la transformacion preserva la distribucion del modelo base.

El entrenamiento se realizo sobre un corpus de 7.242 ejemplos sin destilacion, combinando SFT conjunto con la arquitectura MoE y un proceso de RLVR (Reinforcement Learning with Verifiable Rewards) mediante GRPO con seis verificadores basados en ejecucion. Esto implica que las recompensas del RL se validan ejecutando consultas o comprobando resultados, un enfoque adecuado para dominios donde la correccion es verificable, como SQL y consultas a bases de datos. La cuantizacion GGUF se exporto con imatrix bilingue dividida en 48 chunks.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y portugues de Brasil.
- Generacion y depuracion de SQL para PostgreSQL.
- Trabajo con bases de datos NoSQL.
- Consultas y operaciones con pgvector (busqueda vectorial en PostgreSQL).
- Razonamiento multi-paso orientado a tareas de datos.
- Capacidad de ejecucion verificada derivada del entrenamiento con RLVR (el modelo ha sido optimizado para producir salidas comprobables).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion asistida de SQL en produccion: el modelo puede traducir preguntas en lenguaje natural a consultas PostgreSQL, aprovechando su entrenamiento especifico en SQL y su validacion por ejecucion para reducir errores sintacticos y logicos.
- Asistencia a desarrolladores en migraciones de esquema: con 512K tokens de contexto puede recibir el esquema completo de una base de datos y proponer scripts de migracion o consultas complejas con joins y subconsultas.
- Busqueda semantica con pgvector: el modelo puede redactar consultas de similitud vectorial y ayudar a disenar pipelines de embeddings almacenados en PostgreSQL.
- Atencion a usuarios tecnicos en portugues de Brasil: su entrenamiento bilingue 50/50 permite atender consultas sobre bases de datos en portugues sin degradacion frente al ingles.
- Automatizacion de informes y analitica: generacion de consultas agregadas y explicaciones de resultados para paneles internos, ejecutandose en local con Ollama en equipos con GPU de gama media.
- Chatbot interno de documentacion de datos: con contexto largo puede ingerir documentacion de esquemas, diccionarios de datos y guias internas para responder preguntas de analistas.
- Validacion de consultas en pipelines de CI/CD: el modelo puede revisar consultas propuestas y sugerir correcciones antes de desplegarlas, gracias a su entrenamiento con verificadores de ejecucion.

## Benchmarks y rendimiento

La model card reporta resultados en un conjunto propio denominado "Real-World 40":

| Metrica | Valor |
|---|---|
| Real-World 40 (IQ4_XS) | 88,9% (+24,1% frente a Pilot; PT-BR 91,8%) |
| Real-World 40 (Q5_K_M) | 82,1% |
| Real-World 40 (UD-Q3_K_XL) | 80,2% (7,04 GiB) |
| Divergencia KL paso 0 | 0,000623 |
| Expertos activados | 70/72 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ4_XS ocupa 7,50 GiB; Q5_K_M ocupa 8,73 GiB; UD-Q3_K_XL ocupa 7,04 GiB.
- GPU recomendada: RTX 3060 de 12 GB, donde la model card reporta 48-54 tokens por segundo con IQ4_XS y Q5_K_M.
- Cabe en GPU de consumo con 8-12 GB de VRAM en cuantizaciones Q3/Q4; para Q5 se recomienda al menos 10 GB.
- Opciones de despliegue: llama.cpp, Ollama (incluye Modelfile en el repositorio), y variante MLX para Apple Silicon.
- Latencia y throughput: aproximadamente 48-54 tokens por segundo en RTX 3060 12 GB segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Archeion 1.0 MoE 13B | 13,08B totales / 9,00B activos | 512K | Bases de datos, SQL, pgvector, bilingue EN/PT-BR | Apache 2.0 | GGUF, MLX |
| IFM/K2-Horizon-7B (modelo base) | 7B | no disponible | Generalista | no disponible | Hugging Face |
| Alternativas generalistas de 7-13B | 7-13B | variable | Generalista | variable | variable |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en bases de datos; su rendimiento en tareas generales fuera de ese dominio no esta documentado y probablemente sea inferior al de modelos generalistas del mismo tamano.
- Solo soporta ingles y portugues de Brasil; no hay soporte declarado para castellano ni otros idiomas.
- El corpus de entrenamiento es pequeno (7.242 ejemplos), lo que puede limitar la cobertura de casos raros o esquemas muy complejos.
- Riesgo de alucinacion en consultas SQL complejas o esquemas no vistos durante el entrenamiento; se recomienda validar las salidas antes de ejecutarlas en produccion.
- No se documenta soporte de tool calling ni de agentes, por lo que su integracion en pipelines agenticos requerira envoltorios externos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base IFM/K2-Horizon-7B tiene condiciones no disponibles en la informacion proporcionada; conviene verificar la compatibilidad de licencias antes de desplegarlo comercialmente.
- El repositorio ocupa 51,1 GB, lo que implica descargar multiples cuantizaciones; conviene seleccionar solo el archivo GGUF necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b
- Variante MLX: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b-mlx
- Benchmarks: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/BENCHMARK.md
- Dataset card: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/DATASET_CARD.md
- Modelfile para Ollama: https://huggingface.co/Walkowicz/kairos-archeion-1.0-moe-13b/blob/main/Modelfile
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
