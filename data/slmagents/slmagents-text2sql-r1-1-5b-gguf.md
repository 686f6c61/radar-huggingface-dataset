# slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF

## Resumen

SLMAgents-Text2SQL-R1-1.5B-GGUF es la versión cuantizada en formato GGUF (Q8_0, calibrada con imatrix) del modelo SLMAgents-Text2SQL-R1-1.5B, un modelo de lenguaje pequeño (1.543.714.304 parámetros) especializado en traducción de lenguaje natural a SQL (text-to-SQL) y desarrollado por slmagents. Está construido sobre una base Qwen2.5-Coder y se distribuye bajo licencia Apache 2.0, con soporte para Ollama, LM Studio y llama.cpp.

El modelo aborda el problema de generar consultas SQL ejecutables a partir de esquemas de base de datos y preguntas en lenguaje natural, incorporando razonamiento con etiquetas think y un mecanismo de autocorrección cuando la consulta generada falla al ejecutarse. Su relevancia radica en que ofrece un rendimiento declarado del 85,0 % de exactitud de ejecución y un 100,0 % de SQL válido ejecutable en el conjunto Spider 1.0 Dev (zero-shot), con un tamaño de solo 1,65 GB, lo que permite desplegarlo en hardware de consumo o en el borde.

La versión GGUF incluye únicamente el checkpoint Q8_0 que el autor identifica como ganador, de modo que un único comando de Ollama descarga exactamente la build que reporta 85,0 % de exactitud de ejecución con una latencia de 509 ms, según los datos del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder; detalles de capas y atención no disponibles) |
| Parámetros totales | 1.543.714.304 (1,5B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea n_ctx=4096) |
| Tipos de cuantización | GGUF Q8_0 (calibrada con imatrix); no se distribuyen otras cuantizaciones en este repositorio |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo SLMAgents-Text2SQL-R1-1.5B-Q8_0.gguf, 1,65 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,5B parámetros derivado de Qwen2.5-Coder, ajustado específicamente para la tarea text-to-SQL. La model card menciona técnicas de razonamiento tipo R1 (etiquetas think), autocorrección y "weight-space programming", así como el uso de los datasets trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación destacable es el bucle de autocorrección: el modelo puede recibir el error de ejecución SQL y generar una consulta corregida, lo que explica el 100,0 % de SQL válido ejecutable reportado. La versión GGUF se ha calibrado con imatrix y se ha empaquetado en Q8_0 para su uso directo en Ollama, LM Studio y llama.cpp. El repositorio ocupa 10,8 GB en total, aunque el archivo Q8_0 concreto pesa 1,65 GB.

## Capacidades

- Generación de consultas SQL a partir de esquemas DDL y preguntas en lenguaje natural.
- Razonamiento con etiquetas think antes de emitir la consulta.
- Autocorrección iterativa: ante un error de ejecución de SQLite, el modelo diagnostica el fallo y devuelve una consulta corregida.
- Compatibilidad con múltiples dialectos SQL según las etiquetas del modelo: SQLite, PostgreSQL, MySQL y DuckDB.
- Soporte de conversación multi-turno (pipeline conversational) para encadenar intentos y correcciones.
- Salida orientada a ejecución: el autor reporta un 100,0 % de SQL válido ejecutable en los benchmarks declarados.
- Capacidad multilingüe limitada al inglés.
- No se declaran capacidades de visión, audio, tool calling explícito ni agentes multi-paso más allá del bucle de autocorrección descrito.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo recibe el DDL del esquema y una pregunta en inglés y devuelve una consulta SQL ejecutable; su tamaño de 1,65 GB permite ejecutarlo en local junto a la base de datos sin enviar esquemas a la nube.
- Analítica de autoservicio en aplicaciones web: integrado vía llama-cpp-python u Ollama, puede convertir preguntas de usuarios en consultas SQLite/PostgreSQL sobre tablas normalizadas, con el bucle de autocorrección reduciendo los errores de sintaxis o de nombres de columna.
- Generación de SQL en pipelines de datos: el modelo puede usarse como paso previo a la ejecución en un ETL, validando la consulta contra la base de datos y regenerándola si falla, gracias al 100,0 % de SQL válido reportado.
- Despliegue en el borde (edge AI): con 1,65 GB en Q8_0 y latencias declaradas de 509 ms, es viable en portátiles, mini-PC o dispositivos con GPU de consumo para herramientas de consulta offline.
- Educación y formación en SQL: el modo de razonamiento con etiquetas think permite mostrar al estudiante el proceso de construcción de la consulta antes del resultado final.
- Prototipado rápido con Ollama o LM Studio: un único comando de Ollama descarga la build Q8_0 y permite probar text-to-SQL en SQLite sin infraestructura adicional.
- Evaluación comparativa de dialectos: las etiquetas del modelo indican soporte para SQLite, PostgreSQL, MySQL y DuckDB, lo que permite usarlo como generador base en pruebas de portabilidad de consultas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Modelo | Params / Tamaño | E-Commerce 20 EX | E-Com Valid SQL | Spider Dev 100 EX | Spider Valid SQL | Spider Norm. Exact Match | Latencia media (E-Com) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |

