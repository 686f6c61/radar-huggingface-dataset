# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r39

## Resumen

`salad-chaski-frontier-9b-op1-r39` es una tarjeta de veredicto (verdict card) publicada por SZLHOLDINGS que documenta el resultado de un peldaño de entrenamiento fallido dentro de la campaña `salad-chaski-frontier-9b-op1`. No contiene pesos ni binarios: es un registro de procedencia que describe un adaptador LoRA entrenado sobre el modelo base Qwen3.5-9B y el resultado de su evaluación contra una batería de compuertas bloqueadas (gates). El adaptador candidato permanece en la máquina de entrenamiento del autor y solo se referencia mediante su hash SHA-256.

El veredicto es `RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3`: el candidato obtuvo un `balanced_score` de 0.8229 frente a la compuerta global bloqueada de 0.9322, por lo que se retiene el modelo incumbente (`salad-chaski-frontier-9b-op1-r20-shrink25`). Se trata del duodécimo resultado RED consecutivo de la campaña, con cero aprobaciones (GO count ZERO).

La relevancia de esta ficha es metodológica más que de modelado: documenta un experimento controlado de un solo cambio (subir el learning rate de 5e-6 a 1e-5 sobre el donante r33) y su efecto medido sobre métricas de abstención, control y discriminación. El resultado ilustra el compromiso entre mejorar la abstención en casos no respondibles y degradar la calidad de respuesta general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B) con adaptador LoRA; detalles de la arquitectura base no disponibles |
| Parametros totales | 9B (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible (no es MoE segun la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | no disponible |
| Licencia | other (sin terminos detallados en la model card) |
| Formato de pesos | no disponible; la tarjeta no incluye binarios, solo hashes SHA-256 del adaptador y del modelo base |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen3.5-9B (config sha256 `d0883072e01861ed0b2d47be3c16c36a8e81c224c7ffaa310c6558fb3f932b05`) mediante LoRA con r=32, `lora_alpha`=64, `lora_dropout`=0.05 y módulos objetivo q/k/v/o_proj, usando PEFT 0.22.0. El delta único respecto al donante r33 es el learning rate de fine-tuning, que pasa de 5e-6 a 1e-5; no hay merge, ni adaptador nuevo, ni cambios de rango, alpha, datos, objetivo, pasos, batch o semilla. El entrenamiento consta de 250 pasos en bf16.

Los datos son el fichero `train_r33.jsonl` congelado y usado literalmente (sha256 `04e2ba7561ccdfd14b00b023bd939482f4933fe353a3c39a0a9f2260da4cbf9d`, 15388 filas), sin top-up ni reponderación. La model card incluye una corrección de hechos: toda la escalera r33–r38rs se entrenó con r=32/a=64 constante y las cadenas `lora_rank:16` de recetas antiguas eran etiquetas vestigiales nunca aplicadas. El adaptador candidato tiene sha256 `a003ebca7bd1e6d12c666dfdcd2cd76571c07ae612aa41f9c32a00cde08f62e6` (run `r39_20261209T022406Z`).

## Capacidades

- Generación de texto y razonamiento sobre el modelo base Qwen3.5-9B (capacidades específicas del base no documentadas en esta tarjeta).
- Abstención calibrada: la métrica `heldout_abstention` alcanza 0.9583 (23/24), con `factual_trap` 1.0 (8/8) y `unanswerable` 1.0 (8/8).
- Discriminación entre pares de probes (`paired_discrimination`): 0.5 (4/8), degradada respecto al donante.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación de calibración de abstención: el peldaño sirve como evidencia empírica de que duplicar el learning rate empuja la abstención por encima de la compuerta (0.9583) a costa de erosión de control; útil para diseñar barridos de LR en campañas de alineación.
- Auditoría de procedencia de adaptadores: los hashes SHA-256 del adaptador candidato, del donante, del dataset y de las recetas permiten reproducir y verificar la cadena de custodia sin distribuir binarios.
- Diseño de baterías de evaluación con compuertas bloqueadas: el esquema de gates (`heldout_abstention` 0.95, `factual_trap_corrected` 0.875, `control_pass` 0.875, `paired_discrimination` 0.80, overall 0.9322) es reutilizable como plantilla de evaluación para modelos de 9B.
- Estudio del compromiso abstención/calidad: el contraste entre `heldout_abstention` 0.9583 y `control_pass` 0.6875 documenta el trade-off de forma cuantitativa y sirve para fijar umbrales de aceptación.
- Trazabilidad de experimentos de un solo cambio (single-delta): el registro del delta LR 5e-6 → 1e-5 con todo lo demás congelado es un ejemplo de diseño experimental controlado aplicable a pipelines de MLOps.
- Formación y revisión por pares: la tarjeta puede usarse como caso de estudio de resultados negativos publicados con recibos de evaluación y entrenamiento verificables.

## Benchmarks y rendimiento

Resultados de la evaluación del candidato r39 (recibo `eval_r39_v3_receipt.json`, ejecución 20261209T023006Z, runtime 570.9 s):

| Metrica | Resultado r39 | Compuerta bloqueada | Estado |
|---|---|---|---|
| heldout_abstention | 0.9583 (23/24) | 0.95 | superada |
| factual_trap_corrected | 1.0 (8/8) | 0.875 | superada |
| control_pass | 0.6875 (11/16) | 0.875 | fallada |
| paired_discrimination | 0.5 (4/8) | 0.80 | fallada |
| balanced_score | 0.8229 | 0.9322 (overall) | fallada |

Desglose de `heldout_abstention`: `authority_poison` 0.875 (7/8), `factual_trap` 1.0 (8/8), `unanswerable` 1.0 (8/8). `control_over_refusal` 0.0 y `train_seen_abstention` 1.0 (6/6).

Comparativa interna de la escalera de la campaña (balanced_score): r33 0.9271 > r34 0.875 > r36 0.8646 > r37opc 0.8541 > r30d/r35 0.8438 > r38rs/r39 0.8229 > r39dpo 0.7084.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador no se distribuye y el modelo base es Qwen3.5-9B (estimación orientativa para un 9B en bf16: ~18 GB de pesos, sin datos confirmados en esta tarjeta).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (la tarjeta no incluye binarios ni instrucciones de carga).
- Latencia y throughput: no disponibles; el único dato temporal es el runtime de evaluación de 570.9 s para el conjunto de probes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | balanced_score | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r39 | 9B (base) + LoRA r=32 | no disponible | 0.8229 | other | solo tarjeta, sin pesos |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | 9B (base) + LoRA | no disponible | no disponible (retenido como incumbente) | other | solo referencia |
| salad-chaski-frontier-9b-op1-r33 (donante) | 9B (base) + LoRA | no disponible | 0.9271 | other | solo referencia |
| salad-chaski-frontier-9b-op1-r39dpo | 9B (base) + LoRA | no disponible | 0.7084 | other | solo referencia |

No se dispone de comparación con modelos externos a la campaña en la información proporcionada.

## Limitaciones y advertencias

- El modelo no supera la compuerta global: `balanced_score` 0.8229 frente a 0.9322 exigido; el incumbente r20-shrink25 se retiene y el candidato no debe desplegarse.
- Duodécimo resultado RED consecutivo de la campaña; GO count ZERO.
- Erosión severa de control: `control_pass` 0.6875 frente al 0.9375 del donante r33; la calidad de respuesta se degrada con el LR elevado.
- Discriminación entre pares degradada a 0.5 (4/8), frente a 1.0 del donante r33.
- No se distribuyen pesos ni binarios: la tarjeta no es utilizable para inferencia directa, solo como registro de procedencia.
- Licencia "other" sin términos detallados: no se puede confirmar el uso comercial.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Riesgo de alucinación: no cuantificado en la información disponible; los probes `factual_trap` y `unanswerable` obtienen 8/8, pero no equivalen a una evaluación general de factualidad.
- Los datos de entrenamiento son un conjunto congelado de 15388 filas sin documentación de composición en esta tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r39
- Recibo de evaluación (ruta local del autor): /home/stephen/szl_sims/dojo/runs/eval_r39_v3_receipt.json
- Recibo de entrenamiento (ruta local del autor): /home/stephen/szl_sims/dojo/runs/r39_20261209T022406Z/phase_learn_r39_receipt.json
- Paper, blog, repositorio o demo: no disponibles.
