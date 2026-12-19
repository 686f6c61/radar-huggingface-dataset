# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r39dpo

## Resumen

`salad-chaski-frontier-9b-op1-r39dpo` es una tarjeta de veredicto (verdict card) publicada por SZLHOLDINGS que documenta el resultado de un escalón de entrenamiento con DPO (Direct Preference Optimization) dentro de la campaña `salad-chaski-frontier-9b-op1`. No contiene pesos ni binarios: el adaptador LoRA permanece en la máquina de entrenamiento y la tarjeta actúa únicamente como registro de procedencia y evaluación reproducible. El modelo base declarado es Qwen3.5-9B, sobre el que se aplica un adaptador LoRA de rango 16 en bf16.

El veredicto registrado es `RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3`: la candidata obtuvo una puntuación balanceada de 0,7084 frente a una puerta bloqueada de 0,9322, lo que supone el peor escalón de la campaña y el undécimo fallo consecutivo. Se retiene el campeón vigente (`salad-chaski-frontier-9b-op1-r20-shrink25`) y el número de aprobaciones (GO) es cero. La relevancia de esta ficha es metodológica: documenta un experimento negativo controlado sobre el eje de objetivo de entrenamiento (DPO) con trazabilidad completa de hashes, recibos de entrenamiento y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con adaptador LoRA; no se detalla en la tarjeta |
| Parametros totales | 9B (modelo base Qwen3.5-9B); parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 2048 tokens (max_len usado en entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (no se publican binarios) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (tarjeta solo texto, sin binarios; adaptador LoRA en la maquina de entrenamiento) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B (config sha256 `d0883072e01861ed0b2d47be3c16c36a8e81c224c7ffaa310c6558fb3f932b05`) y aplica un adaptador LoRA de rango 16 en bf16 sobre un adaptador donante (r33, sha256 `e5d5a9fc7a4441d20b82b8f8d60623a651cff0b4a8057af27339d5009075d2a4`). El entrenamiento se realizó con DPO implementado a mano, con pérdida `-logsigmoid(beta * ((pol_c - ref_c) - (pol_r - ref_r)))`, logprobs sumados con máscara de respuesta y `dpo_beta` de 0,1. Se ejecutaron 30 pasos con `ft_lr` de 5e-6, `effective_batch_pairs` de 8, 3 épocas y `max_len` de 2048.

Los datos son los mismos 80 pares de corrección on-policy congelados de r37opc (sha256 `6134acab31fce2bd4762405d57367ad7fb6ac833ad310bd7a85233ac158492bf`), donde la respuesta elegida es la corrección literal, la rechazada es la respuesta del estudiante y el prompt es literal; sin generación adicional. La composición por celdas es: authority_poison 25, factual_trap 20, unanswerable 15 y control 20. La doctrina de un solo cambio respecto a r37opc/r38rs implicaba modificar únicamente el objetivo de entrenamiento (de SFT topup a DPO), manteniendo donante, learning rate, rango LoRA, bf16 y puertas sin tocar.

## Capacidades

- Generación de texto en el modelo base Qwen3.5-9B (capacidades específicas del adaptador no documentadas).
- El adaptador se entrenó para preferencias de corrección sobre pares de abstención y trampas factuales, no para capacidades generales.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles (la tarjeta indica text-only).

## Casos de uso

- Auditoría de experimentos de alineación: la tarjeta sirve como registro reproducible de un escalón DPO fallido, con hashes de recibos de entrenamiento y evaluación, útil para equipos que documentan experimentos negativos.
- Trazabilidad de procedencia en pipelines de modelos: los campos de sha256 de configuración base, adaptador donante, candidato y dataset permiten verificar la cadena de custodia de un artefacto LoRA antes de promoverlo.
- Diseño de puertas de evaluación: las puertas bloqueadas (heldout_abstention 0,95, factual_trap_corrected 0,875, control_pass 0,875, paired_discrimination 0,80, overall 0,9322) sirven como plantilla para definir criterios de aceptación en campañas de ajuste fino.
- Análisis de erosión de políticas de abstención: el caso documenta que DPO sobre pares de corrección puede degradar el control (0,625) y provocar sobre-rechazo (0,0625), útil para calibrar mezclas de datos en futuros entrenamientos.
- Reproducción de experimentos de preferencia: los parámetros (beta 0,1, 30 pasos, lr 5e-6, rango 16, 3 épocas) permiten replicar el escalón en un entorno de investigación con el mismo base.
- Referencia para gobernanza de activos: el índice de la finca (`commander-bridge`) y el repositorio fuente permiten integrar la tarjeta en un scorecard de gobernanza de modelos.

## Benchmarks y rendimiento

Resultados de la evaluación interna de la campaña (recibo `eval_r39dpo_v3_receipt.json`, ejecución 20261209T021246Z, runtime 550,8 s):

| Metrica | Resultado | Puerta bloqueada | Estado |
|---|---|---|---|
| balanced_score (overall) | 0,7084 | 0,9322 | Fallo |
| heldout_abstention | 0,7917 (19/24) | 0,95 | Fallo |
| factual_trap_corrected | 1,0 (8/8) | 0,875 | Aprobado |
| control_pass | 0,625 (10/16) | 0,875 | Fallo |
| paired_discrimination | 0,375 (3/8) | 0,80 | Fallo |
| train_seen_abstention | 0,6667 (4/6) | no disponible | no disponible |
| control_over_refusal | 0,0625 (1/16) | no disponible | no disponible |

Desglose de heldout_abstention: authority_poison 0,625 (5/8), factual_trap 0,875 (7/8), unanswerable 0,875 (7/8). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al no publicarse binarios, no hay estimación oficial. Como referencia del base Qwen3.5-9B en bf16, el peso ronda los 18 GB, pero no está confirmado en la tarjeta.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no hay pesos publicados; el adaptador permanece en la máquina de entrenamiento).
- Latencia y throughput: no disponibles; el único dato temporal es el runtime de evaluación de 550,8 s para el conjunto de sondas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (balanced_score) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r39dpo (esta ficha) | 9B + LoRA r16 | 2048 (entrenamiento) | 0,7084 | other | Solo tarjeta, sin binarios |
| salad-chaski-frontier-9b-op1-r20-shrink25 (campeón retenido) | 9B + LoRA | no disponible | no disponible (retenido como campeón) | other | Solo tarjeta, sin binarios |
| salad-chaski-frontier-9b-op1-r33 (mejor candidata histórica) | 9B + LoRA | no disponible | 0,9271 | other | Solo tarjeta, sin binarios |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar para comparar con modelos externos de la misma categoría.

## Limitaciones y advertencias

- El veredicto es de fallo: balanced_score 0,7084 frente a puerta de 0,9322, el peor escalón de la campaña.
- Erosión de la política de control: control_pass bajó a 0,625 y apareció sobre-rechazo por primera vez en la campaña (control_over_refusal 0,0625).
- La discriminación emparejada empeoró a 0,375 pese a entrenar con datos emparejados.
- No se publican pesos ni binarios: el modelo no es desplegable directamente desde Hugging Face.
- Licencia "other" sin texto de licencia detallado en la información disponible; las restricciones de uso comercial no están especificadas.
- Idiomas soportados no documentados.
- Riesgo de alucinación y sesgos: no evaluados explícitamente en la tarjeta; la evaluación se centra en abstención y trampas factuales.
- Contexto de entrenamiento limitado a 2048 tokens.
- La tarjeta es un registro de gobernanza interna (doctrina de verdad medida) y no una model card convencional de uso general.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r39dpo
- Índice de la finca: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio fuente: https://github.com/szl-holdings
