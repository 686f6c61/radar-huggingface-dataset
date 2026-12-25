# woranov/qwen3.5-9b-text2sql-schema-only

## Resumen

`woranov/qwen3.5-9b-text2sql-schema-only` es un adaptador LoRA (entrenado con QLoRA) sobre el modelo base `Qwen/Qwen3.5-9B`, especializado en generacion de consultas SQL a partir de lenguaje natural (Text-to-SQL) en una configuracion de herramientas concreta: `schema-only`. Lo publica el usuario `woranov` como parte de un estudio comparativo de cuatro condiciones de uso de herramientas sobre el mismo modelo base, aparentemente vinculado a una tesis.

El adaptador no incluye los pesos completos del modelo (el repositorio ocupa 0,1 GB y contiene solo los ficheros PEFT en safetensors), sino los pesos delta de LoRA que deben cargarse sobre el modelo base. La configuracion `schema-only` expone dos herramientas (`search` y `get_column_info`) y no permite ejecutar SQL (`run_sql`), de modo que el modelo debe razonar sobre el esquema recuperado por herramientas antes de emitir la consulta final.

Su relevancia es acotada pero clara: demuestra que un ajuste QLoRA de rango 16 sobre un modelo de 9B con 1.848 trayectorias destiladas mejora la exactitud de ejecucion (EX%@1 de 60,84% a 62,05% con prompt por defecto, y de 66,06% a 66,67% con prompt exhaustivo) frente al modelo base, incluso sin acceso a ejecucion de SQL. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA/QLoRA (PEFT) sobre transformer autoregresivo con vision encoder; atencion con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj` |
| Parametros totales | No disponible (el adaptador LoRA es de rango 16; no se indica el total del modelo base) |
| Parametros activos | No disponible (no se indica si el modelo base es MoE) |
| Longitud de contexto | 12.288 tokens (longitud maxima de secuencia usada en entrenamiento); no se confirma la ventana nativa del modelo base |
| Tipos de cuantizacion | Base cuantizado en 4-bit NF4 con doble cuantizacion para QLoRA; no se documentan GGUF ni otras cuantizaciones publicadas |
| Idiomas soportados | No disponibles (heredados del modelo base, no documentados en la ficha) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA SFT sobre `Qwen/Qwen3.5-9B`: pesos base en 4-bit NF4 con doble cuantizacion y computo en `bfloat16`, usando TRL 1.8.0 y PEFT 0.19.1 en una unica NVIDIA A100 de 80 GB. La configuracion LoRA es `r=16`, `lora_alpha=32`, `lora_dropout=0.05`, aplicada a las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) y excluyendo el vision encoder. La optimizacion usa Paged AdamW 8-bit, LR pico 3e-5, decaimiento coseno con 5% de warmup, 2 epocas, tamano de lote efectivo 8 (micro-lote 1 x 8 pasos de acumulacion) y semilla 42.

El corpus de entrenamiento son 1.848 trayectorias destiladas de un profesor, con longitud maxima de secuencia de 12.288 tokens. La funcion de perdida enmascara los tokens que no son del asistente y pondera a 1 por defecto, pero asigna peso 2 al razonamiento y al SQL de la respuesta final del asistente, a los delimitadores `reasoning`/`answer` y al token final de fin de mensaje del asistente (normalizado por conversacion). El checkpoint publicado es `checkpoint-350` (paso 350 de 462, epoca ~1,52), seleccionado sobre un subconjunto de desarrollo interno de 200 preguntas de BIRD-train sin solapamiento de bases de datos con entrenamiento o evaluacion final.

## Capacidades

- Generacion de consultas SQL Text-to-SQL a partir de enunciados en lenguaje natural, con el esquema como contexto inicial (nombres de tablas y columnas).
- Uso de dos herramientas: `search` y `get_column_info`, para recuperar descripciones y metadatos de columnas.
- Razonamiento explicito en bloque `reasoning` seguido de un bloque `answer` con un bloque de codigo `sql`, segun el formato esperado en inferencia.
- No soporta ejecucion de SQL (no hay herramienta `run_sql` en esta condicion).
- Soporte multilingue: no disponible.
- Capacidades de vision o audio: no documentadas en la ficha; el vision encoder queda excluido del entrenamiento LoRA.
- No se documenta soporte de agentes generico ni function calling fuera del esquema de herramientas del estudio.

## Casos de uso

- Analitica de negocio sobre bases internas: el modelo traduce preguntas en lenguaje natural a SQL consultando primero descripciones de columnas con `get_column_info`, lo que reduce errores de ambiguedad semantica sin exponer ejecucion directa en produccion.
- Asistentes de exploracion de datos para desarrolladores: el modelo puede proponer consultas para revisar manualmente antes de ejecutarlas, encajando en flujos donde no se quiere dar permiso de `run_sql` a un LLM.
- Generacion de SQL en pipelines de BI: util como primer paso de una cadena en la que un segundo componente valida y ejecuta la consulta, dado que el adaptador no tiene herramienta de ejecucion.
- Evaluacion de investigacion en Text-to-SQL: sirve como condicion de control frente a las variantes `all-tools`, `sql-only` y `no-tools` del mismo autor para comparar el impacto de la disponibilidad de herramientas.
- Autocompletado guiado por esquema: en editores de consultas con documentacion parcial, el modelo recupera metadatos via `search` antes de emitir SQL, util para esquemas grandes o mal documentados.
- Formacion interna y prototipado de modelos Text-to-SQL: el repositorio documenta hiperparametros y seleccion de checkpoint completos, lo que permite reproducir el ajuste sobre el modelo base.

## Benchmarks y rendimiento

Evaluacion en Arcwise-Plat-Full (498 preguntas, 11 bases de datos), con exactitud de ejecucion `EX%@1` (una trayectoria) y `EX%@7` (votacion mayoritaria sobre 7 trayectorias muestreadas):

| Modelo y prompt | EX%@1 | EX%@7 |
|---|---|---|
| `Qwen/Qwen3.5-9B` base (prompt por defecto) | 60,84% | 67,87% |
| `Qwen/Qwen3.5-9B` base (prompt exhaustivo) | 66,06% | 71,29% |
| Este adaptador (prompt por defecto) | 62,05% | 69,28% |
| Este adaptador (prompt exhaustivo) | 66,67% | 73,29% |

Ajustes de inferencia reportados: thinking nativo desactivado (`enable_thinking=False`), `temperature=0.6`, `top_p=0.95`, `top_k=20`, `max_tokens=8192`.

## Requisitos de hardware

- El repositorio contiene solo el adaptador (0,1 GB); es necesario descargar el modelo base `Qwen/Qwen3.5-9B` para inferencia.
- VRAM estimada: no disponible de forma explicita; el entrenamiento se realizo en una A100 80 GB con base en 4-bit NF4. En inferencia, con base en `bfloat16`, se requiere la memoria del modelo de 9B mas el overhead de atencion para 8.192 tokens de salida, no cuantificada en la ficha.
- GPU recomendadas: A100 80 GB (usada en entrenamiento); no se documentan requisitos de inferencia ni GPUs alternativas.
- Cabe en GPU consumer: no confirmado; no hay datos de consumo en 24 GB (p. ej. RTX 4090) ni en 16 GB.
- Opciones de despliegue: se documenta unicamente la carga con `transformers` + `peft` (`PeftModel.from_pretrained`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `woranov/qwen3.5-9b-text2sql-schema-only` | Adaptador LoRA r=16 sobre Qwen3.5-9B | 12.288 tokens (max secuencia de entrenamiento) | EX%@1 62,05% / EX%@7 69,28% (prompt por defecto) | No disponible | Hugging Face |
| `woranov/qwen3.5-9b-text2sql-all-tools` | Adaptador LoRA sobre Qwen3.5-9B | No disponible | No disponible en la ficha | No disponible | Hugging Face |
| `woranov/qwen3.5-9b-text2sql-sql-only` | Adaptador LoRA sobre Qwen3.5-9B | No disponible | No disponible en la ficha | No disponible | Hugging Face |
| `woranov/qwen3.5-9b-text2sql-no-tools` | Adaptador LoRA sobre Qwen3.5-9B | No disponible | No disponible en la ficha | No disponible | Hugging Face |

No se proporcionan metricas de los tres adaptadores hermanos, por lo que la comparativa se limita a la condicion de herramientas y al checkpoint seleccionado (paso 350 para `schema-only` y `no-tools`; paso 250 para `all-tools` y `sql-only`).

## Limitaciones y advertencias

- Licencia no declarada: no puede asumirse uso comercial; conviene verificar la licencia del modelo base `Qwen/Qwen3.5-9B` antes de cualquier despliegue.
- El adaptador depende estrictamente del modelo base indicado; no es un modelo autonomo y no incluye pesos completos.
- Sin herramienta `run_sql`: el modelo no puede validar sus consultas contra la base de datos, por lo que la tasa de error de ejecucion (cerca del 38% en EX%@1) no se autocorrige.
- Riesgo de alucinacion de nombres de columnas o tablas cuando el esquema inicial no incluye descripciones y las herramientas devuelven informacion incompleta.
- El formato de salida es estricto (`reasoning` seguido de `answer` con bloque `sql`); desviaciones en el prompt pueden degradar la calidad de la consulta.
- Los datos de evaluacion provienen de un unico benchmark (Arcwise-Plat-Full, 498 preguntas y 11 bases de datos) y de un unico autor; no hay validacion independiente.
- Idiomas soportados no documentados; el entrenamiento se realizo con trayectorias destiladas cuyo idioma no se especifica.
- Configuracion de inferencia sensible: thinking nativo desactivado y parametros de muestreo concretos; no se reporta comportamiento con otras configuraciones.
- La seleccion de checkpoint uso un subconjunto interno de 200 preguntas de BIRD-train, no un conjunto publico independiente.

## Enlaces

- Hugging Face: https://huggingface.co/woranov/qwen3.5-9b-text2sql-schema-only
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Adaptador hermano `all-tools`: https://huggingface.co/woranov/qwen3.5-9b-text2sql-all-tools
- Adaptador hermano `sql-only`: https://huggingface.co/woranov/qwen3.5-9b-text2sql-sql-only
- Adaptador hermano `no-tools`: https://huggingface.co/woranov/qwen3.5-9b-text2sql-no-tools
