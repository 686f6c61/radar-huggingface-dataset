# SKOPION-Intelligence/skopion-verdict-4b-v15.0-edge-int8

## Resumen

SKOPION Verdict 4B v15.0 Edge-INT8 es un modelo de 4.000 millones de parametros desarrollado por SKOPION-Intelligence, especializado en tareas de evaluacion y decision (llm-as-a-judge y reward model) con pipeline declarado de clasificacion de texto. Su proposito es emitir veredictos deterministas y auditables en entornos regulados europeos: cumplimiento KRITIS, NIS-2, DORA y EU AI Act, con soporte para criptografia post-cuantica y prediccion conforme.

La publicacion es una model card archivada de un checkpoint historico con pesos propietarios: el repositorio de Hugging Face contiene telemetria de evaluacion de 56 suites, auditoria energetica (julios por decision) y manifiestos SHA-256, pero los binarios `.safetensors` y la cabeza residual MLP (`verdict_head.pt`) se provisionan por licencia a entidades verificadas de infraestructura critica europea y de investigacion.

El modelo resulta relevante por su enfasis en invariancia posicional (99,97 % de consistencia ante intercambios de candidatos), calibracion conforme con abstención determinista y eficiencia energetica (3,14 julios por decision, 12,8 ms de latencia en perfil edge). Su contexto, arquitectura de backbone detallada y composicion del dataset de entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone fusionado por SLERP (alpha = 0.85) y cabeza residual MLP de decision (`verdict_head.pt`); detalles adicionales no disponibles |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 group-wise simetrica (perfil edge); INT4 (perfil pico) y BF16 (referencia) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia; pesos no publicados en el repositorio) |
| Formato de pesos | Safetensors (`.safetensors`) y cabeza `verdict_head.pt`; no se distribuyen en el repositorio |

## Arquitectura y entrenamiento

El modelo se presenta como un checkpoint "Native-Sovereign" sin PEFT, con fusion completa de pesos mediante SLERP y una cabeza de decision residual MLP entrenada de forma determinista en `bfloat16` dentro de asignaciones de HPC academico europeo. El perfil de ejecucion declarado abarca estaciones de trabajo soberanas y IPC industrial con AVX-512 VNNI, y la cuantizacion INT8 group-wise simetrica ocupa 4,22 GB.

Entre las innovaciones tecnicas declaradas destacan la invariancia bilateral ante permutacion de posiciones mediante una perdida simetrica S4 (99,97 % de consistencia en 35 suites de pares intercambiados, 5.403 de 5.405 veredictos identicos), la calibracion OOD sin reglas heuristicas externas (invariancia de decision del 100 % frente a BF16, deriva maxima de 0,001255) y una garantia de abstención conforme con umbral de riesgo alpha = 0,01 que emite el token determinista `[ABSTAIN_HUMAN_REVIEW]` cuando se supera el limite de no conformidad. El numero de tokens de entrenamiento, la composicion del dataset y el uso de RLHF o DPO no estan disponibles.

## Capacidades

- Clasificacion de texto y emision de veredictos de decision para tareas de evaluacion (judge y reward model).
- Coherencia bilateral: el veredicto se mantiene al intercambiar el orden de los candidatos (A,B) frente a (B,A).
- Abstención calibrada: emite `[ABSTAIN_HUMAN_REVIEW]` cuando la no conformidad supera el umbral conforme.
- Evaluacion de cumplimiento en marcos KRITIS, NIS-2, DORA y EU AI Act.
- Soporte multilingue en ingles, aleman y polaco.
- Ejecucion en perfil edge con baja latencia y auditoria energetica por decision.
- No se documentan capacidades de generacion libre, codigo, matematicas, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Auditoria de cumplimiento KRITIS y NIS-2: el modelo emite veredictos deterministas sobre pares de candidatos para validar controles regulatorios, con abstención automatica ante casos dudosos que requiere revision humana.
- Evaluacion automatica de respuestas de modelos (llm-as-a-judge): comparacion de dos respuestas con invariancia posicional del 99,97 %, adecuada para ranking reproducible en pipelines de evaluacion internos.
- Reward modeling en procesos de ajuste: puntuacion de preferencias humanas o sinteticas en ingles, aleman y polaco sin necesidad de GPU de gran memoria.
- Triaje documental en infraestructura critica: clasificacion de informes de incidentes y evidencias de cumplimiento sobre nodos edge con latencia de 12,8 ms por decision.
- Decisiones auditables en entornos soberanos europeos: despliegue en IPC industrial con AVX-512 VNNI donde se requiere trazabilidad criptografica y bajo consumo energetico (3,14 J por decision).
- Control de calidad en procesos regulados por el EU AI Act: la garantia de abstención conforme permite derivar casos de alto riesgo a revision humana de forma determinista.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica / suite | Modelo | Referencia `baselabs/mammoth-1-27b` | Referencia `basal-omni-1.0-ultra-31b` | Referencia `basal-omni-pico` |
|---|---|---|---|---|
| Strict-54 External Mean (54 suites) | 94,02 % | 94,26 % | 93,50 % | 74,00 % |
| Strict-52-Verified Mean | 94,02 % | 94,26 % | 93,50 % | — |
| KRITIS Wave-11 y Wave-12 (13 suites, 3.900 items) | 100,00 % | 100,00 % | 100,00 % | — |
| Consistencia posicional bilateral (35 suites, 5.405 pares) | 99,97 % (2 flips) | 98,19 % (76 flips) | 97,59 % (101 flips) | — |
| RewardBench 2 (4-Way Strict) | 93,33 % (27B) / 89,33 % (9B) / 89,00 % (4B) | 91,00 % | 89,67 % | — |
| Polish 6-Suite Decision Pack (1.000+ items) | 100,00 % | 99,17 % | 98,89 % | 74,00 % |

