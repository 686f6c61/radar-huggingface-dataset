# slmagents/Text2SQL-R1-1.5B-GGUF

## Resumen
SLMAgents Text2SQL-R1-1.5B-GGUF es la versión cuantizada en formato GGUF (Q8_0, calibrada con imatrix) de SLMAgents-Text2SQL-R1-1.5B, un modelo de 1.543.714.304 parámetros (~1,5B) especializado en traducción de lenguaje natural a SQL (text-to-SQL / NL2SQL). Lo desarrolla slmagents y está construido sobre Qwen2.5-Coder como base, con entrenamiento orientado a razonamiento y autocorrección (etiquetas think) para generar consultas SQL ejecutables.

El modelo está pensado para ejecutarse en local en GPUs de consumo y entornos edge, con un único checkpoint Q8_0 de 1,65 GB que se descarga directamente desde Ollama o LM Studio. Su propuesta diferencial es combinar un tamaño reducido con una precisión declarada del 85,0 % de Execution Accuracy y un 100,0 % de SQL ejecutable en dos benchmarks de ejecución SQLite, además de soportar dialectos SQLite, PostgreSQL, MySQL y DuckDB según las etiquetas del repositorio.

Es relevante ahora porque demuestra que un modelo pequeño (1,5B) puede igualar o superar en tareas acotadas de text-to-SQL a modelos en la nube de mayor tamaño, con latencia declarada de 509 ms por consulta y sin depender de APIs externas, lo que facilita despliegues privados sobre esquemas de bases de datos internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder; detalles completos no disponibles) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de uso emplea n_ctx=4096) |
| Tipos de cuantizacion | GGUF Q8_0 calibrado con imatrix (único checkpoint publicado en este repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base en el repo slmagents/SLMAgents-Text2SQL-R1-1.5B) |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 1,5B parámetros derivado de Qwen2.5-Coder, según las etiquetas del repositorio. La model card no detalla el número de capas, dimensiones ocultas ni cabezas de atención. La cuantización publicada es un GGUF Q8_0 de 1,65 GB calibrado con imatrix, y el autor indica que solo se distribuye el checkpoint Q8_0 "ganador" para que `ollama run` descargue exactamente la build que reporta 85,0 % de Execution Accuracy.

El entrenamiento se apoya en los datasets trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider, según los metadatos. La model card menciona técnicas de razonamiento tipo R1 con etiquetas think, autocorrección (self-correction) ante errores de ejecución y "weight-space-programming". No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. El flujo de inferencia recomendado incluye una pasada inicial, ejecución de la SQL contra SQLite y una segunda pasada de corrección si la ejecución falla.

## Capacidades
- Generación de consultas SQL a partir de esquemas DDL y preguntas en lenguaje natural.
- Razonamiento con etiquetas think y autocorrección guiada por errores de ejecución de la base de datos.
- Soporte de dialectos SQLite, PostgreSQL, MySQL y DuckDB (según etiquetas del repositorio).
- Manejo de esquemas de producción con múltiples tablas, claves foráneas no coincidentes, valores NULL y agregaciones multi-tabla (según el benchmark E-Commerce 15-Table).
- Formato conversacional (chat) compatible con llama.cpp, Ollama y LM Studio.
- Generación de SQL válido y ejecutable en el 100 % de los casos declarados en los benchmarks del autor.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio, tool calling genérico ni agentes multi-paso más allá del bucle de autocorrección SQL.

