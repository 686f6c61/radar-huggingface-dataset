# slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit

## Resumen

SLMAgents Text2SQL-R1-1.5B MLX-8bit es la edición cuantizada a 8 bits en formato MLX del modelo SLMAgents-Text2SQL-R1-1.5B, desarrollado por slmagents. Se trata de un modelo de lenguaje especializado en traducción de lenguaje natural a SQL (text-to-SQL) orientado a ejecución local en Apple Silicon mediante la librería `mlx-lm` y LM Studio.

El modelo parte de una base Qwen2.5-Coder de 1.5B parámetros y ha sido ajustado específicamente para generar consultas SQL válidas y ejecutables sobre esquemas de bases de datos relacionales (SQLite, PostgreSQL, MySQL, DuckDB), incorporando capacidades de razonamiento y autocorrección. Su relevancia radica en que ofrece un rendimiento declarado del 85% de exactitud de ejecución en Spider 1.0 Dev y en un benchmark propio de comercio electrónico de 15 tablas, compitiendo con modelos en la nube de OpenAI según los datos del autor.

Esta variante MLX-8bit ocupa aproximadamente 1.65 GB en disco y está pensada para despliegue en equipos con chips Apple (M1/M2/M3/M4), permitiendo inferencia local sin conexión a servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen2.5-Coder (familia Qwen2) |
| Parametros totales | 1.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX 8bit); la familia incluye también GGUF Q8_0 y ONNX INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-Coder-1.5B, un transformer decoder-only de la familia Qwen2. El ajuste se realizó sobre el modelo base SLMAgents-Text2SQL-R1-1.5B, que a su vez fue entrenado con datasets de text-to-SQL como `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`. La model card menciona técnicas de razonamiento estilo R1, autocorrección y "weight-space programming", así como etiquetas think para el modo de razonamiento.

Esta versión concreta es una cuantización a 8 bits en formato MLX del modelo original, realizada por el autor para su ejecución eficiente en Apple Silicon. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural y un esquema de base de datos proporcionado.
- Soporte declarado para dialectos SQLite, PostgreSQL, MySQL y DuckDB.
- Razonamiento con etiquetas think y modo de autocorrección para refinar consultas.
- Generación de SQL ejecutable (el autor reporta 100% de SQL válido en sus benchmarks).
- Capacidad de manejar esquemas de producción con múltiples tablas (hasta 15 tablas en el benchmark del autor), claves foráneas no coincidentes y valores NULL.
- Soporte de conversación multi-turno mediante plantilla de chat (pipeline `text-generation`, `conversational`).
- No se declaran capacidades de visión, audio ni tool calling genérico.

## Casos de uso

- Asistentes de consulta a bases de datos en local: el modelo traduce preguntas en inglés a SQL ejecutable sobre esquemas SQLite/PostgreSQL/MySQL, permitiendo a analistas no técnicos consultar datos sin escribir SQL a mano.
- Integración en herramientas de BI o notebooks: se puede invocar desde Python con `mlx-lm` para generar consultas a partir de preguntas y ejecutarlas contra la base de datos, con la ventaja de que los datos no salen del equipo.
- Automatización de informes sobre esquemas de comercio electrónico: el autor valida el modelo en un esquema de 15 tablas con agregaciones multi-tabla, adecuado para generar consultas de métricas de ventas, inventario o clientes.
- Agentes de datos en pipelines internos: al soportar modo de razonamiento y autocorrección, puede encadenarse en un flujo donde se genera SQL, se ejecuta, se detecta el error y se corrige la consulta.
- Desarrollo de aplicaciones de escritorio en macOS: gracias al formato MLX y al tamaño de 1.65 GB, puede embeberse en apps nativas para Apple Silicon que ofrezcan consultas SQL asistidas sin depender de la nube.
- Prototipado rápido de interfaces NL2SQL: útil para validar ideas de producto o demos internas en equipos de desarrollo con Mac, evitando costes de API y latencia de red.
- Evaluación comparativa de modelos text-to-SQL: sirve como referencia local de bajo coste para comparar con modelos en la nube en tareas de generación de SQL sobre esquemas propios.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Com Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Com) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1.5B (1.65 GB) | 85.0% | 100.0% | 85.0% | 100.0% | 45.0% | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1.5B (1.65 GB) | 85.0% | 100.0% | 80.0% | 98.0% | 44.0% | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1.5B (1.65 GB) | 75.0% | 90.0% | 80.0% | 97.0% | 44.0% | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1.5B (998 MB) | 75.0% | 100.0% | 80.0% | 97.0% | 44.0% | 2566 ms |
| OpenAI gpt-6-luna | Cloud API | 75.0% | 100.0% | 83.0% | 100.0% | 22.0% | 2346 ms |
| OpenAI gpt-5.6-luna | Cloud API | 75.0% | 100.0% | 85.0% | 100.0% | 16.0% | 2256 ms |
| OpenAI gpt-4.1-mini | Cloud API | 80.0% | 100.0% | 87.0% | 100.0% | 20.0% | 1452 ms |
| OpenAI gpt-4o-mini | Cloud API | 70.0% | 100.0% | 84.0% | 100.0% | 17.0% | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B (4.1 GB) | 70.0% | 90.0% | 58.0% | 78.0% | 0.0% | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3.8B (2.2 GB) | 70.0% | 95.0% | 51.0% | 71.0% | 4.0% | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3.2B (1.8 GB) | 45.0% | 80.0% | 61.0% | 85.0% | 14.0% | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3.1B (1.7 GB) | 70.0% | 95.0% | 69.0% | 89.0% | 17.0% | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1.3B (873 MB) | 50.0% | 85.0% | 86.0% | 96.0% | 44.0% | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1.5B (868 MB) | 55.0% | 80.0% | 60.0% | 80.0% | 19.0% | 912 ms |

