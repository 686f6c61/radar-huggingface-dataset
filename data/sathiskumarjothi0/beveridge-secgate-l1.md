# sathiskumarjothi0/Beveridge-SecGate-L1

## Resumen

Beveridge-SecGate-L1 es un modelo de decisión calibrado de 398 millones de parámetros desarrollado por Sathiskumar Jothi (Big Data Science & Technology Limited, Reino Unido) dentro del proyecto Beveridge. No es un modelo generativo de propósito general: es una "puerta de decisión" (decision gate) especializada en el triaje de hallazgos de escáneres de seguridad. Responde cinco preguntas tipadas sobre un hallazgo —si es real, si es alcanzable en contexto, su prioridad, la acción recomendada y si un humano debe decidir— emitiendo una probabilidad calibrada para cada respuesta.

El modelo se construye sobre Beveridge-Large-C (Apache-2.0), a su vez derivado de ModernBERT-large, y se distribuye con la librería propia `bev-decisions`. Su relevancia reside en la calibración: un umbral de enrutamiento fijado de antemano convierte la probabilidad en una decisión operativa (resolver en solitario o escalar a una persona), lo que permite automatizar parte del triaje manteniendo una tasa de acierto controlada.

La selección del checkpoint se hizo con una regla fijada antes del entrenamiento y la evaluación se realizó una sola vez sobre un conjunto de test sellado, lo que reduce el riesgo de sobreajuste a las métricas reportadas. El modelo se describe en el Paper 3 del proyecto ("Calibrated Decision Gates for Agentic Vulnerability Triage"), cuyo preprint está pendiente de enlace público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de ModernBERT-large via Beveridge-Large-C) |
| Parametros totales | 398.229.261 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria de inferencia | bev-decisions (requiere torch y transformers 5.20.0) |
| Modelo base | sathiskumarjothi0/Beveridge-Large-C |
| Tamano del repositorio | 1.6 GB |
| Fecha de publicacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo parte de Beveridge-Large-C, un modelo derivado de ModernBERT-large (arquitectura transformer encoder con atención bidireccional), y se ajusta como cabecera de decisión con preguntas tipadas. Cada pregunta admite un tipo distinto: `noul` (respuesta binaria o de probabilidad libre) para "real", "reachable" y "human"; y `choice` con criterios explícitos para "priority" (critical/high/medium/low) y "action" (fix_now/fix_next_cycle/accept_risk/false_positive/escalate_to_human). La salida es una probabilidad por respuesta, no texto libre.

El entrenamiento emplea datos de hallazgos de escáneres de seguridad en formato JSON documentado en el dataset card Beveridge-SecGate-Findings. La selección del checkpoint siguió una regla fijada antes del entrenamiento: ningún grupo de habilidad general podía caer más de 2 puntos, y entre los candidatos se eligió el de mayor automatización al 95% sobre validación. La evaluación se realizó una única vez sobre un test sellado abierto el 2026-12-01. La calibración se ajustó sobre validación (validation-fitted calibration). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria calibrada de hallazgos de seguridad: determina si un hallazgo es real (no falso positivo) con una probabilidad asociada.
- Evaluación de alcanzabilidad contextual: estima si el hallazgo es explotable en el contexto del activo concreto (exposición, rol, capa).
- Asignación de prioridad en cuatro niveles: critical, high, medium y low, con criterios explícitos.
- Recomendación de acción entre cinco opciones: fix_now, fix_next_cycle, accept_risk, false_positive y escalate_to_human.
- Decisión de escalado a humano: indica si una persona debe revisar el caso, lo que habilita flujos human-in-the-loop.
- Enrutamiento por umbral: convierte la probabilidad calibrada en una ruta operativa (decisión autónoma o escalado) según un umbral validado.
- Procesamiento por lotes: la API `decide_batch` acepta múltiples pares (hallazgo, preguntas) en una sola llamada.
- Soporte de metadatos de escáner: consume campos como título, herramientas, severidad por herramienta, CVE, CWE, KEV, EPSS y contexto de activo.
- Idioma: únicamente inglés.

## Casos de uso

