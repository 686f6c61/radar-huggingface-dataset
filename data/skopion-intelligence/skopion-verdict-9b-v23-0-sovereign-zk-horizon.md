# SKOPION-Intelligence/skopion-verdict-9b-v23.0-sovereign-zk-horizon

## Resumen

SKOPION Verdict 9B v23.0 SOVEREIGN-ZK-HORIZON es un modelo de 9.000 millones de parametros desarrollado por SKOPION-Intelligence, orientado a clasificacion de texto y a la evaluacion de decisiones en entornos de cumplimiento normativo europeo y de seguridad (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG y CNSA 2.0). El modelo se presenta como un componente de tipo "LLM-as-a-judge" y reward model, no como un generador de texto generalista.

Su propuesta tecnica combina verificacion formal mediante Control Barrier Functions (CBF), compromisos criptograficos Zero-Knowledge Proof-Carrying Verdict Commitments (ZK-PCVC) sobre el campo primo Goldilocks (p = 2^64 - 2^32 + 1) con validacion de Freivalds, y prediccion conforme. Segun el autor, el checkpoint alcanza un 99,59 % de precision media en la matriz externa Strict-178 (180 suites, 53.340 evaluaciones) y un 100,00 % en las 60 suites JSONL de la ola Wave-21..26.

Es relevante ahora porque enlaza la evaluacion automatizada de decisiones criticas con requisitos regulatorios emergentes (EU AI Act, NIS2, DORA), aunque su licencia propietaria y la ausencia de verificacion independiente de los resultados exigen cautela antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no detalla la topologia interna; el pipeline es text-classification sobre transformers) |
| Parametros totales | 9B (9.000 millones) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y Edge-FP8, con soporte declarado de precision nativa PQ2_0 |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria "other"; pesos 100 % propietarios segun la model card) |
| Formato de pesos | no disponible de forma explicita; se menciona bfloat16 / PQ2_0 y un tamano de 18,3 GB para el checkpoint |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura interna (si es transformer denso, MoE o hibrido), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco detalla la capa concreta que produce la cabecera de clasificacion o de "decision head".

Las innovaciones tecnicas que el autor destaca son de tipo verificacion y seguridad, no de arquitectura del modelo: por un lado, los compromisos ZK-PCVC basados en el campo primo Goldilocks y en la tecnica de Freivalds para demostrar sin revelar la correccion algebraica de una decision (el autor indica 0/64 discrepancias residuales); por otro, un envoltorio de barreras de control (Control Barrier Function) que actua como contencion de seguridad continua, combinado con prediccion conforme y primitivas post-cuanticas CNSA 2.0 (ML-KEM-1024 y ML-DSA-87). Las evaluaciones declaradas se ejecutaron de forma determinista (temperature = 0.0, precision bfloat16 / PQ2_0) en asignaciones de HPC academicas alemanas y europeas.

## Capacidades

- Clasificacion de texto y emision de "veredictos" de decision con etiquetas y compromisos criptograficos asociados.
- Uso como LLM-as-a-judge para comparar o validar respuestas de otros modelos.
- Uso como reward model en pipelines de evaluacion o de entrenamiento por refuerzo.
- Verificacion formal de cumplimiento normativo: KRITIS, NIS2, DORA, EU AI Act y NATO STANAG.
- Soporte declarado de criptografia post-cuantica CNSA 2.0 (ML-KEM-1024, ML-DSA-87) en el flujo de compromiso de veredictos.
- Cobertura multilingue en ingles, aleman y polaco.
- No se declara soporte de tool calling, ni modo thinking, ni capacidades de vision, audio o agentes multi-paso.

## Casos de uso