## Casos de uso
- Asistentes de consulta sobre bases de datos internas: el modelo recibe el DDL del esquema y una pregunta del usuario y devuelve SQL ejecutable; su contexto de ejemplo de 4096 tokens permite esquemas de decenas de tablas en despliegues privados sin salida a la nube.
- Analítica self-service para equipos no técnicos: integrado en un chat interno, traduce preguntas como "top cliente en pedidos completados" a SQL sobre SQLite, PostgreSQL o MySQL, con la ventaja de que el 100 % de las consultas declaradas son ejecutables.
- Generación de SQL en pipelines de datos: puede insertarse como paso previo a dbt o scripts ETL para convertir especificaciones en lenguaje natural en consultas versionables, dado su tamaño de 1,65 GB apto para contenedores.
- Autocorrección en producción: el bucle de ejecución y reintento con el mensaje de error de SQLite (documentado en el ejemplo de llama-cpp-python) permite recuperarse de desajustes de esquema sin intervención humana.
- Despliegue en edge o entornos air-gapped: al ejecutarse con Ollama o llama.cpp en GPU de consumo, es adecuado para bases de datos sensibles que no pueden enviarse a APIs en la nube.
- Evaluación y benchmarking de esquemas: el modelo puede usarse para generar consultas candidatas sobre un esquema nuevo y comparar su ejecución contra consultas de referencia, aprovechando su latencia declarada de 509 ms por consulta en Q8_0.
- Educación y formación en SQL: sirve como tutor local que muestra la consulta generada y permite iterar con mensajes de error reales de la base de datos.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados) en la model card y en el model-index:

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider Norm. Exact Match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1,5B (998 MB) | 75,0 % | 100,0 % | 80,0 % | 97,0 % | 44,0 % | 2566 ms |
| OpenAI gpt-6-luna | API en la nube | 75,0 % | 100,0 % | 83,0 % | 100,0 % | 22,0 % | 2346 ms |
| OpenAI gpt-5.6-luna | API en la nube | 75,0 % | 100,0 % | 85,0 % | 100,0 % | 16,0 % | 2256 ms |
| OpenAI gpt-4.1-mini | API en la nube | 80,0 % | 100,0 % | 87,0 % | 100,0 % | no disponible (tabla truncada) | no disponible |

El model-index oficial del Hub declara para este repo 85 % de Execution Accuracy y 100 % de SQL ejecutable tanto en Spider 1.0 Dev (zero-shot SQLite) como en el benchmark propietario SLMAgents Production E-Commerce 15-Table. La model card también cita comparaciones frente a Defog SQLCoder-7B-2 (70,0 % EX, 4,1 GB) y modelos abiertos de 1B–4B, sin detallar sus cifras completas en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint Q8_0 ocupa 1,65 GB en disco; con contexto de 4096 tokens la VRAM necesaria ronda los 2–3 GB, aunque el autor no publica la cifra exacta.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cabe en cualquier GPU de consumo con 4 GB o más (RTX 3060, RTX 4060, RTX 4090) y en aceleradores de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, en GPUs con al menos 4 GB de VRAM; también existe una variante ONNX INT4 de 998 MB para CPU pura con 2566 ms de latencia declarada.
- Opciones de despliegue: Ollama (`ollama run hf.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF`), LM Studio, llama.cpp y llama-cpp-python; el autor no menciona vLLM ni TGI.
- Latencia y throughput: 509 ms por consulta en la build Q8_0 con autocorrección (dato del autor); el throughput en tokens por segundo no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros / Tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B-GGUF | 1,5B / 1,65 GB | No disponible (ejemplo con 4096) | 85,0 % EX E-Commerce 20; 80,0 % EX Spider Dev 100 (Q8_0) | Apache 2.0 | Hugging Face, Ollama, LM Studio, llama.cpp |
| Defog SQLCoder-7B-2 | 7B / 4,1 GB | No disponible | 70,0 % EX (según la model card del autor) | No disponible en la información | Hugging Face |
| OpenAI gpt-6-luna | API en la nube | No disponible | 75,0 % EX E-Commerce 20; 83,0 % EX Spider Dev 100 | Propietaria | API |
| OpenAI gpt-4.1-mini | API en la nube | No disponible | 80,0 % EX E-Commerce 20; 87,0 % EX Spider Dev 100 | Propietaria | API |

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay evaluación independiente publicada en la información disponible.
- El modelo solo declara soporte de inglés; las preguntas en castellano u otros idiomas no están cubiertas oficialmente.
- La longitud de contexto no está documentada en la model card; esquemas muy grandes pueden exceder la ventana práctica y provocar truncamientos.
- Riesgo de alucinación en nombres de columnas o tablas cuando el esquema es ambiguo o incompleto; el bucle de autocorrección con errores de ejecución mitiga pero no elimina este riesgo.
- El rendimiento en dialectos distintos de SQLite (PostgreSQL, MySQL, DuckDB) solo está respaldado por etiquetas del repositorio, sin benchmarks publicados.
- La build Q8_0 con autocorrección tiene una latencia declarada de 509 ms, pero el flujo de dos pasadas en caso de error puede duplicar el coste por consulta.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones derivadas del modelo base Qwen2.5-Coder.
- El repositorio ocupa 10,8 GB aunque solo se distribuye un checkpoint Q8_0 de 1,65 GB; hay que seleccionar explícitamente el archivo `SLMAgents-Text2SQL-R1-1.5B-Q8_0.gguf`.

## Enlaces
- Repositorio Hugging Face (GGUF): https://huggingface.co/slmagents/Text2SQL-R1-1.5B-GGUF
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección Text2SQL-R1: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentación del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
