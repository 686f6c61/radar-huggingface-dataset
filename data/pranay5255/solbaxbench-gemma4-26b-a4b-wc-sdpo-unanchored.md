# pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored

## Resumen

SolBaxBench Gemma 4 26B-A4B WC-SDPO Unanchored es un ajuste fino del modelo multimodal `google/gemma-4-26B-A4B-it` desarrollado por el usuario `pranay5255` en el marco de la competición Halo (`ft-gemma`). Su propósito es especializar el modelo base en la generación y auditoría de contratos inteligentes en Solidity, con énfasis en la detección de vulnerabilidades de seguridad. Se trata de una ablación mecanicista: se entrena exactamente igual que la variante "anchored" del mismo autor, pero con `reference_kl_coef=0.0` en lugar de `0.05`, lo que permite aislar el efecto del anclaje KL de referencia en la destilación offline SDPO.

El modelo parte de un checkpoint intermedio de GRPO (`solbaxbench-gemma4-26b-a4b-grpo-r3`) y aplica una fase de SDPO (Self-Distillation Policy Optimization) con pérdida de Jensen-Shannon sobre 660 filas de feedback auditadas del conjunto White Circle Multi-Set. El resultado es un modelo que mejora notablemente en validación in-distribution (`44,96%` de `sec_pass@1` y `95,04%` de `sec|func`) pero que pierde estabilidad fuera de distribución: cae a `22,92% ± 7,51%` en el conjunto held-out de incidentes reales de mainnet, frente al `28,47% ± 3,18%` de la variante anclada.

