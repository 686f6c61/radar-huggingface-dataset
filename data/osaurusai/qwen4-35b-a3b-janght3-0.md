# OsaurusAI/Qwen4-35B-A3B-JANGHT3.0

## Resumen

OsaurusAI/Qwen4-35B-A3B-JANGHT3.0 es una cuantizacion de tipo JANGHT (trellis mixto Hadamard-128 combinado con codebook de expertos Hadamard-32 odd-cubic) del modelo Qwen/Qwen4-35B-A3B, desarrollada por OsaurusAI para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base es un Mixture-of-Experts (MoE) hibrido de tipo Vision-Language que combina Gated DeltaNet con atencion block-sparse QSA, 40 capas, 256 expertos enrutados con top-8 mas un experto compartido, y una tabla n-gram PLE/Engram de 20.5B parametros que reside en SSD y se transmite bajo demanda.

La propuesta central de esta ficha es el equilibrio entre memoria unificada y almacenamiento: solo 12.72 GiB se cargan en RAM unificada (13.46 GiB con el drafter DFlash2 habilitado), mientras que 11.92 GiB de la tabla Engram/PLE permanecen en SSD y se leen por filas activas mediante `pread`. Esto permite ejecutar un modelo de 35B nominales en Macs de 16 GB o 24 GB de memoria unificada, algo impensable con cuantizaciones convencionales.

El modelo conserva la torre de vision en BF16 bit-exacta, soporta contexto nativo de 1M tokens, prediccion multi-token (MTP) nativa con cabeza propuesta calibrada a 4 bits, y ofrece esfuerzo de razonamiento variable (`off` / `low` / `high` / `xhigh`) con `preserve_thinking`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Gated DeltaNet + QSA block-sparse, Vision-Language, 40 capas, 256 expertos enrutados top-8 + experto compartido, tabla PLE/Engram n-gram de 20.5B parametros |
| Parametros totales | 26.863.948.691 (segun safetensors); modelo base nominal 35B-A3B |
| Parametros activos | no disponible (top-8 sobre 256 expertos; el modelo base se denomina A3B) |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | JANGHT: 2.961 bpw global, 2.209 bpw expertos enrutados, tronco no-experto a 8-bit (group_size=64) via GPTQ Hessiano completo; tabla PLE/Engram en q4/g32; torre de vision en BF16 bit-exacta |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), shards alineados a 4 KiB, shards PLE aislados en SSD |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina capas Gated DeltaNet (estado recurrente lineal) con atencion block-sparse QSA, organizada en 40 capas. El componente MoE consta de 256 expertos enrutados con activacion top-8 mas un experto compartido. Incluye ademas una tabla n-gram PLE/Engram de 20.5B parametros que actua como memoria asociativa de tokens, y una torre de vision multimodal. La innovacion de esta cuantizacion JANGHT reside en el esquema mixto de Hadamard-128 trellis para el tronco y Hadamard-32 odd-cubic codebook para los expertos, junto con la separacion de la tabla Engram en shards `q4/g32` aislados que se transmiten desde SSD bajo demanda, sin cargarse nunca en RAM.

