# queelius/muse-glimmer-30b-self-rpsdg-grpo

## Resumen

Muse-Glimmer-30B Self-RPSDG + Lexicographic Offline GRPO es un ajuste fino (post-entrenamiento) del modelo base `meta-models/Muse-Glimmer-30B`, publicado por el usuario `queelius` en Hugging Face. El modelo se ha entrenado en el marco WhiteCircle Halo para la competición WhiteCircle Halo (pista `ft-meta`), combinando una etapa de SFT mediante Self-RPSDG (destilación automática inversa del propio modelo) con una etapa de GRPO offline con ventana lexicográfica de 3.072 tokens. El checkpoint publicado se denomina internamente "Arm 3c Champion".

El modelo tiene 29.776.626.688 parámetros (aproximadamente 29,8 mil millones) en precisión bf16, con un repositorio de 121,4 GB que incluye el checkpoint fusionado completo más tres adaptadores LoRA (SFT, GRPO de 1.600 tokens y GRPO de 3.072 tokens). La arquitectura subyacente es `MuseGlimmerForConditionalGeneration`, un modelo multimodal de tipo image-text-to-text orientado a razonamiento simbólico (cálculo simbólico y razonamiento abductivo) y a la verificación de circuitos lógicos.

Su relevancia radica en que demuestra que el ajuste fino auto-destilado más GRPO offline puede mejorar sustancialmente el razonamiento verificable (certificados estrictos, pares contrafactuales, tripletas) frente al modelo base, con una reducción notable de los tokens de salida necesarios. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `MuseGlimmerForConditionalGeneration` (image-text-to-text); detalles internos de capas y atención no disponibles |
| Parametros totales | 29.776.626.688 (≈29,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--max-model-len 8192` |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado bf16 + adaptadores LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-30B` (revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`) y se post-entrena en dos etapas dentro del marco WhiteCircle Halo. La primera etapa es un SFT con Self-RPSDG (Reverse-Process Self-Distillation via Generation), un adaptador LoRA de rango 64 y alpha 128 aplicado únicamente a la torre de texto, sin profesor de dominio externo; el replay general incluye 499 turnos de UltraChat generados originalmente con ChatGPT/GPT-3.5-Turbo. La segunda etapa es un GRPO offline con ventana lexicográfica de 3.072 tokens (`loss_type: dapo`, `kl_beta: 0.04`), entrenado sobre el modelo fusionado de la etapa anterior y fusionado posteriormente shard a shard en CPU mediante `merge_peft_adapters.py --streaming`.

El entrenamiento se realizó en Modal con 1×H200, usando SDPA, batch efectivo de 32 y `max_grad` (truncado en la model card). El dataset de entrenamiento es `queelius/self-rpsdg-muse-glimmer-30b` (Apache-2.0; configuraciones `sft_arm2_v3` y `grpo_arm3c_lex3072`). La innovación principal es la combinación de auto-destilación sin profesor externo con GRPO offline y una ventana de contexto de recompensa lexicográfica que prioriza la verificación estricta (certificados) sobre la mera corrección del veredicto, reduciendo además la longitud media de salida (972 tokens frente a 2.193 del base en `circuits_test` a 4.096 tokens).

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline declarado `image-text-to-text`).
- Cálculo simbólico: evaluación de integrales fuera de distribución (`ood_integrals`) y problemas de competición (`ood_competition`).
- Razonamiento abductivo y verificación de circuitos lógicos: veredictos, certificados estrictos, pares contrafactuales (CF-Pair) y tripletas estrictas.
- Modo de razonamiento configurable mediante `reasoning_effort` (el ejemplo usa `"medium"`) y plantilla de chat específica `muse-glimmer-reasoning-effort.jinja`.
- Soporte de evaluación determinista con `rpsdg.eval` (semillas 42, 137, 2026), sin tokens de API ni `HF_TOKEN`.
- Capacidades multilingües: no disponibles (los idiomas no se declaran en la model card).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modelo está orientado a razonamiento de un solo turno con verificación.

## Casos de uso

- Verificación de circuitos lógicos en EDA: el modelo puede emitir veredictos y certificados estrictos sobre circuitos de test y extrapolación, útil en pipelines de validación formal donde se requiere justificación verificable y no solo una respuesta binaria.
- Cálculo simbólico asistido: resolución de integrales y problemas de competición con razonamiento de esfuerzo medio, adecuado para asistentes de matemáticas que necesitan equilibrio entre precisión y coste de tokens.
- Evaluación de modelos de razonamiento: el checkpoint y los adaptadores permiten reproducir experimentos de GRPO offline y Self-RPSDG con `rpsdg.eval`, sirviendo como referencia para investigación en post-entrenamiento.
- Generación de certificados con presupuesto de tokens ajustado: gracias a su menor longitud media de salida (972 tokens frente a 2.193 del base), encaja en entornos con límites estrictos de latencia o coste por consulta.
- Investigación en destilación auto-generada: los adaptadores LoRA publicados (SFT y GRPO) permiten estudiar el efecto de cada etapa por separado sobre el rendimiento en dominios simbólicos.
- Despliegue como servicio OpenAI-compatible: el ejemplo con vLLM (`--enable-prefix-caching`, parser `muse_glimmer`) permite integrarlo en aplicaciones que ya consumen la API `/v1`.
- Razonamiento abductivo en diagnóstico: dado el énfasis del modelo en hipótesis y verificación, puede emplearse en tareas de diagnóstico donde se requiere justificar la causa probable con evidencia verificable.

## Benchmarks y rendimiento

Resultados declarados por el autor (media ± desviación de 3 semillas: 42, 137, 2026; `reasoning_effort = "medium"`, `max_tokens = 1600`):

| Arm | `ood_integrals` (142) | `ood_competition` (37) | `circuits_test` Verdict | `circuits_test` Strict Cert | `circuits_test` CF-Pair | `circuits_test` Triplet Strict | `circuits_extrap` Verdict | `circuits_extrap` Strict Cert | `general_sanity_150` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Arm 0 Base | 68,54% ± 0,40% | 62,16% ± 2,70% | 21,33% ± 2,40% | 0,89% ± 0,77% | 8,67% ± 5,03% | 0,00% ± 0,00% | 6,30% ± 2,31% | 0,00% ± 0,00% | 97,33% |
| Arm 1 Pure Offline GRPO | 70,42% ± 1,86% | 66,67% ± 4,13% | 56,00% ± 5,03% | 14,00% ± 2,00% | 42,67% ± 4,16% | 0,67% ± 1,15% | 12,22% ± 0,00% | 0,00% ± 0,00% | 98,67% |
| Arm 2 v3 Self-RPSDG SFT | 73,47% ± 1,07% | 66,67% ± 1,56% | 66,67% ± 4,00% | 41,33% ± 4,16% | 60,67% ± 5,77% | 25,33% ± 2,31% | 34,81% ± 2,80% | 13,70% ± 1,70% | 95,33% |
| Arm 3b GRPO (1.600 tok) | 82,16% ± 1,07% | 79,28% ± 1,56% | 66,22% ± 2,53% | 37,33% ± 2,00% | 62,00% ± 3,46% | 19,33% ± 1,15% | 38,15% ± 2,79% | 14,81% ± 1,29% | 95,33% |
| Arm 3c Champion (este checkpoint) | 80,98% ± 2,54% (+12,44 pp) | 75,68% ± 5,41% (+13,52 pp) | 70,66% ± 3,06% (+49,33 pp) | 44,00% ± 0,67% (49× Base) | 68,67% ± 1,15% | 26,00% ± 2,00% | 37,04% ± 1,70% | 15,93% ± 1,70% | 93,33% |

Control con presupuesto largo (`max_tokens = 4096`, `seed = 42`):

| Split @ `max_tokens = 4096` | Base (Arm 0) | Arm 3b | Arm 3c Champion | Arm 3c vs Base |
|---|---:|---:|---:|---:|
| `circuits_test` Verdict / Strict Cert | 96,00% / 22,67% (2.193 tok) | 68,00% / 37,33% (978 tok) | 73,33% / 44,67% (972 tok) | +22,00 pp strict (1,97×), 2,26× más corto |
| `circuits_test` Triplet Strict Cert | 2,00% | 18,00% | 30,00% | +28,00 pp (15× Base) |
| `circuits_extrap` Verdict / Strict Cert | 92,22% / 6,67% (2.887 tok) | 34,44% / 12,22% (1.357 tok) | 34,44% / 17,78% (1.389 tok) | +11,11 pp strict (2,67×), 2,08× más corto |

Split `fresh` no visto (`seed=999`, 120 ítems): Arm 3c obtiene 63,33% global (50,83% estricto; 75,0% cálculo, 51,67%/26,67% circuitos) a 1.600 tokens, y 90,00% en cálculo (54/60: tier 3 100%, tier 4 95%, tier 5 75%) a 4.096 tokens, con 0 fugas de hindsight. En `general_sanity_150` obtiene 140/150, cuatro puntos porcentuales por debajo del base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint bf16 de ~29,8 B parámetros ocupa aproximadamente 60 GB en pesos, por lo que la inferencia en bf16 requiere del orden de 60-70 GB de VRAM (estimación basada en el tamaño, no declarada por el autor).
- GPU recomendadas: el autor emplea 1×H200 para servir con vLLM 0.32.0 y menciona también B200.
- GPU de consumo: no disponible; no se publican cuantizaciones GGUF/AWQ/GPTQ que permitan ejecución en GPU de consumo.
- Despliegue: vLLM 0.32.0 (Halo) con `--max-model-len 8192`, `--enable-prefix-caching`, plantilla `muse-glimmer-reasoning-effort.jinja` y parser `muse_glimmer`; también compatible con `transformers` como `MuseGlimmerForConditionalGeneration`.
- Latencia y throughput: no disponibles; la model card solo reporta longitudes medias de salida (972 tokens en `circuits_test` a 4.096 tokens de presupuesto).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (razonamiento simbólico multimodal de ~30 B con post-entrenamiento GRPO). La comparación más directa disponible es con su propio modelo base:

| Modelo | Parametros | Contexto | `circuits_test` Strict Cert (1.600 tok) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-30B (base) | ≈29,8 B | no disponible | 0,89% ± 0,77% | no disponible | Hugging Face |
| Muse-Glimmer-30B Self-RPSDG + Lex3072 GRPO (este) | ≈29,8 B | no disponible | 44,00% ± 0,67% | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgo.
- Riesgo de alucinación: no cuantificado; el modelo está orientado a certificados verificables, pero la model card no reporta tasas de alucinación fuera de los splits evaluados.
- Rendimiento inferior al base en el control de presupuesto largo para veredictos de `circuits_extrap` (34,44% frente a 92,22% del base a 4.096 tokens) y en `general_sanity_150` (93,33% frente a 97,33%), por lo que no es adecuado como sustituto generalista del base.
- El checkpoint se seleccionó usando puntuaciones OOD, lo que puede introducir sesgo de selección; el split `fresh` no informó la selección, pero el autor lo advierte explícitamente.
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Longitud de contexto nativa no documentada; el ejemplo de servicio limita a 8.192 tokens.
- No se publican cuantizaciones, por lo que el despliegue en hardware de consumo no está soportado de forma directa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `meta-models/Muse-Glimmer-30B` tiene licencia no disponible en la información proporcionada, lo que conviene verificar antes de producción.
- El modelo está especializado en cálculo simbólico y circuitos; su uso como asistente general puede degradar la calidad respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/muse-glimmer-30b-self-rpsdg-grpo
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/queelius/self-rpsdg-muse-glimmer-30b
- Framework WhiteCircle Halo: https://github.com/whitecircle/halo
