# slmagents/Text2SQL-R1-1.5B-ONNX

## Resumen

SLMAgents Text2SQL-R1-1.5B-ONNX es la edición cuantizada a INT4 para CPU pura del modelo SLMAgents-Text2SQL-R1-1.5B, un modelo de lenguaje especializado en traducción de lenguaje natural a SQL (text-to-SQL) desarrollado por slmagents. Está construido sobre Qwen2.5-Coder-1.5B y ajustado con datos de Spider y del dataset SQaLe de text-to-SQL, incorporando un modo de razonamiento con etiquetas think y mecanismos de autocorrección.

El modelo se distribuye en formato ONNX para onnxruntime-genai, con un peso de 998 MB en INT4 y 2.0 GB de tamaño total de repositorio, lo que permite ejecutarlo en CPU estándar de Windows, Linux y macOS sin GPU. Su relevancia actual radica en que ofrece una alternativa local y offline a APIs en la nube para tareas de generación de consultas SQL, con una precisión de ejecución declarada del 75 % en una pasada greedy en CPU y del 85 % con autocorrección y votación por ejecución.

La ficha cubre la versión ONNX INT4; la familia incluye también variantes en FP16 Safetensors, GGUF Q8_0 y MLX 8-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.5B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (ONNX); la familia incluye FP16, Q8_0 y MLX 8-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B, un transformer decoder-only denso de 1.5B parámetros, y se ajusta específicamente para la tarea text-to-SQL. Según las etiquetas y la model card, el entrenamiento emplea los datasets `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`, e incorpora técnicas de razonamiento estilo R1 (etiquetas think), autocorrección y weight-space programming. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La versión ONNX se obtiene cuantizando el modelo base a INT4 para ejecución en CPU con onnxruntime-genai. La model card menciona además variantes de inferencia como "Self-Correct + Exec-Vote" (autocorrección con votación por ejecución) y "1-Pass Greedy" (una pasada greedy), que afectan a la precisión y la latencia reportadas. No se documenta en la información disponible el uso de decodificación especulativa ni de atención lineal.

## Capacidades

- Generación de consultas SQL a partir de esquemas y preguntas en lenguaje natural (SQLite, PostgreSQL, MySQL y DuckDB, según las etiquetas).
- Razonamiento con etiquetas think para descomponer la consulta antes de generarla.
- Autocorrección: el modelo puede revisar y corregir la SQL generada, con una variante que vota entre ejecuciones.
- Generación de SQL ejecutable: la model card reporta un 100 % de SQL válido en una pasada en los benchmarks evaluados.
- Soporte de esquemas de producción complejos, incluidas claves foráneas no coincidentes, trampas con NULL y agregaciones multi-tabla (según la model card).
- Capacidades multilingües: solo inglés.
- No se documenta soporte de tool calling, function calling ni de agentes multi-paso en la información disponible.
- No se documenta visión ni audio.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo recibe el esquema (DDL) y la pregunta del usuario y devuelve la consulta SQL lista para ejecutar en SQLite, PostgreSQL o MySQL, sin salida a la nube.
- Generación de SQL en entornos de borde o sin GPU: al ejecutarse en CPU con 998 MB en INT4, es adecuado para portátiles, servidores sin acelerador o contenedores con recursos limitados.
- Automatización de informes y análisis ad-hoc: permite que usuarios no técnicos formulen preguntas en inglés sobre un esquema de e-commerce o similar y obtengan consultas agregadas multi-tabla.
- Integración en pipelines de datos: el modelo puede generar SQL para transformaciones o extracciones dentro de flujos ETL, con autocorrección para reducir errores de sintaxis antes de la ejecución.
- Prototipado de aplicaciones NL2SQL: la librería `slm-text-to-sql` y onnxruntime-genai permiten integrar el modelo en pocas líneas de Python para validar casos de uso antes de escalar a un modelo mayor.
- Evaluación de esquemas de producción: la variante ONNX reporta un 100 % de SQL válido en una pasada greedy sobre el benchmark de e-commerce de 15 tablas, lo que la hace útil para pruebas de regresión de generación de SQL en CI.
- Educación y formación en SQL: el modelo puede servir para mostrar cómo se traduce una pregunta a SQL y cómo se corrige una consulta errónea.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente). La tabla compara la variante ONNX INT4 en una pasada greedy con otras variantes de la familia y con modelos externos, según la model card.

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

