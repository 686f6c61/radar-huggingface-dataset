# slmagents/Text2SQL-R1-1.5B-GGUF

## Resumen

Text2SQL-R1-1.5B-GGUF es la version cuantizada en formato GGUF del modelo slmagents/Text2SQL-R1-1.5B, un modelo de lenguaje especializado en traduccion de lenguaje natural a SQL (text-to-SQL) desarrollado por slmagents. Se basa en la arquitectura Qwen2.5-Coder de 1.5B parametros (1.543.714.304 pesos en total) y ha sido ajustado con tecnicas de razonamiento estilo R1, auto-correccion y weight-space programming para generar consultas SQL ejecutables.

El modelo resuelve el problema de convertir preguntas en lenguaje natural en SQL valido para motores como SQLite, PostgreSQL, MySQL y DuckDB, incorporando un modo de auto-correccion que detecta errores de ejecucion y regenera la consulta. Su relevancia radica en que, con solo 1.65 GB en cuantizacion Q8_0, alcanza un 85% de Execution Accuracy y un 100% de SQL valido en el benchmark Spider 1.0 Dev, superando en precision y velocidad a modelos mucho mayores como SQLCoder-7B-2 y a APIs comerciales como gpt-6-luna.

Esta version GGUF esta calibrada con imatrix y pensada para despliegue local en Ollama, LM Studio y llama.cpp, lo que permite ejecutar text-to-SQL en entornos edge o sin conexion a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder) |
| Parametros totales | 1.543.714.304 (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ejemplo de uso con n_ctx=4096) |
| Tipos de cuantizacion | GGUF Q8_0 (calibrado con imatrix); el repo base ofrece MLX 8-bit y ONNX INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de la familia Qwen2.5-Coder de 1.5B parametros, una arquitectura transformer decoder-only con atencion causal estandar. Sobre esa base, slmagents aplica un ajuste orientado a text-to-SQL con tecnicas de razonamiento estilo R1 (etiquetas think), auto-correccion mediante re-ejecucion de la consulta SQL generada y weight-space programming. El entrenamiento utiliza los datasets trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider.

La cuantizacion GGUF Q8_0 se ha realizado con calibracion imatrix, lo que segun el autor permite conservar el rendimiento del checkpoint original: la version GGUF mantiene el 85% de Execution Accuracy en E-Commerce 20 y el 80% en Spider Dev 100, con una latencia media de 509 ms frente a los 6624 ms del modelo base con Self-Correct + Exec-Vote. El modelo incorpora un mecanismo de auto-correccion en el que, si la consulta falla al ejecutarse contra la base de datos, se reintenta con el mensaje de error como contexto.

## Capacidades

- Generacion de consultas SQL a partir de esquemas DDL y preguntas en lenguaje natural.
- Soporte de multiples dialectos SQL: SQLite, PostgreSQL, MySQL y DuckDB.
- Razonamiento con etiquetas think para descomponer la consulta antes de generarla.
- Auto-correccion: detecta errores de ejecucion SQL y regenera la consulta corregida.
- Soporte de esquemas complejos con multiples tablas, claves foraneas no coincidentes, trampas NULL y agregaciones multi-tabla.
- Ejecucion local en entornos edge mediante llama.cpp, Ollama y LM Studio.
- Generacion de SQL valido y ejecutable (100% de SQL valido declarado en los benchmarks).
- Capacidad de conversacion multi-turno para iterar sobre la consulta (formato chat con roles system/user/assistant).

## Casos de uso

