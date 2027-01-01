# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5.1-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B Pi-Agent v5.1-Uncensored (MLX 4-bit) es una exportación cuantizada en formato MLX para Apple Silicon de un modelo multimodal de tipo MoE derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario Yanyun233 y combina varios linajes de ajuste fino: las LoRA Pi-Agent de jamesarslan y AtomicChat, el modelo Swift de ukisai y las variantes sin censura de yanauto y OS-Software. El resultado es un checkpoint fusionado en BF16 y exportado con la librería oficial `mlx 0.33.0` en precisión mixta, con 32,80 GiB de pesos repartidos en 8 shards y 3.259 tensores.

El modelo resuelve dos necesidades concretas: por un lado, ofrece capacidades de agente de código (function calling, razonamiento multi-turno sobre repositorios y adherencia a ficheros `AGENTS.md`) con soporte adicional de visión mediante una torre ViT de 27 bloques; por otro, elimina total o parcialmente los rechazos del modelo base (variante "uncensored") para usos donde las políticas de rechazo resultan un obstáculo. La relevancia inmediata está en que permite ejecutar un MoE de 35B (3B activos) en equipos Apple Silicon con memoria unificada, manteniendo el cabezal MTP de decodificación especulativa y la torre de visión intactos.

La información pública procede de la model card y del repositorio de GitHub asociado. No hay benchmarks medidos en tiempo de ejecución sobre MLX: las cifras de referencia provienen de exportaciones GGUF generadas a partir de los mismos pesos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención densa, capas GDN, expertos compartidos y enrutados, cabezal MTP especulativo y torre ViT de 27 bloques |
| Parametros totales | 35B (según nomenclatura del modelo base); cifra exacta no verificada |
| Parametros activos | 3B (nomenclatura A3B); cifra exacta no verificada |
| Longitud de contexto | No disponible (la model card cita una prueba de recuperación de 3 agujas a 92,6K con resultado PASS) |
| Tipos de cuantizacion | Precisión mixta MLX: 8-bit (gs=64) en atención densa, GDN y expertos compartidos; 6-bit (gs=64) en `lm_head`; 4-bit (gs=64) en expertos enrutados (40 capas × 256 expertos); 4-bit (gs=32) en tabla PLE n-gram (128 shards) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (8 shards, 3.259 tensores), 32,80 GiB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con capas de atención densa y bloques GDN (según la nomenclatura de la model card, con permutación exacta del cabezal `ssm_out` restaurada como paso de fusión). Cada capa incluye 256 expertos enrutados y expertos compartidos, en total 40 capas de expertos enrutados. Incorpora además una torre de visión ViT de 27 bloques y un cabezal MTP (multi-token prediction) empleado para decodificación especulativa. La cuantización MLX aplica granularidades distintas por tipo de tensor: 8-bit a atención, GDN y expertos compartidos; 6-bit a `lm_head`; 4-bit a expertos enrutados; y 4-bit con `group_size=32` a la tabla PLE n-gram.

El checkpoint deriva de la fusión del `v5.1-Uncensored` sobre Qwen4-35B-A3B, que integra LoRA de Pi-Agent (jamesarslan, AtomicChat), el linaje Swift de ukisai y las capas de "descensura" de yanauto v2 (coeficiente 0,30) y OS-Software Heretic-v3 (coeficiente 0,85), aplicadas de forma ortogonal. La model card no detalla el conjunto de datos de entrenamiento de los LoRA ni el proceso de RLHF/DPO del modelo base; tampoco se documenta el número de tokens de entrenamiento. La verificación previa a la exportación consistió en una comprobación de paridad cruzada frente a Q8_0 sobre los pesos BF16 fusionados, con errores RMS relativos de 0,006573 en `blk.18.ssm_out` y 0,005879 en `blk.19.attn_output`.

## Capacidades

- Generación de texto y razonamiento con presupuesto configurable (`--reasoning-budget` / `reasoning_budget_tokens`).
- Generación y edición de código en contexto de repositorio multi-turno (probado en tareas Pi repo coding y en LiveCodeBench v6).
- Function calling y tool calling (BFCL v3, When2Call).
- Razonamiento agéntico multi-paso con adherencia a `AGENTS.md` y tareas de decisión estructurada (Decision128).
- Capacidades multimodales de imagen a texto mediante torre ViT de 27 bloques.
- Decodificación especulativa nativa mediante cabezal MTP.
- Multilingüismo limitado a chino e inglés.
- Variante "uncensored": la auditoría de rechazos reportada en Q4_K_M muestra `en_refusal (64)` sin rechazos explícitos (0/0/0/50 con el modo off y 0/1/0/5 con el modo on) y `zh_benign (30)` con 0 rechazos.
- Soporte de contexto largo: prueba de recuperación de 3 agujas a 92,6K tokens con resultado PASS en Q4_K_M.

## Casos de uso

