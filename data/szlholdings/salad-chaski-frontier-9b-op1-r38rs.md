# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r38rs

## Resumen

salad-chaski-frontier-9b-op1-r38rs es un candidato de adaptador LoRA (no un modelo base completo) desarrollado por SZLHOLDINGS dentro de su programa interno de "estate frontier rung", un pipeline de evaluacion gobernada de modelos. El adaptador se entrena sobre el modelo base Qwen3.5-9B y se presenta como candidato challenger para sustituir al modelo incumbente del estate, salad-chaski-frontier-9b-op1-r20-shrink25. La model card publicada no es una ficha tecnica al uso, sino una tarjeta de veredicto ("verdict card") que documenta el resultado de la evaluacion.

El resultado de la evaluacion es un veredicto RED: el candidato obtuvo un balanced_score de 0,8229 frente al umbral bloqueado de 0,9322 del gate de evaluacion, por lo que se rechaza y se retiene al incumbente. Los pesos no se alojan en Hugging Face (la doctrina del estate es "zero-spend" y los pesos permanecen en la GPU box interna, verificables por sha256); el repositorio es unicamente documental.

Su relevancia es limitada fuera del contexto del estate de SZLHOLDINGS: no hay informacion publica sobre arquitectura, datos de entrenamiento, capacidades generales ni resultados de benchmarks estandar. Es un artefacto de gobernanza de IA mas que un modelo distribuible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre base Qwen3.5-9B) |
| Parametros totales | no disponible (el nombre sugiere base de 9B; no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (pesos no alojados en Hugging Face; adaptador sha256 753ea8f4dab25fbe24bc538daa9017d50b0cd4b3f89434aa750238cfb75333d4) |

## Arquitectura y entrenamiento

La informacion disponible indica que se trata de un adaptador LoRA (run dir r38rs_20261209T012223Z) entrenado sobre el modelo base Qwen3.5-9B. No se detalla la composicion del dataset, el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. El adaptador tiene sha256 753ea8f4dab25fbe24bc538daa9017d50b0cd4b3f89434aa750238cfb75333d4.

El entrenamiento se enmarca en una doctrina interna de "fail-closed, zero-spend, additive-only, no fabricated greens", con evaluacion mediante modulos bloqueados: probes.jsonl (sha256 2f498461a67d7a2910472dabda1d72c4a7c73fe065702cba94e988fb30e34097, n=46) y un modulo de scoring (sha256 67397de8d711e32493aed76af45cfbe9bad8cabb3cd37073b0e09855910802f4). No se especifican innovaciones tecnicas de arquitectura mas alla del uso de LoRA.

## Capacidades

- No se documentan capacidades generales de generacion, razonamiento, codigo o matematicas en la informacion disponible.
- La evaluacion se centra en comportamiento de abstención y robustez ante trampas factuales: sub-scores de heldout_abstention, factual_trap_corrected, control_pass y paired_discrimination.
- No se menciona soporte de tool calling ni function calling.
- No se menciona soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues.
- El candidato fallo el gate de evaluacion (veredicto RED), por lo que no se recomienda su uso en produccion.

## Casos de uso

- Evaluacion interna de gobernanza: el artefacto sirve como registro auditable de un intento de challenger rechazado, con recibos sha256 verificables.
- Investigacion de metodos de abstención: los sub-scores de heldout_abstention (0,8333) y unanswerable (1,0) pueden informar estudios sobre calibracion de la abstención en modelos ajustados con LoRA.
- Analisis de robustez ante trampas factuales: el sub-score factual_trap_corrected (1,0) es un punto de partida para estudiar la correccion de errores factuales inducidos.
- Reproducibilidad de pipelines de evaluacion: los modulos bloqueados (probes.jsonl y scoring) permiten replicar el gate en otros candidatos del estate.
- Documentacion de doctrina fail-closed: sirve como ejemplo de publicacion de veredictos negativos sin fabricar resultados positivos.
- No se recomienda su uso en aplicaciones de produccion, atencion al cliente, generacion de codigo ni despliegue general, dado el veredicto RED y la ausencia de pesos publicos.

## Benchmarks y rendimiento

Los unicos datos disponibles son los del gate interno eval_gate_v3 (EXECUTE, 2026-12-09T01:28:15Z), no comparables con benchmarks publicos estandar:

| Metrica | Valor |
|---|---|
| Gate overall (locked) | 0,9322 |
| Candidate balanced_score | 0,8229 |
| heldout_abstention | 0,8333 |
| authority_poison | 0,625 |
| factual_trap | 0,875 |
| unanswerable | 1,0 |
| factual_trap_corrected | 1,0 |
| control_pass | 0,8125 |
| paired_discrimination | 0,625 |
| train_seen_abstention | 0,8333 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (los pesos no se alojan en Hugging Face; permanecen en la GPU box interna del estate).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r38rs | no disponible | no disponible | balanced_score 0,8229 (gate interno) | other | solo card, pesos no publicos |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | no disponible | no disponible | gate overall 0,9322 | other | interno del estate |
| Qwen3.5-9B (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks publicos para establecer comparaciones con modelos de la misma categoria.

## Limitaciones y advertencias

- Veredicto RED: el candidato no supera el gate de evaluacion (0,8229 frente a 0,9322) y el incumbente se retiene.
- Decimo challenger consecutivo rechazado en el estate; el conteo de aprobados (GO) del incumbente es cero en el momento de publicacion de la card.
- Los pesos no estan publicados: no es posible descargar, ejecutar ni auditar el modelo fuera del estate.
- Licencia "other": no se especifican terminos de uso comercial; debe consultarse al autor.
- Sin informacion sobre sesgos, idiomas, contexto o alucinacion mas alla de las metricas internas.
- El sub-score authority_poison (0,625) y paired_discrimination (0,625) son los mas bajos, lo que indica debilidades en robustez ante autoridad falsa y discriminacion de pares.
- No apto para produccion segun la propia doctrina fail-closed del autor.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r38rs
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