- Asistentes de analitica empresarial: el modelo permite que usuarios no tecnicos formulen preguntas en lenguaje natural sobre bases de datos de negocio y obtengan SQL ejecutable, con auto-correccion integrada que reduce los errores de sintaxis en esquemas complejos de 15 tablas.
- Integracion en pipelines de BI y reporting: puede generar consultas para dashboards y herramientas de visualizacion (Metabase, Superset) a partir de preguntas en lenguaje natural, con latencia de 509 ms en Q8_0 que lo hace apto para uso interactivo.
- Chatbots de soporte a desarrolladores: como asistente local que traduce requisitos funcionales en consultas SQL para equipos de backend, sin enviar esquemas de base de datos a servicios en la nube.
- Automatizacion de migraciones y auditorias: el modelo puede generar consultas de verificacion y comparacion entre esquemas en distintos motores SQL (PostgreSQL, MySQL, DuckDB) gracias a su soporte multi-dialecto.
- Educacion y formacion en SQL: permite a estudiantes practicar consultas complejas con un modelo local que explica y corrige sus intentos, ejecutando las consultas contra una base SQLite real.
- Agentes autonomos de base de datos: se integra en flujos agenticos donde el modelo genera SQL, lo ejecuta, interpreta errores y corrige en bucle, gracias a su soporte de auto-correccion y formato conversacional.
- Procesamiento de datos en entornos sin conexion: al ser un modelo GGUF de 1.65 GB ejecutable con llama.cpp, puede desplegarse en dispositivos edge o entornos air-gapped donde no se permite acceso a APIs externas.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index y la model card del autor (no verificados de forma independiente):

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Com Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Com) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1.5B (1.65 GB) | 85.0% | 100.0% | 85.0% | 100.0% | 45.0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1.5B (1.65 GB) | 85.0% | 100.0% | 80.0% | 98.0% | 44.0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1.5B (1.65 GB) | 75.0% | 90.0% | 80.0% | 97.0% | 44.0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1.5B (998 MB) | 75.0% | 100.0% | 80.0% | 97.0% | 44.0% | 2566 ms |
| OpenAI gpt-6-luna | Cloud API | 75.0% | 100.0% | 83.0% | 100.0% | 22.0% | 2346 ms |
| OpenAI gpt-5.6-luna | Cloud API | 75.0% | 100.0% | 85.0% | 100.0% | 16.0% | 2256 ms |
| OpenAI gpt-4.1-mini | Cloud API | 80.0% | no disponible | no disponible | no disponible | no disponible | no disponible |
| Defog SQLCoder-7B-2 | 7B (4.1 GB) | 70.0% | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun el autor, el modelo GGUF Q8_0 supera a gpt-6-luna en 10 puntos de Execution Accuracy en E-Commerce 20 con una latencia 4.6 veces menor, y a SQLCoder-7B-2 en 15 puntos con un tamano 2.5 veces menor.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1.8-2.5 GB para el archivo Q8_0 de 1.65 GB con contexto de 4096 tokens; el modelo ONNX INT4 del mismo autor ocupa 998 MB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien puede ejecutarse en CPU con llama.cpp o en Apple Silicon via MLX.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM, y en modo CPU puro con el formato ONNX INT4.
- Opciones de despliegue: Ollama (ollama run hf.co/slmagents/Text2SQL-R1-1.5B-GGUF), LM Studio, llama.cpp y llama-cpp-python; el modelo base tambien tiene variantes MLX 8-bit y ONNX INT4.
- Latencia y throughput estimados: 509 ms de latencia media en E-Commerce 20 con Q8_0 y auto-correccion (dato declarado por el autor); 2566 ms en la version ONNX INT4 pura en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Execution Accuracy (E-Commerce 20) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0) | 1.5B | no disponible | 85.0% | Apache 2.0 | Hugging Face, Ollama |
| Defog SQLCoder-7B-2 | 7B | no disponible | 70.0% | no disponible | Hugging Face |
| OpenAI gpt-6-luna | Cloud API | no disponible | 75.0% | Propietaria | API OpenAI |
| OpenAI gpt-4.1-mini | Cloud API | no disponible | 80.0% | Propietaria | API OpenAI |

El modelo de slmagents ofrece el mejor equilibrio tamano/precision de la comparativa: con 1.5B parametros y 1.65 GB iguala o supera a SQLCoder-7B-2 (7B, 4.1 GB) y a APIs comerciales, con licencia Apache 2.0 permisiva y despliegue local.

## Limitaciones y advertencias

- El modelo solo soporta ingles (idioma declarado: en); las preguntas en castellano u otros idiomas pueden degradar la calidad de la consulta generada.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; el campo "verified" del model-index es false en todas las metricas.
- El benchmark E-Commerce 20 es un conjunto propio del autor (slmagents/ecommerce-sql-20), no un estandar de la comunidad, lo que limita la comparabilidad externa.
- La longitud de contexto no esta especificada en la informacion disponible; el ejemplo de uso emplea n_ctx=4096, por lo que esquemas muy extensos pueden requerir truncado o estrategias de compresion.
- Riesgo de alucinacion en nombres de columnas, tablas o funciones SQL cuando el esquema es ambiguo o incompleto; la auto-correccion mitiga pero no elimina este riesgo.
- El modelo esta especializado exclusivamente en text-to-SQL; no es adecuado para tareas generales de generacion de texto, razonamiento abierto o vision.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder tiene su propia licencia que conviene revisar antes de redistribuir derivados.
- El repo GGUF solo incluye el checkpoint Q8_0; no se ofrecen otras cuantizaciones (Q4_K_M, Q5_K_M) en este repositorio, lo que limita el ajuste fino de memoria en dispositivos muy restringidos.
- Las metricas de latencia dependen del hardware y de la configuracion de llama.cpp; los 509 ms declarados no son extrapolables a cualquier entorno.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/slmagents/Text2SQL-R1-1.5B-GGUF
- Modelo base: https://huggingface.co/slmagents/Text2SQL-R1-1.5B
- Coleccion Text2SQL-R1: https://huggingface.co/collections/slmagents
- Space de demostracion: https://huggingface.co/spaces/slmagents/SLM-Agents
- Documentacion: https://www.slmagents.ai/sql.html
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
