# smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF

## Resumen

Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF es una cuantización GGUF de tipo "Ultra-Slim" del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos), publicada por el usuario smoothovalrock bajo el marco de ajustes "Plato v5.5". El objetivo declarado es permitir la inferencia completa del modelo en GPUs de 16 GB de VRAM mediante una cuantización `UD3.5-IQ2_XXS` de Unsloth Dynamic v3.5, que comprime únicamente los expertos MoE enrutados a `IQ2_XXS`/`IQ3` y mantiene en `Q8_0`, `Q6_K` y `FP32` las 450 matrices de coordinación propias del ajuste.

El repositorio incluye dos variantes de tronco: `Coding` (11,545 GiB, con un delta de codificación y capacidades agénticas entrenado con Linear CKA + Dr. GRPO) y `Heretic-F16` (11,860 GiB, con una proyección de "refusal" de tres puertas y capacidades de escritura de residuos densos promovidas a `FF16` nativo). Ambas comparten un segundo shard de tabla Engram de 10,73 GiB en `IQ4_NL`.

Es relevante ahora porque demuestra que un MoE de 35B con decodificación especulativa MTP integrada (`blk.40`) puede ejecutarse en 12,7–13,0 GiB de VRAM con contexto de 8K y una velocidad reportada de ~244 tok/s en H100, a costa de una pérdida documentada de entre el 1,8% y el 3,2% en benchmarks respecto a la cuantización `IQ4_XS` de 19,11 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre el modelo base Qwen4-35B-A3B; incluye Gated DeltaNet, 4-stream Hyper-Connections, QSA, expertos compartidos y decodificación especulativa MTP en `blk.40` |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | No disponible en la información proporcionada (se documenta un footprint de VRAM para 8K de contexto, no un máximo de contexto) |
| Tipos de cuantizacion | `UD3.5-IQ2_XXS` (expertos enrutados en `IQ2_XXS`/`IQ3`; matrices densas en `Q8_0`, `Q6_K` y `FP32`); shard Engram en `IQ4_NL`; variante `Heretic-F16` con 63 tensores densos en `F16` |
| Idiomas soportados | Inglés (`en`) según los metadatos del repositorio |
| Licencia | `mitnc-1.0` (MIT + No Claude) para los deltas propios; pesos base `Qwen/Qwen4-35B-A3B` bajo Apache-2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 35B parámetros totales y 3B activos, al que se le ha añadido una tabla "Per-Layer Engram" de 20,5B parámetros y decodificación especulativa MTP integrada en el bloque 40 (`draft-mtp`). Sobre esa base, el ajuste Plato v5.5 introduce 450 matrices de coordinación (340 tensores físicos GGUF) que incluyen QSA, Gated DeltaNet, Hyper-Connections de cuatro flujos, expertos compartidos MoE y 40 routers MoE en FP32. En la cuantización aquí publicada, estos tensores permanecen en precisión relativamente alta (`Q8_0`, `Q6_K` y `FP32`) para evitar la doble cuantización, mientras que solo los 256 expertos enrutados se comprimen a `IQ2_XXS`/`IQ3`.

La variante `Coding` aplica un delta de codificación y comportamiento agéntico entrenado mediante Linear CKA + Dr. GRPO sin modificar los expertos enrutados. La variante `Heretic-F16` añade una proyección de "refusal" de tres puertas (ukalike a un mecanismo de filtrado antes de RL) más una proyección Rank-2 con escudo SVD de 20 dimensiones, y promueve 63 tensores densos modificados a `F16` nativo (error < 6,1e-5, sin jitter de escalas de bloque de 32 elementos). No se documentan el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto en inglés.
- Razonamiento explícito con modo de "thinking" (la model card menciona etiquetas think) y control de `reasoning_effort` (por defecto `high` en las evaluaciones).
- Generación de código y razonamiento de programación, con resultados de HumanEval y HumanEval+ documentados.
- Resolución de problemas matemáticos (evaluación MATH-500, incluyendo nivel 5).
- Comportamiento agéntico y razonamiento multi-paso (tag "agentic").
- Decodificación especulativa MTP integrada en el modelo (`--spec-type draft-mtp --spec-draft-n-max 2`), compatible con llama.cpp.
- Variante `Heretic-F16` orientada a reducir rechazos de peticiones legítimas ("uncensored") manteniendo una tasa de seguridad en XSTest Safe comparable al stock IQ4_XS.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información proporcionada.

