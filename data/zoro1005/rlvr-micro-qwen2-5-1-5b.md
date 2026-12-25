# zoro1005/rlvr-micro-qwen2.5-1.5b

## Resumen

`rlvr-micro-qwen2.5-1.5b` es un conjunto de adaptadores LoRA (PEFT) publicados por el usuario zoro1005 sobre el modelo base `Qwen/Qwen2.5-1.5B`, orientados a un estudio empírico reproducible de post-entrenamiento con aprendizaje por refuerzo con recompensa verificable (RLVR). El repositorio compara tres variantes: `m1_sft` (LoRA-SFT de calentamiento), `m3_sft_grpo_stable` (SFT + GRPO estándar) y `m4_sft_dr_grpo_stable` (SFT + Dr. GRPO), entrenadas sobre un benchmark sintético de Countdown con un verificador determinista basado en AST y `Fraction`.

El problema que aborda es medir de forma controlada cuánto mejora el razonamiento de un modelo pequeño mediante RL con recompensas verificables, usando una tarea con cero fugas de datos (4.300 puzles canónicos únicos, con partición ID de 3–4 números y OOD de 5 números). Es relevante porque separa el efecto del SFT del efecto de la etapa RL, con evaluación por `pass@1` y `pass@8` en `test_id` y `test_ood`.

La arquitectura subyacente es el transformer denso de Qwen2.5-1.5B (1.500 millones de parámetros), con adaptadores LoRA de rango 16 que añaden 18.464.768 parámetros entrenables (1,1820 % del total). La longitud de contexto del modelo base es de 32.768 tokens, y la licencia del repositorio es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B) con adaptadores LoRA |
| Parametros totales | 1.500 millones (modelo base) + 18.464.768 entrenables en el adaptador (1,1820 %) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la ficha (32.768 tokens en el modelo base Qwen2.5-1.5B) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base admite cuantización de Transformers) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen2.5-1.5B`, un transformer decoder-only denso. Los adaptadores se aplican a las 7 proyecciones de atención y MLP con configuracion LoRA `r=16`, `lora_alpha=32` y `lora_dropout=0.05`, lo que da 18.464.768 parametros entrenables. El entrenamiento se realizo en `torch.float16` (Tesla T4 nativa) con semilla 42.

El pipeline tiene dos etapas. Primero, `m1_sft` hace un calentamiento SFT de 2 epocas sobre 1.500 trazas. Despues, `m3_sft_grpo_stable` y `m4_sft_dr_grpo_stable` se entrenan sobre el `m1_sft` ya fusionado, con configuracion RL de `G=6`, `ppo_epochs=2`, `clip=0.2`, `kl_beta=0.05`, `lr=5e-6` y 250 pasos. La diferencia entre ambos es el esquema de recompensa normalizada: GRPO estandar frente a Dr. GRPO. La recompensa es binaria y determinista, generada por un verificador AST + `Fraction` sobre puzles de Countdown sinteticos (4.300 puzles unicos; ID de 3–4 numeros, OOD de 5 numeros).

La innovacion metodologica destacable es el diseno de evaluacion libre de fugas y la comparacion controlada de variantes GRPO frente a Dr. GRPO a un solo seed y en una sola familia de modelos.

## Capacidades

- Generacion de texto autoregresiva en ingles via el modelo base Qwen2.5-1.5B.
- Razonamiento paso a paso para tareas de aritmetica combinatoria como Countdown (expresiones que alcanzan un objetivo con numeros dados).
- Capacidad mejorada de `pass@1` en la tarea Countdown ID frente al modelo base (de 0,0 % a 52,3 % en GRPO).
- Generacion con muestreo multiple (`pass@8` con `T=0.8`) para explorar soluciones alternativas.
- Integracion con Hugging Face Transformers + PEFT para carga y fusion de adaptadores.
- Soporte de tool calling y agentes: no documentado en la ficha.
- Capacidades multilingues: no documentado (declarado unicamente ingles).
- Thinking mode, vision o audio: no disponible.

## Casos de uso

- Investigacion reproducible de RLVR: el repositorio y sus adaptadores sirven para replicar experimentos de post-entrenamiento con recompensas verificables en un entorno de un solo GPU T4, comparando SFT, GRPO y Dr. GRPO.
- Estudio de brecha de generalizacion ID/OOD: puede emplearse para analizar como el RL mejora las distribuciones vistas (3–4 numeros) frente a las no vistas (5 numeros) y por que el `pass@8` aun asi progresa mas que el `pass@1`.
- Ajuste de hiperparametros de RL con modelos pequeños: el setup (`G=6`, `kl_beta=0.05`, `lr=5e-6`, 250 pasos) es un punto de partida costo-eficiente para experimentar con recompensas verificables.
- Formacion y docencia: sirve como ejemplo en cursos sobre PEFT, LoRA y algoritmos de policy optimization aplicados a LLMs pequeños.
- Prototipado de verificadores deterministas: el pipeline AST + `Fraction` puede reutilizarse para validar respuestas en otras tareas de matematicas o programacion.
- Baseline para ablaciones: los adaptadores `m1_sft`, `m3` y `m4` actuan como baselines controlados con un unico seed para futuras comparaciones con otros algoritmos (RLOO, PPO, REINFORCE++).

## Benchmarks y rendimiento

| Adaptador | `test_id` greedy `pass@1` | `test_id` `pass@8` | `test_ood` greedy `pass@1` | `test_ood` `pass@8` |
|---|---:|---:|---:|---:|
| `m1_sft` (LoRA-SFT, 2 epocas, 1.500 trazas) | 40,3 % | 73,7 % | 4,3 % | 21,0 % |
| `m3_sft_grpo_stable` (SFT + GRPO estandar) | 52,3 % | 71,0 % | 7,0 % | 22,7 % |
| `m4_sft_dr_grpo_stable` (SFT + Dr. GRPO) | 51,0 % | 72,0 % | 6,7 % | 19,7 % |
| `Qwen/Qwen2.5-1.5B` (base) | 0,0 % | 8,0 % | 0,0 % | 0,7 % |

Condiciones: `n = 300` por split, `n_samples = 8`, temperatura `T = 0.8`, verificador AST + `Fraction` determinista, seed 42.

## Requisitos de hardware

- VRAM estimada: alrededor de 3–4 GB en `float16` para el modelo base (1,5B) mas el adaptador; con cuantizacion de 4 bits puede bajar a ~1–2 GB (depende de la implementacion).
- GPU recomendadas: el autor uso Tesla T4 (16 GB) en `float16`. Caben tambien en RTX 4060/4070/4090, A10, L4, A100 y H100 con holgura.
- Consumer GPU: si, cabe en cualquier GPU >= 8 GB en `float16`; en GPUs < 8 GB conviene cuantizar el modelo base.
- Despliegue: Transformers + PEFT (flujo oficial documentado); tambien es posible exportar el adaptador fusionado para vLLM, llama.cpp, Ollama o TGI, aunque el repo no incluye pesos GGUF.
- Latencia y throughput: no disponibles en la ficha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Countdown ID greedy pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rlvr-micro` sobre Qwen2.5-1.5B (GRPO) | 1,5B + LoRA 18,5M | No disponible | 52,3 % | Apache-2.0 | HF (adaptadores) |
| `Qwen/Qwen2.5-1.5B` base | 1,5B | 32.768 | 0,0 % | Apache-2.0 | HF |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5B | 32.768 | No disponible para esta tarea | Apache-2.0 | HF |
| `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B` | 1,5B | 32.768 | No disponible para esta tarea | MIT | HF |

