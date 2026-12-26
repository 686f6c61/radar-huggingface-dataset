# slmagents/Text2SQL-R1-1.5B

## Resumen

SLMAgents Text2SQL-R1-1.5B es un modelo de lenguaje pequeno (SLM) de 1.543.714.304 parametros (~1,54B) especializado en generacion de consultas SQL a partir de lenguaje natural y de un esquema de base de datos. Lo desarrolla slmagents y se distribuye bajo licencia Apache 2.0. Se obtiene por ajuste fino de Qwen/Qwen2.5-Coder-1.5B-Instruct, una arquitectura transformer tipo Qwen2 con soporte nativo en la libreria transformers.

El modelo esta orientado a tareas Text-to-SQL con razonamiento y autocorreccion: genera SQL para SQLite, PostgreSQL, MySQL y DuckDB, y su model card declara el uso de "etiquetas think" dentro de los pesos mediante Weight-Space Programming (WSP v2). Su interes practico es que ofrece resultados declarados de 85,0% de Execution Accuracy y 100,0% de SQL valido en Spider 1.0 Dev y en un esquema de comercio electronico de 15 tablas, con un peso en disco de 3,1 GB en el repositorio (FP16) y un consumo declarado de 1,65 GB de RAM.

Los datos publicados lo presentan como alternativa ejecutable en local, sin coste de API, frente a modelos generalistas de 3B a 7B y a APIs en la nube. La verificacion de los resultados no consta como confirmada (`verified: false` en el model-index).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (~1,54B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No declarados en el repositorio principal; la model card cita variantes GGUF Q8_0, MLX 8-bit y ONNX INT4 en otros repositorios de la coleccion |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 3,1 GB); variantes GGUF, MLX y ONNX en repositorios separados de la coleccion |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct y se ajusta finamente para la tarea Text-to-SQL. La model card menciona Weight-Space Programming (WSP v2) y "autocorreccion condicional en los pesos" mediante etiquetas think, es decir, comportamiento de razonamiento y correccion incorporado en los pesos del modelo en lugar de dependiendo solo del prompt. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO.

Los conjuntos de datos citados son `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`. El ajuste se presenta como especializacion en SQL con soporte declarado para dialectos SQLite, PostgreSQL, MySQL y DuckDB, y con capacidad de autocorreccion (self-correction) y razonamiento en cadena. No consta informacion sobre decodificacion especulativa, atencion lineal u otras innovaciones de inferencia.

## Capacidades

- Generacion de consultas SQL a partir de lenguaje natural y de un esquema DDL proporcionado en el prompt.
- Razonamiento y autocorreccion: etiquetas think generadas para revisar o corregir la consulta.
- Soporte declarado de dialectos SQLite, PostgreSQL, MySQL y DuckDB.
- Manejo de consultas relacionales complejas: negaciones (EXCEPT / NOT IN), agregaciones multi-tabla, subconsultas y claves foraneas no coincidentes segun los ejemplos de la model card.
- Ejemplos de prompt con formato `### Database Schema`, `### Question` y `### SQL Query`.
- Generacion de texto en ingles unicamente.
- Compatibilidad con transformers, text-generation-inference y despliegues mencionados con vLLM.
- No se declara soporte de tool calling, de vision, de audio ni de agentes multi-paso mas alla del bucle de autocorreccion y votacion por ejecucion descrito en los benchmarks.

## Casos de uso

