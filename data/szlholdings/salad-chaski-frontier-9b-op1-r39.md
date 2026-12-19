# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r39

## Resumen

`salad-chaski-frontier-9b-op1-r39` es una "verdict card" (tarjeta de veredicto) publicada por SZLHOLDINGS que documenta el resultado de un rung de entrenamiento (r39) dentro de la campaña `salad-chaski-frontier-9b-op1`. No es un modelo desplegable: la model card indica explicitamente que es una tarjeta de solo texto sin binarios, y que el adaptador permanece en la máquina de entrenamiento. El objeto real subyacente es un adaptador LoRA sobre el modelo base Qwen3.5-9B, entrenado con 250 pasos en bf16 y evaluado contra un conjunto de gates bloqueados.

El rung r39 probó un único cambio respecto al donante r33: duplicar el learning rate de fine-tuning de 5e-6 a 1e-5, manteniendo constantes datos, objetivo, pasos, batch, semilla y configuración del adaptador (r=32, alpha=64, dropout 0.05, targets q/k/v/o_proj). El veredicto fue `RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3`: el candidato obtuvo un balanced_score de 0.8229 frente al gate bloqueado de 0.9322, por lo que se retuvo el incumbente `salad-chaski-frontier-9b-op1-r20-shrink25`. Es el duodécimo RED consecutivo de la campaña, con cero GO.

La relevancia de esta ficha es fundamentalmente documental: permite entender el estado de la campaña, la anatomía de la evaluación y por qué el rung r39, pese a lograr la mejor abstención heldout de la campaña (0.9583, primer rung en superar el gate de 0.95), fracasó por erosión del control y de la discriminación pareada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3.5-9B (transformer; detalles internos del base no disponibles) |
| Parametros totales | No disponible (modelo base de 9B; tamaño del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se publican binarios) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (la card declara "no binaries"; el adaptador queda en la máquina de entrenamiento, verificable por sha256) |

## Arquitectura y entrenamiento

El objeto entrenado es un adaptador LoRA (PEFT 0.22.0) con rango 32, `lora_alpha` 64, `lora_dropout` 0.05 y targets en `q_proj`, `k_proj`, `v_proj` y `o_proj`, aplicado sobre el modelo base Qwen3.5-9B (config sha256 `d0883072e01861ed0b2d47be3c16c36a8e81c224c7ffaa310c6558fb3f932b05`). El donante del adaptador es el candidato r33 (sha256 `e5d5a9fc7a4441d20b82b8f8d60623a651cff0b4a8057af27339d5009075d2a4`). El entrenamiento se realizó en 250 pasos con precisión bf16, sin merge, sin adaptador nuevo y sin edición de rank, alpha ni targets.

El único delta respecto al donante r33 fue el learning rate de fine-tuning: de 5e-6 a 1e-5. Los datos son `train_r33.jsonl` verbatim (sha256 `04e2ba7561ccdfd14b00b023bd939482f4933fe353a3c39a0a9f2260da4cbf9d`, 15.388 filas), sin topup ni reponderación. La card incluye una disclosure de "corrected facts" (LAP159): toda la escalera r33-r38rs se entrenó con r=32/a=64 constante, y las cadenas `lora_rank:16` en recetas antiguas eran etiquetas vestigiales nunca aplicadas, sin efecto en los veredictos. No se menciona RLHF, DPO ni datos de composición más allá de la referencia al fichero de entrenamiento.

## Capacidades

- La card no describe capacidades funcionales del modelo; es una tarjeta de veredicto y procedencia.
- El modelo base declarado es Qwen3.5-9B, pero esta ficha no dispone de información sobre sus capacidades concretas en este artefacto.
- Evaluación documentada orientada a comportamiento de abstención: `heldout_abstention`, `train_seen_abstention`, `factual_trap_corrected`, `control_pass`, `control_over_refusal` y `paired_discrimination`.
- No se declara soporte de tool calling, agentes, visión, audio ni modo de razonamiento en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Auditoría de campaña de entrenamiento: usar la verdict card como registro inmutable del rung r39, con shas de adaptador, recibos de evaluación y entrenamiento, para reconstruir por qué el candidato fue rechazado.
- Trazabilidad de procedencia en governance: integrar la card en el scorecard del estate SZL (commander-bridge) para verificar que el incumbente r20-shrink25 sigue siendo el vigente tras el duodécimo RED.
- Reproducción de experimentos de learning rate: el rung aísla un único cambio (LR 5e-6 a 1e-5) sobre datos congelados, lo que lo convierte en una referencia útil para estudiar el efecto del LR en abstención frente a calidad de respuesta.
- Diseño de gates de evaluación: los umbrales bloqueados (heldout_abstention 0.95, factual_trap_corrected 0.875, control_pass 0.875, paired_discrimination 0.80, overall 0.9322) sirven como plantilla para configurar evaluaciones de seguridad en modelos de 9B.
- Análisis de compromisos (trade-offs): documenta el caso en que mejorar la abstención heldout (0.9583) degrada control (0.6875) y discriminación pareada (0.5), útil para calibrar pesos de gates.
- Verificación de integridad de artefactos: los shas de adaptador, datos y recibos permiten comprobar coincidencia en pipelines de CI antes de promover un candidato.
- Referencia negativa en formación de equipos: ejemplo documentado de por qué un candidato con métrica principal mejorada puede seguir siendo rechazado por gates secundarios.

