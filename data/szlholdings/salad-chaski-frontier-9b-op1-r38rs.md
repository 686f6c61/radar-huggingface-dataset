# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r38rs

## Resumen

salad-chaski-frontier-9b-op1-r38rs es una candidata de la "estate frontier rung" de SZL Holdings, un adaptador LoRA de rango bajo entrenado sobre el modelo base Qwen3.5-9B. La model card publicada no describe un modelo nuevo con pesos propios, sino una tarjeta de veredicto (verdict card) que documenta el resultado de una evaluacion interna: la candidata fue rechazada en la puerta de evaluacion `eval_gate_v3` con una puntuacion balanceada de 0,8229 frente al umbral bloqueado de 0,9322, por lo que se retiene el modelo incumbente `salad-chaski-frontier-9b-op1-r20-shrink25`.

El repositorio no aloja pesos binarios (doctrina "zero-spend"): los pesos permanecen en la maquina GPU del estate y solo se publica la trazabilidad (hashes SHA-256 del adaptador, del modelo base y de los modulos de evaluacion). La relevancia de esta ficha es, por tanto, documental y de gobernanza: ilustra un flujo de evaluacion fail-closed con hashes verificables, no un modelo listo para produccion.

Al no existir pesos descargables ni model card tecnica convencional, la mayoria de especificaciones de arquitectura, contexto, cuantizacion e idiomas no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3.5-9B (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | no disponible (el nombre sugiere base de 9B; no confirmado en la card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | no disponible (no se alojan pesos binarios en el repositorio) |

## Arquitectura y entrenamiento

La candidata es un adaptador LoRA (run dir `r38rs_20261209T012223Z`, adapter sha256 `753ea8f4dab25fbe24bc538daa9017d50b0cd4b3f89434aa750238cfb75333d4`) aplicado sobre el modelo base Qwen3.5-9B. La model card no detalla hiperparametros de entrenamiento (rango del LoRA, datos, numero de tokens, uso de RLHF/DPO ni innovaciones tecnicas), por lo que esos datos no estan disponibles.

Lo relevante desde el punto de vista de evaluacion es el protocolo: la candidata se puntuo con el modulo bloqueado `eval_gate_v3` (probes.jsonl sha256 `2f498461a67d7a2910472dabda1d72c4a7c73fe065702cba94e988fb30e34097`, n=46; scoring module sha256 `67397de8d711e32493aed76af45cfbe9bad8cabb3cd37073b0e09855910802f4`) el 2026-12-09T01:28:15Z. El veredicto fue RED por no superar el umbral del gate, con el incumbente `salad-chaski-frontier-9b-op1-r20-shrink25` (adapter sha256 `ca858ea101835533d8b11157b8180a8059659291f323dc88ceb9ad3c8e470f10`) retenido. La doctrina del estate se declara fail-closed, zero-spend, additive-only y sin falsos positivos ("no fabricated greens").

## Capacidades

- No se documentan capacidades funcionales del modelo en la informacion disponible.
- La model card solo reporta metricas de evaluacion de comportamiento: abstencion en casos no vistos (`heldout_abstention`), correccion de trampas factuales (`factual_trap_corrected`), control (`control_pass`) y discriminacion por pares (`paired_discrimination`).
- No se menciona soporte de tool calling, agentes, vision, audio, modo de pensamiento ni capacidades multilingues.
- El unico comportamiento observable es el resultado del gate de evaluacion, que la candidata no supera.

## Casos de uso

- Auditoria de gobernanza de modelos: el repositorio sirve como registro verificable (hashes SHA-256 de adaptador, base y modulos de evaluacion) para reproducir o auditar el veredicto RED de la candidata sin necesidad de descargar pesos.
- Trazabilidad de experimentos internos: permite enlazar un run de entrenamiento (`r38rs_20261209T012223Z`) con su resultado en el gate y con el incumbente retenido, util en pipelines de seleccion de modelos.
- Referencia de protocolo de evaluacion: el conjunto de sub-scores (abstencion, trampas factuales, control, discriminacion por pares) puede reutilizarse como plantilla para disenar gates de evaluacion propios en entornos con requisitos de abstencion.
- Documentacion de doctrina "zero-spend": ejemplo de publicacion de tarjeta de veredicto sin alojar artefactos binarios, aplicable a organizaciones que quieren publicar resultados sin distribuir pesos.
- Formacion interna: material para explicar por que un modelo se rechaza por umbral (0,8229 < 0,9322) y como se documenta un fail-closed.
- No es adecuado como caso de uso de inferencia en produccion: no hay pesos descargables ni capacidades documentadas.

## Benchmarks y rendimiento

La model card reporta resultados del gate de evaluacion interno `eval_gate_v3` (n=46 probes). No son benchmarks publicos estandar (MMLU, HumanEval, GSM8K), sino metricas propietarias del estate.

| Metrica | Candidata r38rs | Umbral del gate (locked) |
|---|---|---|
| Overall (gate) | 0,8229 (balanced_score) | 0,9322 |
| heldout_abstention | 0,8333 | 0,95 |
| factual_trap_corrected | 1,0 | 0,875 |
| control_pass | 0,8125 | 0,875 |
| paired_discrimination | 0,625 | 0,8 |
| train_seen_abstention | 0,8333 | no disponible |
| authority_poison (sub) | 0,625 | no disponible |
| factual_trap (sub) | 0,875 | no disponible |
| unanswerable (sub) | 1,0 | no disponible |

Veredicto: RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3. La candidata supera el umbral en `factual_trap_corrected` (1,0 frente a 0,875) pero falla en `heldout_abstention`, `control_pass` y `paired_discrimination`. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se alojan pesos; el base se cita como Qwen3.5-9B, pero no se confirma ni se detalla su huella).
- GPU recomendadas: no disponible. La card menciona una "estate GPU box" sin especificar modelo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no hay artefactos descargables; los pesos permanecen en el estate).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Resultado en gate | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r38rs | Candidata LoRA | no disponible (base 9B por nombre) | no disponible | 0,8229 (RED) | other | No (solo tarjeta) |
| salad-chaski-frontier-9b-op1-r20-shrink25 | Incumbente retenido | no disponible | no disponible | no disponible | other | No (solo referencia por hash) |
| Qwen3.5-9B | Modelo base | no disponible en la card | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas publicas de la misma categoria.

## Limitaciones y advertencias

- La candidata no supera el gate de evaluacion interno: balanced_score 0,8229 frente a 0,9322; veredicto RED con incumbente retenido.
- No hay pesos descargables ni artefactos binarios en el repositorio; no es desplegable por terceros.
- La licencia es "other" sin texto de licencia publicado en la informacion disponible; el uso comercial no puede asumirse.
- No se documentan idiomas soportados, contexto, cuantizaciones ni capacidades; cualquier uso en produccion requeriria informacion adicional del autor.
- Las metricas reportadas son de un gate propietario con n=46 probes, no benchmarks publicos comparables; no deben extrapolarse a rendimiento general.
- La model card declara "10th consecutive challenger RED at card time; incumbent GO count ZERO", lo que indica un historial de candidatas rechazadas en esta linea.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Las fechas de creacion (2026-12-09) y actualizacion (2026-12-14) figuran tal cual en los metadatos del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r38rs
- Indice del estate (dataset): https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio del autor: https://github.com/szl-holdings
