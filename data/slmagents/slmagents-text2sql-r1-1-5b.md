# slmagents/SLMAgents-Text2SQL-R1-1.5B

## Resumen

SLMAgents-Text2SQL-R1-1.5B es un modelo de lenguaje especializado en traduccion de lenguaje natural a SQL (Text-to-SQL) desarrollado por slmagents. Se trata de un ajuste fino de Qwen/Qwen2.5-Coder-1.5B-Instruct, con 1.543.714.304 parametros, orientado a la generacion de consultas SQL ejecutables sobre esquemas relacionales (SQLite, PostgreSQL, MySQL, DuckDB). Su propuesta central es combinar razonamiento con autocorreccion condicional integrada en los pesos (weight-space programming) para producir SQL valido y ejecutable en entornos locales de bajos recursos.

El modelo destaca por su eficiencia: con aproximadamente 1,65 GB de huella en memoria, declara un 85,0% de Execution Accuracy y un 100,0% de SQL valido y ejecutable tanto en Spider 1.0 Dev como en un benchmark propio de comercio electronico de 15 tablas, superando en esas metricas a modelos de mayor tamano como SQLCoder-7B-2 o Phi-3.5-mini-instruct. Esta pensado para despliegue en el borde (edge AI) y entornos sin coste de API, con soporte para vLLM, GGUF, MLX y ONNX.

La relevancia actual radica en que demuestra que un modelo de 1,5B puede competir en tareas estructuradas de generacion de SQL cuando se especializa mediante ajuste fino y tecnicas de autocorreccion, ofreciendo una alternativa Apache-2.0, local y de bajo coste frente a APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, ajuste fino de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (safetensors), GGUF Q8_0, MLX 8-bit, ONNX INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX, ONNX |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante Weight-Space Programming (WSP v2) segun describe el autor. Incorpora autocorreccion condicional integrada en los pesos, con etiquetas think, lo que permite al modelo revisar y corregir sus propias consultas SQL durante la generacion. El autor lo presenta como un SLM (Small Language Model) de razonamiento autocorrector.

Los datos de entrenamiento declarados incluyen los conjuntos trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. No se especifica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor afirma que la evaluacion se realizo zero-shot y sin fuga de datos (zero data leakage) sobre dos suites de ejecucion SQLite.

## Capacidades

- Generacion de consultas SQL a partir de esquemas relacionales y preguntas en lenguaje natural (Text-to-SQL / NL2SQL).
- Razonamiento con autocorreccion condicional mediante etiquetas think integradas en los pesos.
- Generacion de SQL ejecutable y valido en SQLite, PostgreSQL, MySQL y DuckDB (segun los tags del modelo).
- Manejo de esquemas complejos: joins multiples, agregaciones multi-tabla, claves foraneas no coincidentes, trampas con valores NULL y negacion relacional (EXCEPT / NOT IN).
- Soporte de razonamiento multi-paso y correccion de errores en la propia generacion.
- Capacidad conversacional segun los tags del modelo.
- No se mencionan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo traduce preguntas de usuarios de negocio a SQL ejecutable sobre esquemas de produccion, reduciendo la dependencia de analistas para consultas ad-hoc.
- Generacion de SQL en pipelines de analitica: integrado en herramientas de BI o notebooks para convertir preguntas en consultas sobre SQLite, PostgreSQL o DuckDB en entornos locales.
- Agentes de bases de datos en el borde: al caber en 1,65 GB, puede desplegarse en dispositivos con recursos limitados para tareas de consulta sin conexion ni coste de API.
- Automatizacion de informes sobre comercio electronico: el modelo esta evaluado sobre un esquema de 15 tablas con agregaciones multi-tabla, adecuado para generar informes de ventas, clientes y pedidos.
- Validacion y autocorreccion de consultas: su mecanismo de autocorreccion permite generar SQL valido en un alto porcentaje de casos, util como primer paso en pipelines que luego validan la ejecucion.
- Prototipado rapido de interfaces NL2SQL: para equipos que necesitan un componente local y gratuito antes de decidir si migran a una solucion en la nube.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo y explicar su construccion a partir de esquemas sencillos.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index de la model card). La evaluacion se realizo zero-shot sobre dos suites de ejecucion SQLite.

