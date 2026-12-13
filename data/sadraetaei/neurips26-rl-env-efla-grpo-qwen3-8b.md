# sadraetaei/neurips26-rl-env-efla-grpo-qwen3-8b

## Resumen

`neurips26-rl-env-efla-grpo-qwen3-8b` es un adaptador LoRA sobre el modelo base Qwen3-8B, publicado por el usuario sadraetaei en Hugging Face. No se trata de un modelo de propósito general, sino de un artefacto de investigación que documenta un experimento de post-entrenamiento con aprendizaje por refuerzo (GRPO) sobre un entorno de recompensa específico: la resolución de tareas de EDOs matriciales del paper EFLA (arXiv 2512.12602). El adaptador se entrena con dos etapas: un calentamiento SFT seguido de GRPO con TRL.

El interés del artefacto es metodológico más que práctico. El autor documenta con detalle el fenómeno del "precipicio de recompensa cero" (`frac_reward_zero_std = 1.0`) que sufre GRPO en frío cuando el verificador exige `rel_err <= 1e-6`, y cómo un SFT suave previo permite escapar parcialmente de él. Los resultados finales son modestos: una recompensa media de 0.0357 en el split de entrenamiento y 0.0083 en el held-out, con solo una de las diez tareas evaluadas alcanzando una media distinta de cero en el conjunto de validación.

El adaptador tiene un tamaño de repositorio de 0.4 GB, rango LoRA r=16 y alpha=32 aplicado a todas las proyecciones de atención y MLP. La licencia es Apache 2.0, heredada del modelo base. No debe confundirse con un modelo listo para producción: es un checkpoint de investigación con fines de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptadores LoRA (r=16, alpha=32) sobre proyecciones de atención y MLP |
| Parametros totales | 8 mil millones (modelo base Qwen3-8B); el adaptador LoRA añade una fracción no especificada |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-8B, un transformer decoder-only de 8 mil millones de parámetros. El post-entrenamiento se estructura en dos etapas. La primera es un SFT suave de 6 épocas con `lr=5e-05`, restringido estrictamente a las 7 tareas de EDO de entrenamiento (`decay`, `erase`, `gated`, `decoupled`, `affine`, `gated_T`, `decoupled_T`), con el objetivo de enseñar el patrón de series de Taylor `_phi1`/`_phi2` y la contracción rank-1. La segunda etapa es GRPO con TRL durante 28 pasos, `num_generations=8`, `lr=1e-05` y `beta=0.04`, usando el verificador `reward.py` sin modificar en modo `VERIFIER_FAST=1`.

El split held-out (`delta`, `asym`, `gated_decoupled`) nunca se vio en ninguna de las dos etapas y se evaluó solo con el verificador completo (`VERIFIER_FAST=0`). El autor documenta una auditoría anti-reward-hacking: los puntos secundarios del verificador están limitados por `min(1, exact_typical_fraction / 0.25)`, y comprobaciones AST y en tiempo de ejecución bloquean `scipy`, `numpy`, `matrix_exp` y solvers de EDOs. Las sondas `return S`, `torch.linalg.matrix_exp` y `scipy.linalg` obtuvieron 0.000, y el escaneo de las mejores completions en las 10 tareas no encontró imports prohibidos. Además, el held-out `delta` ejecuta un checkpoint EFLA MNIST entrenado sobre 1.000 dígitos ocultos para verificar el efecto de robustez de escalado de intensidad 3× del paper.

## Capacidades

- Generación de código Python para resolver EDOs matriciales lineales mediante series de Taylor (`_phi1`, `_phi2`) y contracción rank-1.
- Razonamiento matemático acotado al dominio de las EDOs del entorno EFLA; no es un modelo de matemáticas general.
- Aprendizaje por refuerzo verificado: el adaptador ha sido optimizado contra un verificador con tolerancia estricta `rel_err <= 1e-6`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta comportamiento agéntico ni razonamiento multi-paso fuera del bucle GRPO.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Reproducibilidad de investigación en RL: el adaptador sirve como referencia para estudiar el fenómeno del precipicio de recompensa cero en GRPO con verificadores estrictos, comparando la curva base → SFT → GRPO documentada por el autor.
- Estudio de reward hacking: los resultados de las sondas (`return S`, `matrix_exp`, `scipy.linalg`) y el escaneo de imports permiten auditar la robustez de verificadores simbólicos en entornos de RL.
- Benchmark de SFT warmup: el par de checkpoints (SFT y SFT+GRPO) permite medir el impacto de un calentamiento supervisado antes del RL en tareas con recompensa escasa.
- Docencia de post-entrenamiento: el repositorio ilustra un pipeline completo PEFT + TRL + GRPO con separación estricta de splits, útil como material didáctico.
- Evaluación de transferencia held-out: las tareas `delta`, `asym` y `gated_decoupled` permiten estudiar la generalización fuera de distribución en un dominio matemático controlado.
- Verificación de robustez numérica: el uso del checkpoint MNIST EFLA sobre 1.000 dígitos ocultos demuestra cómo validar efectos del paper original (escalado 3×) con código generado por el modelo.

