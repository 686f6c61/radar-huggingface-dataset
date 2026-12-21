# slmagents/slm-agents-text-2-sql-1.5b-GGUF

## Resumen

SLMAgents Text2SQL-R1-1.5B GGUF es la distribucion cuantizada en formato GGUF del modelo slmagents/SLMAgents-Text2SQL-R1-1.5B, un modelo de lenguaje de 1.543.714.304 parametros (aproximadamente 1.5B) especializado en traduccion de lenguaje natural a SQL (text-to-SQL). Lo desarrolla slmagents y se publica bajo licencia Apache 2.0, con un unico checkpoint Q8_0 calibrado con imatrix, pensado para ejecutarse en Ollama, LM Studio y llama.cpp. Su proposito es cubrir la generacion de consultas SQL sobre esquemas reales (SQLite, PostgreSQL, MySQL, DuckDB) en entornos locales y de borde, donde el coste de una API en la nube o la latencia de red no son aceptables.

El modelo deriva de la familia Qwen2.5-Coder y se ha ajustado con un enfoque de razonamiento estilo R1 con autocorreccion: genera etiquetas think con un borrador de consulta, ejecuta la consulta contra la base de datos y, si hay un error, produce una version corregida. El autor declara un 85,0 % de Execution Accuracy y un 100,0 % de SQL valido y ejecutable en Spider 1.0 Dev (subconjunto de 100 consultas) y en un benchmark propio de comercio electronico con 15 tablas, con una latencia declarada de 509 ms en el build GGUF Q8_0.

La relevancia actual del modelo es practica: con 1,65 GB de peso en Q8_0 y unos 10,8 GB de repositorio (que incluye varias cuantizaciones), permite integrar un generador de SQL fiable dentro de un pipeline de agentes o de una aplicacion de analitica sin depender de infraestructura GPU de gran tamano. Es un modelo de un solo idioma (ingles) y su ambito es estrictamente text-to-SQL, no un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Qwen2.5-Coder (según tags del autor); no se especifica configuracion interna en la informacion disponible |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de uso con llama-cpp-python (n_ctx=4096); no se declara un maximo oficial distinto |
| Tipos de cuantizacion | GGUF Q8_0 calibrado con imatrix (unico checkpoint publicado en este repo); el repo base dispone de otras variantes (MLX 8-bit, ONNX INT4) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base slmagents/SLMAgents-Text2SQL-R1-1.5B) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de aproximadamente 1,5B parametros, heredado de la familia Qwen2.5-Coder segun los tags del autor. El modelo base es slmagents/SLMAgents-Text2SQL-R1-1.5B, y esta publicacion es la cuantizacion Q8_0 con calibracion imatrix, que el autor presenta como el "winning build" por su equilibrio entre precision y velocidad (1,65 GB, 509 ms de latencia media en el benchmark de comercio electronico).

El entrenamiento declarado combina los datasets trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. El autor menciona tecnicas de razonamiento estilo R1, autocorreccion basada en ejecucion (el modelo recibe el error de SQLite y reescribe la consulta) y "weight-space-programming". No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se especifica si hubo decodificacion especulativa u otras optimizaciones de inferencia mas alla de la cuantizacion.

## Capacidades

- Generacion de consultas SQL a partir de un esquema DDL y una pregunta en lenguaje natural, orientada a SQLite, PostgreSQL, MySQL y DuckDB segun los tags del autor.
- Razonamiento con etiquetas think y autocorreccion: el modelo puede recibir un error de ejecucion de la base de datos y devolver una consulta corregida.
- Generacion de SQL valido y ejecutable en el 100 % de los casos declarados en los benchmarks del autor (Spider Dev 100 y E-Commerce 20).
- Soporte de conversacion multi-turno (tag conversational) para iterar sobre la consulta con el contexto del error.
- Capacidad de manejar esquemas de produccion con multiples tablas, claves foraneas no coincidentes, valores NULL y agregaciones entre tablas (segun el benchmark E-Commerce 15-Table del autor).
- Capacidad de codigo en general, heredada de la base Qwen2.5-Coder, aunque el ajuste se centra en SQL.
- No se declara soporte de tool calling, function calling, vision, audio ni agentes multi-paso fuera del bucle de autocorreccion descrito.
- Modelo unicamente en ingles; no se declara soporte multilingue.

## Casos de uso

