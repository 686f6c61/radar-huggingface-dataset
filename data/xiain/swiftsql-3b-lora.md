# xiain/SwiftSQL-3B-LoRA

## Resumen

SwiftSQL-3B es un adaptador LoRA (r=64) entrenado sobre Qwen2.5-Coder-3B-Instruct para la tarea de text-to-SQL (NL2SQL) bilingue en ingles y chino, con soporte para tres dialectos: PostgreSQL, MySQL y SQLite. Lo desarrolla el usuario xiain y su propuesta central es un modelo pequeno (3B parametros, adaptador de 228 MB) que se ejecuta en hardware de consumo —portatiles de 8-16 GB de RAM, GPUs de 4 GB o incluso CPU— manteniendo un comportamiento anti-alucinacion: cuando el esquema no contiene las columnas solicitadas, el modelo devuelve `"answerable": false` en lugar de inventar campos.

El modelo se distribuye como adaptador PEFT sobre el modelo base y tambien en formato GGUF cuantizado (Q4_K_M de 1,80 GB, Q8_0 de 3,06 GB), lo que facilita su despliegue local via Ollama o llama.cpp. El entrenamiento combina datasets publicos de text-to-SQL (gretelai/synthetic_text_to_sql, trl-lab/SQaLe, jtjt520j/CSpider_and_DUSQL) y una fase de DPO orientada a la negativa controlada y al cumplimiento estricto de JSON.

