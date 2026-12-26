# SKOPION-Intelligence/skopion-verdict-9b-v15.0-native

## Resumen

`skopion-verdict-9b-v15.0-native` es un modelo de 9.000 millones de parametros especializado en clasificacion de texto y evaluacion tipo LLM-as-a-judge, desarrollado por SKOPION-Intelligence. Su proposito es emitir veredictos deterministas sobre pares de candidatos (A/B) y decisiones de cumplimiento normativo en el ambito europeo de infraestructuras criticas, cubriendo marcos como KRITIS, NIS-2, DORA y el Reglamento de IA de la UE.

El modelo combina un backbone transformer fusionado mediante SLERP (alpha = 0,85) con una cabeza residual MLP de decision (`verdict_head.pt`), se distribuye en BF16 nativo (18,3 GB) y dispone de perfiles INT8 (9,61 GB) e INT4 (perfil pico de 4B, 2,25 GB) para despliegue en borde. Su rasgo diferenciador es la invariancia al orden de los candidatos: con la funcion de perdida simetrica S4 alcanza un 99,97 % de consistencia en 5.405 pares intercambiados, ademas de una garantia de abstencion calibrada por prediccion conforme (alpha = 0,01) que emite la etiqueta `ABSTAIN_HUMAN_REVIEW` cuando la no conformidad supera el umbral de seguridad.

Es relevante ahora porque los pesos no son publicos: la ficha es una tarjeta de punto de control archivado (`weights_published = false`) orientada a entidades verificadas de infraestructura critica europea, y la licencia propietaria restringe su uso. Para desarrolladores, sirve como referencia tecnica de un enfoque de evaluacion soberana con calibracion conforme y auditoria energetica por decision (8,55 J por decision, 29,5 ms de latencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone fusionado por SLERP (alpha = 0,85) y cabeza residual MLP de decision (`verdict_head.pt`) |
| Parametros totales | 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo (18,3 GB), INT8 edge (9,61 GB), INT4 pico (perfil 4B, 2,25 GB) |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria) |
| Formato de pesos | safetensors (BF16) y `verdict_head.pt`; pesos no publicados |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer de 9.000 millones de parametros cuyos pesos se fusionan mediante interpolacion esferica lineal (SLERP) con alpha = 0,85, sin adaptadores PEFT, lo que permite ejecucion autonoma sin dependencias de LoRA. Sobre ese backbone se acopla una cabeza MLP residual de veredicto entrenada de forma determinista en `bfloat16` dentro de asignaciones de computacion de alto rendimiento (HPC) academicas europeas aprobadas. La funcion de perdida simetrica S4 impone invariancia al intercambio de posiciones de los candidatos, de modo que el veredicto no depende de si la entrada presenta (A, B) o (B, A).

En el plano de la calibracion, el modelo incorpora un umbral de riesgo conforme calibrado mediante split-conformal con alpha = 0,01, que dispara una abstencion determinista hacia revision humana cuando la no conformidad excede los limites de seguridad. La ganancia de calibracion fuera de distribucion (OOD) declarada es de +9,86 puntos porcentuales (de 89,58 % a 99,44 %) en conjuntos de estres multidominio, sin reglas heuristicas externas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre etapas de RLHF o DPO.

## Capacidades

- Clasificacion de texto y emision de veredictos binarios o por pares (A/B) con invariancia al orden de los candidatos.
- Evaluacion tipo LLM-as-a-judge y funcionamiento como reward model en pipelines de seleccion.
- Decisiones de cumplimiento normativo en marcos KRITIS, NIS-2, DORA y Reglamento de IA de la UE.
- Abstencion calibrada determinista (`ABSTAIN_HUMAN_REVIEW`) ante casos fuera de distribucion.
- Soporte multilingue en ingles, aleman y polaco (paquete de decision en polaco con 100 % declarado).
- Invariacion de decision entre cuantizaciones: 100 % de acuerdo exacto entre BF16, INT8 y INT4 en 250 sondas de calibracion.
- Perfiles de despliegue en borde con huellas de memoria de 2,25 GB (INT4) y 4,22 GB (INT8).
- Telemetria energetica por decision (`Joules/decision`) y manifiestos de verificacion SHA-256.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Auditoria de cumplimiento KRITIS/NIS-2: el modelo clasifica registros y evidencias de cumplimiento y emite veredicto con abstencion automatica cuando el caso queda fuera de la distribucion calibrada, lo que encaja con procesos de auditoria regulada.
- Evaluacion de respuestas en pipelines de LLM-as-a-judge: dado un par de respuestas (A, B), su invariancia al intercambio (99,97 % de consistencia) permite usar el modelo como juez sin sesgo de posicion.
- Reward model para seleccion o filtrado de datos: las puntuaciones de veredicto sirven para descartar candidatos en generacion best-of-N o en curacion de datasets.
- Revision de contratos o expedientes con abstención a humano: el umbral conforme alpha = 0,01 fuerza revision humana en los casos inciertos, lo que reduce el riesgo de decisiones automatizadas erroneas en entornos regulados.
- Despliegue en borde en infraestructura critica: los perfiles INT8 (4,22 GB) e INT4 (2,25 GB) caben en nodos compactos, estaciones de trabajo y dispositivos tipo Jetson Orin NX o HP ZGX Nano AI con latencias de 11,4 a 12,8 ms.
- Clasificacion multilingue en entornos DACH y Polonia: el soporte de aleman y polaco con 100 % declarado en el paquete polaco de 1.000+ elementos lo hace util para flujos de cumplimiento en esos mercados.
- Monitorizacion de coste energetico por decision: la telemetria de 8,55 J por decision permite justificar el consumo en auditorias de eficiencia de centros de datos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados por terceros):

