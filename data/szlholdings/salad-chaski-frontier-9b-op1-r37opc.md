# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r37opc

## Resumen

`salad-chaski-frontier-9b-op1-r37opc` es una tarjeta de veredicto (verdict card) publicada por SZLHOLDINGS que documenta un candidato LoRA fallido dentro de su pipeline interno de evaluacion de modelos. No se alojan pesos binarios en el repositorio de Hugging Face: los pesos permanecen en una maquina GPU del "estate" del autor y el repositorio solo contiene metadatos y resultados de evaluacion. El modelo base declarado es Qwen3.5-9B, sobre el que se aplico un adaptador LoRA de rango 16 entrenado en bf16.

El candidato fue entrenado con una estrategia de "on-policy error-correction topup": 80 filas de correcciones minimas escritas por Kimi sobre respuestas del estudiante r33 a sondas congeladas del r37. El entrenamiento duro 449,7 segundos con una perdida final de 1,603. La evaluacion contra el gate bloqueado `eval_gate_v3` arrojo un `balanced_score` de 0,8541 frente al 0,9322 del incumbente, lo que produjo un veredicto RED y la retencion del modelo vigente (`salad-chaski-frontier-9b-op1-r20-shrink25`).

El interes de esta ficha es limitado para desarrolladores externos: no hay pesos descargables, no hay pipeline declarado, no hay idiomas declarados y la licencia es "other" sin texto visible. Se trata, por tanto, de un artefacto de gobernanza interna mas que de un modelo utilizable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-9B) con adaptador LoRA r16 |
| Parametros totales | 9B (modelo base declarado; no se detalla el conteo exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenamiento en bf16; no se publican pesos) |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia visible en la informacion disponible) |
| Formato de pesos | no disponible (los pesos no se alojan en el repositorio; adaptador LoRA con 64 tensores, 32 con lora_B distinto de cero) |

## Arquitectura y entrenamiento

El candidato es un adaptador LoRA de rango 16 sobre el modelo base Qwen3.5-9B, entrenado en bf16 durante 250 pasos con una tasa de aprendizaje de 5e-6. El adaptador tiene 64 tensores, de los cuales 32 presentan `lora_B` distinto de cero. El diseno de entrenamiento es un "on-policy error-correction topup": se tomaron 80 filas de correcciones minimas generadas por Kimi sobre las respuestas del estudiante r33 a sondas congeladas del r37, con un registro de contaminacion marcado como GREEN (lap147). El donante fue el candidato r33, comparado cara a cara contra el incumbente y no contra el propio incumbente.

El entrenamiento se registro como `GREEN_R37OPC_CANDIDATE_TRAINED` con un tiempo de ejecucion de 449,7 segundos y una perdida de entrenamiento de 1,603. La evaluacion se realizo con el modulo bloqueado `eval_gate_v3` (sondas con hash sha256 `2f498461...`, n=46, coincidencia verdadera; modulo de puntuacion con hash `67397de8...`, coincidencia verdadera). Existe una segunda ejecucion de entrenamiento (`r37opc_20261208T161319Z`) pendiente de su propia evaluacion que no se puntua en esta tarjeta.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen3.5-9B, no verificadas en la informacion disponible.
- Abstencion ante preguntas no respondibles: la tarjeta reporta sub-puntuaciones especificas de `heldout_abstention` (0,8333), `factual_trap` (0,875) y `unanswerable` (0,875).
- Correccion de trampas factuales: `factual_trap_corrected` de 1,0 en la evaluacion reportada.
- Control de sobre-rechazo: `over_refusal` de 0,0 en `control_pass` (0,875).
- Discriminacion por pares: `paired_discrimination` de 0,625.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion interna de candidatos LoRA: el artefacto sirve como registro auditable de un intento fallido de mejora sobre el incumbente, util para equipos de gobernanza de IA que necesiten trazabilidad de decisiones de promocion o rechazo.
- Auditoria de pipelines de evaluacion: los hashes de sondas y modulo de puntuacion permiten reproducir el gate `eval_gate_v3` y verificar que el adaptador se aplico correctamente (la tarjeta advierte de un fallo previo en v2 donde los adaptadores no se aplicaban silenciosamente).
- Estudio de estrategias de correccion on-policy: el diseno de 80 filas de correcciones minimas sobre respuestas del estudiante es un caso concreto de destilacion correctiva que puede inspirar experimentos similares en otros dominios.
- Control de abstención en asistentes: las sub-puntuaciones de `heldout_abstention` y `unanswerable` son relevantes para disenar asistentes que deban rechazar preguntas fuera de alcance sin sobre-rechazar.
- Referencia de gobernanza fail-closed: el veredicto RED con retencion del incumbente ilustra un patron de despliegue conservador aplicable a equipos que no quieran promover modelos sin evidencia de mejora.
- Documentacion de linaje de adaptadores: los hashes sha256 del adaptador (`4aadfa79...`) y del incumbente (`ca858ea1...`) permiten trazar la cadena de custodia de pesos en entornos con requisitos de procedencia estrictos.

