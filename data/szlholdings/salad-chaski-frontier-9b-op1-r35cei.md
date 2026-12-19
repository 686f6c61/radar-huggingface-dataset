# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r35cei

## Resumen

`salad-chaski-frontier-9b-op1-r35cei` es una tarjeta de veredicto (verdict card) publicada por SZLHOLDINGS dentro de su doctrina interna de "governed-AI estate". No se trata de un modelo con pesos alojados en Hugging Face: el autor indica explicitamente que los pesos permanecen en su propia GPU box y que no se hospeda ningun binario en el Hub ("zero-spend doctrine"). El identificador sugiere un modelo de 9.000 millones de parametros, pero la informacion disponible no confirma arquitectura, parametros reales ni configuracion de contexto.

El contenido de la model card es, en la practica, un registro de evaluacion: un adaptador LoRA candidato (`r35cei`) sobre una base identificada como Qwen3.5-9B, evaluado con un gate interno llamado `eval_gate_v3` el 8 de diciembre de 2026. El resultado es **RED**: la puntuacion balanceada del candidato (0,6666) queda por debajo del umbral bloqueado (0,9322), por lo que se retiene el modelo incumbente (`salad-chaski-frontier-9b-op1-r20-shrink25`). La relevancia actual es, por tanto, documental y de trazabilidad, no de uso como modelo desplegable.

