# PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF

## Resumen

`Qwen4-35B-A3B-Vector12G-262K-GGUF` es una cuantización GGUF abliterada del modelo `Qwen/Qwen4-35B-A3B`, publicada por el usuario PabloJuGo (la cuantización base es de Unsloth). El modelo original es un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, que combina capas Gated DeltaNet con Sparse Attention, hiperconexiones de cuatro flujos y una tabla PLE n-gram de 20,5B parámetros, además de un cabezal especulativo MTP-4.

El problema que resuelve esta edición es doble: por un lado, aplica una abliteración quirúrgica (eliminación de rechazos) sobre solo 44 tensores densos en `Q8_0` de las capas 18 a 39, preservando bit a bit los 867 tensores restantes, los 40 expertos enrutados, las hiperconexiones, la tabla PLE y el cabezal MTP-4; por otro, empaqueta el resultado en cuantización dinámica Unsloth `UD-IQ3_XXS` para que quepa y funcione con contexto de 262.144 tokens en una única GPU de 12 GB de VRAM (por ejemplo, una RTX 3060).

Es relevante ahora porque demuestra que es posible ejecutar un MoE de 35B con ventana de 262K, decodificación especulativa y comportamiento sin censura en hardware de consumo, algo que hasta hace poco requería múltiples GPU de datacenter. El repositorio ocupa 30,7 GB y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForCausalLM` (`qwen4exp`): híbrida MoE + Gated DeltaNet / Sparse Attention, hiperconexiones de 4 flujos, tabla PLE n-gram, cabezal especulativo MTP-4 |
| Parametros totales | 56.376.690.560 (dato real en safetensors); el autor describe el modelo base como 35B totales / 3B activos |
| Parametros activos | 3B (según el autor) |
| Longitud de contexto | 262.144 tokens (ventana real con KV en INT8) |
| Tipos de cuantizacion | `UD-IQ3_XXS` (Unsloth Dynamic); componentes internos en `IQ3_S`, `Q4_K`, `IQ4_XS`, `IQ4_NL` y `Q8_0` |
| Idiomas soportados | Español (es), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards principales + sidecar MTP opcional) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido con mezcla de expertos. Según la model card, consta de 40 capas troncales más un bloque MTP nativo (`blk.40`) y una tabla PLE leída bajo demanda. Sustituye la conexión residual simple por cuatro flujos paralelos gobernados por bloques de hiperconexión (`hc_attn_*`, `hc_ffn_*`), y combina mecanismos de atención dispersa con Gated DeltaNet. La tabla PLE n-gram de 20,5B parámetros se almacena en un segundo shard (`11,52 GB`) que se lee desde SSD o CPU sin ocupar VRAM.

Sobre el entrenamiento del modelo original no se aportan datos en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO). La edición publicada aplica una abliteración OT-Ridge en dos etapas sobre BF16 nativo, con un conjunto de preservación de código y conocimiento de siete capas y cierre on-policy de las etiquetas think (denominado Heretic-v3), cuantizada directamente de BF16 a `Q8_0` con la imatrix oficial de Unsloth. Solo se editan 44 de 911 tensores del shard principal (`ssm_out.weight`, `attn_output.weight` y `ffn_down_shexp.weight` de las capas 18 a 39), con un coseno medio frente al original de 0,99783. La innovación técnica destacable es la decodificación especulativa MTP-4, con una tasa de aceptación declarada del 77-88 %, y el diseño de dos shards que separa el tronco (en VRAM) de la tabla PLE (fuera de VRAM).

## Capacidades

- Generación de texto y conversación multi-turno en español e inglés.
- Razonamiento con modo de pensamiento (etiquetas think) y control mediante `reasoning_budget_tokens`.
- Generación de código: la model card reporta 21/21 (100 %) en HumanEval WASI.
- Ciberseguridad y auditoría técnica: 16/16 (100 %) en Cyber Audit, con system prompt específico para CTF y laboratorio.
- Soporte de tool calling y function calling mediante la plantilla de chat oficial de Qwen4.
- Comportamiento abliterado: ausencia de rechazos en consultas que el modelo original rechazaría.
- Decodificación especulativa MTP-4 para acelerar la inferencia.
- Contexto largo real de hasta 262.144 tokens con KV en INT8.
- Compatibilidad con endpoints y con `llama-server -hf`.

## Casos de uso

- Auditoría de seguridad y análisis de código: el modelo puede revisar fragmentos de código en busca de vulnerabilidades y razonar sobre ellos con contexto largo, aprovechando el 100 % declarado en Cyber Audit y el system prompt específico incluido.
- Retos CTF y laboratorio ofensivo: el comportamiento abliterado permite analizar payloads, explicar técnicas y generar scripts de explotación en entornos controlados sin rechazos.
- Asistente de programación en local: con 21/21 en HumanEval WASI y soporte de tool calling, puede integrarse en flujos de edición de código y ejecución de herramientas sobre una RTX 3060.
- Procesamiento de documentos extensos: la ventana de 262K tokens permite resumir, extraer y consultar contratos, informes o bases de código completas en una sola pasada.
- Despliegue en estaciones de trabajo con 12 GB de VRAM: sirve como backend de chat o de agentes en equipos de desarrollo sin GPU de datacenter, con más de 100 tok/s declarados.
- Investigación sobre alineación y abliteración: al preservar bit a bit los expertos y las hiperconexiones, es un caso de estudio controlado para medir el efecto de editar solo tensores densos en `Q8_0`.
- Generación de código en pipelines de CI/CD: la compatibilidad con endpoints y `llama-server` permite invocarlo como servicio para revisión automática de parches.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| HumanEval WASI | 21/21 (100 %) | Medido por el autor |
| Cyber Audit | 16/16 (100 %) | Medido por el autor |
| Throughput | 100-141 tok/s | 1× RTX 3060 12 GB, i7-12700, 32 GB RAM |
| Aceptación MTP-4 | 77-88 % | Decodificación especulativa |
| Coseno medio vs original | 0,99783 | Tensores editados (44) |
| Penalización de velocidad por abliteración | 0,0 % (±0 B) | Pesos integrados sin LoRA en runtime |

No se han publicado resultados de MMLU, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB para el tronco principal en `UD-IQ3_XXS`; la tabla PLE (11,52 GB) se lee desde SSD o CPU y no ocupa VRAM.
- GPU recomendadas: NVIDIA RTX 3060 12 GB (hardware de referencia del autor); cualquier GPU con 12 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4080 y superiores.
- Almacenamiento: 30,7 GB de repositorio; se recomienda SSD NVMe por la lectura bajo demanda de la tabla PLE.
- RAM: 32 GB en la configuración de referencia.
- Opciones de despliegue: `llama.cpp` / `llama-server` (incluido `-hf`), LM Studio, y el runtime `Strata` (`mtp_qwen4_rt.py`) para la decodificación especulativa MTP-4.
- Latencia y throughput: 100-141 tok/s declarados en la RTX 3060 de referencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Vector12G-262K-GGUF | 35B totales / 3B activos | 262.144 | Apache 2.0 | GGUF, 12 GB VRAM |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors y GGUF de Unsloth |
| Otras abliteraciones de Qwen4 | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina los rechazos de seguridad: el modelo puede generar contenido dañino, instrucciones ofensivas o código malicioso sin filtros. No es apto para aplicaciones orientadas al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Solo se declaran español e inglés como idiomas soportados; el rendimiento en otros idiomas no está verificado.
- La ventana de 262K depende de KV en INT8 y de la lectura de la tabla PLE desde SSD; un almacenamiento lento degradará la latencia.
- El uso del sidecar MTP requiere el runtime `Strata`; en `llama.cpp` estándar no se aprovecha la decodificación especulativa.
- La model card no documenta sesgos específicos ni resultados en benchmarks estándar (MMLU, GSM8K), lo que dificulta la comparación rigurosa.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4 antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/PabloJuGo/Qwen4-35B-A3B-Vector12G-262K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
