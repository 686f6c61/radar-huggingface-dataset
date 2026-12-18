# slmagents/slm-agents-text-2-sql-1.5b-onnx

## Resumen

SLMAgents Text-to-SQL 1.5B (ONNX INT4) es un modelo de lenguaje pequeno (SLM) especializado en traduccion de lenguaje natural a SQL (NL2SQL), desarrollado por slmagents. Se obtiene mediante ajuste fino con QLoRA de Qwen/Qwen2.5-Coder-1.5B-Instruct sobre el dataset trl-lab/SQaLe-text-to-SQL-dataset y se distribuye exportado a ONNX Runtime GenAI con cuantizacion INT4 simetrica por bloques de 32.

El modelo resuelve el problema de generar consultas SQL correctas a partir de un esquema de base de datos y una pregunta en lenguaje natural, orientado a dialectos SQLite, PostgreSQL y MySQL. Su relevancia actual radica en que ocupa 998 MB en disco y puede ejecutarse en CPU estandar sin GPU ni claves de API, con una ventana de contexto de 32K tokens y licencia Apache 2.0, lo que facilita despliegues locales y privados en entornos con restricciones de hardware o de confidencialidad de datos.

El repositorio tiene 3 descargas y 0 likes en el momento de la consulta, con fecha de creacion 2026-08-12 y ultima actualizacion 2026-12-18. Forma parte de una coleccion con variantes GGUF, MLX 8-bit y MLX 4-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | 1.5B (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun model card) |
| Tipos de cuantizacion | INT4 simetrica block-32 (ONNX); variantes GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16; MLX 8-bit y 4-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data), runtime onnxruntime-genai >= 0.6.0 |

Datos adicionales: tamano del repo 1.0 GB; model.onnx.data 986 MB (941 MiB); model.onnx 222.5 KB; genai_config.json 1.5 KB.

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1.5B parametros orientado a generacion de codigo, y se ajusta mediante QLoRA sobre el dataset trl-lab/SQaLe-text-to-SQL-dataset. El resultado se exporta a ONNX Runtime GenAI con pesos cuantizados en INT4 simetrico con bloques de 32, lo que reduce el peso en disco a 998 MB y permite inferencia en CPU.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El prompt de sistema recomendado en la model card exige usar solo tablas y columnas presentes en el esquema, emplear subconsultas correlacionadas o JOINs, usar IS NULL / IS NOT NULL para comprobaciones de nulos, aplicar la agregacion correcta (SUM, COUNT, AVG), respetar el orden WHERE despues de los JOINs en SQLite y devolver unicamente la consulta SQL sin explicaciones ni Markdown. El formato de chat emplea las etiquetas especiales <|im_start|> y <|im_end|>, con tokens EOS 151643 y 151645.

## Capacidades