- Auditoria de cumplimiento regulatorio: el modelo clasifica evidencias o respuestas de cumplimiento respecto a requisitos de NIS2, DORA o EU AI Act y emite un veredicto acompanado de un compromiso ZK-PCVC, lo que permite conservar una prueba verificable sin exponer los pesos ni la logica interna.
- Componente de juez en pipelines de evaluacion de LLM: integrado como clasificador determinista (temperature 0.0) para puntuar respuestas candidatas en pruebas de regresion de modelos, con la ventaja de que cada veredicto puede auditarse algebraica y criptograficamente.
- Reward model en entrenamiento por refuerzo: sirve como senal de recompensa binaria o categorica en entornos donde se necesita reproducibilidad y trazabilidad de la senal, requisito habitual en procesos de validacion de sistemas criticos.
- Control de seguridad en sistemas de infraestructura critica (KRITIS): el envoltorio CBF actua como capa de contencion que detecta decisiones fuera de un dominio seguro y las bloquea antes de que se ejecuten, algo aplicable a autorizaciones operativas en entornos OT.
- Verificacion en contextos de defensa y NATO STANAG: clasificacion de eventos o comunicaciones en entornos multilingues (en, de, pl) donde se requiere integridad criptografica post-cuantica de las decisiones registradas.
- Evaluacion de reclamaciones o transacciones con prediccion conforme: el modelo puede asignar una etiqueta acompanada de un intervalo de confianza calibrado, util para flujos financieros sujetos a DORA en los que se necesita cuantificar el riesgo de error de la decision automatizada.
- Filtrado de contenido y politicas internas en organizaciones europeas con requisitos de residencia de datos: el checkpoint se ejecuta en infraestructura propia con peso de 18,3 GB en BF16/Edge-FP8, lo que facilita despliegues on-premise sin salida de datos a terceros.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; el campo `verified` del model-index es `false`):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites, 53.340 evaluaciones, 126 modelos) | Precision media externa Strict-178 (%) | 99,59 |
| Empirical Wave-21..26 JSONL Suites (60 suites, 18.000 items con digests SHA-256) | Precision media (%) | 100,00 |

El autor informa ademas de una energia verificada de 1,85 julios por decision en ejecucion de referencia HPC/edge, aunque no se especifica el hardware exacto ni la metodologia de medicion.

## Requisitos de hardware

- Tamano del checkpoint: 18,3 GB declarados en BF16 / Edge-FP8 / PQ2_0, con lo que la inferencia en BF16 requiere al menos unos 20 GB de VRAM y en FP8 aproximadamente 10-12 GB.
- GPU compatibles: no se indica una lista oficial; por volumen, una RTX 4090 (24 GB) puede alojar el modelo en BF16, y tarjetas con 12-16 GB pueden servir para la variante FP8.
- Opciones de despliegue: el pipeline es text-classification con libreria transformers, por lo que encajan vLLM, TGI, Text Embeddings Inference o un servidor de inferencia custom; no se menciona compatibilidad con llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el autor solo aporta la cifra de 1,85 J por decision, que es un dato energetico y no temporal.
- Entorno de evaluacion declarado: asignaciones academicas HPC alemanas y europeas con ejecucion determinista (temperature 0.0, bfloat16 / PQ2_0).

## Comparativa con modelos similares

No se ha publicado en la informacion disponible una comparativa con modelos comparables. El benchmark propio del autor menciona 126 modelos evaluados en la matriz Strict-178, pero no aporta los nombres ni los resultados individuales de esos modelos, por lo que no es posible construir una tabla comparativa fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 9B v23.0 | 9B | no disponible | 99,59 % (Strict-178, autor); 100,00 % (Wave-21..26, autor) | propietaria (skopion-sovereign-kritis-audit-license-v1.0) | pesos propietarios, no descargables |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Pesos no publicos: la model card indica que los pesos entrenados y los parametros de la cabeza de decision siguen siendo propietarios y no se descargan, lo que impide reproducir o auditar el modelo de forma independiente.
- Resultados sin verificar: el model-index marca las metricas como `verified: false` y provienen del autor; no hay evaluacion externa independiente.
- Licencia restrictiva: la licencia `skopion-sovereign-kritis-audit-license-v1.0` es propietaria, por lo que el uso comercial, la redistribucion y el despliegue en produccion dependen de condiciones que deben consultarse con el titular (SKOPION Intelligence).
- Cobertura linguistica limitada a tres idiomas (en, de, pl); no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Contexto no declarado: la model card no publica la longitud de ventana, lo que impide planificar casos de uso que dependan de entradas largas.
- Arquitectura y datos de entrenamiento no documentados: sin datos sobre dataset, numero de tokens ni metodologia de alineacion, no es posible evaluar sesgos ni riesgo de alucinacion de forma sistematica.
- Capacidad generativa no acreditada: el pipeline declarado es text-classification; no hay evidencia de que el modelo genere texto libre de calidad, por lo que no debe adoptarse como chat o generador general.
- Riesgo de sobreajuste al propio benchmark: la coincidencia del autor con el desarrollo tanto del modelo como de la matriz Strict-178 y de las suites Wave-21..26 exige cautela al extrapolar los resultados a dominios externos.
- Cifras criptograficas y de seguridad (0/64 discrepancias, CNSA 2.0) son declaraciones del autor y no cuentan con verificacion independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v23.0-sovereign-zk-horizon
- Licencia y portal de investigacion (EN): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal de investigacion (DE): https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal de investigacion (PL): https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- DOI de la release: https://doi.org/10.5281/zenodo.25422892
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI del baseline v24.0: https://doi.org/10.5281/zenodo.24295340
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio de benchmarks en GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