Además, el model-index oficial declara para el modelo base SLMAgents Text2SQL-R1-1.5B un 85% de exactitud de ejecución y un 100% de SQL válido tanto en Spider 1.0 Dev (zero-shot SQLite) como en el benchmark SLMAgents Production E-Commerce 15-Table. Todas estas cifras son declaradas por el autor y no están verificadas de forma independiente.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 1.65 GB de pesos en 8 bits; se recomienda al menos 3-4 GB de memoria unificada libre para el modelo, el contexto y el overhead de MLX.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal. El modelo está diseñado específicamente para esta plataforma.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA/AMD en esta variante (para eso están las versiones GGUF u ONNX de la familia).
- Opciones de despliegue: `mlx-lm` (Python) y LM Studio (backend MLX). Para otros entornos, usar las variantes GGUF (llama.cpp, Ollama) u ONNX de la colección del autor.
- Latencia y throughput: el autor reporta 602 ms de latencia media por consulta en modo 1-pass greedy sobre el benchmark de comercio electrónico, y 80% de exactitud de ejecución en Spider en una pasada greedy de 520 ms. No se dispone de datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider EX (declarado) | Licencia | Disponibilidad / formato |
|---|---:|---|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B MLX-8bit | 1.5B | No disponible | 80-85% | Apache 2.0 | MLX 8bit, local en Apple Silicon |
| Prem-1B-SQL (Q4_K_M) | 1.3B | No disponible | 86% | No disponible en la informacion | GGUF, local |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B | No disponible | 58% | No disponible en la informacion | GGUF, local |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | No disponible | 60% | Apache 2.0 | Multiples formatos |
| OpenAI gpt-4o-mini | No disponible (cloud) | No disponible | 84% | Propietaria | API en la nube |

El modelo destaca por combinar un tamano de 1.5B con un rendimiento en Spider comparable a modelos en la nube segun los datos del autor, y por su licencia Apache 2.0 permisiva. Prem-1B-SQL obtiene una exactitud similar en Spider con menor tamano, pero el modelo de slmagents reporta mejor rendimiento en el benchmark de produccion de 15 tablas (85% frente a 50%).

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben interpretarse con cautela.
- El modelo solo declara soporte de ingles; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no está especificada, lo que dificulta planificar esquemas de base de datos muy grandes.
- Al ser un modelo de 1.5B, el riesgo de alucinacion en nombres de columnas, tablas o sintaxis SQL existe, especialmente con esquemas no vistos durante el entrenamiento.
- La cuantizacion a 8 bits puede introducir una ligera degradacion respecto al modelo original, aunque el autor reporta resultados cercanos.
- Esta variante MLX solo es utilizable en Apple Silicon; en otros entornos hay que recurrir a las versiones GGUF u ONNX de la familia.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las licencias de los datasets de entrenamiento (Spider, SQaLe) si se planea redistribucion o uso comercial intensivo.
- El modelo está especializado en text-to-SQL; no es adecuado para tareas generales de generacion de texto o razonamiento fuera de ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Coleccion de la familia Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentacion del autor: https://www.slmagents.ai/sql.html
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