La comparativa relevante es interna al propio estudio (SFT frente a SFT+GRPO frente a SFT+Dr. GRPO); no se han publicado comparaciones con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Destinado exclusivamente a investigacion reproducible de post-entrenamiento RLVR en modelos pequeños; no es un modelo de chat de proposito general ni debe usarse en matematicas de seguridad critica.
- Evaluado con un unico seed (42), una unica familia de modelos (Qwen2.5-1.5B) y una unica tarea sintetica (Countdown).
- Los adaptadores RL (`m3`, `m4`) fueron entrenados sobre `m1_sft` fusionado; es obligatorio fusionar `m1_sft` primero antes de aplicar el adaptador RL.
- La mejora en `pass@1` en la particion OOD es modesta (4,3 % -> 7,0 %), lo que refleja una fuerte brecha de generalizacion fuera de la distribucion.
- Sesgos conocidos: heredados del modelo base y del dataset sintetico; no documentados en la ficha.
- La salida puede contener alucinaciones en tareas distintas de Countdown.
- Idiomas: solo se declara ingles; el comportamiento en castellano no esta caracterizado.
- Licencia Apache-2.0: uso comercial permitido, pero el modelo no esta validado para produccion.
- Ver `docs/LIMITATIONS.md` del repositorio para caveats completos.

## Enlaces

- Hugging Face: https://huggingface.co/zoro1005/rlvr-micro-qwen2.5-1.5b
- Codigo y notebooks: https://github.com/Amankhan1009/rlvr-micro
- Limitaciones del estudio: https://github.com/Amankhan1009/rlvr-micro/blob/main/docs/LIMITATIONS.md
- Preprint (DOI): https://doi.org/10.5281/zenodo.25612651
- Archivo de codigo y datos (DOI): https://doi.org/10.5281/zenodo.25612204
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