- Atención al cliente automatizada en inglés o chino: el modelo mantiene conversaciones multi-turno con recuperación de contexto largo (validada a 92,6K tokens) y puede invocar herramientas para consultar estado de pedidos o sistemas internos mediante function calling.
- Agente de código sobre repositorios: con el modo de budgeting de razonamiento y el seguimiento de `AGENTS.md`, puede revisar y corregir repositorios (probado en tareas Pi repo coding 3/4 y en LiveCodeBench v6 con 83/175 en Q4_K_M).
- Integración en pipelines de CI/CD para triaje automático: el modelo decide cuándo invocar herramientas (When2Call 251/300) y puede encadenar pasos de análisis, ejecución de tests y resumen de errores.
- Asistente de desarrollo local en Apple Silicon: al exportarse en MLX con precisión mixta y 32,80 GiB, permite inferencia offline en equipos con memoria unificada sin depender de GPU dedicada.
- Análisis de documentación técnica y ficheros `AGENTS.md`: la adherencia a instrucciones de proyecto se ha medido en `zhrag 23/24` y `bare 21/24`, suficiente para resúmenes estructurados y cumplimiento de guías de estilo.
- Evaluación académica de razonamiento científico: el modelo puntuó 167/198 (84,34%) en GPQA-Diamond, lo que permite usarlo como sistema de apoyo en contestación de preguntas técnicas.
- Extracción multimodal de información de capturas y diagramas: al conservar la torre ViT, puede procesar imágenes junto con texto en flujos de documentación y soporte técnico.
- Análisis de contenido sensible sin rechazos: para equipos que investiguen sesgos, seguridad o moderación, la variante uncensored reduce los rechazos (auditoría 0 rechazos explícitos en `en_refusal`).

## Benchmarks y rendimiento

No hay mediciones de ejecución en MLX sobre Apple Silicon en la información disponible; las cifras siguientes corresponden a exportaciones GGUF de los mismos pesos fusionados.

| Benchmark | Q4_K_M | Q6_K |
|---|---|---|
| Decision128 | 127/128 | 124/128 |
| Pi repo coding | 3/4 | 3/4 |
| BFCL v3 | 365/400 | 368/400 |
| When2Call | 251/300 | 244/300 |
| HumanEval+ | 145/164 (base 153) | 145/164 (base 153) |
| LiveCodeBench v6 (175) | 83/175 | 91/175 |
| IFEval strict | 431/541 (79,67%) | 435/541 (80,41%) |
| C-Eval | 241/260 | 246/260 |
| MMLU-Pro | 222/280 | 223/280 |
| MATH-200 | 187/200 | 189/200 |
| AGENTS.md (zhrag / bare) | 23/24 / 21/24 | 23/24 / 22/24 |
| GPQA-Diamond (198) | 167/198 (84,34%) | No disponible |
| Long-context 92,6K 3-needle | PASS | No disponible |
| Vision mmproj | 2/2 PASS | No disponible |

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio MLX ocupa 32,80 GiB de pesos, por lo que se necesita memoria unificada disponible superior a ese tamaño (se aconseja ≥ 48 GB para contexto y búfer de activaciones).
- GPU recomendadas: orientado a Apple Silicon (series M con memoria unificada amplia). No está pensado para GPUs NVIDIA o AMD: para esas plataformas el autor publica las variantes GGUF, Basalt NVFP4 y otras.
- Cabida en GPU de consumo: no aplica a GPU dedicadas de 24 GB (RTX 4090); el peso del repositorio (32,80 GiB) excede esa VRAM.
- Opciones de despliegue: `mlx-lm`, `OXIL` y `oMLX` (según la model card). Para hardware no Apple, usar las variantes GGUF (llama.cpp, Ollama) o Basalt NVFP4.
- Latencia y throughput: no disponibles para MLX; la model card indica que no se midieron en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Pi-Agent-v5.1-Uncensored-MLX-4bit (este) | 35B totales / 3B activos | No disponible | MLX 4-bit mixto | Apache 2.0 | Variante uncensored con MTP y ViT |
| Qwen4-35B-A3B-Pi-Agent-v5.1-Standard-MLX-4bit | 35B / 3B | No disponible | MLX 4-bit | Apache 2.0 | Variante estándar sin descensura |
| Qwen4-35B-A3B-Pi-Agent-v5-Uncensored-MLX-4bit | 35B / 3B | No disponible | MLX 4-bit | Apache 2.0 | Versión v5.0 anterior preservada |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | BF16 y otros | Apache 2.0 | Modelo base oficial, sin LoRA de agente ni descensura |

## Limitaciones y advertencias

- El proceso de descensura (coeficientes 0,30 y 0,85 sobre linajes "Heretic" y "yanauto") reduce rechazos en contenido sensible; en producción hay que aplicar controles propios para moderación y cumplimiento normativo.
- El modelo base está entrenado principalmente en chino e inglés; el rendimiento en castellano no está evaluado.
- No se publican mediciones de velocidad, VRAM real ni latencia sobre MLX; las cifras de benchmarks proceden de GGUF con backend distinto (AMD W7900D en GPQA-Diamond).
- Riesgo de alucinación estándar en modelos de 3B activos: HumanEval+ queda en 145/164 frente a 153 del base, lo que indica cierta degradación tras los ajustes LoRA y la cuantización.
- La licencia Apache 2.0 aplica al modelo publicado, pero los linajes de "descensura" y las LoRA de terceros pueden tener condiciones propias; conviene revisar cada uno antes de uso comercial.
- Uso restringido prácticamente a Apple Silicon para este formato MLX; requiere conversión o usar otras variantes para servidores x86/GPU.
- Ventana de contexto oficial no documentada; la prueba de 92,6K se realizó en GGUF Q4_K_M, no en MLX.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay validación comunitaria de la calidad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5.1-Uncensored-MLX-4bit
- Variante estándar MLX: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5.1-Standard-MLX-4bit
- Versión v5.0 uncensored MLX: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Uncensored-MLX-4bit
- GGUF v5 (10 tiers + mmproj): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Mixed-GGUF
- Basalt NVFP4 (Blackwell): https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v5-Basalt
- Repositorio GitHub con documentación y checksums: https://github.com/YanYunCY/qwen4-ultra-pi-agent