Perfil edge INT8: latencia de 12,8 ms por decision, 3,14 J por decision y memoria de 4,22 GB; invariancia de decision del 100 % frente a BF16 con deriva maxima de 0,001255. Perfil pico INT4: 2,25 GB, 11,4 ms, 1,88 J y 93,97 % en Strict-54.

## Requisitos de hardware

- VRAM estimada: 4,22 GB en el perfil edge INT8; 2,25 GB en el perfil pico INT4.
- GPU objetivo declaradas: HP ZGX Nano AI y Jetson Orin NX (perfil INT4); estaciones de trabajo compactas y nodos edge (perfil INT8); IPC industrial con AVX-512 VNNI.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 6 GB de VRAM para INT8 y 4 GB para INT4; no se indican modelos concretos como RTX 4090.
- Opciones de despliegue: libreria `transformers`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia declarada: 12,8 ms por decision en INT8 y 11,4 ms en INT4. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict-54 | Consistencia posicional | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| skopion-verdict-4b-v15.0-edge-int8 | 4B | No disponible | 94,02 % | 99,97 % | skopion-sovereign-kritis-audit-license-v1.0 | No publicados (provision por licencia) |
| baselabs/mammoth-1-27b | 27B | No disponible | 94,26 % | 98,19 % | No disponible | No disponible |
| basal-omni-1.0-ultra-31b | 31B | No disponible | 93,50 % | 97,59 % | No disponible | No disponible |
| basal-omni-pico | No disponible | No disponible | 74,00 % | No disponible | No disponible | No disponible |

El modelo alcanza precisiones cercanas a alternativas de 27B y 31B con un 85-87 % menos de parametros y una huella de 4,22 GB.

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio (`weights_published = false`); solo se distribuyen mediante licencia a entidades verificadas de KRITIS, NIS-2, DORA y entidades de investigacion, lo que impide su uso libre.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- La licencia propia `skopion-sovereign-kritis-audit-license-v1.0` restringe el uso comercial a entidades autorizadas; revisar los terminos en los enlaces de referencia.
- Cobertura linguistica limitada a ingles, aleman y polaco.
- No se documenta la longitud de contexto ni el comportamiento ante entradas largas.
- Es un modelo de clasificacion y veredicto; no esta disenado para generacion abierta ni para tareas generales.
- La calibracion conforme depende del umbral alpha = 0,01 y de la distribucion de referencia; puede aumentar las abstenciones en dominios alejados.
- Riesgo de alucinacion y sesgos: no se aportan datos especificos en la documentacion disponible.
- El checkpoint corresponde a una instantanea historica; la verificacion empirica mas reciente referenciada es `v34.5.0`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v15.0-edge-int8
- Dataset de evaluacion: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Concept DOI (verificacion v34.5.0): https://doi.org/10.5281/zenodo.24005152
- Registro Zenodo asociado: https://doi.org/10.5281/zenodo.25422892
- Licencia y programa de investigacion (EN): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal (PL): https://skopion.pl
- Portal (DE): https://skopion.de
