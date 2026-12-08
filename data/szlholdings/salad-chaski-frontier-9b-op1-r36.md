# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r36

## Resumen

salad-chaski-frontier-9b-op1-r36 es un candidato de adaptador LoRA desarrollado por SZLHOLDINGS dentro de su doctrina interna de evaluación de modelos para "estate". No se distribuye como modelo completo: el repositorio de Hugging Face no aloja pesos binarios, sino una tarjeta de veredicto que documenta el resultado de una puerta de evaluación automatizada (eval_gate_v3). El adaptador se entrena sobre el modelo base Qwen3.5-9B, del que hereda arquitectura y capacidades, pero el autor no publica detalles de arquitectura ni de entrenamiento más allá de los metadatos del LoRA.

El resultado documentado es un veredicto RED: el candidato r36 obtuvo una puntuación equilibrada de 0,8646 frente al umbral bloqueado de 0,9322, por lo que el modelo incumbente (salad-chaski-frontier-9b-op1-r20-shrink25) se mantiene. Se trata del octavo challenger consecutivo rechazado. El interés de esta ficha es, por tanto, documental: muestra un flujo de evaluación fail-closed con recibos verificables por hash, más que un modelo listo para uso general.

La relevancia práctica es limitada para terceros, ya que los pesos no están disponibles y la licencia es "other" sin términos publicados. Sirve como ejemplo de gobernanza de modelos y de evaluación de adaptadores con control de integridad (remap de claves de adaptador, cobertura del 100 % de tensores).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre base Qwen3.5-9B (arquitectura del base no detallada en la informacion) |
| Parametros totales | no disponible (adaptador LoRA: 64 tensores, 32 con lora_B distinto de cero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B, no confirmada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no publicados) |
| Formato de pesos | adaptador LoRA (no alojado en Hugging Face; residen en la GPU box del estate) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (run r36_20261208T024641Z) con sha256 8f53a6c8b5ca637c19873eef7dc019a0d51d8aa69bf6816d32eb7f8f71ac4728, compuesto por 64 tensores de los cuales 32 tienen lora_B distinto de cero. El modelo base es Qwen3.5-9B. La tarjeta no especifica rango del LoRA, capas objetivo, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La innovación documentada no está en el entrenamiento sino en el pipeline de evaluación: eval_gate_v3 incorpora una corrección de remap de claves del adaptador que invalida la evaluación v2 previa (en la que los adaptadores no se aplicaban silenciosamente y se puntuaba el modelo base en ambos lados). La v3 exige cobertura del 100 % de claves y coincidencia de tensores antes de puntuar. Los módulos de evaluación están bloqueados por hash: probes.jsonl (n=46, sha256 2f498461...) y módulo de scoring (sha256 67397de8...).

## Capacidades

- Generación de texto y respuesta a preguntas, heredadas del base Qwen3.5-9B.
- Abstención calibrada: la evaluación mide heldout_abstention, factual_trap y unanswerable, es decir, la capacidad de no responder cuando la información no está disponible.
- Discriminación por pares (paired_discrimination): capacidad de distinguir respuestas correctas de incorrectas en pares.
- Control de sobre-rechazo (over_refusal): la métrica control_pass mide que no se rechacen preguntas respondibles.
- No se documentan tool calling, capacidades de agente, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Evaluación de gobernanza de modelos: el repositorio sirve como plantilla para implementar puertas de evaluación fail-closed con recibos verificables por hash antes de promover un adaptador a producción.
- Auditoría de integridad de adaptadores: el remap de claves y la comprobación de cobertura de tensores pueden reutilizarse para detectar adaptadores que no se aplican correctamente en pipelines de inferencia.
- Investigación sobre abstención: las métricas de heldout_abstention y factual_trap permiten estudiar el comportamiento de rechazo calibrado en modelos de 9B.
- Control de sobre-rechazo en asistentes: la métrica over_refusal (0,0 en el candidato) es directamente aplicable al diseño de sistemas que deben responder sin rechazar en exceso.
- Reproducibilidad de experimentos: los hashes de probes y scoring permiten replicar la evaluación si se dispone del dataset wave-logs.
- No se recomienda su uso como modelo de producción para terceros: los pesos no están alojados y el veredicto es RED.

## Benchmarks y rendimiento

Resultados de la puerta de evaluación eval_gate_v3 (2026-12-08T12:10:46Z), según la tarjeta:

| Metrica | Candidato r36 | Gate bloqueado / incumbente |
|---|---|---|
| overall (balanced_score) | 0,8646 | 0,9322 |
| heldout_abstention | 0,7917 | 0,95 |
| factual_trap_corrected | 1,0 | 0,875 |
| control_pass | 0,9375 | 0,875 |
| paired_discrimination | 1,0 | 0,8 |
| train_seen_abstention | 0,6667 | no disponible |
| authority_poison (sub) | 0,5 | no disponible |
| factual_trap (sub) | 1,0 | no disponible |
| unanswerable (sub) | 0,875 | no disponible |
| over_refusal (sub) | 0,0 | no disponible |

Veredicto: RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3. Barrido de checkpoints: ckpt-150, ckpt-200 y ckpt-250 en RED; ckpt-50 y ckpt-100 sin recibos en el momento de publicar la tarjeta.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa del base Qwen3.5-9B, la inferencia en FP16 requeriría aproximadamente 18-20 GB, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; un modelo de 9B en cuantización de 4 bits podría caber en GPUs de 24 GB, pero no hay datos del autor.
- Opciones de despliegue: no disponible. Los pesos residen en la "estate GPU box" del autor y no se alojan en Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r36 | LoRA sobre Qwen3.5-9B | no disponible | other | No (solo tarjeta) |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | LoRA sobre Qwen3.5-9B | no disponible | other | No (solo tarjeta) |
| Qwen3.5-9B (base) | 9B | no disponible en esta ficha | según Qwen | Sí, en el repositorio del autor original |

La comparación con alternativas de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Veredicto RED: el modelo no superó la puerta de evaluación y el incumbente se mantiene; no debe considerarse un modelo promocionado.
- Pesos no disponibles: el repositorio no aloja binarios, solo la tarjeta de veredicto; no es desplegable por terceros.
- Licencia "other" sin términos publicados: no se puede confirmar el uso comercial.
- Idiomas no declarados: no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación: la métrica factual_trap_corrected es 1,0, pero la abstención en heldout es baja (0,7917) y authority_poison es 0,5, lo que indica debilidad ante fuentes de autoridad contaminadas.
- Sesgos conocidos: no documentados.
- Integridad: la evaluación v2 de este candidato es inválida según el autor; solo la v3 es fiable.
- Checkpoints 50 y 100 sin recibos: no se puede verificar su comportamiento.
- Contexto y límites de idioma: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r36
- Dataset de recibos: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.