| Metrica / Suite | skopion-verdict-9b-v15.0-native | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Strict-54 External Mean (54 suites) | 94,25 % | 94,26 % | 93,50 % | 74,00 % |
| Strict-52-Verified Mean | 94,25 % | 94,26 % | 93,50 % | — |
| Wave-11 y Wave-12 Sovereign KRITIS (13 suites, 3.900 items) | 100,00 % | 100,00 % | 100,00 % | — |
| Bilateral Position Consistency (35 suites, 5.405 pares) | 99,97 % (2 flips) | 98,19 % (76 flips) | 97,59 % (101 flips) | — |
| RewardBench 2 (4-Way Strict) | 93,33 % (27B) / 89,33 % (9B) / 89,00 % (4B) | 91,00 % | 89,67 % | — |
| Polish 6-Suite Decision Pack (1.000+ items) | 100,00 % | 99,17 % | 98,89 % | 74,00 % |

Perfiles de hardware y energia declarados:

| Perfil | Precision | Memoria | Latencia | Energia | Strict-54 |
|---|---|---|---|---|---|
| skopion-verdict-4b-v15.0-pico-int4 | INT4 | 2,25 GB | 11,4 ms | 1,88 J | 93,97 % |
| skopion-verdict-4b-v15.0-edge-int8 | INT8 | 4,22 GB | 12,8 ms | 3,14 J | 94,02 % |
| skopion-verdict-9b-v15.0-native | BF16 | 18,3 GB | 29,5 ms | 8,55 J | 94,25 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,3 GB en BF16 (modelo de 9B); 9,61 GB en INT8; 2,25 GB en el perfil INT4 de 4B.
- GPU recomendadas: el perfil BF16 de 9B requiere aceleradores con al menos 24 GB de memoria (A100 40/80 GB, H100, L40S o RTX 4090); los perfiles INT8 e INT4 pueden ejecutarse en estaciones de trabajo y dispositivos de borde.
- Cabe en GPU de consumo: el perfil INT8 (9,61 GB) cabe en una RTX 4090 24 GB; el perfil INT4 de 4B (2,25 GB) cabe en tarjetas de consumo como RTX 3060/4060 o en hardware integrado tipo Jetson Orin NX y HP ZGX Nano AI.
- Opciones de despliegue: los pesos safetensors son compatibles con la libreria transformers; el autor no documenta integraciones especificas con vLLM, llama.cpp, Ollama o TGI. El despliegue esta restringido a entidades verificadas via contacto del autor.
- Latencia y throughput estimados: 29,5 ms por decision en el perfil de nodo HPC dedicado (9B BF16), 12,8 ms en el perfil edge INT8 y 11,4 ms en el perfil pico INT4. Consumo declarado de 8,55 J por decision en el perfil de referencia. No se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict-54 | Pos. Consistency | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| skopion-verdict-9b-v15.0-native | 9B | No disponible | 94,25 % | 99,97 % | Propietaria KRITIS/Audit v1.0 | Pesos no publicados; acceso verificado |
| baselabs/mammoth-1-27b | 27B | No disponible | 94,26 % | 98,19 % | No disponible | Referencia externa del autor |
| basal-omni-1.0-ultra-31b | 31B | No disponible | 93,50 % | 97,59 % | No disponible | Referencia externa del autor |
| basal-omni-pico | No disponible | No disponible | 74,00 % | No disponible | No disponible | Referencia externa del autor |

Los tres modelos de referencia provienen de la comparativa publicada en la model card del propio SKOPION; no se dispone de datos verificados independientes sobre ellos.

## Limitaciones y advertencias

- Los pesos no estan publicados (`weights_published = false`): el repositorio es una tarjeta de punto de control archivado con telemetria y manifiestos SHA-256, no un modelo descargable.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` es propietaria y restringe el uso comercial a entidades europeas verificadas de infraestructura critica (KRITIS/NIS-2/DORA) y a entidades de investigacion aprobadas; debe contactarse con el autor para su provisionamiento.
- Todos los resultados de benchmarks (94,25 % Strict-54, 100 % KRITIS, 99,97 % de consistencia) estan declarados por el autor con la marca `verified: false`; no se ha publicado verificacion independiente.
- El conjunto de evaluacion (`SKOPION-Verdict-Bench-56Suites`) lo publica el propio autor, lo que introduce un posible sesgo de autoevaluacion.
- La longitud de contexto no esta documentada, una carencia relevante para tareas de extraccion o evaluacion de documentos largos.
- El soporte multilingue documentado se limita a ingles, aleman y polaco; no se declara castellano ni otros idiomas.
- No se documenta el entrenamiento (tokens, composicion del dataset, RLHF/DPO), lo que impide evaluar sesgos de datos.
- El propio autor declara que el paquete de verificacion mas reciente corresponde a `v34.5.0` frente a esta version `v15.0`; los datos de esta ficha son historicos.
- El modelo es de clasificacion/veredicto, no un asistente conversacional: no se documentan capacidades de generacion libre, tool calling ni razonamiento agente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v15.0-native
- Dataset de evaluacion: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI de concepto (paquete empirico v34.5.0): https://doi.org/10.5281/zenodo.24005152
- DOI de registro: https://doi.org/10.5281/zenodo.25422892
- Programa de investigacion SKOPION (alemania): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio del autor (Polonia): https://skopion.pl
