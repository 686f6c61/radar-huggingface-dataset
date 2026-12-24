# slmagents/slm-agents-text-2-sql-1.5b-GGUF

## Resumen

SLMAgents Text2SQL-R1-1.5B-GGUF es la distribucion cuantizada en formato GGUF del modelo SLMAgents-Text2SQL-R1-1.5B, desarrollado por slmagents y especializado en traduccion de lenguaje natural a SQL (text-to-SQL / NL2SQL). Se construye sobre una base de tipo Qwen2.5-Coder de 1.543.714.304 parametros y anade un flujo de razonamiento con etiquetas think y autocorreccion iterativa cuando la consulta generada falla al ejecutarse contra la base de datos.

El paquete publica unicamente un checkpoint Q8_0 calibrado con imatrix, de 1,65 GB, pensado para Ollama, LM Studio y llama.cpp. El autor declara un 85,0 % de exactitud de ejecucion y un 100 % de SQL valido y ejecutable tanto en Spider 1.0 Dev como en un conjunto propio de comercio electronico de 15 tablas, con una latencia media de 509 ms en el conjunto de comercio electronico.

Su relevancia actual radica en que demuestra que un modelo de 1,5 B puede igualar o superar en ejecucion SQL a APIs en la nube mucho mayores con un coste de inferencia muy inferior, y que puede desplegarse integramente en local en equipos modestos con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder-only derivado de Qwen2.5-Coder (base slmagents/SLMAgents-Text2SQL-R1-1.5B) |
| Parametros totales | 1.543.714.304 (1,5 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa n_ctx=4096) |
| Tipos de cuantizacion | GGUF Q8_0 con calibracion imatrix (checkpoint unico publicado); el modelo base dispone de variantes MLX 8-bit y ONNX INT4 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo SLMAgents-Text2SQL-R1-1.5B-Q8_0.gguf, 1,65 GB) |

## Arquitectura y entrenamiento

El modelo es una derivacion de Qwen2.5-Coder de 1,5 B parametros, afinada como asistente de generacion de SQL. Incorpora un modo de razonamiento con etiquetas think que el autor relaciona con el estilo R1 y con tecnicas de self-correction y weight-space-programming, de modo que el modelo puede diagnosticar un error de ejecucion SQL y devolver una consulta corregida en un segundo turno. En la model card el pipeline propuesto ejecuta la SQL generada contra SQLite y, si hay error, reinyecta el mensaje de error al modelo para una pasada de reparacion.

Los conjuntos de datos citados son trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. La version GGUF se cuantiza a Q8_0 con matriz de importancia (imatrix), con el objetivo de conservar el comportamiento del checkpoint ganador del autor en tareas de ejecucion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO. El dialecto objetivo principal es SQLite, y las etiquetas indican compatibilidad declarada con PostgreSQL, MySQL y DuckDB.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y de un esquema DDL en SQLite.
- Razonamiento paso a paso mediante etiquetas think y autocorreccion ante errores de ejecucion devueltos por la base de datos.
- Manejo de esquemas con multiples tablas, claves foraneas no coincidentes, valores NULL y agregaciones multi-tabla, segun el benchmark de comercio electronico de 15 tablas del autor.
- Soporte de conversaciones multi-turno (etiqueta conversational), necesario para el bucle de reparacion SQL.
- Generacion de codigo SQL en el contexto de un asistente de bases de datos; no se declara tool calling explicito en la informacion disponible.
- Uso en modo agente local: la model card lo orienta a agentic-ai y edge-ai con ollama, lm-studio y llama-cpp.
- Capacidad multilingue limitada: solo ingles declarado.

## Casos de uso

