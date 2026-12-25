# slmagents/Text2SQL-R1-1.5B-GGUF

## Resumen
SLMAgents Text2SQL-R1-1.5B-GGUF es una distribucion cuantizada en formato GGUF del modelo SLMAgents-Text2SQL-R1-1.5B, publicado por slmagents y especializado en traduccion de lenguaje natural a SQL (text-to-SQL). Deriva de Qwen2.5-Coder y esta afinado para generar consultas SQL ejecutables sobre esquemas de bases de datos relacionales (SQLite, PostgreSQL, MySQL y DuckDB), con un flujo de razonamiento y autocorreccion basado en etiquetas think.

El modelo cuenta con 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y se distribuye como un unico checkpoint Q8_0 calibrado con imatrix de 1,65 GB, pensado para ejecutarse en local con Ollama, LM Studio o llama.cpp. Su propuesta es ofrecer precision competitiva frente a modelos propietarios en la tarea concreta de generacion de SQL, con una huella de memoria reducida y latencias de decenas o centenas de milisegundos por consulta.

Es relevante ahora porque demuestra que un modelo pequeno y especializado, empaquetado en GGUF con cuantizacion Q8_0, puede alcanzar cifras declaradas por el autor del 85,0 % de exactitud de ejecucion y 100 % de SQL valido en benchmarks de SQLite, lo que lo hace viable para despliegues en edge, agentes de datos y automatizacion de consultas sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen2.5-Coder (no disponible el detalle exacto de capas y atencion) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea n_ctx=4096 |
| Tipos de cuantizacion | GGUF Q8_0 (unico checkpoint incluido), calibrado con imatrix |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 10,8 GB; fichero Q8_0 de 1,65 GB) |

## Arquitectura y entrenamiento
El modelo base es slmagents/SLMAgents-Text2SQL-R1-1.5B, un transformer de aproximadamente 1,5B parametros construido sobre Qwen2.5-Coder y orientado a la generacion y correccion de SQL. La distribucion GGUF aplica cuantizacion Q8_0 calibrada con imatrix y conserva unicamente el checkpoint que el autor identifica como ganador, con el objetivo de que la descarga desde Ollama recupere exactamente la variante evaluada.

Los datos de entrenamiento citados en la model card son trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider, dos conjuntos orientados a text-to-SQL. La model card menciona tecnicas de razonamiento y autocorreccion mediante etiquetas think, ademas de weight-space-programming como etiqueta descriptiva; no se detallan el numero total de tokens, la composicion exacta del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican innovaciones adicionales de atencion o decodificacion.

## Capacidades
- Generacion de consultas SQL a partir de esquemas DDL y preguntas en lenguaje natural.
- Razonamiento interno con etiquetas think y autocorreccion a partir de errores de ejecucion devueltos por el motor SQL.
- Generacion de SQL valido y ejecutable orientado a SQLite, PostgreSQL, MySQL y DuckDB segun las etiquetas del modelo.
- Soporte de conversaciones multi-turno basicas para reintentar y corregir consultas fallidas.
- Uso en entornos locales y edge mediante llama.cpp, Ollama y LM Studio.
- Integracion en pipelines de agentes de datos que ejecutan SQL y realimentan errores al modelo.
- Capacidad multilingue limitada: el modelo declara unicamente ingles.

## Casos de uso
- Asistentes de consulta sobre bases de datos internas: el modelo recibe el DDL del esquema y una pregunta del usuario y devuelve una consulta SQL lista para ejecutar, por lo que resulta adecuado para herramientas de analitica self-service en las que el coste por consulta debe ser bajo.
- Autocorreccion de SQL en produccion: tras ejecutar la consulta, si el motor devuelve un error, se reinyecta el mensaje en la conversacion y el modelo reescribe la consulta; el flujo de ejemplo de la model card implementa exactamente este patron en SQLite.
- Agentes de datos y automatizacion de tareas analiticas: el modelo puede actuar como componente de generacion de SQL dentro de un pipeline agentico que planifica, ejecuta y valida consultas sobre PostgreSQL o MySQL.
- Despliegue local en estaciones de trabajo y equipos edge: al ocupar 1,65 GB en Q8_0, se puede ejecutar con Ollama o llama.cpp en portatiles y mini-PC con GPU consumer, sin necesidad de enviar esquemas ni datos a la nube.
- Generacion de consultas para herramientas de business intelligence: permite convertir preguntas de negocio en consultas SQL sobre esquemas normalizados de muchas tablas, como el esquema de comercio electronico de 15 tablas empleado por el autor en sus pruebas.
- Prototipado y evaluacion de pipelines text-to-SQL: sirve como modelo de referencia ligero para comparar estrategias de prompting, autocorreccion y realimentacion de errores antes de escalar a modelos mayores.
- Educacion y generacion de ejemplos SQL: puede producir consultas de ejemplo sobre un esquema didactico y corregirlas cuando el alumno o el motor detectan errores.