- Generacion de consultas SQL a partir de un esquema y una pregunta en lenguaje natural.
- Soporte de dialectos SQLite, PostgreSQL y MySQL (segun etiquetas del repositorio).
- Razonamiento sobre relaciones entre tablas mediante JOINs y subconsultas correlacionadas.
- Manejo de agregaciones (SUM, COUNT, AVG) y comprobaciones de nulos.
- Generacion determinista con decodificacion greedy (do_sample=False en la configuracion recomendada).
- Contexto de 32K tokens para esquemas de base de datos extensos.
- Ejecucion local en CPU mediante onnxruntime-genai.
- Integracion con el paquete slm-text-to-sql (clase SLMTextToSQL).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de consulta sobre bases de datos internas: el modelo traduce preguntas de usuarios no tecnicos a SQL sobre un esquema dado, ejecutandose en CPU local para evitar enviar esquemas y datos a servicios externos.
- Generacion de SQL en pipelines de analitica: se integra en scripts o servicios que reciben una pregunta y un esquema y devuelven la consulta para ejecutarla contra SQLite, PostgreSQL o MySQL, con decodificacion greedy para resultados reproducibles.
- Herramientas de BI self-service: permite a analistas formular preguntas en lenguaje natural y obtener consultas SQL editables antes de ejecutarlas, gracias al contexto de 32K tokens para esquemas grandes.
- Automatizacion de informes periodicos: el modelo genera consultas de agregacion (SUM, COUNT, AVG) a partir de plantillas de pregunta, reduciendo el trabajo manual de escritura de SQL.
- Despliegue en entornos edge o air-gapped: al ocupar 998 MB en INT4 y ejecutarse en CPU con onnxruntime-genai, es adecuado para servidores sin GPU o con conectividad restringida.
- Educacion y formacion en SQL: el modelo produce consultas de referencia a partir de esquemas de ejemplo, utiles para comparar con la solucion del estudiante.
- Integracion en aplicaciones de escritorio o locales: mediante el paquete slm-text-to-sql se expone una funcion generate_sql(schema, question, temperature) para incrustar la traduccion NL2SQL en herramientas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo esta pensado para CPU con ONNX Runtime GenAI. El peso en disco es de 998 MB en INT4.
- GPU recomendadas: no disponible (el repositorio no documenta requisitos de GPU para esta variante ONNX).
- Cabe en consumer GPU: si, por tamano (1.5B en INT4), aunque la model card no especifica GPUs concretas; las variantes GGUF y MLX cubren CPU/GPU y Apple Silicon respectivamente.
- Opciones de despliegue: onnxruntime-genai >= 0.6.0 (runtime principal); variantes GGUF para Ollama, LM Studio y llama.cpp; variantes MLX para Apple Silicon con mlx-lm y LM Studio MLX; paquete slm-text-to-sql.
- Latencia y throughput estimados: no disponible. La model card solo indica ejecucion en CPU estandar y recomienda n_threads=4 en el ejemplo con slm-text-to-sql.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| slmagents/slm-agents-text-2-sql-1.5b-onnx | 1.5B | 32K | ONNX INT4 | Apache 2.0 | Especializado en NL2SQL, CPU-ready |
| slmagents/slm-agents-text-2-sql-1.5b-GGUF | 1.5B | 32K | GGUF (Q4_K_M a F16) | Apache 2.0 | Misma base, para Ollama/llama.cpp |
| slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit | 1.5B | 32K | MLX 8-bit | Apache 2.0 | Misma base, Apple Silicon, 1.65 GB |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | 1.5B | no disponible en la informacion | safetensors (modelo base) | no disponible en la informacion | Modelo base generalista de codigo, sin ajuste especifico NL2SQL |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (idioma declarado: en); no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion de tablas o columnas inexistentes si el prompt no restringe estrictamente el esquema; la model card recomienda un system prompt con reglas explicitas.
- El ajuste se realizo sobre un unico dataset (trl-lab/SQaLe-text-to-SQL-dataset); no se documenta cobertura de dialectos SQL complejos ni de esquemas muy grandes mas alla del contexto de 32K.
- No se documentan capacidades de tool calling, agentes multi-paso ni vision.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion.
- El repositorio tiene muy pocas descargas (3) y 0 likes, por lo que la validacion comunitaria es limitada.
- La cuantizacion INT4 puede degradar la precision en consultas SQL complejas frente a variantes de mayor precision (GGUF Q8_0/F16 o MLX 8-bit).
- No se han publicado benchmarks que respalden el rendimiento en produccion.

## Enlaces

- Repositorio ONNX: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-onnx
- Variante GGUF: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-GGUF
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-4bit
- Coleccion: https://huggingface.co/collections/slmagents/slmagents-text-to-sql-15b-6b2413bf5975c2e1610456c7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Space de demostracion: https://huggingface.co/spaces/slmagents/SLM-Agents
- Documentacion: https://www.slmagents.ai/sql.html
- ONNX Runtime GenAI: https://onnxruntime.ai/docs/genai/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