El proceso de cuantizacion se valido contra la fuente BF16 sobre 90.600 posiciones held-out estrictamente disjuntas (112 secuencias, incluyendo prompts vision-language y contextos QSA de mas de 2.048 tokens), obteniendo 87.56% de acuerdo top-1 y 0.02337 de divergencia KL mediana. El tronco no-experto (proyecciones de atencion/GDN/QSA, expertos compartidos, proyecciones PLE, `embed_tokens` y `lm_head`) se cuantizo a 8 bits con GPTQ Hessiano completo; routers, `in_proj_a`/`in_proj_b`, convoluciones cortas, `A_log`, `dt_bias`, RMSNorms y todos los pesos de vision permanecen en BF16/FP32. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto, razonamiento con esfuerzo variable (`off` / `low` / `high` / `xhigh`) y `preserve_thinking`.
- Codigo y tareas agenticas (tags `coding`, `agentic`).
- Vision multimodal: pipeline `image-text-to-text` con torre de vision BF16 bit-exacta.
- Tool calling / function calling mediante `tool_parser="qwen"` con formato XML.
- Razonamiento multi-paso y agentes, con parser de razonamiento `reasoning_parser="qwen3"`.
- Contexto largo nativo de 1M tokens (tag `long-context`).
- Decodificacion especulativa mediante MTP nativo (aceptacion depth-1 del 71.28% con cabeza q8, 71.14% con sidecar q4 calibrada) y drafter DFlash2 bundled (`block_size=8`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo soporta tool calling y contexto de 1M tokens, lo que permite cargar repositorios completos y mantener conversaciones multi-turno con el arbol de ficheros en contexto, todo dentro de 12.72 GiB de RAM unificada.
- Agente autonomo multi-paso: con `reasoning_parser="qwen3"` y `tool_parser="qwen"`, se puede orquestar un agente que planifique, invoque herramientas y revise resultados; el esfuerzo `xhigh` se reserva para tareas complejas y `low` para iteraciones rapidas.
- Analisis de documentos e imagenes: la torre de vision BF16 permite extraer informacion de capturas, diagramas y PDFs renderizados, combinando imagen y texto en el mismo contexto de hasta 1M tokens.
- Razonamiento sobre bases de codigo grandes: el contexto de 1M tokens y el rendimiento en el dominio `longctx` (81.53% de acuerdo top-1 en la validacion) lo hacen apto para auditoria de repositorios, revision de cambios y busqueda semantica sobre codigo.
- Generacion aumentada por recuperacion (RAG) local: la tabla Engram/PLE residente en SSD actua como memoria n-gram de tokens, y el contexto largo permite inyectar grandes volumentes de documentacion sin truncar.
- Prototipado e investigacion en Apple Silicon: al caber en 16 GB de RAM unificada, permite experimentar con un MoE multimodal de 35B en portatiles Mac sin GPU dedicada, usando MLX y el runtime Osaurus.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y capacidad de invocar herramientas (consultas a CRM, gestion de tickets) mediante function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de fidelidad de la cuantizacion frente a la fuente BF16:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 global (90.600 posiciones) | 87.56% |
| Divergencia KL mediana global | 0.02337 |
| Divergencia KL media global | 0.18443 |
| Delta NLL medio global | +0.08913 |
| Precision global | 2.961 bpw (2.209 bpw expertos) |
| Aceptacion MTP depth-1 (cabeza q8) | 71.28% |
| Aceptacion MTP depth-1 (sidecar q4 calibrada) | 71.14% |
| Tensores de vision bit-exactos | 333/333 |

Desglose por dominio (acuerdo top-1 / KL mediana): `agentic` 90.57% / 0.01591; `coding` 88.12% / 0.02807; `cyber` 85.42% / 0.04179; `longctx` 81.53% / 0.06563; `reasoning` 91.24% / 0.00131; `vision` 87.35% / 0.01628.

Desglose por esfuerzo de razonamiento (acuerdo top-1 / KL mediana): `off` 91.78% / 0.00055; `low` 87.35% / 0.01567; `high` 86.62% / 0.02333; `xhigh` 87.58% / 0.02722.

## Requisitos de hardware

- RAM unificada: 12.72 GiB para el modelo base (13.46 GiB con drafter DFlash2 habilitado); recomendado Mac con 16 GB o 24 GB+ de Apple Silicon.
- Almacenamiento SSD: 25.64 GiB de descarga total, de los cuales 11.92 GiB corresponden a la tabla Engram/PLE que permanece en SSD y se transmite por `pread`.
- GPU: exclusivamente Apple Silicon (MLX); no se contemplan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: si, en Macs de 16 GB de memoria unificada en adelante.
- Despliegue: runtime Osaurus v1.0.17 o superior (requerido por `osaurus.json`); libreria MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa (MTP nativo y DFlash2) esta pensada para reducir latencia, con aceptacion MTP del 71.28%, pero no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OsaurusAI/Qwen4-35B-A3B-JANGHT3.0 | 26.86B (safetensors); base 35B-A3B | 1M | JANGHT 2.961 bpw, MLX | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | 1M | BF16 | Apache 2.0 | Hugging Face |
| Cuantizaciones MLX convencionales de Qwen4-35B-A3B | 35B-A3B | 1M | 4-bit / 8-bit estandar | Apache 2.0 | no disponible en la informacion |

La comparativa con alternativas de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada, salvo la referencia al modelo base BF16.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: 87.56% de acuerdo top-1 y KL mediana de 0.02337 frente a BF16; el dominio `longctx` es el mas afectado (81.53% de acuerdo, KL 0.06563).
- El modelo depende del runtime Osaurus v1.0.17 o superior y de la libreria MLX; no es portable a otros backends sin conversion.
- La tabla Engram/PLE reside en SSD y se transmite bajo demanda: el rendimiento depende de la velocidad del NVMe y del patron de acceso a tokens.
- Requiere al menos 16 GB de memoria unificada; en configuraciones justas, la cache KV para contexto de 1M tokens puede exceder la RAM disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, presenta riesgo en tareas de hechos.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los componentes bundled (DFlash2 de RadixArk).
- El modelo se creo y actualizo el 2026-12-04 con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OsaurusAI/Qwen4-35B-A3B-JANGHT3.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Osaurus: https://osaurus.ai
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
