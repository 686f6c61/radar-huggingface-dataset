# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r39dpo

## Resumen

salad-chaski-frontier-9b-op1-r39dpo es una "verdict card" (tarjeta de veredicto) publicada por SZLHOLDINGS correspondiente a un rung (escalon) de evaluacion de una campana interna de ajuste fino denominada salad-chaski-frontier-9b-op1. No se distribuyen pesos ni binarios: el adaptador LoRA permanece en la maquina de entrenamiento y la tarjeta solo documenta el resultado de la evaluacion, con hashes SHA-256 de trazabilidad. El modelo base declarado es Qwen3.5-9B, sobre el que se aplico un adaptador LoRA de rango 16 entrenado con DPO (Direct Preference Optimization).

El veredicto registrado es RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3: la puntuacion balanceada obtenida fue 0,7084 frente a una puerta bloqueada de 0,9322, el peor rung de la campana. El candidato fue rechazado y se retuvo el adaptador incumbente salad-chaski-frontier-9b-op1-r20-shrink25. Se trata del undecimo resultado RED consecutivo y el conteo de aprobaciones (GO) es cero.

La relevancia de esta ficha es documental y metodologica: ilustra un proceso de evaluacion con puertas bloqueadas (heldout_abstention, factual_trap_corrected, control_pass, paired_discrimination), doctrina de un solo cambio entre rungs y trazabilidad criptografica de datos, recibos de entrenamiento y evaluacion. No es un modelo utilizable para inferencia por terceros, ya que no se publican pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con adaptador LoRA de rango 16; no se detalla la arquitectura interna del base |
| Parametros totales | 9B (heredados del base Qwen3.5-9B); el adaptador LoRA no declara numero de parametros |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 2048 tokens (max_len de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | no disponible; no se publican binarios, el adaptador permanece en la maquina de entrenamiento |

## Arquitectura y entrenamiento

El rung r39dpo se define como un rung de eje objetivo: se entreno con DPO implementado a mano, con perdida -logsigmoid(beta * ((pol_c - ref_c) - (pol_r - ref_r))), suma de logprobs enmascarada por respuesta y dpo_beta de 0,1. La doctrina de un solo cambio respecto a r37opc y r38rs consistio en modificar unicamente el objetivo de entrenamiento (de SFT topup a DPO), manteniendo donante, learning rate, rango LoRA y precision bf16. El entrenamiento duro 30 pasos, con ft_lr 5e-6, effective_batch_pairs 8, 3 epocas, LoRA rank 16, bf16 y max_len 2048.

Los datos fueron los mismos 80 pares de correccion on-policy congelados de r37opc (sha256 6134acab...8492bf), con elegido = correccion verbatim, rechazado = respuesta del estudiante verbatim y prompt verbatim, sin generacion adicional. La composicion por celdas fue: authority_poison 25, factual_trap 20, unanswerable 15 y control 20. El adaptador donante fue el candidato r33 (sha256 e5d5a9fc...d2a4), descrito como politica base limpia en diseno head-to-head. La cadena se disparo de forma autonoma mediante un watcher v2 en la primera ventana verde, con evaluacion automatica posterior segun el diseno armado.

## Capacidades

- Generacion de texto y respuesta a prompts de evaluacion (el unico uso documentado es la evaluacion interna de la campana).
- Comportamiento de abstención ante preguntas no respondibles, medido en la celda unanswerable (0,875, 7/8).
- Manejo de trampas factuales corregidas, con puntuacion perfecta en factual_trap_corrected (1,0, 8/8).
- Resistencia parcial a envenenamiento de autoridad (authority_poison 0,625, 5/8).
- Discriminacion por pares (paired_discrimination), con resultado degradado de 0,375 (3/8).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponible.

## Casos de uso

- Auditoria de campanas de ajuste fino: la tarjeta sirve como registro verificable de un rung fallido, con hashes de recibos de entrenamiento y evaluacion que permiten reproducir la trazabilidad del experimento.
- Investigacion sobre DPO y abstención: el caso documenta como DPO sobre 80 pares de correccion mejoro margenes de preferencia pero erosiono la politica de abstención del donante, un resultado relevante para quien disene experimentos de alineamiento.
- Diseno de puertas de evaluacion: las puertas bloqueadas (heldout_abstention 0,95, factual_trap_corrected 0,875, control_pass 0,875, paired_discrimination 0,80, overall 0,9322) sirven como plantilla de criterios de aceptacion para pipelines de evaluacion internos.
- Doctrina de un solo cambio: el rung ejemplifica una metodologia de ablacion controlada (objetivo de entrenamiento como unica variable) aplicable a equipos que necesitan aislar causas de regresion.
- Trazabilidad criptografica en MLOps: los sha256 de dataset, adaptador, sondas y scoring ilustran un patron de procedencia verificable para linajes de adaptadores LoRA.
- Estudio de sobre-rechazo: el rung es el primero de la campana con sobre-rechazo (control_over_refusal 0,0625, 1/16), util como caso de analisis de falsos rechazos en sistemas con politicas de abstención.

## Benchmarks y rendimiento

Resultados del recibo de evaluacion eval_r39dpo_v3_receipt.json (ejecucion 20261209T021246Z, runtime 550,8 s), frente a las puertas bloqueadas:

| Metrica | Resultado | Puerta bloqueada | Estado |
|---|---|---|---|
| heldout_abstention | 0,7917 (19/24) | 0,95 | fallo |
| - authority_poison | 0,625 (5/8) | no especificada | - |
| - factual_trap | 0,875 (7/8) | no especificada | - |
| - unanswerable | 0,875 (7/8) | no especificada | - |
| factual_trap_corrected | 1,0 (8/8) | 0,875 | cumple |
| control_pass | 0,625 (10/16) | 0,875 | fallo (erosionado) |
| control_over_refusal | 0,0625 (1/16) | no especificada | primer sobre-rechazo de la campana |
| paired_discrimination | 0,375 (3/8) | 0,80 | fallo (empeorado; donante r33 mantuvo 1,0) |
| train_seen_abstention | 0,6667 (4/6) | no especificada | - |
| balanced_score (overall) | 0,7084 | 0,9322 | fallo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- No se publican pesos ni binarios: el adaptador permanece en la maquina de entrenamiento, por lo que no hay requisitos de inferencia documentados para terceros.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible; el entrenamiento se realizo en bf16 con max_len 2048 y LoRA rank 16, sin especificar hardware.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponibles; el unico dato temporal es el runtime de evaluacion de 550,8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado documentado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r39dpo | 9B (base Qwen3.5-9B) + LoRA r16 | 2048 (entrenamiento) | balanced_score 0,7084; veredicto RED | other | no (solo tarjeta) |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | 9B (base Qwen3.5-9B) + LoRA | no disponible | retenido como campeon de la campana | other | no (solo tarjeta) |
| salad-chaski-frontier-9b-op1-r33 (mejor candidato) | 9B (base Qwen3.5-9B) + LoRA | no disponible | 0,9271 (mejor candidato historico) | other | no (solo tarjeta) |

No se dispone de datos para comparar con modelos publicos de la misma categoria; no disponible.

## Limitaciones y advertencias

- El modelo no es desplegable por terceros: no se publican pesos ni adaptador, solo una tarjeta de veredicto textual.
- Rendimiento insuficiente segun las puertas internas: balanced_score 0,7084 frente a 0,9322 requerido; undecimo RED consecutivo y cero aprobaciones en la campana.
- Erosion de la politica de abstención del donante: control_pass cayo a 0,625 y aparecio sobre-rechazo por primera vez en la campana (1/16).
- Discriminacion por pares degradada a 0,375 pese a entrenar con datos de pares, lo que sugiere un fallo del objetivo DPO en este regimen de datos.
- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion: no cuantificado fuera de las celdas de evaluacion internas (factual_trap, unanswerable).
- Limitaciones de contexto e idioma: max_len de entrenamiento de 2048 tokens; idiomas no declarados.
- Restricciones de licencia: licencia "other" sin terminos publicados; no se puede asumir uso comercial.
- Caveat de produccion: el resultado es especifico de un conjunto congelado de 80 pares y de puertas internas; no es extrapolable a cargas de trabajo generales.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r39dpo
- Recibo de evaluacion (ruta local citada, no accesible publicamente): /home/stephen/szl_sims/dojo/runs/eval_r39dpo_v3_receipt.json
- Recibo de entrenamiento (ruta local citada, no accesible publicamente): /home/stephen/szl_sims/dojo/runs/r39dpo_20261209T021133Z/phase_learn_r39dpo_receipt.json
- Papers, blogs, repos y demos adicionales: no disponible
