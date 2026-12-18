# slmagents/slm-agents-text-2-sql-1.5b-MLX-4bit

## Resumen

SLMAgents Text-to-SQL 1.5B — MLX 4-bit es una conversion cuantizada en 4 bits (4,501 bits por peso, 880 MB) del modelo `slmagents/slm-agents-text-2-sql-1.5b-onnx`, especializado en traduccion de lenguaje natural a SQL (NL2SQL). Lo desarrolla slmagents y esta pensado para ejecutarse en Apple Silicon mediante `mlx-lm` y LM Studio en formato MLX.

El modelo parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct` (arquitectura Qwen2ForCausalLM, 28 capas, hidden 1536, contexto de 32.768 tokens) y se ha ajustado con QLoRA (4-bit NF4, computo en bfloat16) sobre el dataset `trl-lab/SQaLe-text-to-SQL-dataset`. Su proposito es generar consultas SQL validas a partir de un esquema DDL y una pregunta en lenguaje natural, con soporte para dialectos SQLite, PostgreSQL y MySQL.

Es relevante porque ofrece una alternativa de 880 MB ejecutable localmente en equipos Apple Silicon con poca RAM, sin depender de APIs externas, para tareas de generacion de SQL en agentes y aplicaciones de base de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.5B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | MLX 4-bit (4,501 bits/peso); la familia incluye GGUF Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16, MLX 8-bit y ONNX INT4 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), 868,6 MB en `model.safetensors` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only basado en Qwen2ForCausalLM, con 28 capas, dimension oculta de 1536 y 12 cabezas de atencion con 2 cabezas KV (GQA). El contexto nativo es de 32.768 tokens. Se trata de una cuantizacion en 4 bits (4,501 bits por peso) del export canonico ONNX INT4, realizada para el runtime MLX de Apple Silicon.

El entrenamiento se hizo con QLoRA (cuantizacion 4-bit NF4 con computo en bfloat16) mediante `trl` (SFTTrainer) y `peft`, fusionando los adaptadores antes de la exportacion a ONNX. El dataset utilizado es `trl-lab/SQaLe-text-to-SQL-dataset`. El prompt sigue el formato Qwen ChatML con bloques `CREATE TABLE` DDL y una seccion de pregunta en lenguaje natural. No se dispone de datos sobre numero de tokens de entrenamiento ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de consultas SQL a partir de esquemas DDL y preguntas en lenguaje natural (NL2SQL).
- Soporte de dialectos SQLite, PostgreSQL y MySQL, segun las etiquetas del modelo.
- Generacion de codigo SQL con reglas estrictas: uso de JOINs y subconsultas correlacionadas, comprobaciones IS NULL / IS NOT NULL, agregaciones correctas (SUM, COUNT, AVG).
- Modo conversacional con plantilla ChatML de Qwen.
- Decodificacion greedy por defecto (`do_sample: false`).
- Capacidad de ejecucion local en Apple Silicon mediante `mlx-lm` y LM Studio.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Generacion de SQL en aplicaciones de analitica: el modelo recibe el esquema de una base de datos y una pregunta del usuario, y devuelve la consulta SQL lista para ejecutar en SQLite, PostgreSQL o MySQL.
- Asistentes de consulta en bases de datos locales: al ejecutarse en Apple Silicon con solo 880 MB, permite integrar un generador de SQL en aplicaciones de escritorio sin conexion a la nube.
- Agentes de automatizacion sobre bases de datos: el modelo puede formar parte de un pipeline de agentes que traduce peticiones en lenguaje natural a consultas, con validacion posterior.
- Prototipado rapido de interfaces NL2SQL: util para desarrolladores que quieren probar un flujo de pregunta-respuesta sobre un esquema antes de escalar a modelos mayores.
- Educacion y formacion en SQL: el modelo puede generar consultas de ejemplo a partir de esquemas didacticos para explicar patrones de JOIN, subconsultas y agregaciones.
- Integracion en entornos con RAM limitada: al ser la variante mas pequena de la familia (880 MB), es adecuada para Macs con poca memoria o para ejecucion en segundo plano junto a otras aplicaciones.
- Generacion de consultas en pipelines de datos: puede usarse para crear consultas de extraccion a partir de descripciones de negocio, siempre con revision humana antes de ejecutarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 880 MB de pesos en formato MLX 4-bit, mas overhead del runtime y del contexto; se recomienda al menos 2 GB de memoria libre en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante `mlx-lm` o LM Studio en modo MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon con RAM suficiente; para GPU NVIDIA/AMD se recomienda la variante GGUF de la familia.
- Opciones de despliegue: `mlx-lm` (CLI y Python), LM Studio (MLX). Para otros entornos, la familia ofrece GGUF (Ollama, llama.cpp, LM Studio) y ONNX Runtime GenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLMAgents Text-to-SQL 1.5B MLX 4-bit | 1.5B | 32.768 | MLX 4-bit (880 MB) | Apache 2.0 | Hugging Face |
| SLMAgents Text-to-SQL 1.5B MLX 8-bit | 1.5B | 32.768 | MLX 8-bit (1,65 GB) | Apache 2.0 | Hugging Face |
| SLMAgents Text-to-SQL 1.5B GGUF | 1.5B | 32.768 | GGUF (986 MB – 3,09 GB) | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1.5B | 32.768 | safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia y al modelo base, ya que no se dispone de datos de rendimiento de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se documenta soporte multilingue.
- Requiere guardrails de solo lectura: nunca debe ejecutarse el SQL generado contra produccion sin revision y sin permisos de escritura restringidos.
- Riesgo de alucinacion en esquemas: el modelo puede referenciar tablas o columnas inexistentes si el DDL no se proporciona de forma completa.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La cuantizacion 4-bit puede degradar la precision respecto a la variante 8-bit o al modelo base; para Mac se recomienda la variante MLX 8-bit cuando la RAM lo permita.
- No se documentan resultados de benchmarks, por lo que el rendimiento real no esta cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base Qwen2.5-Coder.
- El modelo esta orientado a generacion de SQL; no se documentan capacidades de razonamiento general, vision ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-4bit
- Modelo base (ONNX): https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-onnx
- Variante GGUF: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-GGUF
- Variante MLX 8-bit: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit
- Coleccion de la familia: https://huggingface.co/collections/slmagents/slmagents-text-to-sql-15b-6b2413bf5975c2e1610456c7
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset SQaLe: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Documentacion: https://www.slmagents.ai/sql.html
- Demo en Spaces: https://huggingface.co/spaces/slmagents/SLM-Agents
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