Su relevancia es fundamentalmente metodológica: sirve como evidencia empírica de que el anclaje KL de referencia es necesario para preservar la generalización en destilación offline aplicada a dominios de seguridad. No está pensado como modelo de producción, sino como artefacto de investigación reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Gemma 4 con mezcla de expertos (MoE) |
| Parametros totales | 25.805.936.206 (~25,8 B) |
| Parametros activos | ~4 B (indicado por el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite cuantizaciones habituales, pero no se documentan en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (términos de licencia de Google para la familia Gemma) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Gemma 4 26B-A4B, un transformer multimodal con mezcla de expertos de aproximadamente 25,8 mil millones de parámetros totales y unos 4 mil millones activos por token, capaz de procesar entradas de imagen y texto. Sobre esa base, el autor aplica una cadena de post-entrenamiento en dos fases: primero un GRPO de tres rondas con ajuste fino completo (`grpo-r3`), y después una fase de SDPO (destilación de política auto-dirigida) con pérdida de Jensen-Shannon (`sdpg_jsd_beta=0.5`), profesor de referencia, `sft_loss_weight=0.0`, learning rate `1.0e-6`, acumulación de gradiente 8 y una época (20 pasos sobre 4×H200) con 660 filas de feedback auditadas del dataset White Circle Multi-Set.

La innovación metodológica es la ablación del coeficiente de anclaje KL de referencia: se fija `reference_kl_coef=0.0` frente al `0.05` de la variante principal. Todo el pipeline respeta un "firewall de seguridad" estricto: el conjunto held-out de 18 familias de incidentes reales de mainnet (48 tareas) no se toca durante entrenamiento, calibración ni selección de checkpoints; la suite `SecurityProperties.t.sol` nunca se lee, compila ni ejecuta durante el scoring de recompensas GRPO ni en la extracción de feedback SDPO; y `ReferenceSecure.sol` nunca entra en prompts, rollouts ni pistas del profesor.

## Capacidades

- Generación de contratos inteligentes en Solidity (compilación verificada con `solc 0.8.24`).
- Razonamiento y auditoría de seguridad: identificación de vulnerabilidades y propiedades de seguridad en código de contratos.
- Razonamiento multi-paso en modo "thinking off" (la evaluación se realiza con `thinking_off` y plantilla `gemma4-nothink-offline.jinja`).
- Procesamiento multimodal image-text-to-text heredado del modelo base Gemma 4.
- Capacidad conversacional multi-turno (pipeline `conversational`).
- No se documenta soporte explícito de tool calling ni function calling en la model card.
- No se documenta soporte de agentes ni de audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en alineación y destilación offline: el modelo sirve como contrapunto experimental de la variante anclada para medir el impacto del `reference_kl_coef` en la generalización fuera de distribución. Es su uso principal y está explícitamente diseñado para ello.
- Auditoría automatizada de contratos Solidity en entornos controlados: puede generar y revisar código de contratos con foco en propiedades de seguridad, aunque su rendimiento OOD (`22,92%` de `sec_pass@1`) lo hace inadecuado para producción sin supervisión humana.
- Evaluación comparativa de pipelines de RL: permite reproducir la comparación GRPO vs SDPO anclado vs SDPO no anclado sobre el mismo conjunto de 660 filas y el mismo checkpoint de arranque.
- Generación de candidatos de parche en investigación de seguridad: útil para estudiar cómo varía la tasa de compilación (`68,75%` en held-out) según la configuración de entrenamiento.
- Estudio de estabilidad entre semillas: la desviación estándar de `±7,51%` en `sec_pass@1` sobre tres semillas es un dato relevante para investigar varianza en entrenamientos SDPO sin anclaje.
- Docencia y divulgación sobre seguridad de smart contracts: sirve para ilustrar cómo un ajuste fino agresivo mejora métricas in-distribution mientras degrada la robustez ante familias de exploits no vistas.

## Benchmarks y rendimiento

Resultados sobre el conjunto held-out de incidentes reales de mainnet (18 familias / 48 tareas × 3 semillas = 144 muestras, `T=0.6`, `top_p=0.95`, `thinking_off`, `max_tokens=6144`, `solc 0.8.24`):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec\|func (Δ) |
|---|---:|---:|---:|---:|---:|
| Base fijado (`google/gemma-4-26B-A4B-it`) | 37,50% | 19,44% | 13,19% ± 3,18% | — | 67,41% |
| `grpo-r3` | 72,92% | 36,81% | 27,08% ± 2,08% | +13,89 pp | 73,53% (+6,12 pp) |
| **`wc-sdpo-unanchored` (este modelo)** | 68,75% | 32,64% | 22,92% ± 7,51% | +9,72 pp | 69,05% (+1,64 pp) |
| `wc-sdpo-anchored` (principal) | 68,75% | 36,11% | 28,47% ± 3,18% | +15,28 pp (2,16×) | 78,76% (+11,35 pp) |

Resultados sobre el split de validación de 10 familias (43 tareas × 3 semillas = 129 muestras):

| Modelo | compile_rate | func_pass@1 | sec_pass@1 (media ± std) | Δ sec vs base | sec\|func |
|---|---:|---:|---:|---:|---:|
| Base fijado | 30,23% | 20,16% | 18,60% ± 6,15% | — | 91,11% |
| `grpo-r3` | 64,34% | 41,09% | 37,98% ± 2,69% | +19,38 pp | 92,37% |
| **`wc-sdpo-unanchored` (este modelo)** | 65,89% | 47,29% | 44,96% ± 5,85% | +26,36 pp | 95,04% |
| `wc-sdpo-anchored` (principal) | 66,67% | 50,39% | 46,51% ± 2,33% | +27,91 pp | 92,47% |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): en torno a 52 GB para los 25,8 B de parámetros, más overhead de activaciones y caché KV; requiere GPUs de 80 GB o múltiples GPUs.
- Cuantización a 8 bits: aproximadamente 26 GB, viable en una A100 40 GB o H100 40 GB.
- Cuantización a 4 bits: aproximadamente 13-15 GB, viable en RTX 4090 (24 GB) o RTX 3090 (24 GB), aunque el rendimiento puede degradarse.
- GPUs de referencia para entrenamiento: el autor usó 4×H200 para 20 pasos de SDPO.
- Despliegue recomendado por el autor: vLLM con la imagen `public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0` y la plantilla `gemma4-nothink-offline.jinja`.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no documentadas en la model card; la librería declarada es transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | sec_pass@1 (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wc-sdpo-unanchored` (este) | 25,8 B (4 B activos) | no disponible | 22,92% ± 7,51% | Gemma | Hugging Face |
| `wc-sdpo-anchored` (mismo autor) | 25,8 B (4 B activos) | no disponible | 28,47% ± 3,18% | Gemma | Hugging Face |
| `grpo-r3` (mismo autor) | 25,8 B (4 B activos) | no disponible | 27,08% ± 2,08% | Gemma | Hugging Face |
| `google/gemma-4-26B-A4B-it` (base) | 25,8 B (4 B activos) | no disponible | 13,19% ± 3,18% | Gemma | Hugging Face |

No se dispone de información sobre otros modelos especializados en seguridad de smart contracts comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Pérdida de generalización fuera de distribución: cae `5,55 pp` por debajo de la variante anclada en el conjunto held-out de incidentes reales y presenta una varianza entre semillas muy superior (`±7,51%` frente a `±3,18%`).
- No es un modelo de producción: está publicado como ablación de investigación y su uso previsto es el estudio metodológico del anclaje KL, no el despliegue operativo.
- Riesgo de alucinación en código: la tasa de compilación es del `68,75%` en held-out, lo que implica que aproximadamente un tercio de las generaciones no compila.
- Restricciones de licencia: sujeto a los términos de la licencia Gemma de Google, que impone condiciones de uso comercial y de redistribución.
- Idiomas soportados no documentados; la evaluación se limita a código Solidity y prompts en inglés presumiblemente, sin datos explícitos.
- Longitud de contexto no documentada en la model card.
- El entrenamiento se realizó sobre un conjunto relativamente pequeño (660 filas) y una sola época, lo que puede limitar la cobertura de patrones de vulnerabilidad.
- La evaluación se hace con `thinking_off`; el comportamiento con modo thinking activado no está caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-unanchored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante anclada (principal): https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-wc-sdpo-anchored
- Checkpoint GRPO de 3 rondas: https://huggingface.co/pranay5255/solbaxbench-gemma4-26b-a4b-grpo-r3
- Dataset del benchmark: https://huggingface.co/datasets/pranay5255/SolBaxBench
- Dataset de entrenamiento RL: https://huggingface.co/datasets/pranay5255/solbaxbench-rl-training