- Asistentes de consulta para bases SQLite locales: el modelo recibe el DDL y la pregunta, genera la SQL y, si falla, reinyecta el error para corregirla; su tamano de 1,5 B permite ejecutarlo en el mismo portatil que hospeda la base de datos.
- Generacion de informes de negocio sobre esquemas de comercio electronico: el autor valida un esquema de 15 tablas con claves foraneas no coincidentes, util para preguntas como ranking de clientes o agregaciones por estado de pedido.
- Integracion en agentes conversacionales de BI: el modelo admite conversaciones multi-turno, de modo que un agente puede mantener el historial de reparaciones y reiterar la consulta hasta obtener SQL ejecutable.
- Despliegue en edge y entornos sin red: al cabe en un GGUF Q8_0 de 1,65 GB y estar orientado a Ollama, LM Studio y llama.cpp, es adecuado para entornos industriales, IoT o aire aislado donde no se permite enviar esquemas a una API externa.
- Prototipado de pipelines NL2SQL con llama-cpp-python: el ejemplo de la model card ejecuta SQLite, captura el sqlite3.Error y solicita al modelo la SQL corregida, lo que sirve como base reutilizable en notebooks y pruebas automatizadas.
- Traduccion de preguntas de usuario a consultas en endpoints internos con requisitos de baja latencia: el autor reporta 509 ms de latencia media en su suite de comercio electronico, suficiente para respuestas interactivas.
- Filtrado y normalizacion de datos en scripts batch: el modelo puede generar consultas con condiciones NULL y filtros complejos sobre tablas normalizadas, reduciendo el codigo manual en tareas de extraccion repetitivas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (evaluacion zero-shot con ejecucion SQLite; en el model-index ambos conjuntos se reportan con 85 % de exactitud de ejecucion y 100 % de SQL valido):

| Modelo | Parametros / tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider norm. exact match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (self-correct + exec-vote) | 1,5 B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0, self-correct) | 1,5 B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-pass greedy) | 1,5 B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (CPU INT4, 1-pass) | 998 MB | 75,0 % | 100,0 % | 80,0 % | 97,0 % | 44,0 % | 2566 ms |
| OpenAI gpt-6-luna | API en la nube | 75,0 % | 100,0 % | 83,0 % | 100,0 % | 22,0 % | 2346 ms |
| OpenAI gpt-5.6-luna | API en la nube | 75,0 % | 100,0 % | 85,0 % | 100,0 % | 16,0 % | 2256 ms |
| OpenAI gpt-4.1-mini | API en la nube | 80,0 % | 100,0 % | 87,0 % | 100,0 % | no disponible | no disponible |

En el model-index oficial, los dos resultados registrados para SLMAgents Text2SQL-R1-1.5B son: Spider 1.0 Dev (zero-shot SQLite execution) con 85 % de exactitud de ejecucion y 100 % de SQL ejecutable valido; y SLMAgents Production E-Commerce 15-Table Benchmark con 85 % de exactitud de ejecucion y 100 % de SQL ejecutable valido. Ninguna de las metricas aparece marcada como verificada.

## Requisitos de hardware

