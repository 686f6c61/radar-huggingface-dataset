# slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit

## Resumen

SLMAgents Text-to-SQL 1.5B — MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo `slmagents/slm-agents-text-2-sql-1.5b-onnx`, desarrollado por slmagents. Se trata de un modelo de lenguaje pequeño (SLM) especializado en traducción de lenguaje natural a SQL (text-to-SQL / NL2SQL) para dialectos como SQLite, PostgreSQL y MySQL, pensado para ejecutarse en local sobre Apple Silicon mediante `mlx-lm` o LM Studio (MLX).

El modelo deriva de `Qwen/Qwen2.5-Coder-1.5B-Instruct` (arquitectura `Qwen2ForCausalLM`, 28 capas, dimensión oculta 1536, 12 cabezas de consulta y 2 de clave/valor, contexto de 32.768 tokens) y fue ajustado con QLoRA (4-bit NF4, cómputo en `bfloat16`) sobre el dataset `trl-lab/SQaLe-text-to-SQL-dataset`. Su relevancia radica en ofrecer generación de SQL de forma privada y sin conexión en hardware de consumo, con un peso de 1,65 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.5B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MLX 8-bit (8,501 bits/peso); variantes MLX 4-bit, GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16) y ONNX INT4 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1,64 GB (1.564 MiB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2 (`Qwen2ForCausalLM`), con 28 capas, dimensión oculta de 1536, 12 cabezas de consulta y 2 cabezas de clave/valor (GQA), y una ventana de contexto de 32.768 tokens. Parte de `Qwen/Qwen2.5-Coder-1.5B-Instruct` y se ajustó mediante QLoRA en precisión 4-bit NF4 con cómputo en `bfloat16`, usando `trl` (`SFTTrainer`) y `peft`, con fusión de adaptadores antes de la exportación canónica a ONNX (`onnxruntime_genai.models.builder`, `-p int4 -e cpu`, tamaño de bloque 32).

El entrenamiento se realizó sobre el dataset `trl-lab/SQaLe-text-to-SQL-dataset`. La variante aquí descrita es una conversión posterior a MLX en 8 bits (8,501 bits/peso) del export ONNX, orientada a Metal en Apple Silicon. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de consultas SQL a partir de esquemas DDL (`CREATE TABLE`) y preguntas en lenguaje natural.
- Soporte de dialectos SQL: SQLite, PostgreSQL y MySQL (con instrucciones de sistema que restringen el dialecto de salida).
- Formato de prompt ChatML de Qwen (`<|im_start|>` / `<|im_end|>`) con plantilla de chat incluida (`chat_template.jinja`).
- Generación en modo greedy por defecto (`do_sample: false`), adecuada para salidas deterministas de SQL.
- Capacidad conversacional básica (pipeline `text-generation`, etiqueta `conversational`).
- Especialización en razonamiento sobre esquemas: uso de JOINs, subconsultas correlacionadas, comprobaciones `IS NULL`/`IS NOT NULL` y agregaciones (`SUM`, `COUNT`, `AVG`) según las reglas del prompt de sistema.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de consulta sobre bases de datos locales: el modelo traduce preguntas en inglés a SQL ejecutable contra SQLite, PostgreSQL o MySQL, permitiendo a usuarios no técnicos consultar datos sin escribir SQL.
- Integración en aplicaciones de escritorio para macOS: al estar en formato MLX 8-bit (1,65 GB), puede embeberse en apps nativas de Apple Silicon con `mlx-lm` o LM Studio sin depender de la nube.
- Generación de consultas en pipelines de analítica interna: dado un esquema DDL, produce consultas de agregación (`SUM`, `COUNT`, `AVG`) para informes automatizados sobre tablas de negocio.
- Prototipado de agentes de bases de datos: el modelo actúa como componente NL2SQL dentro de un agente mayor que valida y ejecuta la consulta generada, con contexto de hasta 32.768 tokens para esquemas grandes.
- Herramientas de BI y notebooks: autocompletado o generación de consultas a partir de preguntas formuladas en lenguaje natural sobre esquemas documentados.
- Entornos con requisitos de privacidad: al ejecutarse completamente en local, es apto para consultar bases de datos sensibles sin enviar esquemas ni datos a servicios externos.
- Educación y formación en SQL: genera consultas de referencia a partir de enunciados, útil para comparar soluciones o explicar patrones de JOIN y subconsultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,65 GB de pesos en MLX 8-bit, más overhead de activaciones y tokenizador; la variante MLX 4-bit ocupa 880 MB.
- GPU recomendadas: Apple Silicon (Metal) con `mlx-lm` o LM Studio (MLX); el modelo está optimizado para chips de la serie M de Apple.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; para otras plataformas existen variantes GGUF (986 MB – 3,09 GB) y ONNX INT4 (998 MB).
- Opciones de despliegue: `mlx-lm` (CLI y Python), LM Studio (MLX); variantes alternativas para Ollama, LM Studio y `llama.cpp` (GGUF) y `onnxruntime-genai` (ONNX).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SLMAgents Text-to-SQL 1.5B MLX 8-bit | 1.5B | 32.768 | MLX 8-bit (safetensors) | Apache 2.0 | Especializado en text-to-SQL; 1,65 GB |
| SLMAgents Text-to-SQL 1.5B GGUF | 1.5B | 32.768 | GGUF (Q4_K_M a F16) | Apache 2.0 | Misma familia; 986 MB – 3,09 GB; para `llama.cpp`/Ollama |
| SLMAgents Text-to-SQL 1.5B ONNX INT4 | 1.5B | 32.768 | ONNX INT4 | Apache 2.0 | Export canónico; 998 MB; CPU con `onnxruntime-genai` |
| Qwen2.5-Coder-1.5B-Instruct | 1.5B | 32.768 | safetensors | Apache 2.0 | Modelo base general de código, no especializado en SQL |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés como idioma; las preguntas en otros idiomas pueden degradar la calidad de la consulta generada.
- Riesgo de alucinación de tablas, columnas o sintaxis SQL inexistentes; el prompt de sistema exige ceñirse al esquema, pero no lo garantiza.
- Requiere barreras de solo lectura: nunca debe ejecutarse el SQL generado directamente contra una base de datos de producción sin validación previa.
- La cuantización a 8 bits introduce pérdida de precisión respecto al modelo original; no se documenta el impacto en exactitud de las consultas.
- El recuento de parámetros (1.5B) proviene del nombre del modelo y no está verificado.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de sus términos.
- No se documentan sesgos específicos ni evaluación de robustez frente a esquemas malformados o consultas ambiguas.

## Enlaces

- Hugging Face: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-8bit
- Modelo base ONNX: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-onnx
- Variante GGUF: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-GGUF
- Variante MLX 4-bit: https://huggingface.co/slmagents/slm-agents-text-2-sql-1.5b-MLX-4bit
- Colección: https://huggingface.co/collections/slmagents/slmagents-text-to-sql-15b-6b2413bf5975c2e1610456c7
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/trl-lab/SQaLe-text-to-SQL-dataset
- Documentación: https://www.slmagents.ai/sql.html
- Demo Space: https://huggingface.co/spaces/slmagents/SLM-Agents
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