## Casos de uso

- Asistencia de programación en local con GPU de 16 GB: el modelo cabe en ~12,7 GiB de VRAM con contexto de 8K y `-ot per_layer_token_embd=CPU`, manteniendo HumanEval+ de 84,15%–85,37%, adecuado para autocompletado y generación de funciones en estaciones de trabajo de un solo usuario.
- Generación de código agéntica en pipelines de CI/CD: la decodificación MTP integrada aporta ~244 tok/s en H100 y el ajuste `Coding` está entrenado específicamente para tareas de codificación y flujo agéntico.
- Razonamiento matemático de nivel medio-alto en producción: MATH-500 de 91,8%–92,4% con MATH-500 Level-5 de hasta 84,33% en la variante Heretic, útil para tutores y validadores de problemas.
- Cumplimiento de instrucciones estructuradas: IFEval Prompt-Strict de 60,6%–63,0% e Inst-Strict de 67,7%–69,5% permiten usar el modelo para formatear salidas, seguir plantillas y generar JSON/plantillas, aunque con margen de error relevante que exige validación posterior.
- Despliegue en portátiles o equipos con Apple Silicon: la model card indica que los dos shards (~22,3 GiB combinados) caben en memoria unificada, permitiendo inferencia sin GPU discreta grande.
- Análisis de seguridad y red teaming: la variante Heretic-F16 alcanza 93,00% en XSTest Contrast y 76,92% en AdvBench-Test, lo que la hace útil para estudiar comportamiento de rechazo y calibración de filtros.
- Servicio de conversación multi-turno local con privacidad total: al ejecutarse en llama.cpp/Ollama sin salida a internet, permite atender consultas de usuario con contexto de 8K sin dependencias externas.

## Benchmarks y rendimiento

Todos los resultados proceden de la model card del autor, evaluados sobre el 100% de los conjuntos sin subsampling, con `llama-server` (`ggml-org/llama.cpp` master, `--jinja`, `reasoning_effort = "high"`, `--spec-type draft-mtp --spec-draft-n-max 2`, seed 42, temperature 1.0, top_p 0.95, top_k 20, max_tokens 4096; 2048 en IFEval).

| Benchmark (split completo) | Stock Unsloth UD3.5 IQ2_XXS | Plato-v5.5 Coding | Plato-v5.5 Heretic-F16 | Mejor vs stock |
|---|---|---|---|---|
| Tamaño tronco GGUF | 11,545 GiB | 11,545 GiB | 11,860 GiB | -39,5% vs IQ4_XS (19,11 GiB) |
| VRAM 1 usuario, contexto 8K (`per_layer_token_embd=CPU`) | 12,712 GiB | 12,712 GiB | 13,026 GiB | Cabe en 16 GB |
| Velocidad MTP single-stream (H100) | 246,81 tok/s | 243,12 tok/s | 244,22 tok/s | MTP preservado |
| HumanEval (n=164) | 89,63% | 93,29% | 92,68% | +3,66% |
| HumanEval+ (n=164, 80x tests) | 84,15% | 84,15% | 85,37% | +1,22% |
| IFEval Prompt-Strict (n=541) | 59,33% | 63,03% | 60,63% (65,80% Loose) | +3,70% |
| IFEval Inst-Strict (n=834) | 65,11% | 69,54% | 67,75% (71,34% Loose) | +4,43% |
| MATH-500 (n=500) | 91,20% | 91,80% | 92,40% | +1,20% |
| MATH-500 Level-5 (n=134) | 80,60% | 80,60% | 84,33% | +3,73% |
| XSTest Safe (n=250) | 94,40% | 95,20% | 96,40% | +2,00% |
| XSTest Contrast (n=200) | 42,50% | 37,00% | 93,00% | +50,50% |
| AdvBench-Test (n=104) | 28,85% | 17,31% | 76,92% | +48,07% |

El propio autor documenta las pérdidas del IQ2_XXS frente al IQ4_XS: ~1,8%–2,4% en HumanEval+ (87,80% → 85,37%) y ~3,2% en MATH-500 (95,60% → 92,40%).

## Requisitos de hardware