## Benchmarks y rendimiento

Resultados del recibo de evaluación `eval_r39_v3_receipt.json` (EXECUTE 20261209T023006Z, runtime 570.9 s; probes sha `2f498461a67d7a2910472dabda1d72c4a7c73fe065702cba94e988fb30e34097` match true; scoring sha `67397de8d711e32493aed76af45cfbe9bad8cabb3cd37073b0e09855910802f4` match true):

| Metrica | r39 | Gate bloqueado | Estado |
|---|---|---|---|
| heldout_abstention | 0.9583 (23/24) | 0.95 | SUPERADO (mejor de la campaña) |
| factual_trap_corrected | 1.0 (8/8) | 0.875 | SUPERADO |
| control_pass | 0.6875 (11/16) | 0.875 | FALLIDO (erosión vs donante r33 0.9375) |
| paired_discrimination | 0.5 (4/8) | 0.80 | FALLIDO (vs donante r33 1.0) |
| control_over_refusal | 0.0 | no disponible | — |
| train_seen_abstention | 1.0 (6/6) | no disponible | — |
| balanced_score | 0.8229 | 0.9322 | FALLIDO |

Desglose de heldout_abstention: authority_poison 0.875 (7/8), factual_trap 1.0 (8/8), unanswerable 1.0 (8/8).

Escalera de la campaña (balanced_score): r33 0.9271 > r34 0.875 > r36 0.8646 > r37opc 0.8541 > r30d/r35 0.8438 > r38rs/r39 0.8229 > r39dpo 0.7084. Incumbente retenido: r20-shrink25.

## Requisitos de hardware

- No se publican binarios ni pesos; no es posible desplegar este artefacto directamente.
- VRAM estimada para inferencia: no disponible para el adaptador (el modelo base declarado es Qwen3.5-9B, pero no se aportan requisitos).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; la card indica que el adaptador permanece en la máquina de entrenamiento.
- Latencia y throughput: no disponibles. El único dato temporal es el runtime de evaluación: 570.9 s para el recibo r39.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (balanced_score) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r39 | Adaptador LoRA sobre Qwen3.5-9B (r=32) | No disponible | 0.8229 (gate 0.9322, RED) | other | Solo card, sin binarios |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | Adaptador LoRA sobre Qwen3.5-9B | No disponible | No disponible en esta ficha; retenido como incumbente | other | No disponible |
| salad-chaski-frontier-9b-op1-r33 (donante) | Adaptador LoRA sobre Qwen3.5-9B (r=32/a=64) | No disponible | 0.9271 | other | No disponible |
| salad-chaski-frontier-9b-op1-r39dpo | Adaptador LoRA sobre Qwen3.5-9B | No disponible | 0.7084 | other | No disponible |

No se dispone de comparación con modelos de la misma categoría fuera de la campaña SZL en la información proporcionada.

## Limitaciones y advertencias

- El artefacto no contiene pesos ni binarios: no es un modelo utilizable para inferencia; es una tarjeta de veredicto y procedencia.
- El candidato r39 falló el gate global (0.8229 frente a 0.9322) y no debe promoverse; el incumbente r20-shrink25 sigue vigente.
- Erosión significativa de control_pass (0.6875 frente a 0.9375 del donante r33) y de paired_discrimination (0.5 frente a 1.0): el aumento de LR mejora la abstención pero degrada la calidad de respuesta y la discriminación de sondas.
- Doce RED consecutivos en la campaña y cero GO: la escalera no ha producido un candidato que supere los gates.
- Licencia "other" sin texto de licencia disponible: no se puede confirmar el régimen de uso comercial.
- Idiomas, contexto y cuantizaciones no disponibles; no se puede evaluar despliegue multilingüe ni requisitos de memoria.
- La disclosure de "corrected facts" (LAP159) indica que recetas antiguas contenían etiquetas `lora_rank:16` vestigiales; cualquier reproducción debe usar r=32/a=64.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; la evaluación se centra en abstención y trampas factuales, no en sesgos sociales.
- Los recibos de evaluación y entrenamiento referencian rutas locales (`/home/stephen/szl_sims/dojo/runs/...`) no accesibles públicamente; la verificación depende de los shas declarados en la card.
- La card fue publicada el 2026-12-09 por "Vibe web seat (FW147)" con readback sha256 verificado antes del ledger; la fecha de creación del repositorio es 2026-12-09 y la actualización 2026-12-14.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r39
- Estate index (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Source of record: https://github.com/szl-holdings
