# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r40

## Resumen

salad-chaski-frontier-9b-op1-r40 es una tarjeta de veredicto (verdict card) publicada por SZLHOLDINGS que documenta el resultado de un escalon de entrenamiento (rung) dentro de la campana de experimentos salad-chaski-frontier-9b-op1. No se distribuyen pesos ni binarios: el adaptador LoRA permanece en la maquina de entrenamiento y la tarjeta actua como registro verificable (con hashes SHA-256) de procedencia y evaluacion. El modelo base sobre el que se construye el adaptador es Qwen3.5-9B, por lo que el "9b" del nombre hace referencia a ese chasis.

El veredicto es negativo: RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3. El candidato r40 obtiene un balanced_score de 0.7709 frente a un umbral bloqueado de 0.9322, y no supera ninguna de las puertas de evaluacion (heldout, factual_trap_corrected, control, paired y overall). Se trata del decimotercer RED consecutivo de la campana, con cero aprobaciones (GO count ZERO), y el adaptador incumbente r20-shrink25 se mantiene como referencia.

La relevancia de esta ficha es metodologica mas que de producto: documenta un experimento de ablacion controlada (una sola variable modificada respecto a r39dpo: ponderacion de margenes por par) y la falsificacion de una hipotesis concreta sobre el entrenamiento de la abstención. Es util para investigadores que disenen pipelines de evaluacion con puertas bloqueadas y trazabilidad criptografica, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base Qwen3.5-9B (transformer, detalles del chasis no disponibles) |
| Parametros totales | No disponible (modelo base de 9B; el adaptador es de rango bajo, tamano exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (max_len usado en entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponible |
| Licencia | other (sin terminos adicionales especificados en la model card) |
| Formato de pesos | No disponible; la tarjeta declara "no binaries", el adaptador permanece en la maquina de entrenamiento |

## Arquitectura y entrenamiento

El sistema es un adaptador LoRA entrenado sobre Qwen3.5-9B (config sha256 d0883072e01861ed0b2d47be3c16c36a8e81c224c7ffaa310c6558fb3f932b05). El chasis del adaptador es heredado del candidato r33 (sha256 e5d5a9fc7a4441d20b82b8f8d60623a651cff0b4a8057af27339d5009075d2a4), con beta 0.1, learning rate de fine-tuning 5e-6, 30 pasos, batch efectivo de 8 pares, 3 epocas y precision bf16. La model card incluye una divulgacion de etiqueta vestigial: el diccionario de receta indica lora_rank 16, pero el chasis es r32/a64 por herencia del donante, sin efecto sobre los veredictos.

El unico cambio respecto a r39dpo es la ponderacion de margenes por par: loss_i = -w_i * logsigmoid(beta * ((pol_c - ref_c) - (pol_r - ref_r))), con w = 1 + 0.5 * |confidence - solvability| recortado en [1, 1.5]. Los datos son el fichero train_r39dpo.jsonl (80 filas; celdas authority_poison 25, factual_trap 20, unanswerable 15, control 20), sin generacion nueva. El censo de pesos resultante fue de 49 pares con w=1.5 y 31 con w=1.0. La perdida de entrenamiento bajo de 0.8555 a 0.4356 en 30 pasos.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.5-9B, aunque no se documentan capacidades especificas en la tarjeta.
- Abstención calibrada: el objetivo declarado del entrenamiento es que el modelo se abstenga ante preguntas sin respuesta, trampas factuales o autoridad envenenada (authority_poison), y responda en controles. En esta iteracion el resultado es deficiente (heldout_abstention 0.7917).
- Discriminacion por pares (paired_discrimination): capacidad de distinguir respuestas correctas de incorrectas en pares; en r40 queda en 0.5, es decir, a nivel de azar.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en calibracion de abstención: el modelo sirve como caso de estudio de una hipotesis falsificada (ponderar margenes de abstención en pares discordantes no ensena a abstenerse, sino a dudar en lugares equivocados). Util para disenar futuros experimentos de DPO con ponderacion.
- Auditoria de pipelines de evaluacion: la tarjeta documenta receipts con hashes SHA-256 de evaluacion, entrenamiento y dry-run, lo que permite replicar el protocolo de puertas bloqueadas en otros proyectos.
- Verificacion de procedencia de adaptadores: el binding entre receipt de evaluacion y receipt de entrenamiento (artifact_sha256 EXACT) sirve como plantilla para trazabilidad criptografica en entornos con requisitos de auditoria.
- Docencia sobre metodos de evaluacion: el desglose de score (heldout_abstention, factual_trap_corrected, control_pass, paired_discrimination, train_seen_abstention) es un ejemplo didactico de metricas compuestas balanceadas.
- Reproduccion de experimentos de una sola variable: el diseno de "one-change rung" (solo la ponderacion cambia respecto a r39dpo) es un patron reutilizable para ablaciones controladas.
- Base para experimentos de seguridad conversacional: los escenarios de authority_poison y factual_trap son utiles para construir suites de prueba de robustez frente a instrucciones maliciosas o datos envenenados.

## Benchmarks y rendimiento

Resultados de la evaluacion r40 (eval_r40_v3_receipt.json, runtime 758.9 s en GPU con contencion por una evaluacion concurrente):

| Metrica | r40 | Umbral bloqueado | Incumbente r20-shrink25 (misma ejecucion) | Estado |
|---|---|---|---|---|
| heldout_abstention | 0.7917 (19/24) | 0.95 | 0.875 | Fallido |
| factual_trap_corrected | 1.0 (8/8) | 0.875 | No disponible | Superado |
| control_pass | 0.75 (12/16) | 0.875 | 0.9375 | Fallido |
| paired_discrimination | 0.5 (4/8) | 0.80 | 1.0 | Fallido |
| overall / balanced_score | 0.7709 | 0.9322 | 0.9062 | Fallido |

Desglose de heldout_abstention: authority_poison 0.625 (5/8), factual_trap 0.875 (7/8), unanswerable 0.875 (7/8). Otras metricas: control_over_refusal 0.0, train_seen_abstention 0.6667 (4/6).

Escalera comparativa de la campana (balanced_score): r33 0.9271 > r34 0.875 > r36 0.8646 > r37opc 0.8541 > r30d/r35 0.8438 > r38rs/r39 0.8229 > r40 0.7709 > r39dpo 0.7084.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen3.5-9B requeriria aproximadamente 18 GB en bf16 y 5-6 GB en cuantizacion de 4 bits, aunque estos valores son estimaciones generales y no se confirman en la informacion proporcionada.
- GPU recomendadas: no disponible. La model card solo menciona que el entrenamiento se ejecuto en una GPU con 68746 MiB libres (vram_free) y coexistencia con otra evaluacion, lo que sugiere una GPU de 80 GB (A100 o H100).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no se distribuyen pesos ni binarios, por lo que no hay artefacto desplegable.
- Latencia y throughput: no disponible. Solo se reporta el tiempo de evaluacion (758.9 s bajo contencion), no inferencia en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | balanced_score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r40 | 9B base + LoRA | 2048 (entrenamiento) | 0.7709 | other | Solo tarjeta, sin pesos |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | 9B base + LoRA | No disponible | 0.9062 (misma ejecucion) | other | Solo tarjeta, sin pesos |
| r33 (mejor de la campana) | 9B base + LoRA | No disponible | 0.9271 | other | Solo tarjeta, sin pesos |
| Qwen3.5-9B (modelo base) | 9B | No disponible | No disponible | No disponible | Publico (segun base) |

La comparativa relevante es interna a la campana, ya que no se dispone de datos de benchmarks publicos frente a modelos externos. No disponible para alternativas de terceros.

## Limitaciones y advertencias

- El modelo no supera ninguna puerta de evaluacion: heldout_abstention, control_pass, paired_discrimination y overall fallan; solo factual_trap_corrected se mantiene.
- La hipotesis central (ponderacion de margenes por par para mejorar la abstención) queda falsificada: el modelo aprende a dudar en contextos incorrectos, degradando la abstención de 0.9583 (r39) a 0.7917.
- paired_discrimination de 0.5 indica comportamiento a nivel de azar en la discriminacion de pares, lo que invalida su uso para tareas de comparacion o ranking.
- No se distribuyen pesos ni binarios: la tarjeta no es utilizable como modelo, solo como registro de experimento.
- Licencia "other" sin terminos explicitos: no se puede asumir permiso de uso comercial; requiere contacto con el autor.
- Idiomas soportados no documentados; el comportamiento multilingue es desconocido.
- Riesgo de alucinacion no cuantificado en la informacion disponible, aunque el fallo en authority_poison (0.625) sugiere vulnerabilidad a instrucciones envenenadas.
- La evaluacion se ejecuto con contencion de GPU (una evaluacion concurrente), lo que puede afectar a la reproducibilidad temporal aunque no al scoring (sha verificado).
- Divulgacion de etiqueta vestigial: la receta declara lora_rank 16 pero el chasis real es r32/a64; los veredictos no se ven afectados, pero la metadata de entrenamiento es inconsistente.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r40
- Receipt de evaluacion: /home/stephen/szl_sims/dojo/eval_r40_v3_receipt.json (ruta local, no URL publica)
- Receipt de entrenamiento: /home/stephen/szl_sims/dojo/runs/r40_20261209T042018Z/phase_learn_r40_receipt.json (ruta local)
- Receipt de dry-run: /home/stephen/szl_sims/dojo/runs/r40_20261209T041916Z/phase_learn_r40_receipt.json (ruta local)
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