| Modelo | Parametros / tamano | E-Commerce 20 EX | E-Com Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Com) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0% | 100,0% | 85,0% | 100,0% | 45,0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0% | 100,0% | 80,0% | 98,0% | 44,0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0% | 90,0% | 80,0% | 97,0% | 44,0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1,5B (998 MB) | 75,0% | 100,0% | 80,0% | 97,0% | 44,0% | 2566 ms |
| OpenAI gpt-6-luna | Cloud API | 75,0% | 100,0% | 83,0% | 100,0% | 22,0% | 2346 ms |
| OpenAI gpt-5.6-luna | Cloud API | 75,0% | 100,0% | 85,0% | 100,0% | 16,0% | 2256 ms |
| OpenAI gpt-4.1-mini | Cloud API | 80,0% | 100,0% | 87,0% | 100,0% | 20,0% | 1452 ms |
| OpenAI gpt-4o-mini | Cloud API | 70,0% | 100,0% | 84,0% | 100,0% | 17,0% | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | 70,0% | 90,0% | 58,0% | 78,0% | 0,0% | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3,8B (2,2 GB) | 70,0% | 95,0% | 51,0% | 71,0% | 4,0% | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3,2B (1,8 GB) | 45,0% | 80,0% | 61,0% | 85,0% | 14,0% | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3,1B (1,7 GB) | 70,0% | 95,0% | 69,0% | 89,0% | 17,0% | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | 50,0% | 85,0% | 86,0% | 96,0% | 44,0% | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1,5B (868 MB) | 55,0% | 80,0% | 60,0% | 80,0% | 19,0% | 912 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,65 GB en FP16 (safetensors); 998 MB en ONNX INT4 puro en CPU; 1,65 GB en GGUF Q8_0 y MLX 8-bit.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente para FP16. En entornos de servidor, A100 o H100 no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 2 GB o mas de VRAM, y tambien en CPU mediante ONNX INT4.
- Opciones de despliegue: transformers, vLLM, text-generation-inference (TGI), llama.cpp (GGUF), MLX (Apple Silicon), ONNX Runtime (CPU). El modelo incluye endpoints_compatible.
- Latencia y throughput estimados: segun el autor, 6624 ms de latencia media en E-Commerce 20 con la variante FP16 Self-Correct + Exec-Vote; 509 ms con GGUF Q8_0 Self-Correct; 602 ms con MLX 8-bit; 2566 ms con ONNX INT4 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev EX | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B | 1,54B | no disponible | 85,0% | Apache-2.0 | Hugging Face (safetensors, GGUF, MLX, ONNX) |
| Defog SQLCoder-7B-2 | 7,0B | no disponible | 58,0% | no disponible en la informacion | Hugging Face |
| Prem-1B-SQL | 1,3B | no disponible | 86,0% | no disponible en la informacion | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 60,0% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse sobre datasets de Spider y SQaLe, puede heredar sesgos de esos conjuntos.
- Riesgo de alucinacion: como todo modelo generativo, puede producir SQL sintacticamente valido pero semanticamente incorrecto; el autor declara un 100% de SQL valido y ejecutable, pero la Execution Accuracy es del 85%, lo que implica un 15% de consultas ejecutables que no responden correctamente a la pregunta.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles (en); no se especifica la longitud de contexto, lo que supone una incertidumbre para esquemas muy extensos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y distribucion con atribucion; no obstante, los datos de entrenamiento (Spider, SQaLe) tienen sus propias licencias que conviene revisar.
- Caveats para produccion: los benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index); el benchmark de comercio electronico es propio del autor, no un estandar independiente. La latencia de la variante FP16 con Self-Correct + Exec-Vote (6624 ms) es alta para aplicaciones interactivas, por lo que conviene usar las variantes GGUF o MLX para produccion.
- El modelo esta especializado exclusivamente en Text-to-SQL; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion SLMAgents Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion: https://www.slmagents.ai/sql.html
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
