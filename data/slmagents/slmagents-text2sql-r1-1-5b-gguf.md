# slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF

## Resumen

SLMAgents-Text2SQL-R1-1.5B-GGUF es la distribucion cuantizada en formato GGUF (Q8_0, calibrada con imatrix) del modelo SLMAgents-Text2SQL-R1-1.5B, un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros (~1,5B) especializado en traduccion de lenguaje natural a SQL (text-to-SQL / NL2SQL). Lo desarrolla slmagents y se deriva de la familia Qwen2.5-Coder, con un entrenamiento orientado a razonamiento estilo R1, autocorreccion mediante etiquetas think y tecnicas de weight-space programming.

El modelo resuelve un problema muy concreto: generar consultas SQL ejecutables y correctas a partir de un esquema de base de datos y una pregunta en lenguaje natural, con capacidad de diagnostico y correccion cuando la primera consulta falla al ejecutarse. Su relevancia actual radica en que ofrece un rendimiento declarado del 85,0% de Execution Accuracy y 100% de SQL valido ejecutable en benchmarks de ejecucion SQLite, con un peso de solo 1,65 GB, lo que permite desplegarlo en local o en el edge con Ollama, LM Studio o llama.cpp sin depender de APIs en la nube.

La ficha se centra en la variante GGUF Q8_0, que es la unica que se distribuye en este repositorio y la que el autor identifica como "winning build" con una latencia declarada de 509 ms por consulta en el benchmark de comercio electronico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-Coder (no disponible el detalle exacto de capas y dimensiones) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso fija n_ctx=4096) |
| Tipos de cuantizacion | GGUF Q8_0 calibrado con imatrix (unico checkpoint incluido en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0, ~1,65 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de ~1,5B parametros construido sobre Qwen2.5-Coder, una familia optimizada para generacion de codigo. Sobre esa base, slmagents aplica un entrenamiento especializado en text-to-SQL con un enfoque de razonamiento estilo R1: el modelo puede emitir etiquetas think antes de la respuesta final, lo que habilita un modo de autocorreccion en el que, ante un error de ejecucion SQL, se le puede realimentar el mensaje de error para que diagnostique el fallo de esquema y devuelva una consulta corregida. La model card menciona tambien weight-space programming como tecnica de entrenamiento, aunque no se detalla su implementacion.

Los datasets citados en la model card son trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. No se especifica el numero total de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La cuantizacion GGUF Q8_0 se ha calibrado con imatrix, lo que segun el autor permite conservar el rendimiento del checkpoint original (85,0% de Execution Accuracy) en un fichero de 1,65 GB.

## Capacidades

- Generacion de consultas SQL a partir de esquema DDL y pregunta en lenguaje natural, orientada a SQLite, PostgreSQL, MySQL y DuckDB segun las etiquetas del modelo.
- Razonamiento previo a la respuesta mediante etiquetas think (modo R1), util para consultas complejas con multiples tablas y agregaciones.
- Autocorreccion: ante un error de ejecucion, el modelo puede recibir el mensaje de error y devolver una consulta corregida.
- Soporte de conversaciones multi-turno (etiqueta conversational) para iterar sobre la consulta.
- Capacidad de manejo de esquemas de produccion con claves foraneas no coincidentes, trampas de NULL y agregaciones multi-tabla, segun los benchmarks declarados por el autor.
- Generacion de codigo en general, heredada de la base Qwen2.5-Coder, aunque el foco declarado es SQL.
- No se declaran capacidades de vision, audio, tool calling explicito ni agentes multi-paso mas alla del bucle de autocorreccion.

## Casos de uso

- Asistentes de analitica de datos en local: el modelo recibe el DDL de un esquema y una pregunta de negocio y devuelve una consulta SQL ejecutable, con la ventaja de que corre en 1,65 GB sin enviar datos sensibles a la nube.
- Generacion de SQL en pipelines de BI y ETL: integrado via llama-cpp-python o Ollama, puede transformar preguntas de analistas en consultas para SQLite, PostgreSQL, MySQL o DuckDB dentro de un flujo automatizado.
- Autocorreccion de consultas en produccion: el bucle de realimentacion de errores de ejecucion descrito en la model card permite reintentar la generacion cuando la primera consulta falla, lo que reduce la tasa de fallos en entornos reales.
- Despliegue en edge y dispositivos con recursos limitados: con 1,65 GB en Q8_0 y latencias declaradas de ~509 ms, es viable en portatiles, mini-PC o entornos sin GPU dedicada.
- Educacion y formacion en SQL: el modo de razonamiento con etiquetas think permite mostrar el proceso de construccion de la consulta, util en herramientas de aprendizaje.
- Prototipado rapido de interfaces de consulta en lenguaje natural sobre bases de datos internas, usando Ollama con un solo comando.
- Evaluacion de esquemas y deteccion de ambiguedades: al recibir el DDL completo, el modelo puede senalar tablas o columnas relevantes antes de generar la consulta, aunque esta capacidad no esta documentada de forma explicita.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Com Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Com) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0% | 100,0% | 85,0% | 100,0% | 45,0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0% | 100,0% | 80,0% | 98,0% | 44,0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0% | 90,0% | 80,0% | 97,0% | 44,0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1,5B (998 MB) | 75,0% | 100,0% | 80,0% | 97,0% | 44,0% | 2566 ms |
| OpenAI gpt-6-luna | Cloud API | 75,0% | 100,0% | 83,0% | 100,0% | 22,0% | 2346 ms |
| OpenAI gpt-5.6-luna | Cloud API | 75,0% | 100,0% | 85,0% | 100,0% | 16,0% | 2256 ms |
| OpenAI gpt-4.1-mini | Cloud API | 80,0% | 100,0% | 87,0% | 100,0% | 2 (dato truncado) | No disponible |