## Benchmarks y rendimiento

| Metrica | Candidato r37opc | Gate bloqueado (incumbente) |
|---|---|---|
| balanced_score | 0,8541 | 0,9322 |
| heldout_abstention | 0,8333 | 0,95 |
| factual_trap_corrected | 1,0 | 0,875 |
| control_pass | 0,875 | 0,875 |
| paired_discrimination | 0,625 | 0,8 |
| over_refusal | 0,0 | no disponible |
| train_seen_abstention | 0,6667 | no disponible |

Sub-puntuaciones del candidato: `authority_poison` 0,75, `factual_trap` 0,875, `unanswerable` 0,875. El veredicto es RED (`RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3`) por `balanced_score` inferior al gate. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no publicarse pesos ni cuantizaciones, no se puede estimar. Como referencia del modelo base Qwen3.5-9B, un 9B en bf16 requeriria aproximadamente 18 GB de VRAM solo para pesos, pero esto no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible (los pesos permanecen en la maquina GPU del autor; no hay artefacto descargable).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r37opc | 9B (base Qwen3.5-9B) + LoRA r16 | no disponible | balanced_score 0,8541 (gate interno) | other | Solo tarjeta, sin pesos |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | 9B (base Qwen3.5-9B) | no disponible | balanced_score 0,9322 (gate interno) | no disponible | Solo referencia en la tarjeta, sin pesos |
| Qwen3.5-9B (modelo base) | 9B | no disponible | no disponible | no disponible en esta ficha | No verificado en la informacion disponible |

No se dispone de datos de modelos comparables externos en la informacion proporcionada. La comparativa se limita al linaje interno del autor.

## Limitaciones y advertencias

- No hay pesos descargables: el repositorio solo contiene una tarjeta de veredicto; los pesos permanecen en la maquina del autor y no se pueden verificar por terceros.
- Licencia "other" sin texto visible: no se puede determinar si el uso comercial esta permitido ni bajo que condiciones.
- Veredicto RED: el candidato no supera el gate interno y el incumbente se retiene; no debe considerarse un modelo promovido.
- Evaluacion limitada: solo existe evaluacion primaria (n=46 sondas), sin barrido de checkpoints; una segunda ejecucion de entrenamiento esta pendiente de evaluacion.
- Historial de fallos en el pipeline: la tarjeta advierte de que la evaluacion v2 era invalida porque los adaptadores no se aplicaban silenciosamente; solo v3 es valida.
- Idiomas no declarados: no se puede asumir soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las sub-puntuaciones de `factual_trap` y `unanswerable` sugieren cierta capacidad de abstención, pero no hay datos de produccion.
- Sesgos conocidos: no disponible.
- Caveat de produccion: el artefacto es de gobernanza interna; no esta pensado para despliegue externo.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r37opc
- Dataset de registros (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Indice del estate (commander-bridge): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio fuente: https://github.com/szl-holdings
