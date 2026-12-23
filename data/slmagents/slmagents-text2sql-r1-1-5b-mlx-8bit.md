# slmagents/SLMAgents-Text2SQL-R1-1.5B-MLX-8bit

## Resumen

SLMAgents-Text2SQL-R1-1.5B-MLX-8bit es la edición cuantizada a 8 bits en formato MLX de SLMAgents-Text2SQL-R1-1.5B, un modelo especializado en traducción de lenguaje natural a SQL (text-to-SQL) desarrollado por slmagents. Está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-lm` y LM Studio (MLX), con un peso de 1,65 GB, lo que permite inferencia local en portátiles y equipos de escritorio con chip M de Apple sin depender de APIs en la nube.

El modelo parte de una base Qwen2.5-Coder de 1.5B parámetros y ha sido ajustado específicamente para generar consultas SQL válidas y ejecutables sobre esquemas de bases de datos relacionales (SQLite, PostgreSQL, MySQL, DuckDB). Incorpora razonamiento con etiquetas think y mecanismos de autocorrección, y está orientado a flujos agénticos y de "weight-space programming". Su relevancia actual radica en que, según los datos declarados por el autor, alcanza un 85,0 % de exactitud de ejecución en Spider 1.0 Dev y en un benchmark propio de comercio electrónico de 15 tablas, superando en esas pruebas a modelos comerciales como gpt-4o-mini y a modelos abiertos de mayor tamaño como SQLCoder-7B-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, base Qwen2.5-Coder) |
| Parametros totales | 1.5B |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX 8-bit); el modelo base dispone de otras variantes GGUF Q8_0 y ONNX INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-Coder-1.5B, una arquitectura transformer de tipo decoder-only con 1.5B parámetros. Sobre esa base se ha realizado un ajuste específico para text-to-SQL, con técnicas de razonamiento del estilo R1 (etiquetas think), autocorrección de consultas y lo que el autor denomina "weight-space programming". No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset, aunque se citan como conjuntos de datos empleados `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`.

La versión publicada aquí es una cuantización a 8 bits en formato MLX del modelo base `slmagents/SLMAgents-Text2SQL-R1-1.5B`, con un tamaño de repositorio de 3,3 GB y un peso declarado de 1,65 GB. El autor indica que la variante MLX 8-bit alcanza un 80,0 % de exactitud de ejecución en Spider en una sola pasada greedy de 520 ms, y que combinada con autocorrección y votación por ejecución llega al 85,0 %. No se detallan hiperparámetros de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural y de un esquema de base de datos proporcionado en el prompt.
- Razonamiento con etiquetas think, orientado a descomponer la consulta antes de emitir el SQL.
- Autocorrección de consultas: el autor reporta modos con autocorrección y votación por ejecución que elevan la exactitud.
- Soporte declarado para dialectos SQLite, PostgreSQL, MySQL y DuckDB.
- Capacidad de trabajar con esquemas de producción de múltiples tablas (el benchmark propio usa 15 tablas con claves foráneas no coincidentes y trampas con valores NULL).
- Generación de texto conversacional en inglés.
- Orientado a flujos agénticos y a integración en pipelines de bases de datos.
- No se declaran capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso

- Asistente de consultas para bases de datos internas: el modelo recibe el esquema y la pregunta del usuario y devuelve una consulta SQL ejecutable, lo que permite construir una interfaz de lenguaje natural sobre SQLite, PostgreSQL o MySQL sin exponer al usuario la sintaxis SQL.
- Analítica de autoservicio en comercio electrónico: con esquemas de 15 tablas y agregaciones multitabla, el modelo puede traducir preguntas de negocio ("ventas por categoría en el último trimestre") a consultas listas para ejecutar, escenario validado por el benchmark propio del autor.
- Agentes de bases de datos en local: al ejecutarse en Apple Silicon con MLX, puede integrarse en un agente local que consulte bases de datos sin enviar datos sensibles a la nube.
- Generación de SQL en herramientas de desarrollo: integrado en un IDE o en un pipeline de datos para escribir consultas de migración o de extracción a partir de descripciones en lenguaje natural.
- Validación y autocorrección de consultas: el modo con autocorrección y votación por ejecución puede usarse para revisar SQL generado por otros sistemas y corregir errores de sintaxis o de lógica antes de ejecutarlo.
- Prototipado rápido en portátiles Mac: con 1,65 GB de peso, permite a desarrolladores probar flujos text-to-SQL en local durante el desarrollo sin coste de API ni latencia de red.
- Educación y formación en SQL: el modelo puede generar consultas de ejemplo sobre esquemas didácticos y explicar su construcción mediante el razonamiento previo.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index y de la model card del autor (resultados no verificados de forma independiente). Se evaluaron en modo zero-shot sobre dos suites de ejecución SQLite: Spider 1.0 Dev (subconjunto estratificado de 100 consultas) y un benchmark propio de comercio electrónico de 15 tablas.

| Modelo | Parametros / Tamano | E-Commerce 20 EX | E-Commerce SQL valido | Spider Dev 100 EX | Spider SQL valido | Spider Norm. Exact Match | Latencia media (E-Commerce) |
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

## Requisitos de hardware

- Peso del modelo: 1,65 GB en cuantización MLX 8-bit (tamaño del repositorio: 3,3 GB).
- VRAM/unified memory estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos, el modelo es apto para equipos con memoria unificada de gama de entrada en Apple Silicon.
- GPU recomendadas: chips Apple Silicon (series M) mediante MLX; no se proporcionan requisitos para GPU NVIDIA o AMD en esta variante.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; en GPU NVIDIA/AMD se requeriría la variante GGUF u ONNX, no la MLX.
- Opciones de despliegue: `mlx-lm` y LM Studio (MLX). El autor publica además variantes GGUF (Q8_0) y ONNX (INT4) para otros entornos.
- Latencia y throughput: el autor reporta 520 ms en una pasada greedy en Spider y 602 ms de latencia media en el benchmark de comercio electrónico en modo 1-Pass Greedy; en modo autocorrección con votación por ejecución la latencia media sube a 6624 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spider Dev 100 EX | E-Commerce 20 EX | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SLMAgents-Text2SQL-R1-1.5B-MLX-8bit | 1.5B | No disponible | 85.0% (con autocorrección) / 80.0% (1-Pass) | 85.0% / 75.0% | Apache 2.0 | Hugging Face (MLX) |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B | No disponible | 58.0% | 70.0% | No disponible en la informacion | Hugging Face |
| Prem-1B-SQL (Q4_K_M) | 1.3B | No disponible | 86.0% | 50.0% | No disponible en la informacion | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1.5B | No disponible | 60.0% | 55.0% | No disponible en la informacion | Hugging Face |

Los datos de comparación proceden de la model card del autor. Destaca que Prem-1B-SQL obtiene un 86,0 % en Spider Dev 100, ligeramente por encima del 85,0 % del modelo con autocorrección, pero cae al 50,0 % en el benchmark de comercio electrónico frente al 85,0 % de SLMAgents. SQLCoder-7B-2, con casi cinco veces más parámetros, queda por debajo en ambos benchmarks según los datos declarados.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); no hay evaluación independiente en la información disponible.
- El modelo está entrenado y declarado solo para inglés; su rendimiento en otros idiomas, incluido el castellano, no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones de los datasets de entrenamiento citados (`trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`).
- Riesgo de alucinación de columnas, tablas o sintaxis SQL en esquemas muy grandes o poco habituales; el propio autor recomienda validar la ejecución de las consultas.
- La variante MLX solo es ejecutable en Apple Silicon; para otros entornos hay que usar las variantes GGUF u ONNX.
- No se especifica la longitud de contexto máxima, lo que limita planificar el tamaño de esquemas que se pueden incluir en el prompt.
- El modo con autocorrección y votación por ejecución multiplica la latencia (6624 ms frente a 602 ms en una pasada), por lo que en producción hay que elegir entre exactitud y velocidad.
- El modelo es especializado en text-to-SQL; fuera de esa tarea su utilidad general es limitada frente a modelos de propósito general del mismo tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-MLX-8bit
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentación del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
