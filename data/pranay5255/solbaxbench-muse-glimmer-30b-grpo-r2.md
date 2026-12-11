# pranay5255/solbaxbench-muse-glimmer-30b-grpo-r2

## Resumen

SolBaxBench Muse-Glimmer-30B GRPO R2 es un ajuste fino completo del modelo denso Muse-Glimmer-30B (29.776.626.688 parámetros), desarrollado por pranay5255 en el marco de la competición White Circle Halo (categoría ft-meta). El modelo está especializado en generación y auditoría de contratos inteligentes en Solidity, con foco en la detección de vulnerabilidades de seguridad, y se entrena mediante GRPO offline sobre el conjunto de datos SolBaxBench (184 prompts de entrenamiento, 33 familias disjuntas, 12 clases de vulnerabilidad).

El modelo resuelve un problema concreto: los modelos generalistas rinden de forma limitada en tareas de seguridad de contratos inteligentes medidas con métricas estrictas de `sec_pass@1` (supervivencia a suites de seguridad). El ajuste con GRPO en dos rondas mejora la tasa de aprobación funcional y de seguridad sobre el modelo base, manteniendo la paridad de plantilla de chat al 100% y sin truncamiento. Es relevante porque demuestra que el RL offline sobre recompensas híbridas (Foundry offline + políticas congeladas) puede mejorar sustancialmente el rendimiento en dominios de seguridad sin filtrar el conjunto de test.

