# woranov/qwen3.5-9b-text2sql-all-tools

## Resumen

`woranov/qwen3.5-9b-text2sql-all-tools` es un adaptador LoRA (entrenado con QLoRA SFT) sobre el modelo base `Qwen/Qwen3.5-9B`, especializado en generación de consultas SQL a partir de lenguaje natural (Text-to-SQL) con uso de herramientas. Lo publica el usuario `woranov` como parte de una comparativa de tesis de cuatro condiciones de uso de herramientas (`all-tools`, `sql-only`, `schema-only` y `no-tools`), y corresponde a la condición `all-tools`, donde el modelo dispone de tres herramientas: `search`, `get_column_info` y `run_sql`.

El adaptador se entrenó sobre 1.883 trayectorias destiladas de un modelo profesor, con longitud máxima de secuencia de 24.576 tokens, y se seleccionó el checkpoint 250 (paso 250 de 472, época ~1,06). La configuración `all-tools` parte de un esquema básico (solo nombres de tablas y columnas) y obliga al modelo a recuperar descripciones y metadatos de columnas mediante llamadas a herramientas antes de ejecutar SQL.

Su relevancia radica en que demuestra una mejora medible de exactitud de ejecución frente al modelo base en el conjunto de evaluación Arcwise-Plat-Full (498 preguntas, 11 bases de datos): 71,89 % EX@1 con prompt por defecto frente al 59,24 % del base, y 82,33 % EX@7 frente al 70,28 %. El repositorio ocupa 0,1 GB, lo que confirma que se distribuyen únicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen/Qwen3.5-9B) + adaptador LoRA sobre proyecciones de atención y MLP; se excluye el codificador de visión del adaptador |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 9B (según el identificador Qwen/Qwen3.5-9B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible explícitamente; el entrenamiento usó secuencias de hasta 24.576 tokens |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 con doble cuantización (QLoRA); el adaptador se distribuye en safetensors. Otras cuantizaciones (GGUF, AWQ, GPTQ) no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-9B`, un transformer decoder-only de 9.000 millones de parámetros. El ajuste se realizó con QLoRA SFT: pesos base en 4-bit NF4 con doble cuantización y cómputo en `bfloat16`, usando TRL 1.8.0 y PEFT 0.19.1 sobre una única GPU NVIDIA A100 de 80 GB. La configuración LoRA es r=16, `lora_alpha=32`, `lora_dropout=0.05`, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`; el codificador de visión queda excluido.

El optimizador fue Paged AdamW 8-bit, con LR pico de 3e-5, decaimiento coseno, 5 % de warmup, 2 épocas, tamaño de batch efectivo de 8 (micro-batch 1 × 8 pasos de acumulación) y semilla 42. Se aplicó enmascaramiento de pérdida solo sobre el turno del asistente, con peso 1 por defecto y peso 2 para el razonamiento, el SQL de la respuesta final, los delimitadores `<reasoning>`/`<answer>` y el token de fin de mensaje del asistente (normalizado por conversación). El corpus de entrenamiento son 1.883 trayectorias destiladas de un modelo profesor con longitud máxima de 24.576 tokens, y el checkpoint 250 se seleccionó sobre un subconjunto de desarrollo interno de 200 preguntas auditadas de BIRD-train, sin solapamiento de bases de datos con entrenamiento ni evaluación final.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural sobre esquemas de bases de datos.
- Uso de herramientas (tool calling): `search`, `get_column_info` y `run_sql`, en la configuración `all-tools`.
- Razonamiento explícito en formato de etiquetas `<reasoning>` y respuesta final en bloque `<answer>` con un bloque de código `sql` cercado.
- Ejecución iterativa multi-paso: recuperación de metadatos de columnas mediante herramientas antes de construir la consulta.
- Capacidad de ejecutar SQL propuesto mediante la herramienta `run_sql` para validar resultados.
- El modelo base Qwen3.5-9B incluye codificador de visión (mencionado en la configuración de entrenamiento), aunque el adaptador no lo modifica.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de analítica conversacional: el modelo parte de un esquema básico y recupera descripciones de columnas con `get_column_info`, lo que permite responder preguntas sobre tablas poco documentadas sin inyectar todo el esquema en el prompt.
- Validación automática de consultas en pipelines de datos: con `run_sql` disponible, el modelo puede ejecutar la consulta propuesta y corregirla antes de entregarla, reduciendo errores de ejecución en producción.
- Generación de SQL en entornos con esquemas grandes: al consultar metadatos bajo demanda, el consumo de contexto se mantiene acotado en lugar de volcar el esquema completo.
- Búsqueda semántica sobre catálogos de datos: la herramienta `search` permite localizar tablas o columnas relevantes cuando el nombre exacto no se conoce de antemano.
- Evaluación comparativa de técnicas de tool use: el adaptador forma parte de una comparativa controlada de cuatro condiciones (`all-tools`, `sql-only`, `schema-only`, `no-tools`), útil para medir el impacto de cada herramienta en exactitud de ejecución.
- Integración en agentes de análisis de datos: el formato `<reasoning>`/`<answer>` facilita el parseo de la respuesta final y la extracción del bloque SQL para su ejecución posterior.
- Fine-tuning de referencia para Text-to-SQL: los hiperparámetros, la ponderación de pérdida y el criterio de selección de checkpoint están documentados, lo que sirve de base reproducible para adaptar otros modelos base.

## Benchmarks y rendimiento

Evaluación en Arcwise-Plat-Full (498 preguntas, 11 bases de datos). Exactitud de ejecución (`EX%@1` con una trayectoria, `EX%@7` con votación por mayoría de resultados de ejecución sobre 7 trayectorias muestreadas):

| Modelo y prompt | EX%@1 | EX%@7 |
|---|---:|---:|
| Base `Qwen/Qwen3.5-9B` (prompt por defecto) | 59,24 % | 70,28 % |
| Base `Qwen/Qwen3.5-9B` (prompt exhaustivo) | 71,69 % | 78,31 % |
| Este adaptador (prompt por defecto) | 71,89 % | 82,33 % |
| Este adaptador (prompt exhaustivo) | 77,71 % | 84,94 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento QLoRA se realizó en una única A100 de 80 GB. Para inferencia, el modelo base de 9B en `bfloat16` requiere del orden de 18-20 GB de VRAM (estimación basada en el tamaño de parámetros, no en datos publicados), y en cuantización de 4 bits se reduce aproximadamente a 6-8 GB.
- GPU recomendadas: NVIDIA A100 80 GB para entrenamiento; para inferencia, A100, H100 o GPUs consumer de gama alta con VRAM suficiente.
- Cabe en GPU consumer: sí, en configuraciones de 24 GB (por ejemplo RTX 4090) con cuantización de 4 u 8 bits, o en `bfloat16` en GPUs con 24 GB o más según margen de contexto; no disponible confirmación con cifras medidas.
- Opciones de despliegue: carga mediante `transformers` + `peft` (`PeftModel.from_pretrained`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador en la información disponible.
- Latencia y throughput: no disponibles. Los ajustes de evaluación son `enable_thinking=False`, `temperature=0.6`, `top_p=0.95`, `top_k=20` y `max_tokens=8192`.

## Comparativa con modelos similares

| Modelo / variante | Parametros | Contexto | Rendimiento (EX%@1, Arcwise-Plat-Full, prompt por defecto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `woranov/qwen3.5-9b-text2sql-all-tools` (este) | Base 9B + LoRA r=16 | No disponible | 71,89 % | No disponible | Hugging Face (PEFT) |
| `woranov/qwen3.5-9b-text2sql-sql-only` | Base 9B + LoRA | No disponible | No disponible | No disponible | Hugging Face |
| `woranov/qwen3.5-9b-text2sql-schema-only` | Base 9B + LoRA | No disponible | No disponible | No disponible | Hugging Face |
| `woranov/qwen3.5-9b-text2sql-no-tools` | Base 9B + LoRA | No disponible | No disponible | No disponible | Hugging Face |
| `Qwen/Qwen3.5-9B` (base, sin adaptador) | 9B | No disponible | 59,24 % (prompt por defecto) / 71,69 % (prompt exhaustivo) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un adaptador LoRA: requiere cargar el modelo base `Qwen/Qwen3.5-9B` además de los pesos del adaptador; el repositorio de 0,1 GB no es autosuficiente.
- La configuración esperada es estricta: el modelo produce etiquetas `<reasoning>` y un bloque `<answer>` con código SQL cercado; sin ese formato de prompt el rendimiento puede degradarse.
- Las métricas publicadas se obtuvieron con `enable_thinking=False`; no hay datos sobre el comportamiento con el modo de razonamiento nativo activado.
- La evaluación se realizó en un único conjunto (Arcwise-Plat-Full) y con checkpoint seleccionado sobre un subconjunto de BIRD-train auditado.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento fuera del dominio Text-to-SQL.
- Riesgo de alucinación en esquemas no vistos: el modelo parte de nombres de tablas y columnas y debe recuperar metadatos con herramientas; si las herramientas devuelven información insuficiente, puede generar consultas con columnas o tablas inexistentes.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin revisar la licencia del modelo base y del adaptador.
- En producción conviene restringir la herramienta `run_sql` (permisos de solo lectura, límite de filas y timeouts) porque el modelo ejecuta SQL generado por él mismo.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/woranov/qwen3.5-9b-text2sql-all-tools
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador `sql-only`: https://huggingface.co/woranov/qwen3.5-9b-text2sql-sql-only
- Adaptador `schema-only`: https://huggingface.co/woranov/qwen3.5-9b-text2sql-schema-only
- Adaptador `no-tools`: https://huggingface.co/woranov/qwen3.5-9b-text2sql-no-tools
