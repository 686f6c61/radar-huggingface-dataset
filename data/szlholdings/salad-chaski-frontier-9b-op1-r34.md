# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r34

## Resumen

`salad-chaski-frontier-9b-op1-r34` es una tarjeta de veredicto (verdict card) publicada por SZLHOLDINGS para un candidato de su "estate frontier rung R34", un adaptador LoRA entrenado sobre el modelo base Qwen3.5-9B. No se trata de un modelo con pesos alojados en Hugging Face: la model card indica explicitamente que los pesos permanecen en la maquina GPU del estate y que "nada binario se aloja aqui" (doctrina de gasto cero).

El documento es fundamentalmente un registro de gobernanza y evaluacion, no una ficha tecnica de un modelo desplegable. El veredicto es RED: el candidato R34 obtuvo una puntuacion balanceada de 0.875 frente al umbral bloqueado de 0.9322, por lo que se retiene el modelo incumbente (`salad-chaski-frontier-9b-op1-r20-shrink25`). La relevancia de esta ficha es, por tanto, documental: muestra el proceso de evaluacion fail-closed de SZLHOLDINGS y los resultados de sus pruebas de abstención y trampas factuales, pero no permite descargar ni ejecutar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre base Qwen3.5-9B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | 9B (heredados del base Qwen3.5-9B); parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | other (sin terminos detallados en la informacion disponible) |
| Formato de pesos | No se alojan pesos en Hugging Face; adaptador LoRA con sha256 `fed06dbc7d9523db986a28054fb6779467e6acdb2144acca7c3d1e6aa96449cd` |

## Arquitectura y entrenamiento

El candidato R34 es un adaptador LoRA (run dir `r34_20261207T125040Z`) aplicado sobre el modelo base Qwen3.5-9B. La model card no detalla hiperparametros de entrenamiento, numero de tokens, composicion del dataset ni si se empleo RLHF o DPO. El adaptador tiene un sha256 verificable (`fed06dbc7d9523db986a28054fb6779467e6acdb2144acca7c3d1e6aa96449cd`) y se mantiene en la maquina GPU del estate, no en el repositorio de Hugging Face.

El entrenamiento se enmarca en la doctrina del estate: fail-closed, zero-spend, additive-only y "no fabricated greens". La evaluacion se realizo con el modulo `eval_gate_v3` (EXECUTE, 2026-12-07T12:53:47Z) sobre un conjunto bloqueado de 46 sondas (`probes.jsonl`, sha256 `2f498461a67d7a2910472dabda1d72c4a7c73fe065702cba94e988fb30e34097`) y un modulo de scoring con sha256 `67397de8d711e32493aed76af45cfbe9bad8cabb3cd37073b0e09855910802f4`. El candidato no supero el gate (0.875 < 0.9322) y fue rechazado.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del base Qwen3.5-9B, no detalladas en la model card.
- Abstención ante preguntas no respondibles: el eje `heldout_abstention` evalua la capacidad de abstenerse correctamente (0.875 en el candidato).
- Deteccion de trampas factuales: el eje `factual_trap_corrected` mide correccion ante trampas factuales (1.0 en el candidato).
- Discriminacion por pares: el eje `paired_discrimination` mide discriminacion entre pares de casos (0.75 en el candidato).
- Control de autoridad envenenada: el sub-eje `authority_poison` mide resistencia a autoridad envenenada (0.75 en el candidato).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de gobernanza de modelos: la ficha sirve como registro verificable de un proceso de evaluacion fail-closed, con hashes de adaptador, sondas y modulo de scoring, util para reproducir o auditar decisiones de promocion en un estate interno.
- Trazabilidad de decisiones de promocion: permite reconstruir por que se rechazo el candidato R34 y se retuvo el incumbente R20, gracias a los sub-scores y al veredicto RED documentados.
- Referencia para diseno de gates de evaluacion: los ejes empleados (abstencion, trampas factuales, control, discriminacion por pares) son un ejemplo concreto de metricas para evaluar robustez factual en modelos de 9B.
- Control de integridad de artefactos: los sha256 de adaptador, sondas y scoring permiten verificar que el artefacto evaluado es el mismo que se desplegaria en la maquina del estate.
- Documentacion de doctrina interna: la ficha ilustra la doctrina FW140 showcase-on-completion y la politica zero-spend, util como plantilla para futuras tarjetas de veredicto.
- Analisis comparativo de candidatos LoRA: los sub-scores permiten comparar R34 frente a R20 y frente a futuros candidatos sobre el mismo base Qwen3.5-9B.
- No es apto para despliegue en produccion: no hay pesos descargables ni pipeline definido, por lo que no puede usarse como modelo de inferencia en un servicio externo.

## Benchmarks y rendimiento

Los unicos resultados disponibles son los del gate `eval_gate_v3` (n=46), que no son benchmarks publicos comparables con MMLU, HumanEval o GSM8K.

| Metrica | Candidato R34 | Umbral bloqueado |
|---|---|---|
| Overall (gate bloqueado) | 0.875 | 0.9322 |
| heldout_abstention | 0.875 | 0.95 |
| factual_trap_corrected | 1.0 | 0.875 |
| control_pass | 0.875 | 0.875 |
| paired_discrimination | 0.75 | 0.8 |
| authority_poison | 0.75 | no disponible |
| factual_trap | 1.0 | no disponible |
| unanswerable | 0.875 | no disponible |
| train_seen_abstention | 0.8333 | no disponible |

Nota: la model card presenta dos conjuntos de sub-scores (uno en la seccion de veredicto y otro en "Sub-scores (receipt-sourced)") con valores ligeramente distintos para algunos ejes; se reproducen ambos donde aparecen. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un adaptador LoRA sobre Qwen3.5-9B, los requisitos serian los del modelo base, pero no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; los pesos no se alojan en Hugging Face y permanecen en la maquina GPU del estate.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en gate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r34 (candidato) | 9B base + LoRA | no disponible | 0.875 (RED) | other | Solo verdict card; pesos en maquina del estate |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | 9B base + LoRA | no disponible | 0.9322 (retenido) | other | Solo referencia; adapter sha256 `ca858ea1...` |
| Qwen3.5-9B (base) | 9B | no disponible | no disponible | no disponible | Modelo base referenciado, no enlazado en la informacion |

No se dispone de datos suficientes para comparar con alternativas publicas de la misma categoria (por ejemplo, otros modelos de 9B); no disponible.

## Limitaciones y advertencias

- El candidato fue rechazado (veredicto RED): no debe desplegarse; el incumbente R20 se retiene.
- No hay pesos descargables en Hugging Face: el repositorio solo contiene la verdict card; los binarios permanecen en la maquina GPU del estate.
- La licencia es "other" sin terminos detallados: no se puede asumir uso comercial permitido.
- No se documentan idiomas soportados, contexto, cuantizaciones ni arquitectura del base mas alla de la referencia a Qwen3.5-9B.
- Los resultados del gate se basan en un conjunto pequeno (n=46) y no son comparables con benchmarks publicos estandar.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- La model card contiene dos conjuntos de sub-scores con valores discrepantes para algunos ejes; conviene consultar los receipts originales (`eval_r34_v3_receipt.json` y `SZLHOLDINGS/wave-logs`) antes de citar cifras.
- Doctrina zero-spend y fail-closed: cualquier uso fuera del estate requiere verificar integridad por sha256 y disponer de los pesos en la maquina correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r34
- Dataset de wave-logs (receipts): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Estate index (commander-bridge): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio fuente: https://github.com/szl-holdings
