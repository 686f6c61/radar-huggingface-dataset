# slmagents/SLMAgents-Text2SQL-R1-1.5B

## Resumen

SLMAgents-Text2SQL-R1-1.5B es un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros (1,5B) especializado en traduccion de lenguaje natural a SQL (Text-to-SQL), desarrollado por slmagents y publicado el 18 de diciembre de 2026. Se construye mediante un fine-tuning de Qwen/Qwen2.5-Coder-1.5B-Instruct con tecnicas que el autor denomina Weight-Space Programming (WSP) y razonamiento con etiquetas think y autocorreccion en peso.

El modelo resuelve la generacion de consultas SQL validas y ejecutables sobre esquemas relacionales, con soporte declarado para SQLite, PostgreSQL, MySQL y DuckDB, e incluye mecanismos de razonamiento en dos pasos y correccion iterativa. Su relevancia radica en que, segun los datos del autor, con 1,5B de parametros y 1,65 GB de RAM alcanza un 85% de Execution Accuracy y un 100% de SQL valida tanto en Spider 1.0 Dev como en un benchmark propio de comercio electronico de 15 tablas, por encima de modelos de 3B-7B y de APIs comerciales en ese conjunto.

Se distribuye bajo licencia Apache 2.0 y pesos safetensors en transformers, con variantes adicionales en la coleccion del autor (GGUF, MLX y ONNX), lo que facilita despliegues locales y en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (fine-tune de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 safetensors; variantes publicadas en GGUF (Q8_0), MLX 8-bit y ONNX INT4 (998 MB) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF, MLX y ONNX en la coleccion del autor |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer denso de 1,5B de parametros, y se especializa mediante un fine-tuning sobre los datasets trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. El autor describe el proceso como Weight-Space Programming (WSP) v2 y afirma que incorpora autocorreccion condicional en peso con etiquetas think, de modo que el propio modelo emite razonamiento y corrige la consulta antes de devolver el SQL final.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas del repositorio (weight-space-programming, self-correction, r1) indican un enfoque de razonamiento inspirado en el paradigma R1, y tambien se menciona el uso de Execution-Vote como estrategia de seleccion de respuesta en la evaluacion.

## Capacidades

- Generacion de consultas SQL a partir de esquemas y preguntas en lenguaje natural (nl2sql, text2sql).
- Razonamiento explicito en dos pasos con etiquetas think y autocorreccion de la consulta generada.
- Soporte declarado de multiples dialectos SQL: SQLite, PostgreSQL, MySQL y DuckDB.
- Razonamiento y matematicas orientado a calculos sobre agregaciones y filtros SQL.
- Capacidades conversacionales de base heredadas de Qwen2.5-Coder-1.5B-Instruct.
- Generacion de codigo (heredada del modelo base), orientada a consultas y logica SQL.
- Compatibilidad con transformers, text-generation-inference, vLLM y endpoints_compatible.
- No se declara soporte de tool calling, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: a partir del esquema y una pregunta en ingles, el modelo genera SQL ejecutable con un 100% de validez reportada, reduciendo errores de sintaxis en herramientas de BI (business intelligence).
- Generacion automatizada de informes: para modelos de comercio electronico con muchas tablas (el benchmark del autor usa un esquema de 15 tablas con claves foraneas no coincidentes), el modelo produce agregaciones multi-tabla y filtros los NULL.
- Integracion en pipelines de analitica self-service: al funcionar en 1,65 GB de RAM y en CPU mediante la variante ONNX INT4, puede ejecutarse en el mismo servidor donde residen las bases de datos sin coste de API.
- Agentes de datos y flujos multi-paso: la autocorreccion con etiquetas think permite reintentar consultas fallidas y validar la salida antes de ejecutarla en producción.
- Evaluacion offline en CI para regresiones de consultas: integrar el modelo como generador de referencia y comparar con el conjunto Spider Dev para detectar cambios de esquema.
- Despliegue en entornos de borde (edge-ai) con limitacion de memoria: la variante GGUF Q8_0 reportada consigue el 85% de exactitud en E-Commerce con 509 ms de latencia media.
- Traduccion de preguntas de negocio a SQL en herramientas de chat (p. ej. interacciones con Slack) donde se requiera baja latencia y privacidad de datos.
- Investigacion reproductible en Text-to-SQL: modelo pequeno con pesos publicos y benchmark propio documentado para comparar tecnicas de WSP y razonamiento en peso.

## Benchmarks y rendimiento

Datos declarados por el autor (verified: false en model-index); el autor recomienda evaluacion con SQLite ejecutando las consultas.

| Modelo | Parametros / tamano | E-Commerce 20 EX (%) | E-Commerce SQL valide (%) | Spider Dev 100 EX (%) | Spider SQL valide (%) | Spider Norm. Exact Match (%) | Latencia media E-Commerce (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0 | 100,0 | 85,0 | 100,0 | 45,0 | 6624 |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0 | 100,0 | 80,0 | 98,0 | 44,0 | 509 |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0 | 90,0 | 80,0 | 97,0 | 44,0 | 602 |
| SLMAgents Text2SQL-R1-1.5B-ONNX (INT4 CPU) | 1,5B (998 MB) | 75,0 | 100,0 | 80,0 | 97,0 | 44,0 | 2566 |
| OpenAI gpt-6-luna | API | 75,0 | 100,0 | 83,0 | 100,0 | 22,0 | 2346 |
| OpenAI gpt-4o-mini | API | 70,0 | 100,0 | 84,0 | 100,0 | 17,0 | 1211 |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | 70,0 | 90,0 | 58,0 | 78,0 | 0,0 | 2128 |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3,8B (2,2 GB) | 70,0 | 95,0 | 51,0 | 71,0 | 4,0 | 1953 |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3,2B (1,8 GB) | 45,0 | 80,0 | 61,0 | 85,0 | 14,0 | 863 |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3,1B (1,7 GB) | 70,0 | 95,0 | 69,0 | 89,0 | 17,0 | 1004 |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | 50,0 | 85,0 | 86,0 | 96,0 | 44,0 | 500 |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B (868 MB) | 55,0 | 80,0 | 60,0 | 80,0 | 19,0 | 912 |

En el model-index oficial solo se declaran el 85% de Execution Accuracy y el 100% de SQL valida en Spider 1.0 Dev (split validation) y en SLMAgents Production E-Commerce 15-Table Benchmark (split test). El resto de cifras proceden de tablas añadidas por el autor en la model card.

## Requisitos de hardware

- VRAM/RAM para inferencia: ~1,65 GB en FP16 (variante safetensors); ~998 MB en ONNX INT4; variante GGUF Q8_0 reportada con 1,65 GB.
- Cabe en practicamente cualquier GPU de consumo: RTX 3060/4060 Ti (8 GB), RTX 4090 (24 GB), y tambien en una sola GPU A100 o H100 sin problema; puede ejecutarse en CPU.
- Opciones de despliegue: transformers, text-generation-inference, vLLM, llama.cpp (via GGUF), Ollama (GGUF) y ONNX Runtime (CPU); la model card cita endpoints_compatible y vllm.
- Latencia reportada: 6624 ms con Self-Correct + Exec-Vote en FP16 (mayor coste por razonamiento iterativo), 509 ms con GGUF Q8_0 Self-Correct, 602 ms con MLX 8-bit y 2566 ms con ONNX INT4 en CPU.
- Throughput no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev EX (%) | Licencia | Formato / disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B | 1,5B | no disponible | 85,0 (autor) | Apache 2.0 | safetensors, GGUF, MLX, ONNX |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 60,0 (autor) | Apache 2.0 | safetensors, GGUF |
| Prem-1B-SQL | 1,3B | no disponible | 86,0 (autor) | no disponible en la informacion | GGUF Q4_K_M |
| Defog SQLCoder-7B-2 | 7,0B | no disponible | 58,0 (autor) | no disponible en la informacion; el original suele ser no comercial | GGUF Q4_K_M |
| Qwen2.5-Coder-3B-Instruct | 3,1B | no disponible | 69,0 (autor) | Apache 2.0 | GGUF 4-bit |
| Llama-3.2-3B-Instruct | 3,2B | no disponible | 61,0 (autor) | Llama 3.2 Community License | GGUF 4-bit |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar especializado en ingles y esquemas relacionales, se esperan sesgos del modelo base Qwen2.5-Coder y del dataset Spider/SQaLe.
- Riesgo de alucinacion: el modelo puede inventar nombres de columnas o tablas no presentes en el esquema; el autor recomienda validacion por ejecucion y el mecanismo de autocorreccion no garantiza la correccion semantica (el Spider Exact Match es solo del 45%).
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible y no se documenta comportamiento en otros idiomas ni en esquemas con dialectos distintos de los soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el dataset base (Spider) y el modelo base (Qwen2.5-Coder-1.5B-Instruct) tienen sus propias condiciones; verificar antes de producción.
- Caveat de evaluacion: los benchmarks del model-index estan marcados como no verificados; los datos comparativos con APIs comerciales (gpt-6-luna, gpt-4.1-mini, etc.) proceden de la model card y no de evaluaciones independientes.
- Coste de iteracion: la configuracion Self-Correct + Exec-Vote eleva la latencia a 6,6 segundos por consulta en FP16, muy superior a las variantes de una pasada.
- Advertencia de seguridad: ejecutar el SQL generado contra bases de datos de producción requiere validacion y permisos de solo lectura; el modelo no incluye guardas de seguridad por si mismo.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion del autor: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion: https://www.slmagents.ai/sql.html
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Dataset E-Commerce 20: https://huggingface.co/datasets/slmagents/ecommerce-sql-20