Los resultados del model-index oficial para el modelo base (SLMAgents Text2SQL-R1-1.5B) son 85 % de exactitud de ejecución y 100 % de SQL válido en Spider 1.0 Dev (zero-shot, ejecución SQLite) y en el benchmark de e-commerce de 15 tablas. La variante ONNX INT4 en una pasada greedy reporta 75 % y 80 % de exactitud de ejecución, respectivamente, y 100 % y 97 % de SQL válido.

## Requisitos de hardware

- VRAM: no requiere GPU; la versión ONNX INT4 ocupa 998 MB en disco y se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo está orientado a CPU. Para la variante FP16 Safetensors (3.10 GB) se recomienda una GPU con al menos 4-6 GB de VRAM, aunque la información disponible no detalla GPUs concretas.
- ¿Cabe en GPU consumer? La versión ONNX está pensada para CPU; la variante FP16 cabría en GPUs consumer con 4 GB o más de VRAM.
- Opciones de despliegue: onnxruntime-genai (vía `pip install slm-text-to-sql`), y para la variante FP16 Safetensors se mencionan transformers, vLLM, SGLang y TGI.
- Latencia: 2566 ms de media en el benchmark de e-commerce para la versión ONNX INT4 en una pasada greedy; 6624 ms para la variante con autocorrección y votación por ejecución.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | E-Commerce 20 EX | Spider Dev 100 EX | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| SLMAgents Text2SQL-R1-1.5B-ONNX (este modelo) | 1.5B | No disponible | 75.0% | 80.0% | Apache 2.0 | Hugging Face (ONNX, CPU) |
| Defog SQLCoder-7B-2 | 7.0B | No disponible | 70.0% | 58.0% | No disponible en la información | Hugging Face (GGUF Q4_K_M) |
| Prem-1B-SQL | 1.3B | No disponible | 50.0% | 86.0% | No disponible en la información | Hugging Face (GGUF Q4_K_M) |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | No disponible | 55.0% | 60.0% | No disponible en la información | Hugging Face |
| OpenAI gpt-4o-mini | Cloud API | No disponible | 70.0% | 84.0% | Propietaria | API en la nube |

La variante ONNX INT4 supera en exactitud de ejecución a SQLCoder-7B-2 (75 % frente a 70 %) y a Qwen2.5-Coder-1.5B-Instruct (75 % frente a 55 %) en el benchmark de e-commerce, con un tamaño muy inferior. En Spider Dev 100, Prem-1B-SQL obtiene una exactitud de ejecución superior (86 % frente a 80 %), aunque con un 96 % de SQL válido frente al 97 % de la variante ONNX.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta soporte de otros idiomas.
- Los benchmarks son declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente.
- La exactitud de ejecución en una pasada greedy (75-80 %) es inferior a la de la variante con autocorrección y votación por ejecución (85 %), a costa de una latencia mucho mayor (6624 ms frente a 2566 ms).
- La longitud de contexto no está documentada; esquemas muy grandes o preguntas con mucho contexto podrían no caber o degradar la precisión.
- Riesgo de alucinación en nombres de columnas, tablas o funciones SQL no presentes en el esquema proporcionado; se recomienda validar la SQL generada antes de ejecutarla en producción.
- La cuantización INT4 puede introducir degradación adicional respecto al modelo FP16, aunque la model card reporta un 100 % de SQL válido en una pasada en el benchmark de e-commerce.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (Spider y SQaLe) si se redistribuye el modelo.
- El modelo está especializado exclusivamente en text-to-SQL; no es adecuado para tareas generales de generación de texto, razonamiento abierto o conversación.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su integración en flujos agénticos complejos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/slmagents/Text2SQL-R1-1.5B-ONNX
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección de la familia Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentación: https://www.slmagents.ai/sql.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
