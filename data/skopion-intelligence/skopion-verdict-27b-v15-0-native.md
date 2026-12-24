# SKOPION-Intelligence/skopion-verdict-27b-v15.0-native

## Resumen

SKOPION Verdict 27B v15.0 Native es un modelo de 27.000 millones de parametros desarrollado por SKOPION-Intelligence, orientado a tareas de evaluacion y decision automatizada (llm-as-a-judge y reward model) en entornos regulados por la normativa europea KRITIS, NIS-2 y el Reglamento de IA de la UE. Resuelve el problema de la evaluacion consistente de candidatos en pares, con invarianza al orden de presentacion y capacidad de abstencion calibrada cuando la confianza no alcanza los umbrales de seguridad exigidos.

El modelo se distribuye como instantanea archivada en Hugging Face: la model card indica explicitamente que los pesos completos no se publican en el repositorio (`weights_published = false`) y que el acceso a los binarios `.safetensors` y a la cabeza de decision `verdict_head.pt` se gestiona mediante licencia soberana con entidades europeas de infraestructura critica e investigacion. La arquitectura combina un backbone transformer fusionado por SLERP (`alpha = 0.85`) con una cabeza MLP residual de veredicto, en precision BF16 nativa, con un consumo de memoria declarado de 54,8 GB.

Su relevancia actual radica en la combinacion de tres elementos: un conjunto de evaluacion propio de 56 suites y 16.140 evaluaciones, un mecanismo de calibracion conformal que garantiza la abstencion determinista en casos fuera de distribucion y una invarianza de posicion verificada del 99,97 % frente al intercambio de candidatos A/B. El soporte linguistico abarca aleman, ingles y polaco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone fusionado por SLERP (`alpha = 0.85`) y cabeza MLP residual de veredicto (`verdict_head.pt`) |
| Parametros totales | 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; variantes declaradas INT8 (edge) e INT4 (pico) para la familia de 4B |
| Idiomas soportados | Aleman (de), ingles (en), polaco (pl) |
| Licencia | SKOPION Sovereign KRITIS Audit License v1.0 (licencia `other` con nombre `skopion-sovereign-kritis-audit-license-v1.0`) |
| Formato de pesos | `.safetensors` en BF16 y `verdict_head.pt` para la cabeza de veredicto (no publicados en el repositorio; acceso bajo licencia) |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer de 27B parametros cuya fusion se realiza mediante interpolacion lineal esferica (SLERP) con coeficiente `alpha = 0.85`, sin tecnicas PEFT (adaptadores de bajo rango) en la inferencia. Sobre ese backbone se acopla una cabeza MLP residual de veredicto, entrenada de forma determinista en `bfloat16` dentro de asignaciones de computacion de alto rendimiento (HPC) academicas europeas aprobadas. La salida del sistema es una clasificacion de texto orientada a la emision de un veredicto, con la posibilidad de generar de forma determinista la etiqueta `ABSTAIN_HUMAN_REVIEW` cuando la no conformidad supera el umbral de seguridad fijado.

La innovacion destacada en la documentacion es la funcion de perdida simetrica `S4` para invarianza frente al intercambio de posiciones, que se evalua con 35 suites de pares intercambiados (5.405 pares en total). Complementariamente, el modelo incorpora una garantia de abstencion conformal calibrada con umbral `alpha = 0.01`, prevista para sostener los requisitos del Anexo IV del Reglamento de IA de la UE. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La documentacion menciona una ganancia de calibracion OOD de +6,66 puntos porcentuales (de 91,67 % a 98,33 %) en suites de estres multidominio, atribuida exclusivamente a componentes neuronales, sin reglas heurísticas externas.

## Capacidades

- Evaluacion de pares de candidatos (judge) con veredicto y puntuacion comparativa.
- Clasificacion de texto en pipeline `text-classification`.
- Invarianza frente al orden de presentacion de candidatos: consistencia del 99,97 % en la bateria de pares intercambiados.
- Calibracion conformal con abstencion determinista (`ABSTAIN_HUMAN_REVIEW`) cuando el riesgo de no conformidad supera el umbral.
- Manejo de dominios regulados europeos: KRITIS, NIS-2, DORA y Anexo IV del Reglamento de IA de la UE.
- Capacidad multilingue en aleman, ingles y polaco.
- Compatibilidad con la libreria `transformers`.
- Soporte de `tool calling` y modo de agente multi-paso: no disponible en la documentacion suministrada.

## Casos de uso

- Evaluacion de modelos como juez automatico: el modelo compara respuestas candidatas de otros modelos y emite un veredicto con invarianza de posicion del 99,97 %, lo que permite construir pipelines de evaluacion reproducible sin sesgos por orden de candidatos.
- Cumplimiento regulatorio de infraestructura critica: las suites KRITIS de las olas 11 y 12 reportan un 100 % de acierto sobre 3.900 items, por lo que el modelo es adecuado para clasificar y auditar decisiones en operadores de sectores cubiertos por KRITIS, NIS-2 y DORA.
- Deteccion de casos ambiguos en flujos de aprobacion: la salida `ABSTAIN_HUMAN_REVIEW` permite enrutar automaticamente a revision humana cuando la confianza del veredicto no alcanza el umbral conformal, evitando decisiones automatizadas de alto riesgo.
- Evaluacion comparativa de modelos de recompensa: con un 93,33 % en RewardBench 2 en configuracion 4-way estricta, sirve para puntuar respuestas de otros modelos en pipelines de preferencia y entrenamiento con retroalimentacion.
- Auditoria de cumplimiento multilingue: con soporte de aleman, ingles y polaco y un 100 % en el paquete de decision polaco de 6 suites (mas de 1.000 items), puede emplearse en evaluaciones regulatorias de audiencias con mezcla de idiomas.
- Despliegue en nodos de borde con cuantizacion: las variantes de 4B (pico INT4, 2,25 GB de memoria, 11,4 ms por decision y 1,88 J por decision) permiten desplegar la familia SKOPION Verdict en dispositivos como Jetson Orin NX o HP ZGN Nano AI, con invarianza de decision verificada de forma exacta al 100 % entre BF16, INT8 e INT4 en las 250 sondas de calibracion.

