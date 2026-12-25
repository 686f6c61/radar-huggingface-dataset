# woranov/qwen3.5-9b-text2sql-sql-only

## Resumen

`woranov/qwen3.5-9b-text2sql-sql-only` es un adaptador QLoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3.5-9B` para la tarea de Text-to-SQL bajo una configuracion de herramientas restringida denominada `sql-only`. En esta configuracion el modelo dispone unicamente de la herramienta `run_sql` y recibe de antemano un esquema detallado (descripciones de columnas y valores de ejemplo). Forma parte de un estudio comparativo de cuatro condiciones de uso de herramientas sobre el mismo modelo base, con el identificador de ejecucion `qwen3.5-9b-sql-only-v17-clean-canonical`.

El adaptador se selecciono en el paso 250 de 458 (epoca ~1,09) sobre un subconjunto de desarrollo interno de BIRD-train de 200 preguntas auditadas, sin solapamiento de bases de datos con entrenamiento ni evaluacion final. En el conjunto de evaluacion Arcwise-Plat-Full (498 preguntas, 11 bases de datos) el adaptador mejora al modelo base tanto en precision de ejecucion a un intento (`EX%@1`) como con votacion por mayoria sobre 7 trayectorias (`EX%@7`).

El interes practico reside en que demuestra como un ajuste LoRA de bajo rango sobre un modelo de 9B puede especializarse en generacion de SQL ejecutable con un protocolo de respuesta estructurado (bloques `reasoning` y `answer` con un bloque de codigo SQL), y que la mejora se mantiene cuando el prompt de inferencia es mas completo. El repositorio ocupa 0,1 GB, coherente con un adaptador y no con pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA sobre transformer `Qwen/Qwen3.5-9B` (PEFT) |
| Parametros totales | No disponible (base de 9B; el adaptador LoRA usa r=16, lora_alpha=32, dropout=0,05) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens durante el entrenamiento (max sequence length) |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4 con doble cuantizacion; computo en `bfloat16`; evaluacion/inferencia documentada en `bfloat16` |
| Idiomas soportados | No disponible (no declarados en el repositorio) |
| Licencia | No disponible en el repositorio (sujeto a la licencia del modelo base `Qwen/Qwen3.5-9B`) |
| Formato de pesos | `safetensors` (adaptador PEFT; libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA SFT: los pesos base se cargan en 4-bit NF4 con doble cuantizacion y el computo se realiza en `bfloat16`, con TRL 1.8.0 y PEFT 0.19.1 sobre una unica GPU NVIDIA A100 de 80 GB. El LoRA emplea rango r=16, alpha=32 y dropout 0,05, y se aplica a las proyecciones de atencion y MLP del lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), asi como a proyecciones internas adicionales (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), excluyendo el codificador de vision. La optimizacion usa Paged AdamW 8-bit, LR pico 3e-5, decaimiento coseno con 5% de warmup, 2 epocas, batch efectivo 8 (micro-batch 1 con 8 pasos de acumulacion) y semilla 42.

El corpus consiste en 1.829 trayectorias de profesor destiladas con longitud maxima de secuencia de 32.768 tokens. La funcion de perdida aplica enmascaramiento solo sobre los tokens del asistente, con peso 1 por defecto y peso 2 para el razonamiento y el SQL de la respuesta final del asistente, los delimitadores `reasoning`/`answer` y el token de fin de mensaje, normalizado por conversacion. La condicion de herramientas delega toda la interaccion del esquema en el prompt inicial y limita la accion a `run_sql`.

## Capacidades

- Generacion de consultas SQL a partir de esquemas detallados y preguntas en lenguaje natural (Text-to-SQL).
- Uso de una unica herramienta, `run_sql`, para ejecutar consultas y refinar la respuesta en un bucle de varios pasos.
- Razonamiento explicito mediante bloques `reasoning` seguidos de un bloque `answer` con un bloque de codigo SQL.
- Inferencia con thinking nativo desactivado (`enable_thinking=False`) segun la configuracion de evaluacion.
- Muestreo multiple y votacion por mayoria de resultados de ejecucion (`EX%@7` con 7 trayectorias).
- Capacidad de vision del modelo base no utilizada: el LoRA excluye el codificador de vision.
- Soporte idiomático no documentado en el repositorio.

## Casos de uso

- Asistentes internos de analitica: el adaptador genera SQL sobre un esquema dado y lo valida ejecutandolo con `run_sql`, de modo que el usuario recibe consultas comprobadas en lugar de texto especulativo.
- Integracion en herramientas BI o de chat con bases de datos: el protocolo de respuesta (bloque de codigo SQL en el turno final) permite extraer la consulta de forma determinista para lanzarla en el motor.
- Evaluacion comparativa de estrategias de tool use: al compartir modelo base y receta con las otras tres condiciones (`all-tools`, `schema-only`, `no-tools`), sirve como linea base para medir el coste de restringir herramientas y exponer el esquema completo upfront.
- Generacion de SQL en pipelines de desarrollo con revision humana: con `EX%@1` de 76,31% y `EX%@7` de 86,14%, es adecuado para flujos donde un analista revisa o donde la votacion multiple reduce el error antes de ejecutar.
- Automatizacion de informes sobre esquemas estables: el modelo trabaja con esquemas detallados que incluyen descripciones de columnas y valores de ejemplo, util para dominios con nomenclatura ambigua.
- Prototipado de agentes de datos en investigacion: los checkpoints y la configuracion de decodificacion documentados (`temperature=0.6`, `top_p=0.95`, `top_k=20`, `max_tokens=8192`) facilitan reproducir la evaluacion en nuevos conjuntos.
- Despliegue a bajo coste de almacenamiento y adaptacion: al ser un adaptador de 0,1 GB, se puede servir un unico modelo base con multiples adaptadores intercambiables para distintas tareas.

## Benchmarks y rendimiento

Evaluacion en Arcwise-Plat-Full (498 preguntas, 11 bases de datos), precision de ejecucion `EX%@1` (una trayectoria) y `EX%@7` (votacion por mayoria sobre 7 trayectorias muestreadas):

| Modelo y prompt | EX%@1 | EX%@7 |
|---|---:|---:|
| Base `Qwen/Qwen3.5-9B` (prompt por defecto) | 73,29% | 78,92% |
| Base `Qwen/Qwen3.5-9B` (prompt exhaustivo) | 70,08% | 80,72% |
| Este adaptador (prompt por defecto) | 76,31% | 84,14% |
| Este adaptador (prompt exhaustivo) | 79,92% | 86,14% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- Inferencia con adaptador PEFT: necesita cargar el modelo base completo de 9B; en `bfloat16` son aproximadamente 18 GB de VRAM, con margen para la cache KV a 32.768 tokens de contexto.
- Despliegue cuantizado (4-bit NF4/GGUF Q4): el modelo base se situa en torno a 5-6 GB de pesos; el adaptador LoRA puede fusionarse en el modelo base antes de cuantizar.
- GPUs recomendadas: A100 40/80 GB o H100 para contexto largo y lotes grandes; RTX 4090 (24 GB) es suficiente en `bfloat16` para lotes pequenos o en cuantizacion 4-bit.
- Cabe en GPU de consumo en cuantizacion 4-bit (por ejemplo, RTX 3090, RTX 4090, o GPUs de 8-12 GB con contexto reducido), aunque no se han publicado mediciones concretas para esos casos.
- Entrenamiento documentado en una unica A100 80 GB.
- Opciones de despliegue: PEFT + Transformers (codigo de ejemplo facilitado por el autor); vLLM y TGI admiten multiples adaptadores LoRA sobre un modelo base, aunque no se aportan configuraciones probadas en este repositorio. La ruta GGUF/llama.cpp requeriria fusionar el adaptador primero.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

La unica referencia cuantitativa disponible son el modelo base y las otras condiciones del mismo estudio. No se aportan datos de modelos externos de Text-to-SQL.

| Modelo | Parametros | Herramientas | EX%@1 (defecto) | EX%@7 (defecto) | Licencia |
|---|---|---:|---:|---:|---|
| `Qwen/Qwen3.5-9B` (base) | 9B | no | 73,29% | 78,92% | no disponible |
| `woranov/qwen3.5-9b-text2sql-sql-only` | 9B + LoRA r=16 | `run_sql` | 76,31% | 84,14% | no disponible |
| `woranov/qwen3.5-9b-text2sql-all-tools` | 9B + LoRA | `search`, `get_column_info`, `run_sql` | no disponible | no disponible | no disponible |
| `woranov/qwen3.5-9b-text2sql-schema-only` | 9B + LoRA | `search`, `get_column_info` | no disponible | no disponible | no disponible |
| `woranov/qwen3.5-9b-text2sql-no-tools` | 9B + LoRA | no | no disponible | no disponible | no disponible |

Ganancia del adaptador frente al base con prompt por defecto: +3,02 puntos en `EX%@1` y +5,22 puntos en `EX%@7`. Con prompt exhaustivo: +9,84 y +5,42 puntos respectivamente.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en Text-to-SQL con `run_sql`; fuera de esa tarea puede degradar el comportamiento general del modelo base.
- Espera un protocolo de salida concreto: bloque `reasoning` seguido de un bloque `answer` con un bloque de codigo SQL en el turno final. Las descargas automaticas deben extraer el SQL de ese bloque.
- Requiere el esquema detallado en el prompt inicial; sin el, la calidad no esta garantizada y no se ha evaluado esa condicion en esta ficha.
- El entrenamiento se hizo con thinking nativo desactivado (`enable_thinking=False`); no se documenta el comportamiento con el thinking activado.
- Licencia no declarada en el repositorio: la redistribucion y el uso comercial dependen de los terminos de `Qwen/Qwen3.5-9B`, que tampoco se detallan aqui.
- No se documentan sesgos, idiomas soportados ni tasas de alucinacion; las consultas generadas pueden ser sintacticamente validas pero logicamente incorrectas, de ahi la recomendacion de ejecutar con `run_sql` o de aplicar votacion multiple.
- El corpus de entrenamiento es pequeno (1.829 trayectorias destiladas) y el checkpoint fue seleccionado sobre 200 preguntas; la varianza en dominios nuevos puede ser alta.
- Repositorio sin descargas ni likes y sin pipeline declarado en el momento de la consulta: no hay evidencia de uso en produccion.
- La integracion con vLLM/TGI/llama.cpp no esta documentada por el autor; fusionar el LoRA y cuantizar es responsabilidad del usuario.

## Enlaces

- [woranov/qwen3.5-9b-text2sql-sql-only (Hugging Face)](https://huggingface.co/woranov/qwen3.5-9b-text2sql-sql-only)
- [Qwen/Qwen3.5-9B (modelo base)](https://huggingface.co/Qwen/Qwen3.5-9B)
- [woranov/qwen3.5-9b-text2sql-all-tools](https://huggingface.co/woranov/qwen3.5-9b-text2sql-all-tools)
- [woranov/qwen3.5-9b-text2sql-sql-only](https://huggingface.co/woranov/qwen3.5-9b-text2sql-sql-only)
- [woranov/qwen3.5-9b-text2sql-schema-only](https://huggingface.co/woranov/qwen3.5-9b-text2sql-schema-only)
- [woranov/qwen3.5-9b-text2sql-no-tools](https://huggingface.co/woranov/qwen3.5-9b-text2sql-no-tools)
- No se han encontrado papers, blogs ni demos adicionales en la busqueda web proporcionada.
