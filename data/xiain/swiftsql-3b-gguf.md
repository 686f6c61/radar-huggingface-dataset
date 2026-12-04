# xiain/SwiftSQL-3B-GGUF

## Resumen

SwiftSQL-3B es un modelo especializado en text-to-SQL (nl2sql) construido por el desarrollador independiente xiain mediante ajuste fino del modelo base Qwen2.5-Coder-3B-Instruct. Su proposito es convertir lenguaje natural, junto con un esquema DDL estandar, en consultas SQL ejecutables para PostgreSQL, MySQL y SQLite, tanto en ingles como en chino. Con 3.085.938.688 parametros, se posiciona como una alternativa ligera que puede ejecutarse en portatiles de 8 GB de RAM o GPU de consumo, sin necesidad de infraestructura dedicada.

La innovacion principal del modelo es su comportamiento de rechazo ante columnas inexistentes: en lugar de alucinar campos que no existen en el esquema, devuelve un objeto JSON con `"answerable": false` y lista los campos faltantes. Segun la model card, esto le otorga un Refusal F1 del 98,77% en una prueba de estres de columnas ausentes, frente al 67,69% del modelo base, el 9,52% de XiYanSQL-3B y el 0,00% de Arctic-R1-7B. Esta caracteristica lo hace especialmente util en entornos de produccion donde una consulta SQL incorrecta puede tener consecuencias reales.

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M de 1,80 GB y Q8_0 de 3,06 GB) y como adaptador LoRA de 228 MB. Se entreno con DPO sobre tres datasets publicos de text-to-SQL (gretelai/synthetic_text_to_sql, trl-lab/SQaLe-text-to-SQL-dataset y jtjt520j/CSpider_and_DUSQL_sql_create_context) y esta disenado para integrarse en flujos de automatizacion como Dify o n8n, o en gateways FastAPI con guardrails de solo lectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan `--ctx-size 4096` |
| Tipos de cuantizacion | Q4_K_M (1,80 GB), Q8_0 (3,06 GB); adaptador LoRA en safetensors (228 MB) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado), safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

SwiftSQL-3B parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.085.938.688 parametros. Sobre esa base se aplico un ajuste fino con DPO (Direct Preference Optimization) cuyo objetivo era doble: mejorar la precision de ejecucion de las consultas generadas y ensenar al modelo a rechazar peticiones que referencian columnas inexistentes en el esquema proporcionado. El adaptador LoRA resultante tiene rango 64 y ocupa 228 MB en safetensors.

Los datos de entrenamiento provienen de tres fuentes publicas: gretelai/synthetic_text_to_sql, trl-lab/SQaLe-text-to-SQL-dataset y jtjt520j/CSpider_and_DUSQL_sql_create_context. No se especifica en la model card el numero total de tokens de entrenamiento ni la composicion exacta del dataset. El modelo acepta DDL estandar de `CREATE TABLE` como entrada, sin necesidad de un conversor de esquema personalizado, y produce SQL para PostgreSQL, MySQL o SQLite. Una innovacion destacable es la tarea `repair_sql`, que permite al modelo corregir una consulta SQL fallida en un solo paso (1-shot self-repair) a partir del error devuelto por el motor de base de datos.

## Capacidades

- Generacion de SQL a partir de lenguaje natural y un esquema DDL, con salida estricta en JSON (100% de cumplimiento segun la model card, sin texto conversacional adicional).
- Soporte de multiples dialectos: PostgreSQL, MySQL y SQLite.
- Rechazo controlado ante columnas o tablas inexistentes: devuelve `"answerable": false` y enumera los campos faltantes en lugar de inventarlos.
- Auto-reparacion de SQL en un solo intento mediante la tarea `repair_sql`, usando el mensaje de error del motor.
- Bilinguismo ingles-chino en la formulacion de la pregunta y en la respuesta.
- Integracion con tool calling a nivel de infraestructura: el modelo se expone como endpoint compatible con OpenAI a traves de llama.cpp (`llama-server`) y Ollama.
- Capacidad de ejecucion en CPU pura, sin GPU, gracias a las cuantizaciones GGUF.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistentes de consulta para bases de datos internas: el modelo recibe el DDL de las tablas y la pregunta del usuario en lenguaje natural y devuelve una consulta SQL lista para ejecutar; su comportamiento de rechazo evita que se generen consultas contra columnas inexistentes cuando el usuario desconoce el esquema.
- Automatizacion de informes en Dify o n8n: al ejecutarse en formato GGUF sobre llama.cpp u Ollama, puede integrarse como nodo de generacion de SQL dentro de flujos de trabajo que alimentan dashboards o envian resultados por correo, sin depender de APIs externas.
- Gateway de autoservicio para analistas: el repositorio del autor incluye un gateway FastAPI con autenticacion por API key, limitacion de tasa y bloqueo de solo lectura mediante sqlglot, adecuado para desplegar un endpoint de text-to-SQL seguro sobre una base de datos de produccion.
- Correccion automatica de consultas fallidas en pipelines de CI/CD: la tarea `repair_sql` permite tomar el error devuelto por PostgreSQL o MySQL y regenerar la consulta corregida, reduciendo la intervencion manual en tareas de migracion o testing de consultas.
- Prototipado rapido en portatiles: con Q4_K_M (1,80 GB) el modelo cabe en equipos de 8 GB de RAM o GPU de 4 GB, lo que permite a desarrolladores iterar sobre esquemas reales sin aprovisionar servidores.
- Traduccion de esquemas entre dialectos: dado un DDL y una consulta en un dialecto, el modelo puede generar la version equivalente para MySQL o SQLite, util en migraciones de bases de datos.
- Educacion y formacion en SQL: el modelo explica implicitamente la relacion entre pregunta y consulta mediante la estructura JSON de salida, y su rechazo de columnas inexistentes sirve como ejemplo de buenas practicas en el diseno de esquemas.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluacion retenida de 300 muestras, multi-dialecto):

