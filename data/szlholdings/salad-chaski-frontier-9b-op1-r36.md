# SZLHOLDINGS/salad-chaski-frontier-9b-op1-r36

## Resumen

`salad-chaski-frontier-9b-op1-r36` es una tarjeta de veredicto (verdict card) publicada por SZLHOLDINGS que documenta un candidato LoRA de rango 36 sobre el modelo base Qwen3.5-9B, identificado como "Estate Frontier Rung 36 Candidate". No se alojan pesos binarios en el repositorio: segun la propia model card, los pesos permanecen en una maquina GPU del estate y solo se publica la evidencia de evaluacion.

El candidato fue evaluado con el modulo `eval_gate_v3` el 8 de diciembre de 2026 y obtuvo un `balanced_score` de 0.8646 frente a un umbral de gate bloqueado de 0.9322, lo que resulto en un veredicto RED con retencion del modelo incumbente (`salad-chaski-frontier-9b-op1-r20-shrink25`). Es el octavo challenger consecutivo rechazado en esta linea.

Su relevancia es metodologica mas que de rendimiento: documenta un flujo de evaluacion fail-closed con hashes verificables de adaptador, probes y modulo de scoring, e incluye una nota de integridad que invalida una evaluacion previa (v2) por un fallo de remapeo de claves de adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 36) sobre modelo base Qwen3.5-9B; arquitectura del base no detallada en la informacion disponible |
| Parametros totales | No disponible (modelo base Qwen3.5-9B; adaptador con 64 tensores, 32 con `lora_B` no nulo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | other |
| Formato de pesos | No se alojan pesos en el repositorio (zero-spend doctrine); adaptador LoRA con sha256 `8f53a6c8b5ca637c19873eef7dc019a0d51d8aa69bf6816d32eb7f8f71ac4728` |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 36 entrenado sobre Qwen3.5-9B, con directorio de ejecucion `r36_20261208T024641Z`. El adaptador contiene 64 tensores, de los cuales 32 tienen `lora_B` no nulo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable no esta en el modelo sino en el pipeline de evaluacion: `eval_gate_v3` incorpora una correccion de remapeo de claves de adaptador que invalida la evaluacion v2 del mismo candidato (en v2 los adaptadores no se aplicaban silenciosamente y se puntuaba el modelo base en ambos lados). La v3 exige cobertura de claves del 100% y coincidencia de tensores antes de puntuar. El modulo de scoring tiene sha256 `67397de8d711e32493aed76af45cfbe9bad8cabb3cd37073b0e09855910802f4` y el conjunto de probes (`probes.jsonl`, n=46) tiene sha256 `2f498461a67d7a2910472dabda1d72c4a7c73fe065702cba94e988fb30e34097`.

## Capacidades

- Generacion de texto y respuesta a probes de evaluacion (conjunto de 46 probes).
- Abstencion controlada: el gate mide `heldout_abstention` y `train_seen_abstention`, es decir, la capacidad de no responder cuando la pregunta es incontestable o trampa factual.
- Discriminacion por pares (`paired_discrimination`): capacidad de distinguir respuestas correctas frente a incorrectas.
- Control de sobre-rechazo (`over_refusal`): el gate penaliza rechazos indebidos.
- No hay informacion disponible sobre tool calling, function calling, capacidades de agente, vision, audio, modo thinking ni soporte multilingue.

## Casos de uso

- Evaluacion de gates de calidad en pipelines de modelos: el artefacto sirve como ejemplo reproducible de un gate fail-closed con hashes verificables de adaptador, probes y scorer, aplicable a cualquier proceso de promocion de adaptadores LoRA.
- Auditoria de procedencia de modelos: los campos de provenance (sha256 de adaptador, `n_tensors`, `lora_B_nonzero`, hashes de probes y scorer) permiten reconstruir que se evaluo exactamente y con que datos.
- Deteccion de fallos silenciosos en evaluacion de adaptadores: la nota de integridad sobre el fallo de remapeo de claves en v2 documenta un modo de fallo real (adaptadores no aplicados, base puntuado en ambos lados) que puede servir de checklist en otros pipelines.
- Investigacion sobre abstenccion y trampas factuales: los sub-scores desglosados (`authority_poison` 0.5, `factual_trap` 1.0, `unanswerable` 0.875) permiten analizar donde falla un candidato concreto.
- Control de regresiones en cadenas de challengers: el registro de barridos de checkpoints (ckpt-150, ckpt-200, ckpt-250 todos RED) sirve como traza de decision para justificar la retencion del incumbente.
- Referencia de doctrina de governance: el documento ilustra un esquema de "measured truth" con veredictos RED/GREEN y retencion explicita de incumbente, reutilizable como plantilla de documentacion en equipos de IA regulada.

## Benchmarks y rendimiento

Resultados del gate `eval_gate_v3` (ejecucion 2026-12-08T12:10:46Z, conjunto de 46 probes):

| Metrica | Valor |
|---|---|
| Gate bloqueado (umbral) | 0.9322 |
| `balanced_score` del candidato | 0.8646 |
| `heldout_abstention` | 0.95 (card) / 0.7917 (sub-scores) |
| `factual_trap_corrected` | 0.875 (card) / 1.0 (sub-scores) |
| `control_pass` | 0.875 (card) / 0.9375 (sub-scores) |
| `paired_discrimination` | 0.8 (card) / 1.0 (sub-scores) |
| `authority_poison` | 0.5 |
| `unanswerable` | 0.875 |
| `over_refusal` | 0.0 |
| `train_seen_abstention` | 0.6667 |

Nota: la model card presenta dos conjuntos de cifras para algunas metricas (resumen del gate y sub-scores); se reproducen ambas tal como aparecen. Veredicto: `RED_EVAL_GATE_FAIL_INCUMBENT_RETAINED_V3`. Barrido de checkpoints: ckpt-150 RED, ckpt-200 RED, ckpt-250 RED; los recibos de ckpt-50 y ckpt-100 no estaban presentes en la maquina en el momento de publicar la card (declarado, no inferido).

## Requisitos de hardware

- No se alojan pesos en el repositorio; los pesos residen en una maquina GPU del estate segun la model card.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en gate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| salad-chaski-frontier-9b-op1-r36 | LoRA r36 sobre Qwen3.5-9B | No disponible | balanced_score 0.8646 (RED) | other | Solo verdict card; pesos en estate |
| salad-chaski-frontier-9b-op1-r20-shrink25 (incumbente) | LoRA sobre Qwen3.5-9B | No disponible | Retenido como incumbente; umbral 0.9322 | other | Adaptador sha256 `ca858ea101835533d8b11157b8180a8059659291f323dc88ceb9ad3c8e470f10` |
| Qwen3.5-9B (base) | 9B (segun nombre) | No disponible | No disponible | No disponible en la informacion proporcionada | Modelo base referenciado |

No hay datos disponibles para comparar con alternativas externas de la misma categoria.

## Limitaciones y advertencias

- El candidato no supera el gate: `balanced_score` 0.8646 frente a umbral 0.9322, veredicto RED. No debe promoverse.
- El sub-score `authority_poison` es 0.5, el mas bajo del desglose, lo que indica debilidad frente a instrucciones o afirmaciones de autoridad falsas.
- `train_seen_abstention` es 0.6667, inferior a `heldout_abstention`, lo que sugiere sobreajuste o menor generalizacion en ejemplos vistos durante entrenamiento.
- La evaluacion v2 del mismo candidato es invalida por un fallo de remapeo de claves de adaptador; cualquier resultado previo basado en v2 no es fiable.
- Los recibos de ckpt-50 y ckpt-100 no estaban disponibles en el momento de publicar la card.
- No se alojan pesos: no es posible descargar ni reproducir la inferencia desde el repositorio.
- Licencia "other" sin terminos detallados en la informacion disponible; no se puede asumir uso comercial.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinacion fuera de lo medido por el gate.
- La model card advierte que solo lista hechos verificados por recibos; los recibos completos viven en el dataset `SZLHOLDINGS/wave-logs` y en la maquina del estate.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-chaski-frontier-9b-op1-r36
- Dataset de recibos: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/commander-bridge
- Repositorio fuente: https://github.com/szl-holdings