- Triaje automatizado de hallazgos de escáneres: el modelo recibe el JSON del hallazgo (nuclei, severidad, CVE, CWE, KEV, EPSS, contexto de activo) y devuelve probabilidades de realidad, alcanzabilidad, prioridad y acción. Es adecuado porque su calibración permite fijar un umbral de aceptación y automatizar solo la fracción de casos que supera el 95% de acierto validado.
- Enrutamiento human-in-the-loop en un SOC: la pregunta "human" y el umbral de enrutamiento permiten derivar automáticamente a un analista solo los hallazgos ambiguos, reduciendo la carga de revisión manual sin renunciar al control humano en los casos dudosos.
- Priorización de colas de remediación: con la salida de prioridad y acción, un equipo de vulnerabilidades puede ordenar el backlog y decidir qué se corrige en el ciclo actual, qué se acepta como riesgo y qué se marca como falso positivo, usando las probabilidades como señal de confianza.
- Filtrado de falsos positivos en pipelines de CI/CD: integrado como paso previo a la creación de tickets, el modelo descarta hallazgos con alta probabilidad de falso positivo antes de que lleguen al equipo de desarrollo, reduciendo el ruido en el gestor de incidencias.
- Triage en entornos con datos sensibles: al ser un modelo local de 398M parámetros, puede desplegarse en infraestructura propia sin enviar hallazgos ni metadatos de activos a servicios externos, lo que encaja con requisitos de confidencialidad.
- Evaluación de nuevos activos o grupos de vulnerabilidad: la métrica de automatización al 95% sobre el subconjunto PRIMARY (nuevos objetivos y nuevos grupos) permite estimar de antemano qué fracción de hallazgos nuevos puede gestionarse de forma autónoma antes de desplegar el modelo en un estado nuevo.
- Auditoría y trazabilidad de decisiones: al emitir probabilidades calibradas y no texto libre, las decisiones son reproducibles y auditables, lo que facilita el registro y la revisión posterior de por qué un hallazgo se escaló o se resolvió automáticamente.

## Benchmarks y rendimiento

Resultados del test sellado (abierto una vez el 2026-12-01; calibración ajustada sobre validación; intervalos de confianza bootstrap sobre hallazgos). "Automatización al 95%" es la fracción de respuestas, de mayor a menor confianza, que puede aceptarse manteniendo al menos un 95% de acierto.

| Subconjunto | Modelo | Respuestas | Precision % [IC 95%] | ECE | Automatizacion al 95% [IC 95%] |
|---|---|---|---|---|---|
| all (2499) | bev-m6-l1 | 8183 | 84.05 [83.01, 84.96] | 0.0289 | 65.0 [61.8, 68.6] |
| all (2499) | bev-large-c | 8183 | 58.58 [57.53, 59.56] | 0.1426 | 0.1 [0.0, 0.2] |
| all (2499) | bev-pro-c | 8183 | 57.91 [56.98, 58.74] | 0.0957 | 22.1 [20.3, 23.3] |
| all (2499) | judge-gemma4-31b | 8183 | 73.65 [72.57, 74.67] | 0.1804 | 0.0 [0.0, 0.1] |
| all (2499) | judge-qwen3.8-27b | 8183 | 73.91 [72.74, 75.08] | 0.1634 | 1.8 [1.4, 2.2] |
| temporal hold-out (1368) | bev-m6-l1 | 4875 | 92.23 [91.43, 92.94] | 0.0676 | 92.3 [89.4, 94.3] |
| temporal hold-out (1368) | bev-large-c | 4875 | 66.91 [66.1, 67.74] | 0.2523 | 35.3 [33.6, 37.0] |
| temporal hold-out (1368) | bev-pro-c | 4875 | 57.66 [56.65, 58.68] | 0.1336 | 25.3 [24.1, 26.7] |
| temporal hold-out (1368) | judge-gemma4-31b | 4875 | 75.63 [74.54, 76.71] | 0.1832 | 0.0 [0.0, 0.1] |
| temporal hold-out (1368) | judge-qwen3.8-27b | 4875 | 76.66 [75.45, 77.91] | 0.1537 | 2.5 [2.0, 3.1] |
| unseen lab, all (1131) | bev-m6-l1 | 3308 | 72.01 [70.27, 73.99] | 0.0404 | 32.9 [24.6, 40.0] |
| unseen lab, all (1131) | bev-large-c | 3308 | 46.31 [44.65, 47.91] | 0.0473 | 0.2 [0.1, 0.5] |
| unseen lab, all (1131) | bev-pro-c | 3308 | 58.28 [56.62, 59.87] | 0.0854 | 13.7 [10.2, 18.3] |
| unseen lab, all (1131) | judge-gemma4-31b | 3308 | 70.74 [68.87, 72.78] | 0.2072 | 0.1 [0.0, 1.6] |
| unseen lab, all (1131) | judge-qwen3.8-27b | 3308 | 69.86 [67.75, 71.99] | 0.2019 | 0.6 [0.2, 2.1] |
| unseen lab, PRIMARY (578) | bev-m6-l1 | 1854 | 67.15 [64.52, 69.66] | 0.0714 | 32.3 [24.9, 37.8] |
| unseen lab, PRIMARY (578) | bev-large-c | 1854 | 39.75 [37.25, 42.02] | 0.134 | 0.4 [0.2, 1.0] |
| unseen lab, PRIMARY (578) | bev-pro-c | 1854 | 55.77 [53.59, 57.89] | 0.122 | 7.4 [5.2, 11.3] |
| unseen lab, PRIMARY (578) | judge-gemma4-31b | 1854 | 65.05 [62.45, 67.55] | 0.2653 | 4.5 [0.0, 11.1] |
| unseen lab, PRIMARY (578) | judge-qwen3.8-27b | 1854 | 62.94 [59.89, 65.89] | 0.2754 | 0.8 [0.4, 6.6] |

