# spcv/qwen2.5_coder_text2sql_onnx

## Resumen
`spcv/qwen2.5_coder_text2sql_onnx` es la edición ONNX Runtime GenAI en INT4 puro para CPU de `slmagents/SLMAgents-Text2SQL-R1-1.5B`, un modelo especializado en traducción de lenguaje natural a SQL (text-to-SQL) de 1.5B parámetros derivado de la familia Qwen2.5-Coder. Lo publica el usuario `spcv` en Hugging Face, manteniendo la licencia Apache 2.0 del modelo base y un peso total de repositorio de 2.0 GB (998 MB en el artefacto INT4 según la model card del modelo base).

El modelo resuelve el problema de generar consultas SQL ejecutables a partir de un esquema de base de datos y una pregunta en lenguaje natural, con soporte declarado para SQLite, PostgreSQL, MySQL y DuckDB, y capacidades de razonamiento y autocorrección heredadas de la variante R1 del modelo base. Su relevancia actual radica en que ofrece una alternativa local ejecutable en CPU sin GPU, orientada a entornos de borde, agentes ligeros y despliegues privados donde no se quiere depender de una API en la nube.

La ficha se basa únicamente en la información disponible en la ficha de Hugging Face y en la model card del modelo base; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2.5-Coder (derivado de `slmagents/SLMAgents-Text2SQL-R1-1.5B`), exportado a ONNX Runtime GenAI. No se detallan capas, dimensiones ni mecanismo de atención en la información disponible |
| Parametros totales | 1.5B |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (edición ONNX pura para CPU). El modelo base también dispone de variantes FP16 Safetensors, GGUF Q8_0 y MLX 8-bit en otros repositorios |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería `onnxruntime-genai`); el modelo base se distribuye en safetensors, GGUF y MLX |

## Arquitectura y entrenamiento
El modelo es una cuantización/exportación ONNX INT4 de `slmagents/SLMAgents-Text2SQL-R1-1.5B`, que a su vez parte de la arquitectura Qwen2.5-Coder (transformer decoder-only) y está especializado en text-to-SQL. La model card cita etiquetas relacionadas con razonamiento tipo R1, autocorrección, "weight-space programming" y agentes ligeros, pero no describe en detalle la configuración de capas, cabezas de atención ni la longitud de contexto. El artefacto está orientado a ejecución en CPU mediante `onnxruntime-genai`, con un tamaño declarado de 998 MB en INT4.

Los conjuntos de datos citados en la ficha son `trl-lab/SQaLe-text-to-SQL-dataset` y `xlangai/spider`. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona modos de autocorrección y votación por ejecución ("Self-Correct + Exec-Vote") para la variante completa del modelo base, así como un modo de pasada única codiciosa ("1-Pass Greedy") para la edición ONNX; no se detalla el procedimiento exacto de entrenamiento ni de ajuste.

## Capacidades
- Generación de consultas SQL a partir de esquemas y preguntas en lenguaje natural (text-to-SQL / NL2SQL).
- Soporte declarado para dialectos SQLite, PostgreSQL, MySQL y DuckDB.
- Razonamiento y autocorrección (etiquetas think, según la model card del modelo base) para revisar y corregir consultas generadas.
- Generación de SQL válido y ejecutable en modo de una pasada codiciosa sobre CPU.
- Capacidades de agente ligero ("SLM agents") orientadas a flujos de base de datos.
- Generación de texto conversacional básica en inglés.
- No se declaran capacidades de visión, audio ni tool calling explícito en la información disponible.

## Casos de uso
- Asistente de consultas sobre bases de datos internas: el modelo recibe el esquema (DDL) y una pregunta en inglés y devuelve una consulta SQL ejecutable, útil para empleados no técnicos que necesitan consultar SQLite, PostgreSQL, MySQL o DuckDB sin escribir SQL.
- Despliegue en entornos sin GPU: al ejecutarse con ONNX Runtime GenAI en CPU con cuantización INT4, es adecuado para portátiles, servidores sin acelerador o dispositivos de borde donde no es viable un modelo de mayor tamaño.
- Integración en pipelines de análisis de datos: puede generar consultas para informes o procesos ETL ligeros a partir de descripciones en lenguaje natural, siempre que se valide la sintaxis y el resultado antes de ejecutar en producción.
- Agentes de base de datos en local: combinado con un ejecutor SQL y reglas de validación, puede formar parte de un agente que traduce preguntas, ejecuta consultas y devuelve resultados sin enviar datos a la nube.
- Prototipado de interfaces de consulta (chat-to-SQL): permite construir demos de asistentes de datos para aplicaciones internas con coste de infraestructura bajo.
- Automatización de tareas de soporte técnico: para responder preguntas frecuentes sobre esquemas y tablas generando consultas de ejemplo o de verificación.
- Evaluación de calidad de datos: generar consultas de comprobación (por ejemplo, detección de nulos o duplicados) a partir de descripciones del esquema.

