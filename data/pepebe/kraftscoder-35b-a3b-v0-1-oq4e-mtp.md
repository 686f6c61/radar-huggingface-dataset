# pepebe/KraftsCoder-35B-A3B-v0.1-oQ4e-mtp

## Resumen

KraftsCoder-35B-A3B-v0.1-oQ4e-mtp es un ajuste fino orientado a programación agéntica del modelo MoE disperso Qwen4-35B-A3B en formato MLX oQ4e-mtp, publicado por el usuario pepebe. El modelo base es `mlx-community/Qwen4-35B-A3B-oQ4e-mtp`, sobre el que se ha aplicado un proceso de SFT por pasos con capas congeladas y posterior escalado de aritmética de tareas (`lora_b` a 0,65x) para evitar sobreajuste.

La arquitectura es un transformer MoE disperso con aproximadamente 3B de parámetros activos sobre 35B totales (56,8B incluyendo la tabla PLE/N-gram y MTP), con 40 capas, de las que solo las 8 superiores (32 a 39) fueron ajustadas. El modelo conserva intactos los tensores de decodificación especulativa MTP (76 tensores `mtp.*`), el tower de visión (333 tensores `vision_tower.*`) y los tensores PLE (398 tensores `ple.*`), manteniendo compatibilidad con decodificación especulativa DFlash2 (bloque 8).

Es relevante porque demuestra un flujo completo de entrenamiento, fusión y evaluación ejecutado íntegramente en un único Mac Studio con Apple M5 Max y 128 GB de memoria unificada, y porque la evaluación reportada muestra mejoras sobre el modelo base en 7 de 8 benchmarks estándar (90,6% frente a 89,3% global a 32k) con 16,5 minutos menos de tiempo total de evaluación y menos truncamientos (21 frente a 25).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Qwen4, `qwen4_moe`) con MTP y DFlash2 |
| Parámetros totales | ~35B (56,8B incluyendo tabla PLE/N-gram y MTP) |
| Parámetros activos | ~3B |
| Longitud de contexto | Hasta 128k verificado en memoria (evaluaciones hasta 100k-128k; `max_tokens=32768` en benchmarks estándar) |
| Tipos de cuantización | 4 bits (`oQ4e-mtp`, formato MLX) |
| Idiomas soportados | Inglés (en), alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 7 shards, 33,0 GB en disco, 3.260 tensores) |

## Arquitectura y entrenamiento

El modelo parte del Qwen4-35B-A3B en versión MLX oQ4e-mtp, un MoE disperso de 40 capas con aproximadamente 3B de parámetros activos sobre 35B totales. La variante base incluye un tower de visión (333 tensores), una tabla PLE/N-gram (398 tensores) y mecanismos de decodificación especulativa MTP (76 tensores `mtp.*`), todos preservados de forma byte-idéntica en el ajuste.

El entrenamiento consistió en SFT por pasos con congelación selectiva de capas sobre 3.502 pasos de agente de código verificados, ajustando únicamente las 8 capas superiores (32 a 39) en 13 iteraciones locales. Tras el SFT se aplicó aritmética de tareas escalando `lora_b` a 0,65x (variante `v8-scaled`, publicada como `v0.1`) para recuperar generalización y reducir el sobreajuste observado en comprobaciones generales. El razonamiento por defecto está ajustado a `high` en `encoding_qwen4.py`, con modo `low` seleccionable por petición.

## Capacidades

- Generación de texto en inglés y alemán.
- Programación: generación, depuración, refactorización y edición quirúrgica de código, con soporte políglota (JS, SQL, Bash, REST).
- Razonamiento multi-paso en bucles agénticos con las herramientas `list_files`, `read_file`, `edit_file`, `write_file` y `run_command`.
- Modo de razonamiento configurable (`high` por defecto, `low` por petición).
- Decodificación especulativa MTP y DFlash2 (bloque 8) activa, con throughput e2e de 240-267 tok/s en M5 Max.
- Capacidad de visión heredada del modelo base (tensores `vision_tower.*` preservados; sin evaluación reportada en la información disponible).
- Contexto largo: evaluado hasta 100k-128k tokens.

## Casos de uso