La relevancia actual reside en su enfoque de "guardrail" para entornos de produccion: salida JSON 100% estricta, reparacion de SQL en un paso (`Task: repair_sql`) y una ventana de contexto corta que prioriza latencia y throughput frente a modelos de 7B con cadena de pensamiento, que son entre 4,6 y 5,7 veces mas lentos y generan muchas mas tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-3B-Instruct) con adaptador LoRA (r=64) |
| Parametros totales | 3B (modelo base) + 228 MB de adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el benchmark usa `max_length=2560` y `MAX_SCHEMA_CHARS=5500` |
| Tipos de cuantizacion | GGUF Q4_K_M (1,80 GB), GGUF Q8_0 (3,06 GB), adaptador safetensors en FP (228 MB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (modelos cuantizados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only con atencion causal estandar. Sobre el se aplica un adaptador LoRA de rango 64 (228 MB en safetensors), lo que permite cargarlo sobre el modelo base sin reentrenar los pesos completos. La fase de ajuste se complementa con DPO (Direct Preference Optimization), segun las etiquetas de la model card, orientada a reforzar dos comportamientos: la negativa explicita cuando faltan columnas en el esquema y la emision de JSON estricto sin texto conversacional.

Los datos de entrenamiento provienen de tres fuentes publicas: `gretelai/synthetic_text_to_sql`, `trl-lab/SQaLe-text-to-SQL-dataset` y `jtjt520j/CSpider_and_DUSQL_sql_create_context`. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion porcentual de cada dataset. La innovacion tecnica destacable es el modo de reparacion de SQL en un unico paso (`Task: repair_sql`), que permite reintentar una consulta fallida sin cambiar de modelo, y la salida JSON estricta con campos como `answerable` y la lista de campos faltantes.

## Capacidades

- Generacion de SQL a partir de lenguaje natural (NL2SQL) en ingles y chino.
- Soporte de tres dialectos: PostgreSQL, MySQL y SQLite, a partir de DDL estandar (`CREATE TABLE`).
- Salida JSON estricta con estructura parseable directamente (100% de cumplimiento declarado).
- Negativa controlada ante columnas inexistentes: devuelve `"answerable": false` y lista los campos que faltan.
- Reparacion de SQL en un paso mediante la tarea `repair_sql` (1-shot self-repair).
- Ejecucion local offline en CPU, GPU de consumo o portatiles.
- Integracion con Ollama y llama.cpp a traves de los GGUF publicados.
- No se declaran capacidades de vision, audio, tool calling generico ni agentes multi-paso fuera del flujo text-to-SQL.

## Casos de uso

- Asistente SQL para bases de datos de negocio: el modelo recibe el DDL de la base (tablas y columnas) y la pregunta del usuario en ingles o chino, y devuelve una consulta lista para ejecutar en PostgreSQL, MySQL o SQLite. Su ventana corta y su salida JSON lo hacen adecuado para integrarse en un backend que valide el JSON antes de lanzar la consulta.
- Guardrail anti-alucinacion en produccion: cuando el usuario pide un campo que no existe en el esquema (por ejemplo, `phone` cuando solo hay `name` y `city`), el modelo responde con `answerable: false` y la lista de campos faltantes, evitando consultas erroneas contra la base de datos.
- Automatizacion de flujos en Dify o n8n: la model card menciona explicitamente la integracion con estas plataformas de orquestacion; el modelo actua como nodo de generacion SQL dentro de un workflow que conecta con la base de datos y devuelve resultados al usuario.
- Reparacion automatica de consultas fallidas: si una consulta generada falla al ejecutarse, se reenvia al modelo con `Task: repair_sql` y el error del motor, y el modelo devuelve una version corregida en un solo paso, reduciendo la latencia frente a esquemas de reintento multi-turno.
- Despliegue en portatiles de desarrollo o entornos sin GPU: con el GGUF Q4_K_M (1,80 GB) el modelo corre en CPU o en GPUs de 4 GB de VRAM, lo que permite probar y validar pipelines NL2SQL en local antes de llevarlos a produccion.
- Analitica de autoservicio para equipos no tecnicos: un analista escribe la pregunta en lenguaje natural y el modelo genera la consulta contra el data warehouse en el dialecto correspondiente, con la garantia de que si la pregunta no es respondible con el esquema disponible se lo indicara en lugar de inventar columnas.
- Generacion de SQL multi-dialecto en herramientas internas: una misma herramienta puede apuntar a PostgreSQL en produccion y SQLite en tests, pidiendo al modelo el dialecto objetivo sin cambiar de modelo ni de prompt.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Metrica | Base-3B | SwiftSQL-3B | SwiftSQL-3B + 1-shot repair |
|---|---|---|---|
| Execution Accuracy (EX) | 59,42% | 69,15% | 70,15% |
| Refusal F1 (anti-alucinacion) | 0,00% | 90,41% | 90,41% |
| Strict JSON Compliance | 100,0% | 100,0% | 100,0% |
| Multi-Dialect Syntax Valid | 99,63% | 97,38% | 97,38% |

Comparativa head-to-head en benchmark publico (BIRD Mini-Dev 2026 + prueba de negativa ante columnas faltantes):

| Metrica | SwiftSQL-3B | Base-3B | XiYanSQL-3B | Arctic-R1-7B |
|---|---|---|---|---|
| Refusal F1 (missing-column stress) | 98,77% | 67,69% | 9,52% | 0,00% |
| BIRD truncated-schema SQLite EX | 4,32% | 3,09% | 3,70% | 8,02% |
| Tokens de salida medios | 98,9 | 81,5 | 74,0 | 566,3 |
| Latencia por peticion (ms, L4) | 2.981,7 | 2.364,5 | 2.068,4 | 13.694,1 |
| Throughput batch (QPS, L4) | 1,10 | 1,48 | 1,53 | 0,08 |

Nota del autor: la evaluacion BIRD se realizo con `MAX_SCHEMA_CHARS=5500` y `max_length=2560`, lo que trunca esquemas empresariales de 15.000-35.000 caracteres y comprime el EX absoluto de todos los modelos, incluido Arctic-R1-7B.

## Requisitos de hardware

- VRAM estimada: 1,80 GB para Q4_K_M, 3,06 GB para Q8_0, aproximadamente 6-7 GB en FP16 si se carga el modelo base completo con el adaptador.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M; 6 GB o mas para Q8_0. El autor cita la NVIDIA L4 como GPU de referencia en sus benchmarks de latencia.
- Cabe en GPU de consumo: si, en tarjetas de 4-6 GB (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en portatiles de 8-16 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SwiftSQL-3B-GGUF:Q8_0`), llama.cpp, vLLM y TGI para el adaptador PEFT sobre el modelo base.
- Latencia y throughput declarados: 2.981,7 ms por peticion y 1,10 QPS en batch sobre NVIDIA L4 con el modelo en su configuracion evaluada; 98,9 tokens de salida medios por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal F1 | BIRD SQLite EX | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SwiftSQL-3B | 3B + LoRA | no disponible (uso con `max_length=2560`) | 98,77% | 4,32% | Apache 2.0 | Hugging Face (LoRA + GGUF) |
| Qwen2.5-Coder-3B-Instruct (base) | 3B | 32K (modelo base) | 67,69% | 3,09% | Apache 2.0 | Hugging Face |
| XiYanSQL-3B | 3B | no disponible | 9,52% | 3,70% | no disponible | Hugging Face |
| Arctic-R1-7B | 7B | no disponible | 0,00% | 8,02% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El Execution Accuracy absoluto en BIRD es bajo (4,32%) por el truncado de esquemas; en esquemas reales de mas de 5.500 caracteres el rendimiento puede degradarse significativamente.
- Solo soporta ingles y chino; no se declaran otros idiomas.
- El modelo esta especializado en text-to-SQL y no es un asistente general: no cubre tool calling generico, agentes multi-paso ni otras tareas fuera de NL2SQL y reparacion de SQL.
- La negativa controlada puede producir falsos negativos si el esquema se trunca o se pasa incompleto, marcando como no respondible una pregunta que si lo era.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los datasets de entrenamiento (gretelai, SQaLe, CSpider/DUSQL) antes de un uso comercial.
- El adaptador LoRA requiere cargar el modelo base Qwen2.5-Coder-3B-Instruct; el repositorio del adaptador no incluye los pesos completos.
- No se especifica la ventana de contexto nativa del modelo ajustado; el autor limita las evaluaciones a `max_length=2560`, por lo que esquemas largos pueden no caber.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/xiain/SwiftSQL-3B-LoRA
- Hugging Face (GGUF cuantizados): https://huggingface.co/xiain/SwiftSQL-3B-GGUF
- GitHub (codigo, benchmarks y gateway FastAPI): https://github.com/2422725977/swift-sql
- Notebook de benchmark publico: https://github.com/2422725977/swift-sql/blob/main/notebooks/05_public_benchmark.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Dataset gretelai/synthetic_text_to_sql: https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
- Dataset trl-lab/SQaLe-text-to-SQL-dataset: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset jtjt520j/CSpider_and_DUSQL_sql_create_context: https://huggingface.co/datasets/jtjt520j/CSpider_and_DUSQL_sql_create_context
