# sadraetaei/neurips26-rl-env-efla-grpo-qwen3-8b

## Resumen

`neurips26-rl-env-efla-grpo-qwen3-8b` es un adaptador LoRA publicado por el usuario sadraetaei sobre el modelo base Qwen/Qwen3-8B, entrenado mediante SFT seguido de GRPO (TRL) sobre el entorno de RL Exact-Flow (EFLA, arXiv 2512.12602). El adaptador tiene rango `r=16` y `alpha=32`, aplicado a las proyecciones de atención y MLP, y se distribuye como safetensors PEFT de 0,4 GB. El objetivo declarado era enseñar al modelo a derivar formas cerradas para 7 tareas de matrix-ODE del entorno Harbor de EFLA.

El propio autor marca el repositorio como **superseded**: se trata de un intento temprano (v2, con logs adicionales de v3) que **no mejoró la recompensa en tareas held-out**. La tarjeta indica explícitamente que las diferencias observadas son ruido estadístico con 4 muestras por tarea y que no se reclama ninguna mejora held-out. El modelo final del proyecto es otro adaptador sobre Qwen2.5-Coder-14B-Instruct. Este repositorio se mantiene público únicamente como registro auditable del historial de intentos.

Por su naturaleza (adaptador LoRA de investigación con resultados nulos), no es un modelo destinado a producción, sino un artefacto de trazabilidad experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-8B) + adaptador LoRA PEFT (r=16, alpha=32, proyecciones de atención y MLP) |
| Parametros totales | No disponible (adaptador LoRA sobre Qwen3-8B; el repo pesa 0,4 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-8B; no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (adaptador safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-8B en modo no-thinking y se entrena en dos fases sobre las 7 tareas de entrenamiento del entorno Exact-Flow Harbor: primero un SFT warmup de 6 épocas con `lr=5e-05`, y después GRPO con TRL durante 28 pasos (`num_generations=8`, `lr=1e-05`, `beta=0.04`). El verificador estricto exige `rel_err <= 1e-6`.

El punto de partida con GRPO puro zero-shot no produjo señal de aprendizaje: recompensa 0 en 6 de 7 tareas, `frac_reward_zero_std = 1.0` y `grad_norm = 0`. Tras SFT + GRPO, la media de entrenamiento subió a 0,036 (impulsada por una única muestra correcta en `decay`) y la media held-out a 0,008 (una muestra parcialmente puntuada en `delta`). El autor concluye que, con 4 muestras por tarea, estas diferencias son ruido y no evidencia de aprendizaje.

La versión v3 (solo logs en `logs/v3/`) sustituyó los datos de SFT por soluciones de referencia exactas en modo thinking: la recompensa de entrenamiento llegó a ~0,93 pero la held-out se mantuvo en 0, lo que sugiere memorización de las respuestas de entrenamiento en lugar de derivación de formas cerradas. Además, la evaluación base de v3 no es un baseline válido porque las completions se truncaron a 1.536 tokens. El autor incluye comprobaciones anti-reward-hacking: sondas con `return S`, `torch.linalg.matrix_exp` y `scipy.linalg` puntúan 0, y las mejores completions entrenadas no contienen imports prohibidos (`scipy`, `numpy`, `matrix_exp`, `solve_ivp`, `odeint`, `os.environ`, `open(`).

## Capacidades

- Generación de código Python para tareas de matrix-ODE (formas cerradas), aunque **sin mejora demostrada** sobre el base.
- Razonamiento matemático limitado al dominio del entorno EFLA (7 tareas de entrenamiento: `decay`, `erase`, `gated`, `decoupled`, `affine`, `gated_T`, `decoupled_T`).
- Soporte de tool calling: no documentado en la ficha.
- Soporte de agentes y multi-step reasoning: no documentado; el formato de salida esperado es código evaluado por un verificador.
- Capacidades multilingües: no disponibles.
- Modo thinking: v3 se entrenó con soluciones de referencia en modo thinking, pero los resultados no se consideran válidos.

## Casos de uso

- Auditoría de experimentos de RL: el repositorio sirve para reproducir y revisar el historial de intentos (v2 y logs de v3) del proyecto EFLA, no para inferencia en producción.
- Estudio de señal de recompensa en GRPO: útil como caso documentado de `frac_reward_zero_std = 1.0` y `grad_norm = 0` con verificadores estrictos (`rel_err <= 1e-6`), para calibrar diseños de reward y currículos.
- Investigación sobre reward hacking: los logs y las sondas documentadas (`return S`, `matrix_exp`, `scipy.linalg`) sirven como referencia para diseñar verificadores robustos.
- Análisis de memorización vs. generalización: la comparación v2 (SFT + GRPO) frente a v3 (soluciones exactas en thinking, recompensa de train ~0,93 y held-out 0) es un ejemplo concreto de sobreajuste a respuestas de entrenamiento.
- Base para continuar el proyecto: el autor redirige al adaptador final sobre Qwen2.5-Coder-14B-Instruct; este repo puede usarse como punto de partida para reproducir el pipeline SFT → GRPO con TRL.
- Docencia y formación en post-entrenamiento: ejemplo realista de un resultado nulo publicado con transparencia, útil para enseñar a interpretar métricas con pocas muestras y sin intervalos de confianza.

## Benchmarks y rendimiento

Resultados del verificador completo (n = 4 muestras por tarea, temperatura 0,6):

| Split | Base | Tras SFT | Tras SFT + GRPO |
|---|---:|---:|---:|
| Media train (7 tareas) | 0,000 | 0,000 | 0,036 |
| Media held-out (3 tareas) | 0,000 | 0,000 | 0,008 |

Desglose por tarea:

| Tarea | Split | Base | Tras SFT | Final (máx.) |
|---|---|---:|---:|---|
| `decay` | train | 0,000 | 0,000 | 0,250 (1,000) |
| `erase` | train | 0,000 | 0,000 | 0,000 |
| `gated` | train | 0,000 | 0,000 | 0,000 |
| `decoupled` | train | 0,000 | 0,000 | 0,000 |
| `affine` | train | 0,000 | 0,000 | 0,000 |
| `gated_T` | train | 0,000 | 0,000 | 0,000 |
| `decoupled_T` | train | 0,000 | 0,000 | 0,000 |
| `delta` | held-out | 0,000 | 0,000 | 0,025 (0,100) |
| `asym` | held-out | 0,000 | 0,000 | 0,000 |
| `gated_decoupled` | held-out | 0,000 | 0,000 | 0,000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha. El adaptador pesa 0,4 GB y se carga sobre Qwen3-8B; en BF16 el base requiere del orden de 16 GB de VRAM, en cuantización de 4 bits del orden de 5-6 GB (estimación general, no documentada por el autor).
- GPU recomendadas: no documentadas. Por tamaño del base (8B), cabría en RTX 4090 (24 GB) en BF16 con margen limitado, y en GPUs de datacenter (A100, H100) sin problema.
- Consumer GPU: sí, en GPUs de 24 GB o superiores con cuantización o BF16; en GPUs de 12-16 GB solo con cuantización agresiva.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre Qwen/Qwen3-8B; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en EFLA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-8B + LoRA, v2) | LoRA sobre 8B | No disponible | Held-out 0,008 (ruido) | Apache 2.0 | Hugging Face |
| `sadraetaei/neurips26-efla-exact-flow-qwen25-coder14b-grpo` (v5) | LoRA sobre 14B | No disponible | Sin transferencia estricta held-out según la ficha | No disponible | Hugging Face |
| Qwen/Qwen3-8B (base) | 8B | No disponible | 0,000 en EFLA | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Resultado nulo: el autor declara explícitamente que el adaptador no mejora la recompensa held-out; las diferencias observadas son ruido con n = 4.
- Repositorio superseded: existe un modelo final distinto (Qwen2.5-Coder-14B-Instruct, v5) que tampoco muestra transferencia estricta held-out.
- Memorización en v3: la recompensa de entrenamiento de ~0,93 con held-out 0 indica sobreajuste a las respuestas de entrenamiento.
- Baseline inválido en v3: las completions se truncaron a 1.536 tokens, por lo que la evaluación base de v3 no es comparable.
- Dominio muy restringido: solo 7 tareas de matrix-ODE del entorno EFLA; no hay evidencia de capacidades generales.
- Riesgo de alucinación: no evaluado; el verificador estricto (`rel_err <= 1e-6`) hace que la mayoría de salidas puntúen 0.
- Sesgos conocidos: no documentados.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el artefacto no es apto para producción por su rendimiento nulo.
- Caveat de producción: no usar como componente de sistemas reales; su valor es exclusivamente documental y de auditoría.

## Enlaces

- Hugging Face: https://huggingface.co/sadraetaei/neurips26-rl-env-efla-grpo-qwen3-8b
- Modelo final del proyecto: https://huggingface.co/sadraetaei/neurips26-efla-exact-flow-qwen25-coder14b-grpo
- Dataset del entorno: https://huggingface.co/datasets/sadraetaei/neurips26-rl-env-efla-2512.12602
- Paper EFLA: https://arxiv.org/abs/2512.12602
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