- Subagente de programación en CLI (`hermes-cli`): el modelo está optimizado para operar como subagente en bucles agénticos con herramientas de ficheros y shell, alcanzando 5/5 en las tareas AE-01..05 con `reasoning_effort=low` en 120,9 s y 734k tokens, frente a 155,8 s y 950k del base.
- Edición y refactorización de repositorios: soporta ediciones quirúrgicas sobre codebases con hasta 100k tokens de contexto, apto para tareas de depuración, migración de SQL y corrección de regresiones de límites.
- Despliegue local en Apple Silicon: con 33,9-37,8 GB de pico en memoria unificada (1k-128k de contexto), cabe en un Mac Studio de 128 GB y permite ejecutar un MoE de 35B cuantizado a 4 bits sin GPU dedicada.
- Integración en pipelines offline de evaluación de código: los benchmarks HumanEval, MBPP y LiveCodeBench muestran mejoras sobre el base (96,3% frente a 93,3%, 95,0% frente a 94,0% y 81,5% frente a 80,5%) con reducciones de tiempo de entrega del 12% al 18%.
- Razonamiento STEM y matemático: GSM8K con 97,0% (frente a 95,0% del base) en 53,2 s, adecuado para asistencia matemática con verificación.
- Agentes de larga duración con control de coste: la reducción de tokens en modo `low` (734k frente a 950k en AE-01..05) lo hace apto para bucles agenticos donde el presupuesto de tokens es la restricción principal.
- Evaluación de seguridad y adherencia a formatos: SafeBench con 84,5% con un 33% menos de tiempo, y 28/32 en la suite determinista DT-32 que cubre ReDoS, seguridad y disciplina JSON.

## Benchmarks y rendimiento

Benchmarks estándar (`oMLX`, `max_tokens=32768`, `Think=Yes`, DFlash2, default `high`):

| Benchmark | Base | KraftsCoder v0.1 | Delta |
|---|---|---|---|
| MMLU_PRO (n=300) | 85,0% (754,8 s) | 87,3% (770,6 s) | +2,3% |
| ARC_CHALLENGE (n=200) | 97,0% (58,6 s) | 97,5% (51,0 s) | +0,5% |
| WINOGRANDE (n=200) | 90,5% (208,4 s) | 91,5% (113,2 s) | +1,0%, -46% tiempo |
| GSM8K (n=100) | 95,0% (58,0 s) | 97,0% (53,2 s) | +2,0%, -8% tiempo |
| HUMANEVAL (n=164) | 93,3% (212,2 s) | 96,3% (186,0 s) | +3,0%, -12% tiempo |
| MBPP (n=200) | 94,0% (1.406,0 s) | 95,0% (1.267,7 s) | +1,0%, -10% tiempo |
| LIVECODEBENCH (n=200) | 80,5% (3.924,2 s) | 81,5% (3.233,0 s) | +1,0%, -18% tiempo |
| SAFETYBENCH (n=200) | 85,0% (134,4 s) | 84,5% (89,4 s) | -0,5%, -33% tiempo |
| Total (n=1.564) | 89,3%, 25 cutoffs, 112,6 min | 90,6%, 21 cutoffs, 96,1 min | +20 ítems, -4 cutoffs, -16,5 min |
| Núcleo de código (n=564) | 89,0%, 24 cutoffs | 90,6%, 20 cutoffs | +9 ítems, -4 cutoffs |

Suite agéntica y holdout (`reasoning_effort=low`):

| Modelo | AE-01..05 (low) | AE-01..05 (think) | Holdout (30) | DT-32 (low) |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 5/5 (155,8 s, 950k tok) | 5/5 (375,3 s, 1.571k tok) | 24/30 (80,0%) | 29/32 |
| Qwen3.8-Flash-Next (ref.) | 5/5 (290,0 s, 1.059k tok) | 5/5 (281,5 s, 964k tok) | 18/30 (60,0%) | 31/32 |
| KraftsCoder v0.1 | 5/5 (120,9 s, 734k tok) | 5/5 (276,8 s, 1.153k tok) | 24/30 (80,0%) | 28/32 |

Throughput y memoria (`oMLX`, DFlash2, M5 Max):

