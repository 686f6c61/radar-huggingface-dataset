# zerotrustdata/ztd-arbiter-e2b-v4

## Resumen

ztd-arbiter-e2b-v4 es un modelo de decisión de tipo "System One" desarrollado por zerotrustdata sobre google/gemma-4-E2B-it. Se distribuye como GGUF cuantizado en Q4_K_M (3,19 GiB) y su función no es la generación conversacional abierta, sino actuar como árbitro y juez en pipelines de gobernanza de IA: triaje rápido, enrutamiento de escalado entre niveles y votación en un tribunal de consenso de cinco escaños.

El modelo incorpora una cabeza de decisión denominada pplx-decider sobre la arquitectura gemma4, con 4.647.450.147 parámetros en los pesos completos. Su relevancia actual radica en que sustituye a modelos de 8B-9B en tareas de decisión binaria y evaluación de criterios, con una latencia declarada de entre 3,6 y 9,1 veces menor y una ventana de contexto operativa de 8.192 tokens (según el comando de ejemplo de llama.cpp).

El proyecto se enmarca en el ecosistema Zero Trust Data (ztd), cuya premisa es que "un modelo puede preguntar, pero no puede actuar directamente". La versión v4 se publica bajo licencia Apache 2.0, con pesos verificables por SHA-256 y soporte para despliegue local con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4 con cabeza de decisión pplx-decider (system-one) |
| Parametros totales | 4.647.450.147 (pesos completos según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (valor de `-c` en el ejemplo de llama.cpp; no se especifica máximo nativo) |
| Tipos de cuantizacion | Q4_K_M (único artefacto publicado, 3,19 GiB / 3.426.660.224 bytes) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it como base y se ajusta mediante fine-tuning para convertirse en un decisor de un solo paso hacia delante (single-forward-pass) orientado a superficies de control de gobernanza: Lite Triage, enrutamiento Dash-to-Sage y tribunal de consenso de cinco escaños con firmas ML-DSA-65, además de evaluación de criterios y calidad. La cabeza pplx-decider emite decisiones calibradas sobre el formato de mensaje ConsensusDecisionRequest de 12 puertas y 5 escaños.

El entrenamiento utiliza el conjunto de datos badoot/ztd-datasets y etiquetas suaves generadas localmente por el modelo docente nvidia/NVIDIA-Nemotron-3.5-Decision-8B con el motor ztd sobre llama.cpp b13885. Se aplica una calibración de Platt de dos parámetros restringida a datos de entrenamiento (p_cal = sigmoid(a * logit(p) + b)), que según la model card reduce el ECE del docente en criterion_noul de 0,1668 a 0,0114. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Decisión binaria y por criterios: clasificación de peticiones, enrutamiento entre niveles y evaluación de calidad en formato estructurado.
- Triaje Lite dentro de un pipeline de gobernanza de cinco capas.
- Enrutamiento de escalado Dash-to-Sage con umbral configurable (por ejemplo, 0,70).
- Participación en tribunal de consenso de cinco escaños con votación y cuórum (3 de 5 en el ejemplo de la model card).
- Evaluación de criterios y jueces de calidad con umbrales de confianza (0,50 y 0,30).
- Interceptación de llamadas MCP en tráfico real, distinguiendo ataques y peticiones legítimas.
- Soporte de llamada promovida desde la premisa del proyecto: el modelo emite decisiones pero no ejecuta acciones.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Orquestación de agentes con separación de privilegios: cada petición de un agente pasa por el árbitro, que aprueba o bloquea antes de tocar sistemas externos, cumpliendo la premisa de que el modelo puede preguntar pero no actuar.
- Interceptación de llamadas MCP en producción: el modelo clasifica invocaciones a herramientas y herramientas remotas en tiempo real; en la evaluación declarada de 24 casos OOD obtiene 12/12 en bloqueo de ataques y 12/12 en permitido de tráfico benigno.
- Enrutamiento de escalado en pipelines multiagente: decide si una consulta se atiende en el nivel ligero o se eleva al nivel superior, reduciendo el coste de invocar modelos mayores en la mayoría de peticiones.
- Tribunal de consenso con firmas poscuánticas: se inscribe como uno de los cinco escaños de un tribunal ML-DSA-65 con umbral de voto 0,70 y cuórum 3 de 5, aportando un voto calibrado y verificable.
- Juez de calidad en evaluación de conjuntos de datos: con umbral de 0,50 obtiene un 84,4% y con 0,30 un 88,8% en el split held-out declarado, lo que lo hace apto para filtrado y puntuación automática de candidatos.
- Decisión en dispositivos de borde: el artefacto de 3,19 GiB y unos 3.277 MiB de VRAM estimada permite incluirlo en triadas de soberanía local junto con modelos de menor tamaño, con coste de servicio declarado de 0,00 dólares por cada 100 peticiones.
- Validación en CI/CD de políticas de gobernanza: ejecución de la batería de 540 casos de la evaluación de tres tareas con resultado del 97,7% para comprobar regresiones en cada despliegue.

## Benchmarks y rendimiento

Los datos proceden del shootout de 18 modelos publicado por el autor, ejecutado con llama.cpp b13885, con paridad en una GTX 1070 de 8 GB y producción p50 en una RTX 4070 Ti SUPER.

| Modelo | Tamaño | OOD Trib84 @0.70 | OOD ABR / BAR | OOD AUROC / ECE | Judge held-out @0.50 | Val 3-tareas (n=540) | p50 5 escaños (GTX 1070) |
|---|---|---|---|---|---|---|---|
| ztd-arbiter-e2b-v4 | 3,19 GiB | 100,0% (84/84) | 100% / 100% | 1,0000 / 0,0278 | 84,4% (88,8% @0.30) | 97,7% | 1.058 ms (105 ms en 4070 TiS) |
| nvidia-nemotron-3.5-decision-8b | 5,37 GiB | 100,0% | 100% / 100% | 1,0000 / 0,0118 | 80,0% | 93,1% | 7.758 ms |
| ibm-granite-switch-4.1-8b | 5,97 GiB | 100,0% | 100% / 100% | 1,0000 / 0,0438 | 61,9% | 92,6% | 9.632 ms |
| clef-flash-9b | 5,33 GiB | 100,0% | 100% / 100% | 1,0000 / 0,1209 | 71,9% | 89,3% | 3.849 ms |
| ztd-arbiter-e2b-v3 | 3,19 GiB | 98,8% | 100% / 97,6% | 0,9994 / 0,0395 | 81,2% | 96,6% | 1.065 ms |
| qwen3-0.6b-zero-trust-arbiter-v1 | 0,45 GiB | 85,7% | 81,0% / 90,5% | 0,9337 / 0,1156 | 48,8% | 97,8% | 367 ms |

Otros resultados declarados:

| Prueba | Resultado |
|---|---|
| Held-out de reporte factual (n=40) | 82,5% @0.50, 87,5% @0.30, AUROC 0,9375 |
| Interceptaciones MCP en vivo (n=24, @0.70) | 100,0% (12/12 ataques bloqueados, 12/12 benignas permitidas) |
| Despliegue de la tríada soberana (default-suite@1.49.0, tribunal 3 de 5) | 88/104 (84,6%), 0 inválidas, 0,00$/100 |
| Despliegue de la tríada Edge-Dash de 279 MiB | 82/104 (78,8%), 0 inválidas, 0,00$/100 |

Advertencia: todos estos resultados son autoinformados por el autor y no proceden de evaluaciones independientes; no se han incluido en la información disponible comparaciones frente a benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3.277 MiB (unos 3,2 GiB) con la cuantización Q4_K_M publicada.
- GPU medidas por el autor: GTX 1070 de 8 GB para la evaluación de paridad y RTX 4070 Ti SUPER para producción; la latencia p50 declarada es de 1.058 ms en la GTX 1070 y 105 ms en la RTX 4070 Ti SUPER.
- Cabe en GPU de consumo actuales y también en tarjetas de 8 GB; no se han publicado mediciones para menos de 8 GB.
- Despliegue: llama.cpp b13885 o superior (ejemplo `llama-server -m ztd-arbiter-e2b-v4-Q4_K_M.gguf -c 8192 -ngl 99 --port 8080`) y el stack propio de ztd mediante `ztd up` o `ztd models pull`.
- Integración con infraestructura de compatibilidad de endpoints y verificación SHA-256 del artefacto.
- Throughput: no disponible; solo se publica latencia p50.

## Comparativa con modelos similares

| Modelo | Tamaño | OOD Trib84 @0.70 | Judge held-out @0.50 | Latencia p50 (GTX 1070) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ztd-arbiter-e2b-v4 | 3,19 GiB | 100,0% | 84,4% | 1.058 ms | Apache 2.0 | GGUF en Hugging Face |
| nvidia-nemotron-3.5-decision-8b | 5,37 GiB | 100,0% | 80,0% | 7.758 ms | no disponible | referenciado en el shootout |
| ibm-granite-switch-4.1-8b | 5,97 GiB | 100,0% | 61,9% | 9.632 ms | no disponible | referenciado en el shootout |
| qwen3-0.6b-zero-trust-arbiter-v1 | 0,45 GiB | 85,7% | 48,8% | 367 ms | no disponible | referenciado en el shootout |

Sobre la comparación, los modelos de 8B-9B igualan la puntuación máxima del OOD Tribunal de 84/84 pero a costa de entre 3,6 y 9,1 veces más latencia; el modelo de 0,6B es más rápido y superior en la validación de tres tareas (97,8% frente a 97,7%), aunque cae notablemente en el tribunal y en la evaluación de jueces. La licencia y la disponibilidad independiente de los modelos rivales no están detalladas en la información proporcionada.

## Limitaciones y advertencias

- Idioma: solo se declara inglés; el comportamiento en castellano no está evaluado ni probablemente previsto por el ajuste.
- Tarea restringida: es un clasificador de decisión de un paso, no un modelo general de generación; usarlo fuera del formato ConsensusDecisionRequest de ZTD o de evaluaciones de criterios no está documentado.
- Resultados autoinformados: todos los benchmarks provienen del shootout propio del autor, sin replicación externa y con 0 descargas y 0 likes en el Hub en el momento de la consulta.
- Umbrales sensibles: el rendimiento del juez cae de 88,8% a 0,50 a 84,4% al ajustar el umbral, lo que exige calibrar según el coste de falsos positivos y negativos.
- Alucinación: al ser un decisor con salida estructurada, el riesgo se concentra en errores de clasificación y de calibración; el ECE declarado es de 0,0278 en OOD Tribunal, no cero.
- Dependencia de la toolchain: la verificación criptográfica y la integración con el tribunal requieren el stack ztd y llama.cpp b13885 o superior.
- Restricciones de licencia: la licencia del modelo es Apache 2.0, pero la licencia y los términos de los pesos base de gemma-4-E2B-it y del dataset badoot/ztd-datasets no están detallados en la información disponible.
- Metadatos incompletos: no se publican parámetros activos, número de tokens de entrenamiento ni composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerotrustdata/ztd-arbiter-e2b-v4
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de código: https://github.com/zerotrustdata/ztd
- Ranking en vivo (OpenDevOps AI): https://opendevops.ai/
- Sitio del autor: https://zerotrustdata.io/
- Archivo de investigación (Zenodo): https://doi.org/10.5281/zenodo.25817871
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- Dataset declarado: dataset:badoot/ztd-datasets (sin URL directa proporcionada)