| Metrica | Base-3B | SwiftSQL-3B | SwiftSQL-3B + 1-shot repair |
|---|---|---|---|
| Execution Accuracy (EX) | 59,42% | 69,15% | 70,15% |
| Refusal F1 (anti-alucinacion) | 0,00% | 90,41% | 90,41% |
| Cumplimiento JSON estricto | 100,0% | 100,0% | 100,0% |
| Sintaxis multi-dialecto valida | 99,63% | 97,38% | 97,38% |

Comparativa publica (BIRD Mini-Dev 2026, con truncado de esquema a 5.500 caracteres):

| Metrica | SwiftSQL-3B | Base-3B | XiYanSQL-3B | Arctic-R1-7B |
|---|---|---|---|---|
| Refusal F1 (estres de columna ausente) | 98,77% | 67,69% | 9,52% | 0,00% |
| BIRD Truncated-Schema SQLite EX | 4,32% | 3,09% | 3,70% | 8,02% |
| Tokens de salida medios | 98,9 | 81,5 | 74,0 | 566,3 |
| Latencia por peticion (ms, L4) | 2.981,7 | 2.364,5 | 2.068,4 | 13.694,1 |
| Throughput por lotes (QPS, L4) | 1,10 | 1,48 | 1,53 | 0,08 |

Nota del autor: el truncado de esquemas a 5.500 caracteres reduce la EX absoluta de todos los modelos, incluido Arctic-R1-7B, porque los esquemas empresariales de BIRD superan con frecuencia los 15.000-35.000 caracteres.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para Q4_K_M y 3,5 GB para Q8_0, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); para mayor concurrencia, NVIDIA L4, A10 o superiores. Los benchmarks del autor se ejecutaron en una L4.
- Cabe en GPU de consumo: si, en modelos con 4 GB o mas de VRAM. Tambien funciona en CPU pura y en portatiles de 8 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SwiftSQL-3B-GGUF:Q8_0`), llama.cpp (`llama-server` con `--parallel 4 --flash-attn`), y gateway FastAPI propio del autor. Compatible con endpoints estilo OpenAI.
- Latencia y throughput: segun la model card, 2.981,7 ms por peticion y 1,10 QPS en una L4 con la configuracion de evaluacion; 4,6 veces mas rapido y 5,7 veces menos tokens que Arctic-R1-7B, y 13,8 veces mas throughput por lotes que este ultimo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EX (BIRD truncado) | Refusal F1 | Licencia | Formato |
|---|---|---|---|---|---|---|
| SwiftSQL-3B | 3,09B | no disponible (ejemplos con 4.096) | 4,32% | 98,77% | Apache 2.0 | GGUF, LoRA |
| Qwen2.5-Coder-3B-Instruct (base) | 3,09B | 32.768 (modelo base) | 3,09% | 67,69% | Apache 2.0 | safetensors, GGUF |
| XiYanSQL-3B | ~3B | no disponible | 3,70% | 9,52% | no disponible | no disponible |
| Arctic-R1-7B | ~7B | no disponible | 8,02% | 0,00% | no disponible | no disponible |

SwiftSQL-3B destaca en rechazo de columnas ausentes y eficiencia de tokens frente a Arctic-R1-7B, aunque este ultimo obtiene mayor EX absoluta en el benchmark truncado a costa de 5,7 veces mas tokens y 4,6 veces mas latencia.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no se ha validado su comportamiento en castellano ni en otros idiomas.
- La ventana de contexto no se documenta en la model card; los ejemplos de despliegue usan 4.096 tokens, lo que puede ser insuficiente para esquemas empresariales grandes (BIRD contiene esquemas de 15.000-35.000 caracteres).
- La Execution Accuracy absoluta en BIRD truncado es baja (4,32%), aunque el autor atribuye parte de ello al truncado del esquema; no debe interpretarse como un modelo adecuado para esquemas muy extensos sin estrategias de recuperacion de tablas relevantes.
- Riesgo de alucinacion reducido pero no eliminado: el Refusal F1 es alto en la prueba de estres, pero la metrica de sintaxis multi-dialecto valida baja del 99,63% (base) al 97,38%, lo que implica que aproximadamente 1 de cada 40 consultas puede tener errores de sintaxis.
- No se especifican sesgos conocidos ni evaluaciones de sesgo en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-3B-Instruct tiene sus propios terminos que deben verificarse.
- En produccion es imprescindible aplicar guardrails de solo lectura (el autor incluye uno basado en sqlglot) y validar las consultas antes de ejecutarlas contra bases de datos reales.
- El modelo no genera explicaciones ni texto conversacional: la salida es exclusivamente JSON, lo que limita su uso en interfaces conversacionales sin una capa adicional.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/xiain/SwiftSQL-3B-GGUF
- Adaptador LoRA: https://huggingface.co/xiain/SwiftSQL-3B-LoRA
- Repositorio GitHub (codigo, benchmarks y gateway FastAPI): https://github.com/2422725977/swift-sql
- Notebook de benchmark publico: https://github.com/2422725977/swift-sql/blob/main/notebooks/05_public_benchmark.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset trl-lab/SQaLe-text-to-SQL-dataset: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset jtjt520j/CSpider_and_DUSQL_sql_create_context: https://huggingface.co/datasets/jtjt520j/CSpider_and_DUSQL_sql_create_context