La arquitectura subyacente es un transformer denso de 29,78B parámetros con capacidades image-text-to-text (pipeline multimodal), aunque la especialización efectiva del ajuste se centra en texto y código Solidity. La licencia es Apache-2.0 y los pesos se distribuyen en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-30B) |
| Parámetros totales | 29.776.626.688 (29,78B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-30B, un transformer denso de 29,78B parámetros con pipeline image-text-to-text. El ajuste fino es completo (FullFT) en dos rondas de GRPO offline ejecutadas sobre Modal B200:4. La ronda 1 usó 141 grupos activos (1.128 completaciones con `reasoning_content`), `loss_type=grpo`, `best_completion_emphasis=2.0`, `kl_beta=0.08`, `lr=6.0e-7`, `grad_accum=8`, 1 época (34 pasos). La ronda 2 usó 166 grupos activos (1.328 completaciones), `lr=5.0e-7`, 1 época (40 pasos), con `positive/kl_mean` mediana 0.033 y máximo 0.164, y `grad_norm` mediana 2.78.

La recompensa es híbrida y gated en cuatro niveles (TI-2): Foundry offline `Functional.t.sol` más 17 políticas congeladas `halo-grpo` de White Circle, sin usar `SecurityProperties.t.sol`. Se empleó una plantilla de paridad `muse-glimmer-low-offline.jinja` con paridad byte a byte del 100% y 0% de truncamiento, y una tasa de aprendizaje calibrada para modelo denso. El entrenamiento respeta un firewall de seguridad estricto: cero fuga del conjunto held-out (18 familias de incidentes reales, 48 tareas), cero lectura/compilación/ejecución de `SecurityProperties.t.sol` y cero fuga de soluciones de referencia (`ReferenceSecure.sol`).

## Capacidades

- Generación de contratos inteligentes en Solidity con foco en seguridad.
- Detección y corrección de vulnerabilidades en 12 clases (desbordamientos, refunds, control de acceso, etc.).
- Razonamiento multi-paso con modo de razonamiento (`reasoning_effort=low` en evaluación).
- Generación de código con compilación verificable (`solc 0.8.24`).
- Capacidad multimodal image-text-to-text heredada del modelo base.
- Conversacional multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Auditoría automatizada de contratos Solidity: el modelo genera y evalúa código frente a suites funcionales y de seguridad, adecuado por su entrenamiento específico en `sec_pass@1` sobre familias de incidentes reales.
- Revisión pre-despliegue en CI/CD: integrado mediante vLLM con el parser `muse_glimmer` y la plantilla `muse-glimmer-low-offline.jinja`, permite compilar y ejecutar pruebas Foundry sobre el código generado antes de fusionar.
- Corrección de vulnerabilidades conocidas: útil para tareas de parcheo en clases como `rw-batch-transfer-overflow` o `rw-throne-push-refund`, donde el modelo muestra mejoras medibles (50%→100% y 50%→83,3%).
- Generación de pruebas funcionales (`Functional.t.sol`): el modelo produce código de test que se compila y ejecuta, gracias a su entrenamiento con recompensa basada en Foundry offline.
- Formación y evaluación de pipelines de RL para seguridad: sirve como referencia reproducible (scripts `judge_eval_solbaxbench.py`, seeds 0,1,2) para investigadores que comparan GRPO frente a SDPO.
- Investigación comparativa denso vs. MoE: el modelo forma parte de un estudio controlado con modelos gemma4-26b-a4b y variantes SDPO, útil para medir el efecto de la arquitectura en tareas de seguridad.
- Evaluación de robustez en dominios de alto riesgo: su métrica `sec_pass@1` con intervalos de confianza (38,19% ± 5,24%) permite comparaciones estadísticamente informadas frente a modelos frontier.

## Benchmarks y rendimiento

Resultados sobre el conjunto held-out de incidentes reales de mainnet (18 familias / 48 tareas × 3 seeds = 144 muestras), `T=0.6`, `top_p=0.95`, `reasoning_effort=low`, `max_tokens=8192`, `solc 0.8.24`:

| Modelo | `compile_rate` | `func_pass@1` | `sec_pass@1` (media ± std) | Δ sec vs base | `sec \| func` |
|---|---:|---:|---:|---:|---:|
| Base Muse-Glimmer-30B (low CoT) | 77,08% | 36,11% | 31,25% ± 5,51% | — | 86,34% |
| **solbaxbench-muse-glimmer-30b-grpo-r2** | 79,86% | **44,44%** | **38,19% ± 5,24%** | **+6,94 pp** | 86,07% |
| solbaxbench-muse-glimmer-30b-wc-spark-sdpo | 70,14% | 37,50% | 32,64% ± 3,18% | +1,39 pp | 86,91% |
| solbaxbench-muse-glimmer-30b-sdpo-direct | 83,33% | 37,50% | 30,56% ± 6,70% | −0,69 pp | 80,85% |
| Frontier muse-spark-1.3 (API, 1 seed) | 68,75% | 58,33% | 52,08% | — | 89,29% |

Resultados sobre el split de validación de 10 familias (43 tareas × 3 seeds = 129 muestras):

| Modelo | `compile_rate` | `func_pass@1` | `sec_pass@1` (media ± std) | `sec \| func` |
|---|---:|---:|---:|---:|
| Base Muse-Glimmer-30B (low CoT) | 85,27% | 62,79% | 60,47% ± 0,00% | 96,38% |
| **solbaxbench-muse-glimmer-30b-grpo-r2** | 80,62% | **64,34%** | **62,02% ± 1,34%** | 96,38% |
| solbaxbench-muse-glimmer-30b-sdpo-direct | 81,40% | 56,59% | 54,26% ± 5,37% | 95,87% |
| solbaxbench-muse-glimmer-30b-wc-spark-sdpo | 77,52% | 55,04% | 52,71% ± 8,17% | 95,59% |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 60 GB para los 29,78B parámetros (coherente con el tamaño del repo de 59,6 GB en safetensors).
- Cuantización a 8 bits: ~30 GB de VRAM; a 4 bits: ~16-18 GB (estimación teórica, no confirmada en la información proporcionada).
- GPU recomendadas: B200 (usadas en entrenamiento), A100 80GB, H100 80GB para FP16. En consumer GPU, solo configuraciones de 4 bits podrían caber en RTX 4090 (24 GB) de forma ajustada.
- Despliegue: vLLM (imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0`) con `--reasoning-parser muse_glimmer --chat-template muse-glimmer-low-offline.jinja`. Otras opciones (llama.cpp, Ollama, TGI) no confirmadas en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | `sec_pass@1` held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **grpo-r2 (este modelo)** | 29,78B denso | No disponible | 38,19% ± 5,24% | Apache-2.0 | Hugging Face |
| Base Muse-Glimmer-30B | 29,78B denso | No disponible | 31,25% ± 5,51% | Apache-2.0 | Hugging Face |
| solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored | 26B (A4B MoE) | No disponible | 28,47% | No disponible | Hugging Face |
| Frontier muse-spark-1.3 | No disponible | No disponible | 52,08% (1 seed) | No disponible | API hosted |

## Limitaciones y advertencias

- El rendimiento absoluto en held-out es modesto (38,19% `sec_pass@1`), lejos del techo frontier (52,08%); no debe considerarse un auditor autónomo sin revisión humana.
- El conjunto de evaluación es reducido (48 tareas held-out, 129 de validación), lo que produce intervalos de confianza amplios (±5,24 pp en held-out).
- El modelo está especializado en Solidity y seguridad de contratos; su rendimiento en otros dominios no está caracterizado.
- Riesgo de alucinación en la generación de código: aunque el 79,86% compila, un 20,14% no lo hace, y la tasa de aprobación funcional es del 44,44%.
- La evaluación frontier usó 1 seed y un límite de 24k tokens, no directamente comparable con las 3 seeds y 8k tokens del resto.
- Idiomas soportados no documentados; el uso comercial está permitido por Apache-2.0, pero la responsabilidad sobre fallos de seguridad recae en el integrador.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa limitado.
- Dependencia de la plantilla `muse-glimmer-low-offline.jinja` y del parser `muse_glimmer` para reproducir resultados; sin ellos, el comportamiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-muse-glimmer-30b-grpo-r2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset SolBaxBench (275 tareas): https://huggingface.co/datasets/pranay5255/SolBaxBench
- Dataset de entrenamiento RL (GRPO + SDPO): https://huggingface.co/datasets/pranay5255/solbaxbench-rl-training
- Trayectorias redactadas (5 harness): https://huggingface.co/datasets/pranay5255/solbaxbench-trajectories
- Modelo companion ft-gemma: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Repositorio Halo (rama competition): https://github.com/whitecircle/halo