- Asistente de analitica en local: el modelo traduce preguntas de negocio en consultas SQL sobre una base SQLite o DuckDB embebida, lo que permite construir una interfaz de "pregunta en lenguaje natural" dentro de una aplicacion de escritorio o un cuaderno sin enviar datos a la nube.
- Generacion de SQL en pipelines de datos: integrado en un script de Python con llama-cpp-python, el modelo puede generar consultas para un esquema de produccion de 15 tablas (como el benchmark E-Commerce del autor) y validarlas ejecutandolas antes de pasarlas al motor.
- Autocorreccion de consultas en produccion: el bucle descrito en la model card (enviar el error de SQLite al modelo y pedir la consulta corregida) reduce la tasa de fallo cuando el esquema cambia o la consulta inicial no es valida.
- Agente de base de datos en entornos de borde: con 1,65 GB en Q8_0 y ejecucion via Ollama o llama.cpp, el modelo cabe en un portatil o en un dispositivo con GPU integrada, lo que permite desplegar un generador de SQL sin conexion.
- Herramienta de desarrollo para ingenieros de datos: el modelo puede generar borradores de consultas para revision humana en un IDE o en un cuaderno, aprovechando su capacidad de razonamiento con etiquetas think para explicar el borrador antes de ejecutarlo.
- Educacion y prototipado: sirve para ensenar conceptos de SQL y para prototipar interfaces de consulta en lenguaje natural en cursos o demos, dado su tamano reducido y su licencia Apache 2.0.
- Evaluacion de esquemas: el modelo puede recibir un DDL y generar consultas de prueba para validar que un esquema es consultable, util en tareas de migracion o de documentacion de bases de datos.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo en la model card y en el model-index; no estan verificados de forma independiente.

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider Norm. Exact Match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1.5B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1.5B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1.5B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (CPU INT4 1-Pass) | 1.5B (998 MB) | 75,0 % | 100,0 % | 80,0 % | 97,0 % | 44,0 % | 2566 ms |
| OpenAI gpt-6-luna | API en la nube | 75,0 % | 100,0 % | 83,0 % | 100,0 % | 22,0 % | 2346 ms |
| OpenAI gpt-5.6-luna | API en la nube | 75,0 % | 100,0 % | 85,0 % | 100,0 % | 16,0 % | 2256 ms |
| OpenAI gpt-4.1-mini | API en la nube | 80,0 % | 100,0 % | 87,0 % | 100,0 % | no disponible (fila truncada en la informacion) | no disponible |

El model-index oficial del repositorio declara para SLMAgents Text2SQL-R1-1.5B un 85,0 % de Execution Accuracy y un 100,0 % de SQL valido y ejecutable en Spider 1.0 Dev (split validation) y en el benchmark SLMAgents Production E-Commerce 15-Table. El autor afirma que el build GGUF Q8_0 supera a gpt-6-luna en 10 puntos y es 4,6 veces mas rapido, y que supera a Defog SQLCoder-7B-2 en 15 puntos con un tamano 2,5 veces menor; estas comparaciones no estan verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,65 GB para el checkpoint Q8_0 en disco; en GPU, el peso ocupa del orden de 1,6-2 GB de VRAM, mas la cache KV para el contexto (con n_ctx=4096 y 1,5B de parametros, del orden de cientos de MB adicionales).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para Q8_0 (RTX 3050, RTX 4060, RTX 4090); en entornos de servidor, A100 o H100 no aportan ventaja practica dado el tamano del modelo, pero permiten mayor concurrencia.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU con llama.cpp, con latencias mayores.
- Opciones de despliegue: Ollama (`ollama run hf.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF`), LM Studio, llama.cpp y llama-cpp-python; el autor menciona tambien variantes MLX 8-bit y ONNX INT4 para CPU en el modelo base.
- Latencia y throughput estimados: el autor declara 509 ms de latencia media en el benchmark E-Commerce 20 para el build GGUF Q8_0 con autocorreccion, y 602 ms para MLX 8-bit; no se proporcionan cifras de throughput (tokens por segundo) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros / Tamano | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0) | 1,5B / 1,65 GB | 4096 tokens en el ejemplo de uso | 85,0 % EX en E-Commerce 20 y 80,0 % en Spider Dev 100 (autor) | Apache 2.0 | Hugging Face, Ollama, llama.cpp |
| Defog SQLCoder-7B-2 | 7B / 4,1 GB | no disponible | 70,0 % EX segun la comparativa del autor | no disponible en esta ficha | Hugging Face |
| OpenAI gpt-6-luna | API en la nube | no disponible | 75,0 % EX en E-Commerce 20 y 83,0 % en Spider Dev 100 (autor) | propietaria | API de OpenAI |
| OpenAI gpt-4.1-mini | API en la nube | no disponible | 80,0 % EX en E-Commerce 20 y 87,0 % en Spider Dev 100 (autor) | propietaria | API de OpenAI |

La ventaja principal del modelo frente a SQLCoder-7B-2 es el tamano (1,65 GB frente a 4,1 GB) con un rendimiento declarado superior en el benchmark del autor. Frente a los modelos en la nube, la ventaja es la ejecucion local sin coste por token ni envio de datos, a cambio de un rendimiento ligeramente inferior en Spider Dev 100 (80,0 % frente a 83,0-87,0 %).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado solo en ingles y sobre datasets de SQL en ingles (Spider, SQaLe), el rendimiento en preguntas en otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar tablas o columnas que no existen en el esquema; el autor mitiga esto con el bucle de autocorreccion basado en ejecucion, pero la consulta generada debe validarse contra la base de datos antes de usarse en produccion.
- Limitaciones de contexto o idioma: el ejemplo de uso fija n_ctx=4096; esquemas DDL muy grandes o conversaciones largas pueden exceder ese contexto. El modelo solo soporta ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; conviene revisar las obligaciones de la licencia (incluir el aviso de copyright y la licencia) al redistribuir el modelo.
- Caveats para produccion: los benchmarks son declarados por el autor y no estan verificados de forma independiente; las comparaciones con gpt-6-luna y SQLCoder-7B-2 provienen de la model card del propio autor. La latencia de 509 ms corresponde al benchmark E-Commerce 20 con autocorreccion y puede variar segun el hardware y el esquema. El repositorio ocupa 10,8 GB, por lo que conviene descargar solo el archivo Q8_0 necesario.
- Ambito limitado: el modelo esta ajustado para text-to-SQL; no es un asistente general ni soporta tool calling, vision o audio segun la informacion disponible.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-GGUF
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion Text2SQL-R1: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