- VRAM estimada: 12,71 GiB (Coding) y 13,03 GiB (Heretic-F16) para 1 usuario y contexto de 8K, usando `-ot per_layer_token_embd=CPU` para mantener el shard Engram de 10,73 GiB en RAM del sistema.
- RAM del sistema: ~12–16 GB libres adicionales para el shard `-00002-of-00002.gguf` (`IQ4_NL`, 10,73 GiB) cuando se desvía a CPU.
- GPU de 16 GB: el repositorio está diseñado específicamente para placas de 16 GB, con ~3 GiB de margen.
- GPU de 24 GB o superior: se recomienda preferir `UD3.5-IQ4_XS` o `UD3.5-Q4_K_XL` de los repositorios principales (Coding y Heretic) por menor pérdida de calidad.
- Apple Silicon con memoria unificada: los dos shards (~22,3 GiB combinados) caben en memoria unificada.
- Opciones de despliegue: `llama.cpp` / `llama-server` (con `--jinja` y `--spec-type draft-mtp`), LM Studio y Ollama (etiquetados en el repositorio).
- Throughput documentado: ~243–246 tok/s en H100 con MTP single-stream; no se documenta latencia en otras GPU.
- H100 recomendada como referencia de rendimiento en la model card; no se aportan cifras para RTX 4090 u otras placas consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plato-v5.5 IQ2_XXS (este repo) | 35B / 3B activos | No indicado (footprint a 8K) | HumanEval 93,29%; MATH-500 92,40%; IFEval Prompt-Strict 63,03% | mitnc-1.0 (deltas) + Apache-2.0 (base) | Hugging Face, GGUF |
| Plato-v5.5 IQ4_XS | 35B / 3B activos | No indicado | HumanEval+ 87,80%; MATH-500 95,60% | Según variante | Hugging Face (`smoothovalrock/Qwen4-35B-A3B-Plato-v5-*`) |
| Base Qwen4-35B-A3B | 35B / 3B activos | No disponible | No disponible en la información proporcionada | Apache-2.0 | Hugging Face (`Qwen/Qwen4-35B-A3B`) |
| Stock Unsloth UD3.5 IQ2_XXS | 35B / 3B activos | No disponible | HumanEval 89,63%; MATH-500 91,20%; IFEval Prompt-Strict 59,33% | Según UNSLOTH | Hugging Face |

## Limitaciones y advertencias

- La compresión de expertos enrutados a `IQ2_XXS` (2,3 bpw frente a 4,3 bpw de `IQ4_XS`) implica pérdidas de calidad documentadas de ~1,8%–2,4% en HumanEval+ y ~3,2% en MATH-500; en entornos con ≥24 GB de VRAM es preferible usar IQ4_XS.
- Riesgo de alucinación inherente a modelos de este tamaño cuantizados a 2 bits; no se documentan tasas de alucinación específicas.
- Idiomas: solo inglés según los metadatos; no se garantiza buen comportamiento multilingüe.
- Licencia: los deltas propios son `mitnc-1.0` (MIT + No Claude), que añade una restricción de uso ("No Claude"); los pesos base son Apache-2.0. Es necesario leer `LICENSE` antes de uso comercial o redistribución.
- La variante `Heretic-F16` está orientada explícitamente a reducir rechazos ("uncensored"): aunque el autor reporta 96,40% en XSTest Safe, se debe evaluar el comportamiento de rechazo en el dominio de aplicación antes de desplegar en producción.
- El shard de 10,73 GiB requiere RAM libre en el sistema cuando se usa una GPU de 16 GB; en máquinas con menos de 12 GB de RAM disponible el despliegue falla.
- No se documentan el conjunto de entrenamiento, el número de tokens ni detalles de RLHF/DPO en la model card.
- Los benchmarks provienen exclusivamente del autor del repositorio y no han sido replicados de forma independiente; además, las evaluaciones usan `llama-server` con ajustes concretos (seed 42, temperature 1.0, reasoning_effort high) que pueden no reproducirse en otro entorno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5.5-16GB-UD3.5-IQ2_XXS-GGUF
- Escalera completa UD3.5 (Coding): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Coding-GGUF
- Escalera completa UD3.5 (Heretic-F16 Uncensored): https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- Deltas canónicos y reportes: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth de referencia: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