La model card también cita comparaciones con modelos externos: OpenAI gpt-6-luna (75,0 % EX, 2346 ms) y Defog SQLCoder-7B-2 (70,0 % EX, 4,1 GB). No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2,0 GB para el archivo Q8_0 de 1,65 GB, más overhead de contexto (el ejemplo usa n_ctx=4096).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque el modelo está claramente orientado a hardware de consumo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más; también es viable en CPU con llama.cpp.
- Opciones de despliegue: Ollama (ollama run hf.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF), LM Studio, llama.cpp y llama-cpp-python.
- Latencia y throughput estimados: el autor reporta 509 ms de latencia media en el conjunto E-Commerce 20 con Q8_0 y autocorrección; no se proporcionan cifras de throughput (tokens/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents-Text2SQL-R1-1.5B-GGUF | 1,5B | No disponible | 85,0 % EX / 100,0 % SQL válido (E-Commerce 20); 80,0 % EX en Spider Dev 100 | Apache 2.0 | Hugging Face (GGUF Q8_0) |
| Defog SQLCoder-7B-2 | 7B | No disponible | 70,0 % EX (según la model card) | No disponible en la información | Hugging Face |
| OpenAI gpt-6-luna | No disponible (API) | No disponible | 75,0 % EX, 2346 ms (según la model card) | Propietaria | API de OpenAI |
| OpenAI gpt-4o-mini | No disponible (API) | No disponible | Mencionado en la comparativa sin cifras concretas | Propietaria | API de OpenAI |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos en el propio entorno antes de tomar decisiones de producción.
- El modelo solo declara soporte de inglés, por lo que las preguntas en castellano u otros idiomas pueden degradar la calidad de la consulta generada.
- La longitud de contexto no está documentada; el ejemplo oficial usa 4096 tokens, lo que limita esquemas muy grandes o conversaciones largas.
- El repositorio de 10,8 GB contiene únicamente el checkpoint Q8_0 según la model card, pero el tamaño total del repo sugiere archivos adicionales no detallados; verificar el archivo descargado antes de desplegar.
- Riesgo de alucinación en nombres de tablas, columnas y funciones SQL cuando el esquema es ambiguo o incompleto; el bucle de autocorrección mitiga, pero no elimina, este riesgo.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base Qwen2.5-Coder y los datasets empleados pueden tener condiciones propias que deben revisarse.
- El soporte de dialectos PostgreSQL, MySQL y DuckDB se indica mediante etiquetas, pero los benchmarks publicados se centran en SQLite; la calidad en otros motores no está cuantificada.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B-GGUF
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección Text2SQL-R1: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Space de demostración (SLM-Agents): https://huggingface.co/spaces/slmagents/SLM-Agents
- Playground SQLite: https://huggingface.co/spaces/slmagents/SLMAgents-Text2SQL-R1-1.5B-Playground
- Documentación del autor: https://www.slmagents.ai/sql.html
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
