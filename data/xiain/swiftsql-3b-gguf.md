# xiain/SwiftSQL-3B-GGUF

## Resumen

SwiftSQL-3B es un modelo especializado en traducción de lenguaje natural a SQL (text-to-SQL) construido sobre Qwen2.5-Coder-3B-Instruct mediante ajuste fino con DPO. Lo desarrolla el autor independiente xiain y está diseñado para integrarse directamente en bases de datos empresariales reales y flujos de automatización, con soporte para PostgreSQL, MySQL y SQLite en inglés y chino. Su propuesta diferencial es la honestidad ante esquemas incompletos: en lugar de inventar columnas inexistentes, el modelo devuelve `"answerable": false` y enumera los campos que faltan.

Con 3.085.938.688 parámetros, el modelo se distribuye en formato GGUF cuantizado (desde 1,80 GB en Q4_K_M hasta 3,06 GB en Q8_0), lo que permite ejecutarlo en portátiles de 8-16 GB de RAM, GPUs de consumo con 4 GB o incluso solo CPU. Esta eficiencia, junto con su salida JSON estricta y su capacidad de auto-reparación de errores SQL en un disparo, lo sitúan como una opción práctica para pipelines de automatización locales y despliegues en Dify o n8n.

La relevancia actual del modelo radica en su enfoque en el fallo seguro (refusal) frente a la alucinación de esquemas, un problema crítico en producción, y en su rendimiento medido en benchmarks propios: 70,15 % de precisión de ejecución con reparación de un disparo y un F1 de rechazo anti-alucinación del 98,77 % en la evaluación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (1,80 GB), Q8_0 (3,06 GB); adaptador LoRA en safetensors |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-3B-Instruct, un transformer decoder-only denso de 3.085.938.688 parámetros, y se ajusta mediante DPO (Direct Preference Optimization) para especializarlo en text-to-SQL. El entrenamiento utiliza tres conjuntos de datos: `gretelai/synthetic_text_to_sql`, `trl-lab/SQaLe-text-to-SQL-dataset` y `jtjt520j/CSpider_and_DUSQL_sql_create_context`, lo que aporta cobertura multilingüe (inglés y chino) y multi-dialecto (PostgreSQL, MySQL, SQLite).

La innovación técnica principal es el entrenamiento orientado al rechazo seguro: el modelo aprende a devolver `"answerable": false` con la lista de campos faltantes cuando la consulta solicita columnas ausentes del esquema, en lugar de generar SQL inválido o alucinado. Además, incorpora una tarea nativa de reparación de SQL (`Task: repair_sql`) que permite corregir errores de ejecución en un solo disparo, y garantiza una salida JSON estricta sin texto conversacional adicional. El adaptador LoRA se publica por separado con rango 64.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural en inglés y chino, con salida JSON estricta y parseable directamente.
- Soporte multi-dialecto: PostgreSQL, MySQL y SQLite a partir de DDL estándar `CREATE TABLE`.
- Rechazo seguro ante esquemas incompletos: devuelve `"answerable": false` y enumera los campos faltantes en lugar de inventar columnas.
- Auto-reparación de SQL en un disparo mediante la tarea `repair_sql`, que corrige errores de ejecución a partir del mensaje de error.
- Cumplimiento estricto de JSON (100 % en las evaluaciones declaradas) sin relleno conversacional.
- Capacidad de ejecución local offline en CPU, GPU de consumo y portátiles, con cuantizaciones ligeras.
- Integración con Ollama y llama.cpp para despliegue directo.
- No se declaran capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente de consultas para bases de datos empresariales: el modelo recibe el DDL del esquema y la pregunta del usuario en lenguaje natural, y devuelve SQL listo para ejecutar en PostgreSQL, MySQL o SQLite. Su rechazo seguro evita que se generen consultas sobre columnas inexistentes, reduciendo errores en producción.
- Automatización en Dify o n8n: se integra como nodo de generación SQL dentro de flujos de trabajo de automatización, donde la salida JSON estricta permite encadenar la consulta directamente a un ejecutor de base de datos sin post-procesado.
- Auto-reparación en pipelines de CI/CD: ante un fallo de ejecución SQL, se invoca la tarea `repair_sql` con el mensaje de error para obtener una versión corregida, reduciendo la intervención manual en pipelines de datos.
- Analítica de autoservicio para usuarios no técnicos: empleados sin conocimiento de SQL formulan preguntas en inglés o chino y obtienen consultas ejecutables, con la garantía de que el modelo indicará qué campos faltan si la pregunta no es respondible con el esquema disponible.
- Despliegue en entornos con hardware limitado: gracias a su cuantización Q4_K_M de 1,80 GB, puede ejecutarse en portátiles de 8 GB de RAM o CPU-only, lo que lo hace adecuado para oficinas sin infraestructura GPU dedicada.
- Generación de SQL multi-dialecto en herramientas de migración: a partir de un mismo DDL estándar, el modelo produce variantes para PostgreSQL, MySQL y SQLite, facilitando la portabilidad de consultas entre motores.
- Prototipado rápido de interfaces de consulta: con `ollama run hf.co/xiain/SwiftSQL-3B-GGUF:Q4_K_M` se puede levantar un servicio local en un solo comando para validar la viabilidad de un producto de consulta en lenguaje natural antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Métrica | Base-3B | SwiftSQL-3B | SwiftSQL-3B + 1-Shot Repair |
|---|---|---|---|
| Execution Accuracy (EX) | 59,42 % | 69,15 % | 70,15 % |
| Refusal F1 (anti-alucinación) | 0,00 % | 90,41 % | 90,41 % |
| Strict JSON Compliance | 100,0 % | 100,0 % | 100,0 % |
| Multi-Dialect Syntax Valid | 99,63 % | 97,38 % | 97,38 % |

