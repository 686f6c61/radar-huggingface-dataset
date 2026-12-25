# slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF

## Resumen

SLMAgents-Text2SQL-R1-1.5B-GGUF es la distribucion cuantizada en formato GGUF del modelo SLMAgents-Text2SQL-R1-1.5B, desarrollado por el proyecto slmagents y orientado especificamente a la generacion de consultas SQL a partir de lenguaje natural (text-to-SQL / NL2SQL). Se publica como un unico checkpoint Q8_0 calibrado con imatrix (1,65 GB), disenado para ejecutarse directamente en Ollama, LM Studio y llama.cpp sin friccion de conversion.

El modelo parte de una base Qwen2.5-Coder de 1,5B parametros y se ha refinado con tecnicas de weight-space programming y un esquema de razonamiento con autocorreccion mediante etiquetas think. Su propuesta de valor es un modelo pequeno, local y sin dependencia de API, con una precision declarada del 85% en ejecucion SQL sobre Spider 1.0 Dev y sobre un benchmark propio de esquema de comercio electronico de 15 tablas, con un 100% de consultas SQL validas y ejecutables en ambos casos.

La relevancia actual es doble: por un lado, demuestra que un SLM de 1,5B puede igualar o superar en esta tarea concreta a APIs comerciales en la comparativa publicada por el autor; por otro, al ser GGUF de 1,65 GB cabe en GPU de consumo y even en CPU, lo que permite desplegar agentes SQL en entornos edge o con requisitos de privacidad de datos estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible de forma explicita en la documentacion (el tag indica qwen2.5-coder como base, es decir, familia transformer decoder-only de codigo) |
| Parametros totales | 1.543.714.304 (~1,5B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la ficha; el ejemplo de codigo usa n_ctx=4096 |
| Tipos de cuantizacion | Unica cuantizacion publicada en este repo: Q8_0 con calibracion imatrix. Existen otros formatos del mismo modelo en otros repos (MLX 8-bit, ONNX INT4) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre una base Qwen2.5-Coder de 1,5B parametros (segun los tags publicados). La documentacion del autor no describe en detalle el proceso de preentrenamiento ni el numero de tokens vistos; si menciona que el refinamiento se realiza mediante weight-space programming, una tecnica que ajusta los pesos directamente en lugar de aplicar un fine-tuning clasico, y que se incorpora un modo de razonamiento con autocorreccion que expone etiquetas think antes de emitir la consulta SQL final. Esta autocorreccion se aprovecha en inferencia mediante un bucle ejecutar-error-corregir: se ejecuta la SQL en la base de datos, se captura el error del motor (SQLite en el ejemplo) y se reenvia al modelo junto con el esquema para que diagnostique y reformule la consulta.

En cuanto a datos, la model card declara cuadros de entrenamiento sobre trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. El autor reporta evaluacion zero-shot con "zero data leakage" sobre Spider 1.0 Dev (subconjunto estratificado de 100 consultas con seed=42) y sobre un benchmark propio de comercio electronico con 15 tablas. No se han proporcionado datos detallados del numero de tokens, composicion exacta del dataset, ni detalle de las etapas de RLHF o DPO; los resultados de cuantizacion se publique en el repo junto con el checkpoint Q8_0 que obtiene el mejor resultado del conjunto publicado.

## Capacidades

- Generacion de consultas SQL (SQLite, PostgreSQL, MySQL, DuckDB son los dialectos citados en los tags) a partir de esquema DDL y pregunta en lenguaje natural.
- Razonamiento interno con etiquetas think antes de emitir la consulta final.
- Autocorreccion de SQL a partir de errores de ejecucion: se le pasa el error devuelto por el motor y el modelo diagnostica y reescribe la consulta.
- Salida restringida a SQL unico sin markdown cuando se le instruye correctamente en el prompt de sistema.
- Integracion con bases de datos a traves de codigo (ejecucion real via sqlite3, etc.).
- Uso como modelo local de tamano reducido (SLM) para entornos edge y agentes de codigo especializados.
- Capacidades multilingues: no disponibles (el modelo esta etiquetado solo como ingles).
- No se documentan otras capacidades como vision, audio, tool calling generalista o simulacion multi-agente fuera del flujo SQL descrito.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: dado un DDL y una pregunta en lenguaje natural, el modelo genera la SQL y, si falla en la ejecucion, se reinyecta el error para que la corrija. El bucle de autocorreccion hace que la fiabilidad operativa sea alta (el autor reporta un 100% de SQL valida y ejecutable).
- Chatbot de analisis self-service para equipos de negocio: se puede envolver en Ollama y servir en local, de modo que el usuario formule preguntas sobre un esquema normalizado de 15 tablas (como el benchmark E-Commerce del autor) y obtenga la consulta ejecutable correspondiente.
- Integracion en pipelines CI/CD de datos: el modelo puede actuar como generador de consultas de validacion o de transformacion en tareas de test, donde se necesita SQL deterministico y ejecutable con la ejecucion como criterio de aceptacion.
- Agente local de analitica sobre SQLite en dispositivos con recursos limitados: con el GGUF Q8_0 de 1,65 GB se puede desplegar en portatiles o incluso en entornos sin GPU, manteniendo los datos localmente y sin llamadas a APIs externas (preocupacion habitual en datos financieros o clinicos).
- Generacion de SQL para prototipado rapido en herramientas de BI o notebooks: con llama-cpp-python o LM Studio se puede cargar el modelo y generar consultas sobre esquemas nuevos en segundos, con latencias del orden de cientos de milisegundos segun el propio autor (509 ms en Q8_0).
- Soporte a ingenieria de datos para migraciones entre dialectos (por ejemplo, de SQLite a PostgreSQL): los tags declaran soporte para varios motores, y el usuario puede indicar en el prompt el dialecto objetivo; util para esbozar consultas antes de revisarlas manualmente.
- Docencia de SQL y bases de datos: permite generar preguntas de ejemplo y soluciones ejecutables en tiempo real sin necesidad de conexion a un servicio en la nube, lo que facilita entornos de aula con hardware modesto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros; el model-index los marca con verified: false).