## Benchmarks y rendimiento

Los siguientes resultados los declara el autor del modelo y aparecen marcados como `verified: false` en el model-index. Se reproducen tal cual, sin modificaciones.

| Metrica / Familia de suite | skopion-verdict-27b-v15.0-native | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Media externa Strict-54 (54 suites) | 94,95 % | 94,26 % | 93,50 % | 74,00 % |
| Media Strict-52-Verified | 94,95 % | 94,26 % | 93,50 % | — |
| Sovereign KRITIS olas 11 y 12 (13 suites, 3.900 items) | 100,00 % | 100,00 % | 100,00 % | — |
| Consistencia de posicion bilateral (35 suites, 5.405 pares) | 99,97 % (2 flips) | 98,19 % (76 flips) | 97,59 % (101 flips) | — |
| RewardBench 2 (4-way estricto) | 93,33 % (27B) / 89,33 % (9B) / 89,00 % (4B) | 91,00 % | 89,67 % | — |
| Paquete de decision polaco (6 suites, mas de 1.000 items) | 100,00 % | 99,17 % | 98,89 % | 74,00 % |

Ademas, la documentacion declara una ganancia OOD de calibracion de +6,66 puntos porcentuales (91,67 % a 98,33 %) y una latencia de 78,0 ms con un consumo energetico de 26,52 J por decision en un nodo HPC de referencia en BF16.

## Requisitos de hardware

- Memoria estimada para inferencia: 54,8 GB en BF16 nativo segun la model card. Las variantes de la familia de 4B ocupan 4,22 GB en INT8 y 2,25 GB en INT4 pico.
- GPU recomendadas para el modelo de 27B: nodos HPC de gama alta con al menos 64-80 GB de VRAM para inferencia en BF16 sin tacticas de descarga a CPU; la documentacion no especifica modelos concretos.
- Compatibilidad con GPU de consumo: el modelo de 27B en BF16 no es desplegable en GPUs de consumo convencionales. La documentacion de la familia menciona HP ZGN Nano AI y Jetson Orin NX para la variante de 4B en INT4.
- Opciones de despliegue: compatibilidad declarada con `transformers`; el repositorio no detalla soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,0 ms por decision en el nodo HPC de referencia (BF16); 12,8 ms en la variante de 4B INT8 y 11,4 ms en la de 4B INT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict-54 | Posicion bilateral | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| skopion-verdict-27b-v15.0-native | 27B | No disponible | 94,95 % | 99,97 % | SKOPION Sovereign KRITIS Audit License v1.0 | Checkpoint archivado, pesos bajo licencia |
| baselabs/mammoth-1-27b | 27B | No disponible | 94,26 % | 98,19 % | No disponible | Referencia en la model card |
| basal-omni-1.0-ultra-31b | 31B | No disponible | 93,50 % | 97,59 % | No disponible | Referencia en la model card |
| basal-omni-pico | No disponible | No disponible | 74,00 % | No disponible | No disponible | Referencia en la model card |

## Limitaciones y advertencias

- Los pesos no estan publicados en Hugging Face: la model card indica `weights_published = false` y remite a los canales de contacto de SKOPION para el acceso bajo licencia.
- La licencia SKOPION Sovereign KRITIS Audit License v1.0 no es una licencia abierta estandar; el uso comercial requiere la concesion explicita del titular, restringida a entidades europeas de infraestructura critica e investigacion acreditada.
- Todos los resultados de benchmarks del model-index figuran con `verified: false`; proceden del autor y no de una evaluacion independiente.
- La mayoria de comparativas se basan en las cifras de referencia que el propio autor incluye en la model card para modelos rivales; no hay verificacion externa de esas cifras en la informacion suministrada.
- La longitud de contexto no se declara, lo que impide evaluar su idoneidad para tareas con documentos largos.
- El soporte linguistico se limita a aleman, ingles y polaco; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- No se documenta el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO, lo que dificulta auditar sesgos.
- El modelo esta orientado a clasificacion de veredictos y evaluacion en pares; el repositorio no documenta capacidades generales de generacion de texto, codigo o vision.
- La arquitectura y los hiperparametros del mecanismo de abstencion conformal (`alpha = 0.01`) no se detallan mas alla del umbral.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v15.0-native
- Dataset de evaluacion SKOPION-Verdict-Bench-56Suites: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Pagina del programa de investigacion (SKOPION, Alemania): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal SKOPION (Polonia): https://skopion.pl
- Concept DOI del paquete de verificacion v34.5.0: https://doi.org/10.5281/zenodo.24005152
- Registro DOI: https://doi.org/10.5281/zenodo.25422892