- Inferencia en CPU: el GGUF Q8_0 ocupa 1,65 GB y la comparativa del autor incluye una variante ONNX INT4 de 998 MB para ejecucion integra en CPU, con 2566 ms de latencia media. El Q8_0 es ejecutable en CPU, aunque con mayor consumo de memoria y menor velocidad que la variante INT4.
- Inferencia en GPU de consumo: los 1,65 GB de Q8_0 caben sin problema en tarjetas de 6 a 8 GB, como RTX 3060, RTX 4060 o superiores; con offload completo (`n_gpu_layers=-1`) el modelo reside integramente en VRAM junto con un contexto de 4096 tokens.
- GPU de datacenter: no se requieren A100 ni H100 para este modelo; H100 o A100 solo tendrian sentido para servir muchas peticiones concurrentes, escenario para el que no hay datos publicados.
- Opciones de despliegue: Ollama (`ollama run hf.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF`), LM Studio, llama.cpp y llama-cpp-python. La model card no menciona vLLM ni TGI para esta variante GGUF.
- Latencia y throughput: el autor reporta 509 ms de latencia media por consulta en la suite de comercio electronico con Q8_0 y autocorreccion, y 6624 ms para el checkpoint completo con voto por ejecucion. No se publican cifras de throughput en peticiones por segundo.
- Contexto practico: el ejemplo oficial fija n_ctx=4096, razonable para DDL de esquemas medianos y preguntas en lenguaje natural.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B-GGUF | 1,5 B (1,65 GB) | no disponible (ejemplo con 4096) | 85,0 % EX en E-Commerce 20; 80,0 % EX en Spider Dev 100 (GGUF Q8_0, 509 ms) | Apache 2.0 | Hugging Face, Ollama, LM Studio, llama.cpp |
| SLMAgents Text2SQL-R1-1.5B (pesos completos, self-correct + exec-vote) | 1,5 B | no disponible | 85,0 % EX en E-Commerce 20; 85,0 % EX en Spider Dev 100; 6624 ms | Apache 2.0 | Hugging Face |
| OpenAI gpt-6-luna | API en la nube (tamano no disponible) | no disponible | 75,0 % EX en E-Commerce 20; 83,0 % EX en Spider Dev 100; 2346 ms | propietaria | API de pago |
| OpenAI gpt-4.1-mini | API en la nube (tamano no disponible) | no disponible | 80,0 % EX en E-Commerce 20; 87,0 % EX en Spider Dev 100 | propietaria | API de pago |
| Defog SQLCoder-7B-2 | 7 B (4,1 GB segun la model card) | no disponible | 70,0 % EX en E-Commerce 20 segun el autor (el resto de metricas no disponibles) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

Las cifras de los modelos de terceros provienen de la tabla comparativa del autor y no estan verificadas de forma independiente. El modelo base MLX 8-bit y la variante ONNX INT4 aparecen en la misma tabla con 75,0 % de EX en E-Commerce 20 y 80,0 % en Spider Dev 100 en modo de una sola pasada.

## Limitaciones y advertencias

- Sesgos: no hay informacion publicada sobre sesgos del modelo; al derivar de Qwen2.5-Coder y de datasets en ingles, su comportamiento fuera de dominios de bases de datos esta poco estudiado.
- Riesgo de alucinacion: el modelo puede inventar columnas o tablas inexistentes; la model card mitiga el riesgo con ejecucion real y reparacion, pero no elimina el problema, especialmente si el DDL esta incompleto o hay dialectos no cubiertos.
- Idiomas: solo se declara ingles; las preguntas en castellano o en otros idiomas no estan soportadas de forma oficial y pueden degradar la calidad del SQL.
- Contexto: no se especifica la longitud de contexto del modelo base; el ejemplo usa 4096 tokens, por lo que esquemas grandes con muchas tablas o documentacion extensa pueden no caber en una sola peticion.
- Dialectos SQL: aunque las etiquetas mencionan SQLite, PostgreSQL, MySQL y DuckDB, las evaluaciones publicadas son sobre ejecucion en SQLite; el rendimiento en otros motores no esta respaldado por benchmarks.
- Licencia: Apache 2.0 permite uso comercial y modificaciones, pero conviene conservar el aviso de licencia y las atribuciones del modelo base y de los datasets citados.
- Evaluacion: los benchmarks del autor no estan verificados de forma independiente y los conjuntos propios (E-Commerce 20) pueden favorecer al modelo; las metricas de Spider se refieren a un subconjunto estratificado de 100 consultas, no al conjunto dev completo.
- Produccion: el flujo de autocorreccion consume mas tokens y latencia que una generacion simple; debe validarse el SQL antes de ejecutarlo contra bases de datos de produccion y establecer permisos de solo lectura.
- Variante GGUF: solo se publica el checkpoint Q8_0; quien necesite cuantizaciones menores (Q4, Q5) debera generarlas a partir del modelo base, con el posible impacto en exactitud de ejecucion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-GGUF
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion Text2SQL-R1: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Benchmark del autor (E-Commerce 20): https://huggingface.co/datasets/slmagents/ecommerce-sql-20
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