- Asistente de consultas analiticas internas: un analista escribe una pregunta en ingles natural y el modelo devuelve SQL ejecutable contra el esquema DDL que se le pasa, gracias a su especializacion en esquemas de varias tablas.
- Integracion en herramientas de BI: generar SQL bajo demanda sobre un almacen SQLite, DuckDB o PostgreSQL local sin depender de una API en la nube, con un consumo declarado de 1,65 GB de RAM.
- Automatizacion de informes periodicos: el modelo traduce plantillas de preguntas recurrentes ("quien gasto mas en pedidos completados") a consultas SQL que se ejecutan en un job programado.
- Entornos con restricciones de privacidad: procesar esquemas y datos sensibles en local, en una maquina de escritorio o en edge, evitando enviar informacion de base de datos a servicios externos.
- Educacion y soporte a desarrolladores: explicar o generar consultas complejas (negaciones con EXCEPT, agregaciones condicionales) con un modelo pequeno que puede ejecutarse en portatil.
- Evaluacion de dialectos: usar el soporte declarado de SQLite, PostgreSQL, MySQL y DuckDB para generar borradores de consulta que luego se revisan o adaptan manualmente.
- Bucle de autocorreccion con validacion por ejecucion: seguir el flujo de la model card (generar, ejecutar, corregir y votar entre candidatos) en un servidor de aplicaciones que tenga acceso a la base de datos de prueba.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`).

| Modelo | Parametros / tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider Norm. Exact Match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (autocorreccion + voto por ejecucion) | 1.5B (1,65 GB) | 85,0% | 100,0% | 85,0% | 100,0% | 45,0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0, autocorreccion) | 1.5B (1,65 GB) | 85,0% | 100,0% | 80,0% | 98,0% | 44,0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1 pasada, greedy) | 1.5B (1,65 GB) | 75,0% | 90,0% | 80,0% | 97,0% | 44,0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (CPU puro, INT4, 1 pasada) | 1.5B (998 MB) | 75,0% | 100,0% | 80,0% | 97,0% | 44,0% | 2566 ms |
| OpenAI gpt-6-luna | API cloud | 75,0% | 100,0% | 83,0% | 100,0% | 22,0% | 2346 ms |
| OpenAI gpt-5.6-luna | API cloud | 75,0% | 100,0% | 85,0% | 100,0% | 16,0% | 2256 ms |
| OpenAI gpt-4.1-mini | API cloud | 80,0% | 100,0% | 87,0% | 100,0% | 20,0% | 1452 ms |
| OpenAI gpt-4o-mini | API cloud | 70,0% | 100,0% | 84,0% | 100,0% | 17,0% | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B (4,1 GB) | 70,0% | 90,0% | 58,0% | 78,0% | 0,0% | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3.8B (2,2 GB) | 70,0% | 95,0% | 51,0% | 71,0% | 4,0% | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3.2B (1,8 GB) | 45,0% | 80,0% | 61,0% | 85,0% | 14,0% | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3.1B (1,7 GB) | 70,0% | 95,0% | 69,0% | 89,0% | 17,0% | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1.3B (873 MB) | 50,0% | 85,0% | 86,0% | 96,0% | 44,0% | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B (868 MB) | 55,0% | 80,0% | 60,0% | 80,0% | 19,0% | 912 ms |

Los resultados de Spider 1.0 Dev corresponden a una submuestra estratificada de 100 consultas (seed=42) segun la model card, no al conjunto completo.

## Requisitos de hardware

- Inferencia en FP16 (safetensors): el modelo pesa 3,1 GB en el repositorio, lo que implica en torno a 3 GB de memoria solo para pesos; con cache KV y overhead de runtime cabe en GPU consumer de 8 GB de VRAM como RTX 3060, RTX 4060 o RTX 4090, y en memoria unificada de portatiles con Apple Silicon.
- La model card declara 1,65 GB de RAM en su perfil de despliegue optimizado; la variante ONNX INT4 ocupa 998 MB y funciona en CPU pura.
- No se especifican GPU de datacenter concretas; por tamano, A100 y H100 son innecesarias salvo para servir muchas peticiones en paralelo via batching.
- Opciones de despliegue citadas: transformers, text-generation-inference, vLLM; la coleccion incluye GGUF (Q8_0), MLX 8-bit y ONNX INT4 para llama-runtime, Apple Silicon y CPU.
- Latencia declarada: 6624 ms (E-Commerce) en el formato principal con autocorreccion y voto por ejecucion; 509 ms en GGUF Q8_0 con autocorreccion; 602 ms en MLX 8-bit a una pasada; 2566 ms en ONNX INT4 en CPU.
- No se declara throughput (tokens/s) ni datos de batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado (Spider Dev EX) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B | 1,54B | no disponible | 85,0% (100% SQL valido) | Apache 2.0 | Hugging Face, variantes FP16/GGUF/MLX/ONNX |
| Prem-1B-SQL (Q4_K_M) | 1,3B | no disponible | 86,0% (96% SQL valido) | no disponible en la informacion | Hugging Face |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B | no disponible | 58,0% (78% SQL valido) | no disponible en la informacion | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,54B | no disponible | 60,0% (80% SQL valido) | Apache 2.0 | Hugging Face |
| OpenAI gpt-4o-mini | API cloud | no disponible | 84,0% (100% SQL valido) | propietaria | API de pago |

## Limitaciones y advertencias

- Los resultados de benchmarks estan marcados como no verificados (`verified: false`); han sido declarados por el autor y evaluados en subconjuntos (por ejemplo, 100 consultas de Spider Dev y un benchmark propio de comercio electronico de 15 tablas), no sobre los conjuntos oficiales completos.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- No se especifica la longitud de contexto; para esquemas DDL largos de bases de datos de produccion puede quedar limitado y conviene comprobar el truncamiento antes de usarlo.
- Riesgo de alucinacion de nombres de tabla y columna cuando el esquema no esta completo o contiene ambiguedades; el SQL puede ser sintacticamente valido pero incorrecto semanticamente.
- La fiabilidad depende del bucle de autocorreccion y voto por ejecucion: en modo de una sola pasada (greedy), los resultados declarados bajan (75,0% en E-Commerce, 90,0% de SQL valido) y la latencia del modo con autocorreccion aumenta hasta 6624 ms.
- La evaluacion asume una base de datos SQLite en ejecucion para validar consultas; en dialectos PostgreSQL, MySQL o DuckDB no hay evidencias publicadas en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero debe revisarse el cumplimiento de la licencia del modelo base Qwen2.5-Coder-1.5B-Instruct.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o robustez frente a prompts adversarios.
- La cifra de descargas (134) y de likes (0) indica un modelo reciente (creado el 18 de diciembre de 2026) con poca validacion externa publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slmagents/Text2SQL-R1-1.5B
- Variante principal citada en la model card: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion SLMAgents Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SQaLe Text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