Comparación con la línea base de mayoría de entrenamiento (calculada tras la apertura a partir de etiquetas, sin respuesta del modelo):

| Subconjunto | Respuestas | Precision mayoria % | Precision M6-L1 % | Diferencia (puntos) |
|---|---|---|---|---|
| all | 8183 | 75.44 | 84.05 | 8.61 |
| temporal hold-out | 4875 | 85.25 | 92.23 | 6.98 |
| unseen lab, all | 3308 | 60.97 | 72.01 | 11.04 |
| unseen lab, PRIMARY | 1854 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 398M parámetros en safetensors (fp32) el peso ronda 1.6 GB; en fp16/bf16 aproximadamente 0.8 GB; una cuantización a 8 bits reduciría a unos 0.4 GB. Estas cifras son estimaciones a partir del tamaño del repo, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para fp32; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes de `decide_batch` conviene 8 GB o más (RTX 3070/4070, A10, L4).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con 4 GB o más de VRAM, dado el tamaño del modelo.
- Opciones de despliegue: la librería oficial `bev-decisions==0.2.5` sobre `torch` y `transformers==5.20.0`; al ser un encoder con cabecera de decisión propia, no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible. El modelo es pequeño y la inferencia por lotes sugiere throughput alto, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (all, sellado) | ECE | Automatizacion al 95% | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Beveridge-SecGate-L1 (bev-m6-l1) | 398M | no disponible | 84.05% | 0.0289 | 65.0% | apache-2.0 | Hugging Face |
| Beveridge-Large-C (base) | no disponible | no disponible | 58.58% | 0.1426 | 0.1% | apache-2.0 | Hugging Face |
| Beveridge-Pro-C | no disponible | no disponible | 57.91% | 0.0957 | 22.1% | no disponible | no disponible |
| judge-gemma4-31b | 31B (aprox.) | no disponible | 73.65% | 0.1804 | 0.0% | no disponible | no disponible |
| judge-qwen3.8-27b | 27B (aprox.) | no disponible | 73.91% | 0.1634 | 1.8% | no disponible | no disponible |

La comparativa muestra que un modelo de 398M parámetros supera en precisión y, sobre todo, en calibración (ECE 0.0289 frente a 0.16-0.27 de los jueces de 27-31B) a modelos mucho mayores en esta tarea específica. La ventaja en automatización al 95% es la más marcada: 65.0% frente a 0.0-1.8% de los jueces.

## Limitaciones y advertencias

- Ámbito estrecho: el modelo solo responde las cinco preguntas de triaje definidas; no es un generador de texto ni un asistente general.
- Idioma: únicamente inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Datos no disponibles: no se especifican la longitud de contexto, los tipos de cuantización soportados, el número de tokens de entrenamiento ni la composición exacta del dataset.
- Riesgo de degradación en estados nuevos: en el subconjunto PRIMARY (nuevos grupos de vulnerabilidad) la precisión cae al 67.15% y la automatización al 95% al 32.3%, muy por debajo del 92.23% y 92.3% del hold-out temporal. No debe asumirse el rendimiento del hold-out en entornos nuevos.
- Dependencia de umbral: la automatización solo es segura si se aplica el umbral validado; aceptar respuestas por debajo de ese umbral rompe la garantía del 95% de acierto.
- Calibración dependiente del dominio: la ECE reportada se ajustó sobre validación del mismo proyecto; cambios en la distribución de hallazgos o en el formato de entrada pueden degradar la calibración.
- Formato de entrada estricto: el modelo espera el JSON de hallazgo con los campos documentados (title, tools, severity_by_tool, layer, cve, cwe, kev, epss, asset_context); entradas mal formadas pueden producir decisiones poco fiables.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad del uso operativo recae en el integrador.
- Dependencia de versiones: requiere `transformers==5.20.0` y `bev-decisions==0.2.5`, lo que puede complicar la integración en entornos con versiones fijadas de otras librerías.
- Sin datos de sesgo: no se documentan sesgos conocidos ni evaluaciones de equidad; el dominio es técnico y el riesgo de sesgo social es bajo, pero no se ha verificado.
- Preprint pendiente: el Paper 3 se cita sin enlace público, por lo que la revisión por pares del método no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sathiskumarjothi0/Beveridge-SecGate-L1
- Modelo base Beveridge-Large-C: https://huggingface.co/sathiskumarjothi0/Beveridge-Large-C
- Dataset de hallazgos Beveridge-SecGate-Findings: https://huggingface.co/datasets/sathiskumarjothi0/Beveridge-SecGate-Findings
- Paper del modelo base (arXiv:2611.18655): https://arxiv.org/abs/2611.18655
- Paper 3 del proyecto (preprint pendiente de enlace): no disponible
- Repositorio o demo adicional: no disponible