Comparativa pública head-to-head (BIRD Mini-Dev 2026 + prueba de rechazo por columna faltante):

| Métrica | SwiftSQL-3B | Base-3B | XiYanSQL-3B | Arctic-R1-7B |
|---|---|---|---|---|
| Refusal F1 (missing-column) | 98,77 % | 67,69 % | 9,52 % | 0,00 % |
| BIRD Truncated-Schema SQLite EX | 4,32 % | 3,09 % | 3,70 % | 8,02 % |
| Avg Output Tokens | 98,9 | 81,5 | 74,0 | 566,3 |
| Latencia por petición (ms, L4) | 2.981,7 | 2.364,5 | 2.068,4 | 13.694,1 |
| Throughput por lotes (QPS, L4) | 1,10 | 1,48 | 1,53 | 0,08 |

Nota del autor: la evaluación BIRD se realizó con límites de contexto corto (`MAX_SCHEMA_CHARS=5500`, `max_length=2560`), lo que trunca esquemas empresariales grandes y comprime la precisión absoluta de todos los modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB con Q4_K_M y 3,5 GB con Q8_0, según los tamaños de archivo publicados (1,80 GB y 3,06 GB).
- GPU recomendadas: cualquier GPU de consumo con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060); en el benchmark se utilizó una NVIDIA L4.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM; también funciona en CPU-only y en portátiles de 8-16 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/xiain/SwiftSQL-3B-GGUF:Q4_K_M`), llama.cpp, y el gateway FastAPI con guardrails publicado en el repositorio de GitHub del autor.
- Latencia y throughput: 2.981,7 ms por petición y 1,10 QPS por lotes en una L4, según los datos declarados por el autor; el modelo base es más rápido (2.364,5 ms, 1,48 QPS) pero con mucha menor precisión y sin capacidad de rechazo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusal F1 | BIRD EX | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SwiftSQL-3B | 3,09 B | No disponible | 98,77 % | 4,32 % | Apache 2.0 | GGUF y LoRA en HF |
| Base Qwen2.5-Coder-3B-Instruct | 3,09 B | No disponible | 67,69 % | 3,09 % | Apache 2.0 | HF |
| XiYanSQL-3B | ~3 B | No disponible | 9,52 % | 3,70 % | No disponible | HF |
| Arctic-R1-7B | 7 B | No disponible | 0,00 % | 8,02 % | No disponible | HF |

SwiftSQL-3B destaca frente a sus alternativas en la métrica de rechazo anti-alucinación (98,77 % frente a 67,69 % del base, 9,52 % de XiYanSQL-3B y 0,00 % de Arctic-R1-7B) y en eficiencia (98,9 tokens de salida frente a 566,3 de Arctic-R1-7B). En precisión de ejecución BIRD queda por debajo de Arctic-R1-7B (4,32 % frente a 8,02 %), aunque este último es un modelo de 7 B con mayor coste computacional. En latencia y throughput, el modelo base y XiYanSQL-3B son más rápidos, pero con menor calidad de rechazo.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La precisión de ejecución en BIRD es baja en términos absolutos (4,32 %) debido al truncado de esquemas; en esquemas empresariales reales de 15.000-35.000 caracteres el rendimiento puede degradarse.
- El modelo solo soporta inglés y chino; no se declara soporte para castellano ni otros idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con esquemas extensos.
- Riesgo de alucinación residual: aunque el F1 de rechazo es alto, no es del 100 %, por lo que pueden generarse consultas sobre columnas inexistentes en casos límite.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte empresarial declarado.
- El adaptador LoRA se publica por separado; para ajustes adicionales es necesario combinar el adaptador con el modelo base.
- No se declaran capacidades de tool calling, agentes multi-paso ni otras tareas fuera del text-to-SQL.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/xiain/SwiftSQL-3B-GGUF
- Hugging Face (LoRA): https://huggingface.co/xiain/SwiftSQL-3B-LoRA
- GitHub (código, benchmarks y gateway FastAPI): https://github.com/2422725977/swift-sql
- Notebook de benchmark público: https://github.com/2422725977/swift-sql/blob/main/notebooks/05_public_benchmark.ipynb
- Demo interactiva (playground 4-en-1): https://huggingface.co/spaces/xiain/targeted-slms-playground
- Benchmarks SLM Suite: https://huggingface.co/spaces/xiain/targeted-slm-benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