## Benchmarks y rendimiento
Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo | Tarea / Dataset | Métrica | Valor |
|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B | Spider 1.0 Dev (Zero-Shot SQLite Execution) | Execution Accuracy (%) | 85 |
| SLMAgents Text2SQL-R1-1.5B | Spider 1.0 Dev (Zero-Shot SQLite Execution) | Valid Executable SQL (%) | 100 |
| SLMAgents Text2SQL-R1-1.5B | SLMAgents Production E-Commerce 15-Table Benchmark | Execution Accuracy (%) | 85 |
| SLMAgents Text2SQL-R1-1.5B | SLMAgents Production E-Commerce 15-Table Benchmark | Valid Executable SQL (%) | 100 |

La model card del modelo base incluye además una comparativa amplia (E-Commerce 20, Spider Dev 100, latencias y modelos como gpt-4o-mini, SQLCoder-7B-2, Phi-3.5-mini o Qwen2.5-Coder-1.5B). En esa tabla, la edición ONNX INT4 en una pasada codiciosa figura con 75.0% de Execution Accuracy y 100.0% de SQL válido en E-Commerce 20, y 80.0% de Execution Accuracy y 97.0% de SQL válido en Spider Dev 100, con una latencia media de 2566 ms en E-Commerce. Estos datos deben interpretarse como declaraciones del autor y no como resultados verificados de forma independiente.

## Requisitos de hardware
- VRAM estimada: no requiere GPU; el artefacto INT4 declarado ocupa 998 MB en disco y está pensado para ejecución en CPU.
- GPU recomendadas: no aplicable para esta edición ONNX CPU; el modelo base FP16 Safetensors (3.10 GB) puede ejecutarse en GPU con `transformers`, vLLM, SGLang o TGI.
- Cabe en GPU consumer: sí, las variantes del modelo base de 1.5B en FP16 (3.10 GB) o GGUF Q8_0 (1.65 GB) caben en GPUs consumer con 8 GB o más de VRAM; la edición ONNX INT4 está orientada a CPU.
- Opciones de despliegue: `onnxruntime-genai` (edición ONNX), paquete `slm-text-to-sql` para Python; el modelo base admite `transformers`, vLLM, SGLang, TGI y GGUF (llama.cpp/Ollama, no confirmado explícitamente en la información disponible).
- Latencia y throughput: la model card del modelo base reporta una latencia media de 2566 ms en E-Commerce 20 para la edición ONNX INT4 en CPU (una pasada codiciosa), frente a 6624 ms de la variante FP16 con autocorrección y votación por ejecución. No se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Params / Tamaño | E-Commerce 20 EX | Spider Dev 100 EX | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text2SQL-R1-1.5B ONNX INT4 | 1.5B (998 MB) | 75.0% (1 pasada) | 80.0% (1 pasada) | Apache 2.0 | Hugging Face, ejecución local CPU |
| SLMAgents Text2SQL-R1-1.5B (FP16, Self-Correct + Exec-Vote) | 1.5B (1.65 GB) | 85.0% | 85.0% | Apache 2.0 | Hugging Face |
| OpenAI gpt-4o-mini | API en la nube | 70.0% | 84.0% | Propietaria | API |
| Defog SQLCoder-7B-2 (Q4_K_M) | 7.0B (4.1 GB) | 70.0% | 58.0% | No disponible en la información | Hugging Face |
| Prem-1B-SQL (Q4_K_M) | 1.3B (873 MB) | 50.0% | 86.0% | No disponible en la información | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (Base) | 1.5B (868 MB) | 55.0% | 60.0% | Apache 2.0 | Hugging Face |

Los valores de la comparativa proceden de la tabla publicada en la model card del modelo base; se recomienda tratarlos como datos declarados por el autor.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente con datos en inglés y enfocado a text-to-SQL, su comportamiento fuera de dominio es limitado.
- Riesgo de alucinación: como modelo generativo, puede producir SQL sintácticamente válido pero semánticamente incorrecto o hacer referencia a columnas y tablas inexistentes; conviene validar contra el esquema y ejecutar en un entorno controlado antes de usar en producción.
- Limitaciones de contexto e idioma: solo se declara soporte de inglés y no se informa la longitud máxima de contexto, lo que puede limitar el manejo de esquemas de gran tamaño.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; sin embargo, la cuantización ONNX ha sido publicada por un tercero (`spcv`) a partir del modelo de `slmagents`, por lo que conviene revisar la procedencia y reproducibilidad de los pesos.
- Caveat para producción: los benchmarks publicados no están verificados de forma independiente; la edición ONNX se ha evaluado en modo de una pasada codiciosa, con resultados inferiores a la variante FP16 con autocorrección y votación por ejecución (75.0% frente a 85.0% en E-Commerce 20).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/spcv/qwen2.5_coder_text2sql_onnx
- Modelo base: https://huggingface.co/slmagents/SLMAgents-Text2SQL-R1-1.5B
- Colección SLMAgents Text2SQL-R1-1.5B: https://huggingface.co/collections/slmagents/slmagents-text2sql-r1-15b-6b2413bf5975c2e1610456c7
- Documentación SLMAgents SQL: https://www.slmagents.ai/sql.html
- Dataset SQaLe text-to-SQL: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Dataset Spider: https://huggingface.co/datasets/xlangai/spider
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