## Benchmarks y rendimiento

Resultados de recompensa del verificador completo (`n=4` muestras por tarea, `temp=0.6`), tal como los reporta el autor:

| Tarea | Split | Base (media/máx) | Tras SFT | Final SFT+GRPO (media/máx) | Δ vs base |
|---|---|---:|---:|---:|---:|
| `decay` | train | 0.000 / 0.000 | 0.000 | 0.250 / 1.000 | +0.250 |
| `erase` | train | 0.000 / 0.000 | 0.000 | 0.000 / 0.000 | +0.000 |
| `gated_T` | train | 0.000 / 0.000 | 0.000 | 0.000 / 0.000 | +0.000 |
| `decoupled_T` | train | 0.000 / 0.000 | 0.000 | 0.000 / 0.000 | +0.000 |
| `delta` | heldout | 0.000 / 0.000 | 0.000 | 0.025 / 0.100 | +0.025 |
| `gated` | train | 0.000 / 0.000 | 0.000 | 0.000 / 0.000 | +0.000 |
| `decoupled` | train | 0.000 / 0.000 | 0.000 | 0.000 / 0.000 | +0.000 |
| `affine` | train | 0.000 / 0.000 | 0.000 | 0.000 / 0.000 | +0.000 |
| `asym` | heldout | 0.000 / 0.000 | 0.000 | 0.000 / 0.000 | +0.000 |
| `gated_decoupled` | heldout | 0.000 / 0.000 | 0.000 | 0.000 / 0.000 | +0.000 |

Medias agregadas: train 0.0000 → SFT 0.0000 → final 0.0357; held-out 0.0000 → SFT 0.0000 → final 0.0083. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.4 GB; el modelo base Qwen3-8B requiere su propio espacio en VRAM o en RAM.
- Inferencia en FP16/BF16 del base de 8B: aproximadamente 16 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- En cuantización de 8 bits: ~8-9 GB; en 4 bits: ~5-6 GB, lo que permite ejecución en GPUs consumer como RTX 3090, RTX 4090 o RTX 4070 Ti.
- GPUs recomendadas para servicio: A100 40/80 GB, H100, L40S; para experimentación local, RTX 4090 con cuantización.
- Opciones de despliegue: el adaptador es PEFT/LoRA, por lo que se carga con `peft` sobre el base; para servir en producción se puede fusionar y exportar a vLLM, TGI o llama.cpp (previa conversión a GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `neurips26-rl-env-efla-grpo-qwen3-8b` | 8B + LoRA | no disponible | EDOs matriciales (EFLA) | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | 8B | no disponible en esta ficha | Generalista | Apache 2.0 | Hugging Face |
| Adaptadores GRPO comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre adaptadores GRPO comparables en el mismo dominio. La comparación más directa es contra el propio base Qwen3-8B, cuyos resultados en las 10 tareas del entorno son 0.000 en todas ellas antes del post-entrenamiento.

## Limitaciones y advertencias

- Rendimiento final muy bajo: solo `decay` (train) y `delta` (held-out) superan 0 en recompensa media; 8 de las 10 tareas quedan a 0.000.
- El modelo no es apto para producción general: está especializado en un conjunto cerrado de 7 EDOs de entrenamiento y 3 de validación.
- Riesgo alto de sobreajuste a las tareas de entrenamiento; la transferencia held-out es marginal (0.0083 de media).
- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: no evaluado; el verificador estricto mitiga el riesgo en el dominio, pero no se reportan métricas fuera de él.
- Limitaciones de idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el valor práctico del adaptador fuera de investigación es nulo.
- El autor documenta el fallo del GRPO en frío (`frac_reward_zero_std = 1.0`, `grad_norm = 0`), lo que advierte sobre la fragilidad del pipeline en entornos con recompensa escasa.
- El adaptador depende del verificador `reward.py` y del entorno Harbor para reproducir los resultados; sin ellos, las métricas no son verificables.

## Enlaces

- Hugging Face: https://huggingface.co/sadraetaei/neurips26-rl-env-efla-grpo-qwen3-8b
- Dataset del entorno: https://huggingface.co/datasets/sadraetaei/neurips26-rl-env-efla-2512.12602
- Paper EFLA: arXiv 2512.12602
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
