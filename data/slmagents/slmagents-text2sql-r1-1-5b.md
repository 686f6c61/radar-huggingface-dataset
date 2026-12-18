# slmagents/SLMAgents-Text2SQL-R1-1.5B

## Resumen

SLMAgents-Text2SQL-R1-1.5B es un modelo de lenguaje especializado en traducción de lenguaje natural a SQL (Text-to-SQL) desarrollado por slmagents. Se trata de un ajuste fino de Qwen/Qwen2.5-Coder-1.5B-Instruct, con 1.543.714.304 parámetros, orientado a la generación de consultas SQL ejecutables y auto-corregidas mediante un modo de razonamiento interno con etiquetas think.

El modelo resuelve el problema de la generación fiable de SQL en entornos de producción, donde la sintaxis incorrecta o las alucinaciones de esquema invalidan la consulta. Su propuesta diferencial es combinar razonamiento paso a paso, auto-corrección condicional en pesos y una estrategia de votación por ejecución (Exec-Vote) que eleva la tasa de SQL ejecutable al 100 % en los benchmarks declarados por el autor.

Es relevante ahora porque demuestra que un modelo pequeño (1,5B) puede igualar o superar en precisión de ejecución a modelos propietarios en la nube y a modelos open source de mayor tamaño (3B-7B) en tareas Text-to-SQL, con un coste de inferencia local muy bajo (aproximadamente 1,65 GB de RAM) y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, ajuste fino de Qwen2.5-Coder-1.5B-Instruct) |
| Parámetros totales | 1.543.714.304 (1,54B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información de la model card; se mencionan variantes GGUF (Q8_0), MLX 8-bit y ONNX INT4 en la tabla comparativa |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante una técnica que el autor denomina Weight-Space Programming (WSP v2), junto con una auto-corrección condicional implementada en los pesos (in-weight conditional self-correction) con etiquetas think. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

Los conjuntos de datos declarados para el ajuste son trl-lab/SQaLe-text-to-SQL-dataset y xlangai/spider. La model card menciona además una estrategia de decodificación con votación por ejecución (Exec-Vote) y auto-corrección, que forma parte del procedimiento de inferencia recomendado para alcanzar las métricas reportadas. No se especifica si hubo RLHF, DPO u otro tipo de alineación posterior.

## Capacidades

- Generación de consultas SQL a partir de esquemas de base de datos y preguntas en lenguaje natural.
- Razonamiento paso a paso con etiquetas think para descomponer la consulta antes de emitir el SQL.
- Auto-corrección condicional: el modelo puede revisar y corregir su propia consulta.
- Compatibilidad declarada con SQLite, PostgreSQL, MySQL y DuckDB.
- Soporte de consultas multi-tabla con agregaciones, negaciones relacionales (EXCEPT, NOT IN) y manejo de valores NULL.
- Capacidad de ejecución local en entornos con recursos limitados (edge AI / SLM).
- Compatible con transformers, vLLM y text-generation-inference según las etiquetas del repositorio.
- No se declaran capacidades de visión, audio, tool calling genérico ni agentes multi-paso más allá del flujo Text-to-SQL.

## Casos de uso

- Asistentes de consulta para bases de datos internas: el modelo traduce preguntas de usuarios de negocio a SQL ejecutable sobre esquemas de producción, con auto-corrección para reducir errores de sintaxis antes de ejecutar la consulta.
- Generación de SQL en pipelines de analítica: integrado en un servicio que recibe una pregunta y un esquema, devuelve la consulta lista para ejecutar contra SQLite, PostgreSQL, MySQL o DuckDB.
- Herramientas de BI conversacional: permite a analistas formular preguntas en lenguaje natural sobre tablas normalizadas con claves foráneas no coincidentes y agregaciones multi-tabla.
- Despliegue en entornos con recursos limitados: con aproximadamente 1,65 GB de RAM en cuantización de 8 bits, es viable en portátiles, servidores pequeños o dispositivos edge sin depender de API en la nube.
- Automatización de informes y extracción de datos: generación de consultas para informes recurrentes sobre esquemas de comercio electrónico con 15 tablas, según el benchmark declarado por el autor.
- Prototipado rápido de interfaces de datos: permite a desarrolladores exponer una capa de consulta en lenguaje natural sobre una base de datos existente sin entrenar un modelo propio.
- Evaluación y educación: servir como referencia de un SLM especializado con razonamiento y auto-corrección para estudiar técnicas de WSP y decodificación con votación por ejecución.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index y de la model card del autor. No están verificados de forma independiente (verified: false).

| Modelo | Parámetros / tamaño | E-Commerce 20 EX | E-Commerce SQL válido | Spider Dev 100 EX | Spider SQL válido | Spider Norm. Exact Match | Latencia media (E-Commerce) |
|---|---:|---:|---:|---:|---:|---:|---:|
| SLMAgents Text2SQL-R1-1.5B (Self-Correct + Exec-Vote) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 85,0 % | 100,0 % | 45,0 % | 6624 ms |
| SLMAgents Text2SQL-R1-1.5B-GGUF (Q8_0 Self-Correct) | 1,5B (1,65 GB) | 85,0 % | 100,0 % | 80,0 % | 98,0 % | 44,0 % | 509 ms |
| SLMAgents Text2SQL-R1-1.5B-MLX-8bit (1-Pass Greedy) | 1,5B (1,65 GB) | 75,0 % | 90,0 % | 80,0 % | 97,0 % | 44,0 % | 602 ms |
| SLMAgents Text2SQL-R1-1.5B-ONNX (Pure-CPU INT4 1-Pass) | 1,5B (998 MB) | 75,0 % | 100,0 % | 80,0 % | 97,0 % | 44,0 % | 2566 ms |
| OpenAI gpt-6-luna | API en la nube | 75,0 % | 100,0 % | 83,0 % | 100,0 % | 22,0 % | 2346 ms |
| OpenAI gpt-5.6-luna | API en la nube | 75,0 % | 100,0 % | 85,0 % | 100,0 % | 16,0 % | 2256 ms |
| OpenAI gpt-4.1-mini | API en la nube | 80,0 % | 100,0 % | 87,0 % | 100,0 % | 20,0 % | 1452 ms |
| OpenAI gpt-4o-mini | API en la nube | 70,0 % | 100,0 % | 84,0 % | 100,0 % | 17,0 % | 1211 ms |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7,0B (4,1 GB) | 70,0 % | 90,0 % | 58,0 % | 78,0 % | 0,0 % | 2128 ms |
| Microsoft Phi-3.5-mini-instruct (4-bit) | 3,8B (2,2 GB) | 70,0 % | 95,0 % | 51,0 % | 71,0 % | 4,0 % | 1953 ms |
| Meta Llama-3.2-3B-Instruct (4-bit) | 3,2B (1,8 GB) | 45,0 % | 80,0 % | 61,0 % | 85,0 % | 14,0 % | 863 ms |
| Qwen2.5-Coder-3B-Instruct (4-bit) | 3,1B (1,7 GB) | 70,0 % | 95,0 % | 69,0 % | 89,0 % | 17,0 % | 1004 ms |
| Prem-1B-SQL (Q4_K_M) | 1,3B (873 MB) | 50,0 % | 85,0 % | 86,0 % | 96,0 % | 44,0 % | 500 ms |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1,5B (868 MB) | 55,0 % | 80,0 % | 60,0 % | 80,0 % | 19,0 % | 912 ms |

Según el autor, la evaluación es zero-shot y sin fuga de datos, sobre dos suites de ejecución SQLite: un esquema de comercio electrónico de 15 tablas no visto durante el entrenamiento (E-Commerce 20) y un subconjunto estratificado de 100 consultas de Spider 1.0 Dev.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,65 GB en cuantización de 8 bits (dato declarado por el autor para la variante GGUF Q8_0 y MLX 8-bit); 998 MB en la variante ONNX INT4 para CPU.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Por tamaño, el modelo cabe en cualquier GPU consumer con 4 GB o más de VRAM.
- Cabe en GPU consumer: sí, dado el tamaño de 1,5B y las cuantizaciones disponibles.
- Opciones de despliegue: transformers, vLLM y text-generation-inference (según las etiquetas del repositorio); también existen variantes GGUF, MLX y ONNX según la tabla comparativa.
- Latencia y throughput estimados: latencia media de 6624 ms en la configuración Self-Correct + Exec-Vote, 509 ms en GGUF Q8_0 con auto-corrección y 2566 ms en ONNX INT4 en CPU, según los datos del autor. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento Text-to-SQL (Spider Dev EX) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SLMAgents-Text2SQL-R1-1.5B | 1,5B | No disponible | 85,0 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible | 60,0 % | Apache 2.0 | Hugging Face |
| Prem-1B-SQL | 1,3B | No disponible | 86,0 % | No disponible | Hugging Face |
| Defog SQLCoder-7B-2 | 7,0B | No disponible | 58,0 % | No disponible | Hugging Face |
| Qwen2.5-Coder-3B-Instruct | 3,1B | No disponible | 69,0 % | Apache 2.0 | Hugging Face |

La comparativa se basa en los datos declarados por el autor en la model card; no se dispone de verificación independiente. Prem-1B-SQL obtiene una precisión de ejecución en Spider Dev ligeramente superior (86,0 % frente a 85,0 %), pero con menor tasa de SQL válido (96,0 % frente a 100,0 %) y menor resultado en el benchmark de comercio electrónico (50,0 % frente a 85,0 %).

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados; no se han reproducido de forma independiente.
- El modelo está entrenado y evaluado únicamente en inglés; no se declara soporte multilingüe.
- La longitud de contexto no está documentada, lo que limita la planificación de esquemas muy extensos.
- El rendimiento depende del procedimiento de decodificación (Self-Correct + Exec-Vote); en modo 1-Pass Greedy la precisión de ejecución baja al 75 % en el benchmark de comercio electrónico.
- Riesgo de alucinación de columnas o tablas en esquemas no vistos; la auto-corrección reduce pero no elimina este riesgo.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a esquemas mal formados o preguntas ambiguas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-1.5B-Instruct también debe cumplir su propia licencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se especifican requisitos de formato de prompt más allá de los ejemplos de la model card (secciones Database Schema, Question y SQL Query).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección Text2SQL-R1: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentación del autor: https://www.slmagents.ai/sql.html
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/slmagents/SLM-Agents
- Playground SQLite: https://huggingface.co/spaces/slmagents/SLMAgents-Text2SQL-R1-1.5B-Playground
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