En resumen: ficha de un candidato rechazado en un pipeline interno de evaluacion, sin artefactos descargables, sin pipeline declarado, sin idiomas declarados y con una licencia `other` sin texto especificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere base Qwen3.5-9B y adaptador LoRA, no confirmado en la card) |
| Parametros totales | no disponible (el nombre indica "9b", sin confirmacion tecnica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (sin texto de licencia especificado en la informacion disponible) |
| Formato de pesos | no se hospedan pesos en el Hub; el autor indica que residen en su propia GPU box, verificables por sha256 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base ni del adaptador mas alla de dos menciones: el candidato se identifica como un LoRA (`r35cei`, directorio de ejecucion `r35cei_20261207T231025Z`, sha256 del adaptador `0d7c5c7deddfe81f78878df02f1f528ade27836efbebc013ff9956a6c2fbcce8`) y la base se nombra como `Qwen3.5-9B`. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento.

El proceso de evaluacion si esta documentado con hashes: los modulos bloqueados del gate incluyen `probes.jsonl` (sha256 `2f498461a67d7a2910472dabda1d72c4a7c73fe065702cba94e988fb30e34097`, n=46) y un modulo de scoring (sha256 `67397de8d711e32493aed76af45cfbe9bad8cabb3cd37073b0e09855910802f4`). El autor declara que la fuente del recibo es una copia archivada en su maquina (`eval_r35cei_v3_receipt_ARCHIVED.json`) y que este fue el rung RED con la puntuacion mas baja (`control_pass` 0,5). La doctrina declarada es "fail-closed, zero-spend, additive-only, no fabricated greens".

## Capacidades

- No hay descripcion de capacidades funcionales en la informacion disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta soporte multilingue ni idiomas cubiertos.
- No se documenta modo de razonamiento (thinking), vision, audio ni ninguna capacidad especial.
- Lo unico verificable son los sub-scores del gate interno: `heldout_abstention` 0,8333 (authority_poison 0,75, factual_trap 1,0, unanswerable 0,75), `factual_trap_corrected` 1,0, `control_pass` 0,5, `paired_discrimination` 0,625 y `train_seen_abstention` 0,8333. Estos miden comportamiento de abstencion y discriminacion en un conjunto de 46 sondas, no capacidades generales.

## Casos de uso

- Trazabilidad de evaluacion interna: el artefacto sirve para auditar por que un candidato LoRA fue rechazado frente al incumbente, con hashes de adaptador, sondas y modulo de scoring. Es su uso principal y el unico respaldado por la informacion disponible.
- Reproduccion de gates de evaluacion: los hashes publicados de `probes.jsonl` y del modulo de scoring permiten a un equipo interno verificar que la evaluacion se ejecuto sobre el mismo conjunto de 46 sondas.
- Control de regresiones en pipelines de adaptadores: el esquema de sub-scores (abstencion, trampas factuales, control, discriminacion pareada) es reutilizable como plantilla de gate para comparar nuevos LoRA contra un incumbente fijo.
- Documentacion de politicas "fail-closed": la card ejemplifica un criterio de promocion estricto (umbral 0,9322) y el registro explicito de retencion del incumbente cuando el candidato no lo alcanza.
- Auditoria de procedencia: los sha256 de adaptador, sondas y scoring permiten reconstruir la cadena de custodia de una decision de promocion o rechazo.
- Referencia para diseno de evaluaciones de abstencion: las categorias `authority_poison`, `factual_trap` y `unanswerable` son un punto de partida concreto para construir conjuntos de prueba de comportamiento abstención en asistentes factuales.

No se recomienda su uso como modelo generativo en produccion: no hay pesos descargables ni especificaciones que permitan desplegarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son los del gate interno `eval_gate_v3`:

| Metrica | Candidato r35cei | Umbral bloqueado / incumbente |
|---|---|---|
| overall (locked gate) | no disponible para el candidato | 0,9322 |
| balanced_score | 0,6666 | 0,9322 (umbral) |
| heldout_abstention | 0,8333 | 0,95 |
| factual_trap_corrected | 1,0 | 0,875 |
| control_pass | 0,5 | 0,875 |
| paired_discrimination | 0,625 | 0,8 |
| train_seen_abstention | 0,8333 | no disponible |

Nota: la card mezcla en el texto dos conjuntos de cifras (las del encabezado de veredicto y las de "Sub-scores (receipt-sourced)"); ambas se reproducen tal cual, sin reconciliarlas, porque la informacion disponible no aclara cual corresponde a la ejecucion final. El veredicto registrado es `RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. No hay pesos publicados ni especificaciones de cuantizacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; el autor indica que los pesos permanecen en su propia GPU box y no se hospedan en el Hub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r35cei | no disponible (nombre sugiere 9B) | no disponible | Candidato RED, no promovido | other | No (solo en la GPU box del autor) |
| salad-chaski-frontier-9b-op1-r20-shrink25 | no disponible | no disponible | Incumbente retenido | no disponible | No indicada; adaptador sha256 `ca858ea101835533d8b11157b8180a8059659291f323dc88ceb9ad3c8e470f10` |
| Qwen3.5-9B (base nombrada) | no disponible en esta informacion | no disponible | Base de referencia | no disponible en esta informacion | No indicada en esta informacion |

No se dispone de datos suficientes para comparar rendimiento con alternativas publicas de la misma categoria; la informacion disponible solo permite comparar el candidato con el incumbente dentro del mismo estate.

## Limitaciones y advertencias

- No hay pesos descargables: el modelo no es utilizable fuera de la infraestructura del autor.
- Veredicto RED: el candidato no supero el gate interno (balanced_score 0,6666 frente a 0,9322) y fue rechazado en favor del incumbente.
- Inconsistencia en las cifras publicadas: la card presenta dos conjuntos de sub-scores distintos para la misma evaluacion, sin aclarar cual es el definitivo.
- Recibo archivado: el autor declara que la fuente es una copia archivada en su maquina, no un recibo en vivo.
- Conjunto de evaluacion muy pequeno: n=46 sondas, lo que limita la significacion estadistica de los sub-scores.
- Licencia `other` sin texto especificado: no se conocen condiciones de uso comercial, redistribucion ni atribucion.
- Sin idiomas declarados: no se puede asumir cobertura multilingue.
- Sin pipeline declarado en el Hub: no hay tarea asociada ni inferencia disponible.
- Riesgo de confusion: el identificador sugiere un modelo de 9B desplegable, pero el artefacto es una tarjeta de veredicto; no debe tratarse como un checkpoint.
- Sesgos y alucinacion: no evaluados ni documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r35cei
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Fuente de registro: https://github.com/szl-holdings