| Modelo | Parametros / tamano | E-Commerce 20 EX | E-Commerce SQL valida | Spider Dev 100 EX | Spider SQL valida | Spider match exacto normalizado | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0% | 100,0% | 85,0% | 100,0% | 45,0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0% | 100,0% | 80,0% | 98,0% | 44,0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0% | 90,0% | 80,0% | 97,0% | 44,0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1,5B (998 MB) | 75,0% | 100,0% | 80,0% | 97,0% | 44,0% | 2566 ms |
| OpenAI gpt-6-luna | API | 75,0% | 100,0% | 83,0% | 100,0% | 22,0% | 2346 ms |
| OpenAI gpt-5.6-luna | API | 75,0% | 100,0% | 85,0% | 100,0% | 16,0% | 2256 ms |
| OpenAI gpt-4.1-mini | API | 80,0% | 100,0% | 87,0% | 100,0% | 2,0% | no disponible |

En el model-index de la Hub, el repositorio reporta los mismos datos agregados para la variante GGUF: 85,0% de Execution Accuracy y 100,0% de Valid Executable SQL en Spider 1.0 Dev validation, y los mismos valores en el benchmark SLMAgents Production E-Commerce 15-Table Benchmark (split test). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repo solo publica un unico GGUF Q8_0 de 1,65 GB. Para inferencia, ese tamanio cabe ampliamente en GPU de consumo y en CPU con RAM suficiente; no se publican requisitos oficiales de VRAM, pero como orden de magnitud se puede tomar el tamanio del archivo como cota inferior.
- GPU recomendadas: no se especifican por el autor. Dado el tamano de 1,65 GB, cabe en practicamente cualquier GPU moderna con >= 2 GB de VRAM, incluidas RTX 3050, RTX 4060, RTX 3060, RTX 4090, y en portatiles con GPU integrada moderada; tambien funciona en CPU.
- Opciones de despliegue documentadas: Ollama (el README incluye el comando directo "ollama run ..."), LM Studio, llama-cpp-python (ejemplo incluido en la model card). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput declarados por el autor: 509 ms de latencia media por consulta en la variante Q8_0 con bucle de autocorreccion sobre el benchmark E-Commerce; 6624 ms con el checkpoint no cuantizado + Self-Correct + Exec-Vote. No se especifica hardware de medicion ni throughput en tokens/s.

## Comparativa con modelos similares

No se dispone de una comparativa exhaustiva contra otros modelos open source en la informacion proporcionada. Los unicos terminos de comparacion publicados son las APIs propietarias de OpenAI (gpt-6-luna, gpt-5.6-luna, gpt-4.1-mini) y el SQLCoder-7B-2 de Defog, mencionado en la model card como referencia (+15,0 puntos y 2,5 veces menor tamanio a favor del SLMAgents 1.5B). La tabla anterior resume esos datos.

| Modelo | Parametros | Contexto | Exec. Acc. E-Commerce | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| SLMAgents-Text2SQL-R1-1.5B-GGUF | 1,5B | no disponible (ejemplo usa 4096) | 85,0% | Apache-2.0 | Hugging Face, Ollama, LM Studio, llama.cpp |
| OpenAI gpt-6-luna | API cerrada | no disponible | 75,0% | propietaria | API |
| OpenAI gpt-5.6-luna | API cerrada | no disponible | 75,0% | propietaria | API |
| OpenAI gpt-4.1-mini | API cerrada | no disponible | 80,0% | propietaria | API |
| Defog SQLCoder-7B-2 | 7B | no disponible | 70,0% (segun la model card del autor) | no disponible en la informacion proporcionada | Hugging Face |

Otros modelos comparables de la misma categoria (1B-4B, text-to-SQL) no se han evaluado en la informacion disponible.

## Limitaciones y advertencias

- Los resultados de benchmark son declarados por el autor y no han sido verificados de forma independiente (asi consta en el model-index con verified: false). Las comparativas contra APIs comerciales deben tomarse con cautela.
- El modelo esta etiquetado unicamente en ingles; no hay evidencia de soporte para instrucciones en castellano u otros idiomas.
- No se documenta la longitud de contexto real del modelo: el ejemplo usa n_ctx=4096, y esquemas DDL grandes (muchas tablas o columnas) podrian exceder el contexto disponible.
- La ficha no detalla datos de entrenamiento ni sesgos conocidos; al tratarse de un modelo derivado de Qwen2.5-Coder conviene asumir sesgos heredados de la base.
- Riesgo de alucinacion en SQL: aunque el autor reporta un 100% de consultas validas ejecutables en sus pruebas, la correccion semantica final de la consulta frente a la intencion del usuario requiere validacion humana o un orquestador que ejecute y compruebe resultados.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero se recomienda revisar las obligaciones de atribucion y los terminos de la base Qwen2.5-Coder subyacente.
- El repo publica unicamente la cuantizacion Q8_0; no hay variantes Q4/Q5 en este repo, lo que limita el ajuste fino del equilibrio entre precision y huella en memoria.
- El bucle de autocorreccion implica multiples pasadas de inferencia por consulta, con el coste de latencia correspondiente; el valor de 509 ms corresponde a la variante Q8_0 con Self-Correct segun el autor, pero no se detalla el hardware.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF
- Modelo base (no cuantizado): https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion Text2SQL-R1: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del proyecto: https://www.slmagents.ai/sql.html
- Dataset SQaLe (text-to-SQL): https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
