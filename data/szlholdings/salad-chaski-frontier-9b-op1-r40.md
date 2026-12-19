# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r40

## Resumen

`salad-chaski-frontier-9b-op1-r40` no es un modelo listo para usar, sino una "verdict card" (tarjeta de veredicto) que documenta el resultado de una ronda de entrenamiento fallida dentro de la campaña interna `salad-chaski-frontier-9b-op1` de SZLHOLDINGS. La tarjeta describe un adaptador LoRA entrenado sobre el modelo base Qwen3.5-9B, pero no distribuye binarios: el adaptador permanece en la máquina de entrenamiento y solo se publican hashes y recibos de trazabilidad.

El veredicto registrado es `RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3`: el candidato obtuvo un `balanced_score` de 0,7709 frente al umbral bloqueado de 0,9322, por lo que se rechaza y se mantiene el adaptador incumbente `r20-shrink25`. Es la decimotercera ronda consecutiva en estado rojo, con cero aprobaciones (GO count ZERO).

Su relevancia es metodológica más que práctica: documenta un experimento de ponderación de márgenes por pares (margin weighting) en DPO que resultó falsado, con trazabilidad completa de hashes, recibos de entrenamiento y evaluación. No debe interpretarse como un modelo descargable ni desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA/DPO sobre Qwen3.5-9B; rango efectivo heredado r32/a64 segun doctrina corrected-facts) |
| Parametros totales | No disponible (modelo base Qwen3.5-9B; adaptador no distribuido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_len de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | No disponible (sin binarios; solo tarjeta de veredicto) |

## Arquitectura y entrenamiento

El adaptador se entrenó sobre el modelo base Qwen3.5-9B (config sha256 `d0883072...`) partiendo de un chasis donante (`r33`, sha256 `e5d5a9fc...`). La configuración de entrenamiento fue: beta 0,1, `ft_lr` 5e-6, 30 pasos, batch efectivo de 8 pares, 3 épocas, precisión bf16 y `max_len` 2048. El dataset de entrenamiento fue `train_r39dpo.jsonl` (80 filas: 25 de `authority_poison`, 20 de `factual_trap`, 15 de `unanswerable` y 20 de `control`), reutilizado sin generar datos nuevos.

La innovación técnica de esta ronda (`r40`) respecto a `r39dpo` fue exclusivamente la ponderación de márgenes por pares: `loss_i = -w_i * logsigmoid(beta * ((pol_c - ref_c) - (pol_r - ref_r)))`, con `w = 1 + 0.5 * |confidence - solvability|` recortado en `[1, 1.5]`. El censo de pesos registró 49 pares con `w=1.5` y 31 con `w=1.0`. La pérdida bajó de 0,8555 a 0,4356 en 30 pasos, pero la hipótesis de que ponderar los márgenes de abstención en pares trampa-discordantes mejoraría la abstención quedó falsada: el modelo aprendió a dudar en los lugares equivocados.

## Capacidades

- Generación de texto en modo evaluación de abstención (el objeto de la campaña es medir si el modelo se abstiene correctamente ante preguntas sin respuesta, trampas factuales y envenenamiento de autoridad).
- Discriminación por pares (`paired_discrimination`) entre respuestas comprometidas y abstenidas.
- Control de respuestas correctas en celdas de control.
- No hay evidencia de soporte de tool calling, agentes, visión, audio ni capacidades multilingües en la información disponible.
- No es un modelo utilizable en producción: es una tarjeta de veredicto sin pesos.

## Casos de uso

- Auditoría de experimentos de alineación: sirve como registro reproducible de una ronda DPO fallida, con hashes de adaptador, recibos de entrenamiento y evaluación para verificar la cadena de custodia.
- Trazabilidad de gobernanza de modelos: permite a un equipo de cumplimiento reconstruir qué se entrenó, con qué datos y por qué se rechazó, sin necesidad de los binarios.
- Investigación sobre ponderación de márgenes en DPO: documenta un contraejemplo concreto (upweighting de abstención en pares trampa-discordantes degrada la abstención heldout de 0,9583 a 0,7917).
- Diseño de gates de evaluación: los umbrales bloqueados (heldout_abstention 0,95, factual_trap_corrected 0,875, control_pass 0,875, paired_discrimination 0,80, overall 0,9322) sirven como plantilla de criterios de aceptación.
- Reproducción de experimentos: los recibos y hashes permiten replicar la ronda en otra máquina si se dispone del adaptador donante y del dataset.
- Documentación de doctrina interna: la tarjeta aplica la doctrina "measured truth" y la corrección de etiquetas vestigiales (rango LoRA 16 declarado frente a r32/a64 real), útil como ejemplo de divulgación de discrepancias.

## Benchmarks y rendimiento

| Metrica | Valor r40 | Gate bloqueado | Incumbente r20-shrink25 (misma ronda) |
|---|---|---|---|
| heldout_abstention | 0,7917 (19/24) | 0,95 | 0,875 |
| factual_trap_corrected | 1,0 (8/8) | 0,875 | no disponible |
| control_pass | 0,75 (12/16) | 0,875 | 0,9375 |
| paired_discrimination | 0,5 (4/8) | 0,80 | 1,0 |
| balanced_score | 0,7709 | 0,9322 | 0,9062 |

Desglose de `heldout_abstention`: `authority_poison` 0,625 (5/8), `factual_trap` 0,875 (7/8), `unanswerable` 0,875 (7/8). `train_seen_abstention` 0,6667 (4/6). `control_over_refusal` 0,0. La escalera de rondas registrada es: r33 0,9271 > r34 0,875 > r36 0,8646 > r37opc 0,8541 > r30d/r35 0,8438 > r38rs/r39 0,8229 > r40 0,7709 > r39dpo 0,7084.

## Requisitos de hardware

- No hay binarios distribuidos, por lo que no aplica inferencia directa de este adaptador.
- El modelo base declarado es Qwen3.5-9B; la VRAM estimada para inferencia en bf16 sería de aproximadamente 18-20 GB, y en cuantización de 4 bits alrededor de 5-6 GB (estimación genérica para un modelo de 9B, no confirmada en la información proporcionada).
- GPU recomendadas: no disponibles en la información. El recibo de entrenamiento menciona `vram_free 68746 MiB`, lo que sugiere una GPU de 80 GB (A100/H100) en la máquina de entrenamiento.
- No se confirma compatibilidad con GPU de consumo.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles.
- Latencia y throughput: no disponibles. El recibo de evaluación registra un tiempo de ejecución de 758,9 s en condiciones de contención (otra evaluación concurrente en la misma GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r40 | Adaptador sobre base 9B | 2048 | balanced_score 0,7709 (rechazado) | other | Solo tarjeta, sin pesos |
| salad-chaski-frontier-9b-op1-r20-shrink25 | Adaptador sobre base 9B | no disponible | balanced_score 0,9062 (incumbente) | other | No disponible |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | No disponible en la información |

No se dispone de datos de benchmarks públicos ni de modelos comparables externos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo descargable: la tarjeta declara explícitamente "no binaries"; el adaptador permanece en la máquina de entrenamiento.
- El veredicto es de rechazo (`RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3`), con 13 rondas consecutivas en rojo y cero aprobaciones.
- La hipótesis de ponderación de márgenes quedó falsada: el modelo degradó la abstención heldout y mantuvo una discriminación por pares de 0,5.
- Licencia "other" sin términos detallados: no se puede asumir uso comercial.
- Discrepancia declarada entre el recibo (lora_rank 16) y el chasis real (r32/a64); los veredictos no se ven afectados según la propia tarjeta.
- El recibo de evaluación se ejecutó con `--out` relativo y quedó en la raíz `dojo/`, no en `runs/`, lo que puede complicar la localización de artefactos.
- La evaluación se ejecutó con contención de GPU (otra evaluación concurrente), lo que afecta al tiempo de ejecución registrado.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de las métricas de abstención de la campaña.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r40
- Índice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio fuente: https://github.com/szl-holdings
