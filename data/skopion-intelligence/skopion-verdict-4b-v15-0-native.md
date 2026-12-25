# SKOPION-Intelligence/skopion-verdict-4b-v15.0-native

## Resumen

SKOPION Verdict 4B v15.0 Native-Sovereign es un modelo de decisión y evaluacion (llm-as-a-judge y reward model) de 4.000 millones de parametros desarrollado por SKOPION-Intelligence para tareas de clasificacion y veredicto en contextos de cumplimiento normativo europeo. El modelo esta orientado a la evaluacion de pares de respuestas (orden A/B frente a B/A), la deteccion de conformidad con normativas KRITIS, NIS-2 y el Reglamento Europeo de IA, y la emision de decisiones calibradas con abstención estadistica.

La arquitectura combina un backbone transformer fusionado mediante SLERP (alpha = 0.85) con una cabeza de decisión MLP residual denominada `verdict_head.pt`, entrenada en bfloat16 sobre asignaciones de HPC academico europeo. Destaca por su invarianza al intercambio de posiciones (99,97 % de consistencia bilateral) y por un esquema de abstención por conformal prediction (alpha = 0.01) que emite tokens de revision humana cuando la no conformidad excede los limites de seguridad.

Es relevante ahora porque propone un caso de uso muy acotado —veredicto automatizado y auditable para infraestructura critica europea— con perfiles de cuantizacion preparados para despliegue en borde (INT8 e INT4) y metricas de consumo energetico por decisión. No obstante, la publicacion es solo de metadatos: los pesos no se distribuyen abiertamente y la licencia es restrictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone fusionado por SLERP (alpha = 0.85) y cabeza de decision MLP residual (`verdict_head.pt`) |
| Parametros totales | 4B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo, INT8 (edge), INT4 (pico); invarianza de decision declarada del 100 % entre las tres |
| Idiomas soportados | Ingles, aleman y polaco |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria, acceso bajo solicitud) |
| Formato de pesos | `safetensors` (metadatos publicados; pesos no publicados: `weights_published = false`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone transformer cuyos pesos se fusionan mediante interpolacion esferica lineal (SLERP) con un factor alpha = 0.85, sobre el que se acopla una cabeza de decision MLP residual que emite el veredicto final. El entrenamiento se realizo de forma determinista en precision bfloat16 dentro de asignaciones de computacion de alto rendimiento academicas europeas aprobadas. La model card menciona una perdida simetrica de tipo `S4` orientada a garantizar la invarianza frente al intercambio de posiciones entre candidatos (A, B) y (B, A).

En cuanto a los datos y procedimientos, no se detalla el numero de tokens ni la composicion del dataset de entrenamiento. Si se documenta la existencia de un marco de calibracion por conformal prediction con umbral de riesgo alpha = 0.01, que actua como mecanismo de abstención determinista ante casos fuera de distribucion. La model card declara una mejora de +8,82 puntos porcentuales en calibracion OOD (de 90,63 % a 99,44 %) sin reglas heuristicas externas, asi como un consumo de 3,87 julios por decision y una latencia de 14,6 ms en un nodo HPC de referencia.

## Capacidades

- Evaluacion comparativa de respuestas en formato 4-way (RewardBench 2) con resultados declarados del 93,33 % (27B), 89,33 % (9B) y 89,00 % (4B).
- Clasificacion de conformidad normativa para KRITIS, NIS-2 y Reglamento Europeo de IA (anexo IV).
- Invarianza bilateral frente al orden de presentacion de candidatos, con un 99,97 % de consistencia en 5.405 pares.
- Abstención calibrada por conformal prediction: emision de tokens `[ABSTAIN_HUMAN_REVIEW]` cuando la no conformidad supera el umbral.
- Capacidades multilingues en ingles, aleman y polaco, con un paquete de decision en polaco declarado al 100 %.
- Ejecucion standalone sin adaptadores PEFT (zero-PEFT), con cuantizacion INT8 e INT4 sin perdida de acuerdo en las decisiones.
- Etiquetas propias del modelo relacionadas con criptografia post-cuantica, aunque no se detalla como capacidad operativa verificable.

## Casos de uso

- Auditoria de conformidad KRITIS y NIS-2: el modelo evalua respuestas frente a 13 conjuntos de pruebas soberanos (3.900 items) y emite un veredicto clasificado con la posibilidad de marcar revision humana, lo que encaja en flujos de revision interna de infraestructura critica.
- Evaluacion automatizada de respuestas de modelos (llm-as-a-judge): su invarianza al intercambio de posiciones reduce el sesgo de orden en comparaciones A/B, algo esencial cuando se construyen paneles de evaluacion reproducibles.
- Banderas de seguridad regulatoria en pipelines de IA: integrado antes de la publicacion de un sistema, el modelo puede clasificar resultados sospechosos y forzar la abstención en lugar de emitir un veredicto falso.
- Despliegue en el borde: los perfiles INT4 (`2,25 GB`, `1,88 J/decision`) e INT8 (`4,22 GB`, `3,14 J/decision`) permiten ejecutar decisiones locales en hardware como Jetson Orin NX en entornos con restricciones de conectividad.
- Analisis multilingue en polaco y aleman: el paquete polaco declarado al 100 % permite gestionar documentos regulatorios locales sin traducir a ingles, y la cobertura alemana encaja en corpus KRITIS germanofonos.
- Trazabilidad y auditoria energetica: la documentacion incluye auditoria de consumo de julios por decision, adecuada para informes de cumplimiento que requieran tiempo y energia por inferencia.

## Benchmarks y rendimiento

Los resultados que siguen son declarados por el autor en la model-index y no estan verificados (`verified: false`).

| Metrica | skopion-verdict-4b v15.0 | baselabs/mammoth-1-27b | basal-omni-1.0-ultra-31b | basal-omni-pico |
|---|---|---|---|---|
| Media Strict-54 (54 suites) | 94,04 % | 94,26 % | 93,50 % | 74,00 % |
| Media Strict-52-Verified | 94,04 % | 94,26 % | 93,50 % | — |
| KRITIS Wave-11 y Wave-12 (3.900 items) | 100,00 % | 100,00 % | 100,00 % | — |
| Consistencia bilateral de posicion (5.405 pares) | 99,97 % (2 flips) | 98,19 % (76 flips) | 97,59 % (101 flips) | — |
| RewardBench 2 (4-way estricto) | 93,33 % (27B) / 89,33 % (9B) / 89,00 % (4B) | 91,00 % | 89,67 % | — |
| Paquete de decision en polaco (6 suites, 1.000+ items) | 100,00 % | 99,17 % | 98,89 % | 74,00 % |

La model card tambien reporta una invarianza total de decisiones entre precisión BF16, INT8 e INT4 en 250 sondas bilaterales, con una deriva maxima de probabilidad de 0,001255 para INT8 y de 0,018734 para Pico-INT4. Otros benchmarks como MMLU, HumanEval o GSM8K no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Perfil nativo BF16: huella de memoria de 8,04 GB; requiere un nodo HPC o estacion de trabajo con GPU compatible con BF16 (A100, H100, L40S o equivalente).
- Perfil INT8 (edge): 4,22 GB de memoria, 12,8 ms de latencia y 3,14 J por decision; adecuado para estaciones de trabajo compactas o nodos de borde con GPU de gama profesional.
- Perfil INT4 (pico): 2,25 GB de memoria, 11,4 ms de latencia y 1,88 J por decision; disenado para HP ZGX Nano AI y Jetson Orin NX.
- Cabe en GPU de consumo con el perfil INT4 o INT8, siempre que se disponga de los pesos (no publicados).
- Opciones de despliegue: no se especifican frameworks concretos; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados, y la cabeza de decision MLP residual implica una integracion ligada al pipeline del propio modelo en lugar de solo llama.cpp u Ollama.
- Rendimiento y latencia: los datos anteriores proceden de mediciones internas sobre el nodo HPC de referencia; no hay cifras publicadas de throughput en otros entornos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| skopion-verdict-4b-v15.0-native | 4B | No disponible | Propietaria (SKOPION Sovereign) | Solo metadatos, pesos bajo solicitud | 94,04 % Strict-54; 99,97 % consistencia bilateral |
| baselabs/mammoth-1-27b | 27B | No disponible | No disponible | No disponible | 94,26 % Strict-54; 98,19 % consistencia bilateral |
| basal-omni-1.0-ultra-31b | 31B | No disponible | No disponible | No disponible | 93,50 % Strict-54; 97,59 % consistencia bilateral |
| basal-omni-pico | No disponible | No disponible | No disponible | No disponible | 74,00 % Strict-54 |

El modelo logra una precision comparable a referencias de 27B y 31B con un cuarto a un octavo de los parametros, aunque la comparacion debe tomarse con cautela: los rivales aparecen solo en la documentacion del autor y ambas partes de los resultados se declaran no verificadas.

## Limitaciones y advertencias

- Pesos no publicados: el repositorio es un checkpoint archivado con `weights_published = false`, por lo que no puede reproducirse el rendimiento sin acceso contractual.
- Resultados no verificados: todas las metricas de la model-index tienen `verified: false`, incluidas las de referencia de la comparativa; no hay evidencia externa independiente.
- Alcance reducido: el modelo esta orientado a tareas de veredicto y conformidad, no es un LLM generalista; el contexto maximo es desconocido y no se documenta.
- Idiomas limitados a ingles, aleman y polaco, sin cobertura documentada de otras lenguas oficiales europeas.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` restringe el uso a infraestructura critica europea verificada e entidades de investigacion; cualquier uso comercial fuera de ese perfil requiere gestion directa con SKOPION.
- La emision de tokens `[ABSTAIN_HUMAN_REVIEW]` implica un coste operativo de revision humana que no se cuantifica en la documentacion.
- Riesgo de sobreajuste a las 54 suites del benchmark propias: la brecha entre 100 % en KRITIS y 94,04 % de media sugiere un rendimiento dependiente de dominio que conviene validar con datos propios.
- La documentacion menciona conformal prediction y criptografia post-cuantica sin publicar la metodologia completa; la reproducibilidad tecnica es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v15.0-native
- Dataset de evaluacion SKOPION-Verdict-Bench-56Suites: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI del paquete de verificacion empirica: https://doi.org/10.5281/zenodo.24005152
- Registro Zenodo: https://doi.org/10.5281/zenodo.25422892
- Licencia y programa de investigacion: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Sitio oficial: https://skopion.pl y https://skopion.de
