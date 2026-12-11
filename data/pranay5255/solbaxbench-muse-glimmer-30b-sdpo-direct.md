# pranay5255/solbaxbench-muse-glimmer-30b-sdpo-direct

## Resumen

SolBaxBench Muse-Glimmer-30B — Direct Anchored WC+Spark SDPO es un ajuste fino completo del modelo base `meta-models/Muse-Glimmer-30B` (29,78B parámetros densos, licencia Apache-2.0) orientado a la generación y corrección de contratos inteligentes en Solidity con énfasis en seguridad. Lo desarrolla el equipo liderado por `@pranay5255` en el marco de la White Circle Halo Competition (categoría `ft-meta`) y se publica como una ablación reproducible del estudio Dense vs. MoE de SolBaxBench.

El modelo se entrena directamente sobre rollouts del modelo base (`G=8`) aplicando una variante de destilación auto-dirigida (SDPO) anclada a la referencia, sin pasar por una fase previa de GRPO. La innovación metodológica es el uso de `sft_loss_weight=0.0`, pérdida Jensen-Shannon entre alumno y profesor de referencia (`reference_kl_coef=0.05`) y críticas quirúrgicas generadas por `muse-spark-1.3`, todo ello sobre 637 filas auditadas por tokens que combinan diagnósticos `Functional.t.sol` de Foundry, idiomas de remediación multi-conjunto de White Circle y pares verificados.