## Benchmarks y rendimiento
Los datos siguientes proceden del model-index de la model card y estan declarados por el autor (verified: false). No se han publicado otros resultados en la informacion disponible.

| Dataset / tarea | Metrica | Valor |
|---|---|---|
| Spider 1.0 Dev (zero-shot, ejecucion SQLite) | Execution Accuracy (%) | 85,0 |
| Spider 1.0 Dev (zero-shot, ejecucion SQLite) | Valid Executable SQL (%) | 100,0 |
| SLMAgents Production E-Commerce 15-Table Benchmark | Execution Accuracy (%) | 85,0 |
| SLMAgents Production E-Commerce 15-Table Benchmark | Valid Executable SQL (%) | 100,0 |

Ademas, la model card incluye una tabla comparativa declarada por el autor en la que la variante GGUF Q8_0 con autocorreccion obtiene 85,0 % de exactitud de ejecucion en E-Commerce 20, 80,0 % en Spider Dev 100, 98,0 % de SQL valido y una latencia media de 509 ms en E-Commerce. Estas cifras son afirmaciones del autor y no estan verificadas de forma independiente.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,65 GB para el fichero Q8_0 en memoria, con margen adicional para la ventana de contexto y la cache KV; con n_ctx=4096 el uso practico ronda los 2 a 3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 4060, RTX 4090 o superiores; en entornos de servidor, A100 y H100 son sobredimensionadas para este modelo, pero funcionan sin problema.
- Cabe en GPU consumer: si, en tarjetas integradas o de gama de entrada con 4 GB o mas de VRAM, y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama (comando directo con el identificador del repositorio), LM Studio, llama.cpp y llama-cpp-python; el autor no menciona soporte de vLLM ni TGI para esta variante GGUF.
- Latencia y throughput estimados: la model card declara 509 ms de latencia media por consulta en E-Commerce 20 con Q8_0 y autocorreccion; no se proporcionan cifras de tokens por segundo.

## Comparativa con modelos similares
La comparativa se basa en la tabla publicada por el autor del modelo; los valores de terceros no estan verificados de forma independiente.

| Modelo | Parametros / tamano | E-Commerce 20 EX | Spider Dev 100 EX | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0, autocorreccion) | 1,5B / 1,65 GB | 85,0 % | 80,0 % | Apache 2.0 | Hugging Face, Ollama |
| SLMAgents Text2SQL-R1-1.5B (base) | 1,5B / 1,65 GB | 85,0 % | 85,0 % | Apache 2.0 | Hugging Face |
| OpenAI gpt-6-luna | API en la nube | 75,0 % | 83,0 % | Propietaria | API |
| OpenAI gpt-5.6-luna | API en la nube | 75,0 % | 85,0 % | Propietaria | API |
| OpenAI gpt-4.1-mini | API en la nube | 80,0 % | 87,0 % | Propietaria | API |

El autor tambien menciona Defog SQLCoder-7B-2 con un 70,0 % de exactitud en sus pruebas y un tamano de 4,1 GB, pero no se dispone de la tabla completa en la informacion proporcionada para comparar todas las metricas.

## Limitaciones y advertencias
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados; conviene reproducirlos en el propio esquema antes de tomar decisiones de produccion.
- El modelo declara unicamente ingles, por lo que las preguntas en castellano u otros idiomas pueden degradar la calidad de la consulta generada.
- No se dispone de informacion sobre la longitud de contexto real soportada mas alla del ejemplo con n_ctx=4096; esquemas muy grandes pueden exceder la ventana.
- Riesgo de alucinacion en nombres de tablas y columnas cuando el esquema es ambiguo o incompleto; el flujo de autocorreccion mitiga este problema solo si se le devuelve el error real del motor.
- El modelo esta orientado a SQL y no es un asistente general; su uso fuera de la tarea text-to-SQL no esta garantizado.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a ataques de prompt injection en el esquema.
- Aunque la licencia es Apache 2.0, los modelos base y los datasets de entrenamiento pueden tener sus propias condiciones, que no se detallan en la informacion disponible.
- El repositorio pesa 10,8 GB en total, aunque el fichero Q8_0 utilizable ocupa 1,65 GB; hay que seleccionar el fichero correcto al descargar.

## Enlaces
- Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B-GGUF
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion del autor: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