Nota: la fila de gpt-4.1-mini aparece truncada en la informacion proporcionada; no se dispone del valor completo de Normalized Exact Match ni de la latencia. Los benchmarks de Spider Dev 100 se describen como un subconjunto estratificado de 100 consultas sobre las 19 bases SQLite de desarrollo (seed=42, sin solapamiento con entrenamiento). El benchmark E-Commerce 20 usa un esquema de produccion de 15 tablas no visto durante el entrenamiento. El autor declara que el build GGUF Q8_0 alcanza 85,0% de Execution Accuracy y 100% de SQL valido ejecutable en Spider 1.0 Dev segun el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,65 GB para los pesos en Q8_0, mas overhead de contexto (el ejemplo usa n_ctx=4096). En la practica, entre 2 y 3 GB de VRAM o memoria unificada son suficientes.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) puede ejecutarlo con todas las capas en GPU (n_gpu_layers=-1). En GPUs de datacenter (A100, H100) el modelo queda infrautilizado; es mas adecuado para edge.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, y tambien en CPU pura (el autor reporta 2566 ms en la variante ONNX INT4 para CPU).
- Opciones de despliegue: Ollama (ollama run hf.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF), LM Studio, llama.cpp y llama-cpp-python. No se mencionan vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: el autor declara 509 ms de latencia media por consulta en el benchmark E-Commerce 20 con el build Q8_0 en modo Self-Correct, frente a 6624 ms del modelo base sin cuantizar en el mismo escenario. No se proporciona throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents-Text2SQL-R1-1.5B-GGUF | 1,5B | No disponible | 85,0% EX en E-Commerce 20 y Spider Dev 100 (autor) | Apache 2.0 | GGUF en Hugging Face, Ollama, LM Studio |
| Defog SQLCoder-7B-2 | 7B | No disponible en la informacion | 70,0% EX en E-Commerce 20 (autor) | No disponible en la informacion | Hugging Face (4,1 GB) |
| OpenAI gpt-6-luna | Cloud API | No disponible | 75,0% EX en E-Commerce 20, 83,0% en Spider Dev 100 (autor) | Propietaria | API en la nube |
| OpenAI gpt-4.1-mini | Cloud API | No disponible | 80,0% EX en E-Commerce 20, 87,0% en Spider Dev 100 (autor) | Propietaria | API en la nube |

El autor situa al modelo por delante de SQLCoder-7B-2 en +15,0 puntos de Execution Accuracy con un tamano 2,5 veces menor, y por delante de gpt-6-luna en +10,0 puntos con una latencia 4,6 veces menor en el benchmark E-Commerce 20. Estas comparaciones son declaraciones del autor y no han sido verificadas de forma independiente.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y aparecen como no verificados (verified: false) en el model-index; conviene validarlos en el esquema y el dominio propios antes de confiar en ellos.
- El modelo solo declara soporte de ingles; las preguntas en otros idiomas, incluido el castellano, pueden degradar la calidad de la consulta generada.
- La longitud de contexto no esta documentada; el ejemplo de uso fija n_ctx=4096, por lo que esquemas muy grandes pueden no caber y requerir truncado o seleccion previa de tablas.
- Riesgo de alucinacion de columnas, tablas o funciones SQL no presentes en el esquema, especialmente en esquemas con nombres poco descriptivos o sin claves foraneas explicitas.
- El modo de autocorreccion depende de ejecutar la consulta y realimentar el error; en entornos sin acceso a la base de datos durante la generacion, la tasa de exito puede ser inferior a la reportada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder tiene su propia licencia que conviene revisar antes de redistribuir.
- El repositorio incluye solo el checkpoint Q8_0; no se ofrecen variantes mas pequenas (Q4, Q5) en este repo, lo que limita el despliegue en dispositivos con menos de 2 GB de memoria.
- El rendimiento en motores distintos de SQLite (PostgreSQL, MySQL, DuckDB) se menciona en las etiquetas pero no se aportan benchmarks especificos para ellos.
- La fecha de creacion del repositorio (diciembre de 2026) y el numero reducido de descargas (351) y likes (0) indican un modelo reciente con poca validacion comunitaria.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion Text2SQL-R1: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
