# StenRuediger/qwen3-8b-german-law-halo-grpo

## Resumen

`qwen3-8b-german-law-halo-grpo` es un adaptador LoRA de atencion (r=32, alpha=64) sobre el modelo instructivo `Qwen/Qwen3-8B` en modo thinking, especializado en analisis de casos juridicos alemanes en estilo *Gutachtenstil* (civil y penal). Lo desarrolla StenRuediger (@sr-networks) como participacion en la competicion White Circle Halo (track `ft-hf`).

El adaptador se post-entrena con `OfflineGRPOTrainer` de Halo mediante un esquema iterativo de dos pasadas con refresco periodico de rollouts (`std_2x2_iterative`, 9 epocas, 5 lotes de rollout, 3.600 rollouts totales) sobre 120 tareas sinteticas de analisis juridico. El objetivo declarado es superar a `Qwen3-32B` en esta tarea especifica con un modelo de 8B parametros.

Su relevancia radica en demostrar que un ajuste fino ligero (solo proyecciones de atencion, ~0,1 GB de pesos) con GRPO offline puede mejorar sustancialmente el rendimiento en un dominio vertical muy tecnico, con una evaluacion held-out de 40 casos disjuntos y un juez LLM como evaluador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA en proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) |
| Parametros totales | 8B (modelo base) + adaptador LoRA r=32, alpha=64 (tamano de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | aleman (`de`) como idioma objetivo del ajuste; el base Qwen3-8B es multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-8B` en su revision `b968826d9c46dd6066d109eabc6255188de91218`, con `enable_thinking=True`. El LoRA cubre exclusivamente las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) con rango 32, alpha 64 y dropout 0,05.

El entrenamiento usa Halo 1.3.0 (`OfflineGRPOTrainer`) con objetivo `reinforce`, `loss_type=dr_grpo`, `advantage_method=z_norm`, `kl_beta=0.005` y `min_log_prob=-3.0`. Optimizador con `lr=6e-5`, decaimiento `0.90^epoch`, `warmup_ratio=0.1`, `max_grad_norm=0.5` y tamano de batch efectivo 24. El esquema `std_2x2_iterative` ejecuta 9 epocas repartidas en 5 lotes de rollout con refresco periodico, acumulando 3.600 rollouts sobre 120 casos sinteticos de analisis juridico aleman (dataset `german-law-rubric-grpo-train-120`). La evaluacion se realiza sobre 40 casos disjuntos (`german-law-rubric-grpo-eval-40`).

## Capacidades

- Generacion de texto y razonamiento juridico en aleman, orientado al estilo *Gutachtenstil* (analisis de casos de derecho civil y penal).
- Modo thinking heredado de Qwen3-8B (`enable_thinking=True`), con etiquetas think.
- Razonamiento multi-paso aplicado a la estructura de dictamen juridico (subsunción, premisas, conclusion).
- Generacion de texto en otros idiomas segun las capacidades del modelo base, aunque el ajuste esta orientado al aleman.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion proporcionada.

## Casos de uso

- Formacion juridica automatizada: generacion de dictamenes modelo en *Gutachtenstil* para estudiantes de derecho aleman, con estructura de subsuncion completa y citas normativas, aprovechando el ajuste especifico sobre 120 casos sinteticos.
- Evaluacion y correccion de ejercicios: el adaptador puede servir como referencia para comparar respuestas de alumnos o modelos en tareas de analisis de casos, dado el esquema de rubrica usado en el entrenamiento.
- Investigacion en RL para dominios verticales: reproduccion del pipeline `std_2x2_iterative` con Halo para estudiar el efecto de GRPO offline en tareas de razonamiento estructurado.
- Prototipado de asistentes juridicos internos: generacion de borradores de analisis para revision humana en despachos, con la advertencia de que no sustituye asesoramiento legal.
- Benchmarking de modelos legales: uso como referencia de comparacion frente a Qwen3-32B, Qwen3-14B y Qwen3-30B-A3B en tareas de derecho aleman.
- Generacion de datos sinteticos: produccion de analisis de casos etiquetados para ampliar datasets de entrenamiento juridico, partiendo del estilo y rubrica del adaptador.

## Benchmarks y rendimiento

Evaluacion held-out con N=120 (40 casos disjuntos x 3 muestras), juez `meta/muse-spark-1.3-contributor` (`reasoning_effort=low`, `holistic_weight=0.0`, `max_tokens=6144`, `temp=0.6`, `top_p=0.95`, `seed=42`):

| Modelo | Rubric Reward (N=120) | Items superados | Palabras medias | t pareada vs base (n=40) |
|---|---:|---:|---:|---:|
| `Qwen/Qwen3-8B` original | 0,1556 | 19,1 % | 658 | — |
| `qwen/qwen3-30b-a3b` (ref) | 0,1973 | 23,7 % | 633 | — |
| `qwen/qwen3-32b` (ref) | 0,2150 | 25,3 % | 613 | — |
| `standard` 1-pass on-policy ep4 (3.600 rollouts) | 0,2170 | 25,3 % | 635 | +2,61 |
| `qwen/qwen3-14b` (ref) | 0,2267 | 26,5 % | 654 | — |
| `off_policy` ep4 (720 rollouts) | 0,2300 | 26,0 % | 655 | +3,81 |
| **Este adaptador (`std_2x2_iterative` ep8, 3.600 rollouts)** | **0,2722** | **31,2 %** | **635** | **+5,19 (31W/1T/8L)** |
| `thinkingmachines/inkling-2-mini` (no-think, ref) | 0,2987 | 33,4 % | 1010 | — |

El autor advierte que los resultados describen 40 ejercicios sinteticos bajo un unico juez y no establecen fiabilidad en casos nuevos ni idoneidad para asesoramiento legal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el base Qwen3-8B en bf16 se requieren aproximadamente 16 GB, y en cuantizacion de 4 bits alrededor de 5-6 GB (estimacion estandar para un modelo de 8B, no confirmada en la model card).
- GPU recomendadas: no especificadas en la informacion proporcionada. El entrenamiento se ejecuto en un entorno Halo 1.3.0 Hopper (GPU Hopper, p. ej. H100).
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en bf16 (RTX 4090, RTX 4080) o en 8 GB con cuantizacion de 4 bits, segun el modelo base.
- Opciones de despliegue: carga via `peft` + `transformers` (codigo de ejemplo incluido en la model card). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rubric Reward (N=120) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador sobre Qwen3-8B | 8B + LoRA | no disponible | 0,2722 | apache-2.0 | Hugging Face (PEFT) |
| Qwen/Qwen3-8B original | 8B | no disponible | 0,1556 | apache-2.0 | Hugging Face |
| Qwen3-14B | 14B | no disponible | 0,2267 | apache-2.0 | Hugging Face |
| Qwen3-32B | 32B | no disponible | 0,2150 | apache-2.0 | Hugging Face |
| Qwen3-30B-A3B (MoE) | 30B totales | no disponible | 0,1973 | apache-2.0 | Hugging Face |
| thinkingmachines/inkling-2-mini (no-think) | no disponible | no disponible | 0,2987 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Evaluacion limitada a 40 casos sinteticos y un unico juez LLM; el autor explicita que no demuestra fiabilidad en casos nuevos.
- No apto para asesoramiento legal real: los resultados no establecen idoneidad profesional.
- Riesgo de alucinacion en citas normativas y jurisprudencia, inherente a modelos de lenguaje sin base de conocimiento verificada.
- El ajuste esta orientado exclusivamente al aleman juridico; el rendimiento en otros dominios o idiomas puede degradarse respecto al base.
- La evaluacion se hizo con un esquema de rubrica concreto; el rendimiento puede variar con otros criterios de evaluacion.
- El adaptador requiere cargar el modelo base Qwen3-8B en la revision especificada (`b968826d9c46dd6066d109eabc6255188de91218`) para reproducir resultados.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse tambien la licencia del modelo base Qwen3-8B.
- El repositorio tiene 45 descargas y 0 likes; es un artefacto de competicion sin validacion externa extendida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StenRuediger/qwen3-8b-german-law-halo-grpo
- Writeup completo (Space): https://huggingface.co/spaces/StenRuediger/qwen3-8b-german-law-halo-grpo
- Dataset de entrenamiento (120 casos): https://huggingface.co/datasets/StenRuediger/german-law-rubric-grpo-train-120
- Dataset de evaluacion held-out (40 casos): https://huggingface.co/datasets/StenRuediger/german-law-rubric-grpo-eval-40
- Codigo (fork de Halo): https://github.com/sr-networks/halo/tree/work
- Receta de entrenamiento: https://github.com/sr-networks/halo/blob/work/examples/grpo/offline/qwen3/offline-grpo-qwen3-8b-legal-hybrid.yaml
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