Su relevancia actual es doble: por un lado, alcanza la tasa de compilación retenida más alta de la familia (`83,33%` sobre el conjunto de incidentes reales de mainnet), y por otro, documenta un fenómeno de "Hindsight-Reasoning Mismatch" en tokens de razonamiento `to=self` (`30,56%` en held-out) que duplica la pérdida SFT (`0,114 → 0,222`) y degrada la precisión de seguridad frente al modelo base (`-0,69 pp`). Es, por tanto, un artefacto de investigación tanto como un modelo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de `meta-models/Muse-Glimmer-30B`), multimodal image-text-to-text |
| Parametros totales | 29.776.626.688 (29,78B, denso) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (`max_length` de entrenamiento: 10.240 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`); tamano del repo 59,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `Muse-Glimmer-30B`: un transformer denso de 29,78B parámetros con capacidad multimodal image-text-to-text (pipeline declarado en Hugging Face). El ajuste fino es completo (no LoRA) y se realizó sobre 637 filas auditadas por tokens que cubren 184 tareas de entrenamiento, con `max_length=10240`, en hardware `B200:8` (y `B200:4` en algunas fases) usando el framework Halo (rama `competition`) sobre Modal.

La innovación técnica central es el esquema SDPO (Self-Distillation Policy Optimization) "directo y anclado": se parte de rollouts del modelo base con `G=8`, se usa como profesor la propia referencia (`sdpg_teacher_source='reference'`) y se optimiza una pérdida Jensen-Shannon (`sdpg_jsd_beta=0.5`) con `reference_kl_coef=0.05`, `sft_loss_weight=0.0`, `lr=1.0e-6`, `grad_accum=4` y una sola época (19 pasos). No hay fase GRPO previa, a diferencia del modelo companion `grpo-r2`. El corpus combina diagnósticos de Foundry (`Functional.t.sol`), idioms de remediación multi-conjunto de White Circle y críticas quirúrgicas/peers verificados generados por `muse-spark-1.3`. Se respetó estrictamente el "Security Firewall" de SolBaxBench: cero filtración del split `test` (18 familias de incidentes reales / 48 tareas), de `SecurityProperties.t.sol` ni de `ReferenceSecure.sol` en prompts, rollouts o pistas del profesor.

## Capacidades

- Generación de contratos inteligentes en Solidity (objetivo declarado del ajuste, con `solc 0.8.24` como compilador de referencia).
- Razonamiento sobre seguridad de contratos: identificación y remediación de vulnerabilidades siguiendo idioms de White Circle.
- Reparación de código a partir de diagnósticos de compilación y tests de Foundry (`Functional.t.sol`).
- Capacidad multimodal image-text-to-text heredada del modelo base (pipeline declarado en la model card).
- Modo de razonamiento con etiquetas think y `reasoning_effort` configurable (`low` en la evaluación publicada).
- Conversacional multi-turno (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoría asistida de contratos Solidity: el modelo puede recibir el código de un contrato y generar diagnósticos de seguridad al estilo de `Functional.t.sol`, aprovechando su entrenamiento específico en idioms de remediación de White Circle y su tasa de compilación retenida del `83,33%`.
- Reparación automática de contratos que no compilan: dado un error de `solc 0.8.24`, el modelo genera parches y recompila; su alta `compile_rate` lo hace adecuado como primer paso en un pipeline de CI que bloquee merges con contratos no compilables.
- Generación de tests de seguridad: puede producir suites de propiedades al estilo de `SecurityProperties.t.sol` (aunque el modelo nunca vio el original durante el entrenamiento), útiles como borrador para revisión humana.
- Investigación en alineación y destilación: sirve como artefacto reproducible para estudiar el "Hindsight-Reasoning Mismatch" en tokens `to=self` y comparar SDPO directo frente a GRPO+SDPO en tareas de código con verificación formal.
- Evaluación comparativa Dense vs. MoE: al ser un denso de 29,78B, permite contrastar con el companion `gemma4-26b-a4b` (MoE) en las mismas tareas de SolBaxBench, aislando el efecto de la arquitectura.
- Educación y formación en seguridad de smart contracts: el modelo puede explicar por qué un patrón es vulnerable y proponer la remediación concreta, con la salvedad de que su `sec_pass@1` es inferior al del base y requiere supervisión.
- Prototipado rápido de contratos con requisitos de seguridad: útil en fases tempranas donde se prioriza que el código compile y sea revisable, no que pase auditoría automática.

## Benchmarks y rendimiento

Resultados publicados en la model card (3 semillas, `T=0.6`, `top_p=0.95`, `reasoning_effort=low`, `max_tokens=8192`, `solc 0.8.24`).

Conjunto held-out de incidentes reales de mainnet (18 familias / 48 tareas × 3 semillas = 144 muestras):

| Modelo | `compile_rate` | `func_pass@1` | `sec_pass@1` (media ± std) | `Δ sec` vs base | `sec \| func` |
|---|---:|---:|---:|---:|---:|
| Base `Muse-Glimmer-30B` (`low` CoT) | 77,08% | 36,11% | 31,25% ± 5,51% | — | 86,34% |
| `solbaxbench-muse-glimmer-30b-grpo-r2` | 79,86% | 44,44% | 38,19% ± 5,24% | +6,94 pp | 86,07% |
| `solbaxbench-muse-glimmer-30b-wc-spark-sdpo` | 70,14% | 37,50% | 32,64% ± 3,18% | +1,39 pp | 86,91% |
| **`solbaxbench-muse-glimmer-30b-sdpo-direct`** | **83,33%** | 37,50% | 30,56% ± 6,70% | -0,69 pp | 80,85% |
| `muse-spark-1.3` (API, 1 semilla, 24k) | 68,75% | 58,33% | 52,08% | — | 89,29% |

Split de validación de 10 familias (43 tareas × 3 semillas = 129 muestras):

| Modelo | `compile_rate` | `func_pass@1` | `sec_pass@1` (media ± std) | `sec \| func` |
|---|---:|---:|---:|---:|
| Base `Muse-Glimmer-30B` (`low` CoT) | 85,27% | 62,79% | 60,47% ± 0,00% | 96,38% |
| `solbaxbench-muse-glimmer-30b-grpo-r2` | 80,62% | 64,34% | 62,02% ± 1,34% | 96,38% |
| **`solbaxbench-muse-glimmer-30b-sdpo-direct`** | 81,40% | 56,59% | 54,26% ± 5,37% | 95,87% |
| `solbaxbench-muse-glimmer-30b-wc-spark-sdpo` | 77,52% | 55,04% | 52,71% ± 8,17% | 95,59% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamaño (29,78B denso), en FP16 requiere en torno a 60 GB de pesos, y en cuantizaciones de 8 bits / 4 bits bajaría a ~30 GB / ~16 GB, aunque el autor no publica cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en `B200:8` / `B200:4`; para inferencia se sugiere hardware de clase A100 80 GB, H100 80 GB o B200 para FP16 sin cuantizar.
- Cabe en GPU consumer: no de forma nativa en FP16; requeriría cuantización agresiva (4 bits) en GPUs de 24 GB como la RTX 4090, sin datos publicados de calidad tras cuantizar.
- Opciones de despliegue: vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` y los flags `--reasoning-parser muse_glimmer --chat-template muse-glimmer-low-offline.jinja` (plantilla incluida en el repo). Otras opciones como llama.cpp, Ollama o TGI no están documentadas en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `sec_pass@1` held-out | `compile_rate` held-out | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| **sdpo-direct (este modelo)** | 29,78B denso | no disponible | 30,56% | 83,33% | Apache-2.0 | Hugging Face |
| `grpo-r2` (misma familia) | 29,78B denso | no disponible | 38,19% | 79,86% | Apache-2.0 | Hugging Face |
| `wc-spark-sdpo` (misma familia) | 29,78B denso | no disponible | 32,64% | 70,14% | Apache-2.0 | Hugging Face |
| Base `Muse-Glimmer-30B` | 29,78B denso | no disponible | 31,25% | 77,08% | Apache-2.0 | Hugging Face |
| `muse-spark-1.3` (API) | no disponible | 24k (cap de evaluación) | 52,08% | 68,75% | no disponible | API hosted |

Frente a los modelos de la misma familia, `sdpo-direct` destaca en compilación (`83,33%`, el mejor de todos) pero queda por debajo del base y de `grpo-r2` en seguridad (`-0,69 pp` y `-7,63 pp` respectivamente). El techo lo marca `muse-spark-1.3` vía API, con `52,08%` en `sec_pass@1`.

## Limitaciones y advertencias

- Degradación de seguridad frente al base: `sec_pass@1` cae `0,69 pp` en held-out y `6,21 pp` en validación; el modelo compila mejor pero es menos seguro.
- "Hindsight-Reasoning Mismatch": la destilación de turno completo duplica la pérdida SFT (`0,114 → 0,222`) en tokens de razonamiento `to=self` y produce un `30,56%` de desajuste en held-out, lo que indica que el modelo puede generar cadenas de razonamiento inconsistentes con la respuesta final.
- `sec | func` cae al `80,85%` en held-out (frente al `86,34%` del base), señal de que la seguridad condicionada a pasar tests funcionales es peor.
- Riesgo de alucinación en diagnósticos de seguridad: el modelo puede inventar vulnerabilidades o dar por seguros contratos que no lo son; no debe usarse como única línea de defensa.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada; el entrenamiento está centrado en inglés técnico de Solidity y Foundry.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los datasets asociados deben verificarse por separado; el modelo se publica como artefacto de investigación con 0 descargas y 0 likes en el momento de la ficha.
- Contexto de entrenamiento limitado a 10.240 tokens: contratos o trazas de error más largas pueden degradar el rendimiento.
- Requiere la plantilla de chat y el parser de razonamiento específicos (`muse_glimmer`); un despliegue con plantilla genérica puede alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-muse-glimmer-30b-sdpo-direct
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de benchmark: https://huggingface.co/datasets/pranay5255/SolBaxBench
- Dataset de entrenamiento RL: https://huggingface.co/datasets/pranay5255/solbaxbench-rl-training
- Trayectorias redactadas: https://huggingface.co/datasets/pranay5255/solbaxbench-trajectories
- Modelo companion (Gemma 4 MoE): https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Framework Halo: https://github.com/whitecircle/halo