| Test | TG TPS (v0.1 vs base) | Pico MLX RAM |
|---|---|---|
| PP1024 / TG128 | 164,6 vs 153,3 tok/s (+7,4%) | 33,90 GB |
| PP4096 / TG128 | 201,8 vs 205,5 tok/s | 34,02 GB |
| PP8192 / TG128 | 116,6 vs 113,0 tok/s (+3,2%) | 34,66 GB |
| PP32768 / TG128 | 158,1 vs 152,4 tok/s (+3,7%) | 35,39 GB |
| PP131072 / TG128 | 110,7 vs 121,0 tok/s | 37,78 GB |
| Batch 8x (PP1024 / TG128) | 373,5 vs 403,1 tok/s | no disponible |

Con DFlash2 en una entrada de 1.024 tokens, el modelo alcanzó 240,2-267,4 e2e_tps, frente a ~199-200 e2e_tps con MTP solo.

## Requisitos de hardware

- Memoria: pico MLX de 33,9-37,8 GB según contexto (1k a 128k). El formato oQ4e-mtp ocupa 33,0 GB en disco.
- Plataforma recomendada: Apple Silicon con memoria unificada suficiente; todas las mediciones proceden de un Mac Studio con M5 Max y 128 GB, con 33,9-37,8 GB de pico.
- GPU NVIDIA: no disponible; el formato MLX es específico de Apple Silicon y no se reportan resultados en A100, H100 ni RTX 4090.
- Opciones de despliegue: mlx-vlm / MLX y oMLX con `trust_remote_code: true`; DFlash2 requiere configurar `dflash_enabled` y `dflash_draft_model` en `~/.omlx/model_settings.json`.
- Throughput: 110,7-201,8 tok/s en generación de un lote según longitud de prompt; en batch 8x, 373,5 tok/s; 240-267 e2e_tps con DFlash2 en prompt de 1.024 tokens.
- Latencia: no se reporta latencia por petición fuera de los tiempos de suite; los benchmarks estándar consumen 96,1 minutos para 1.564 ítems.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KraftsCoder-35B-A3B-v0.1 | ~3B activos / ~35B totales (56,8B con PLE/MTP) | hasta 128k | Total 90,6% (n=1.564); HumanEval 96,3%; GSM8K 97,0% | Apache 2.0 | Hugging Face (0 descargas, MLX) |
| Qwen4-35B-A3B-oQ4e-mtp (base) | ~3B activos / ~35B totales | hasta 128k | Total 89,3%; HumanEval 93,3%; GSM8K 95,0% | Apache 2.0 (heredada) | Hugging Face, comunidad mlx-community |
| Qwen3.8-Flash-Next | no disponible | no disponible | AE-01..05 5/5; holdout 18/30; DT-32 31/32 | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no se reporta análisis de sesgo en la información disponible; el ajuste solo cubre inglés y alemán, por lo que el rendimiento en castellano no está evaluado.
- Alucinación: el SFT se limitó a 3.502 pasos de agente de código, por lo que la generalización fuera de ese dominio depende del modelo base; el conjunto holdout de 30 repos muestra 80,0% de acierto, sin mejora sobre el base.
- Seguridad: SafeBench baja 0,5 puntos porcentuales frente al base (84,5% frente a 85,0%), aunque con un 33% menos de tiempo.
- Riesgo de sobreajuste: la versión sin escalar sobreajustaba en comprobaciones generales; el escalado 0,65x reduce la intensidad del ajuste, con lo que las ganancias en código son moderadas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base está sujeto a su propia licencia y condiciones; verificar antes de producción.
- Hardware: solo soportado en formato MLX para Apple Silicon; no hay pesos GGUF ni safetensors estándar para vLLM o llama.cpp en la información disponible.
- Rendimiento degradado en contexto muy largo: en PP131072 / TG128 el throughput baja a 110,7 tok/s, un 9% inferior al modelo base (121,0 tok/s).
- Validación limitada: 0 descargas y 0 likes en el momento de publicación; la propia evaluación la realizó el autor, sin replicación externa.

## Enlaces

- Hugging Face: https://huggingface.co/pepebe/KraftsCoder-35B-A3B-v0.1-oQ4e-mtp
- Modelo base: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Repositorio de herramientas asociado: https://github.com/pepebe86/LLM-Research_v2
- Blog técnico (DE/EN): https://llm.kraftsclub.org/blog/kraftscoder-v0-1-qwen4-finetuning/
