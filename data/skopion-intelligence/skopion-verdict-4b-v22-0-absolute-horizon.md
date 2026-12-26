# SKOPION-Intelligence/skopion-verdict-4b-v22.0-absolute-horizon

## Resumen

SKOPION Verdict 4B v22.0 ABSOLUTE-HORIZON es un modelo de 4.000 millones de parametros desarrollado por SKOPION-Intelligence, presentado como un juez clasificador (LLM-as-a-judge) especializado en verificacion formal, pruebas zkML, criptografia post-cuantica y cumplimiento normativo (KRITIS, NIS2, DORA, EU AI Act). Su pipeline declarado en Hugging Face es `text-classification` y se publica bajo la licencia propietaria SKOPION Sovereign KRITIS Audit License v1.0, con pesos no publicados (`weights_published = false`): la ficha documenta una instantanea historica de evaluacion, no un checkpoint descargable.

El modelo se distribuye en BF16 (8,04 GB declarados) y se asocia a etiquetas de conformal prediction, razonamiento multi-paso, STANAG de la OTAN y compuertas de decision externas. Su relevancia actual reside en el nicho: evaluadores deterministas con garantias criptograficas de auditoria y controles de riesgo split-conformal, orientados a entornos regulados europeos.

No hay datos publicados sobre arquitectura interna, longitud de contexto, tokenizador, composicion del dataset de entrenamiento ni proceso de alineamiento (RLHF, DPO o GRPO mas alla de la referencia "FP-GRPO" en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante; la model card solo indica "4B Parameters") |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint declarado en BF16, 8,04 GB) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria, `license: other`) |
| Formato de pesos | no disponible (pesos no publicados; `weights_published = false`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna mas alla de la etiqueta `transformers` y el tamano de 4.000 millones de parametros en BF16. Se menciona "FP-GRPO" como componente del entrenamiento, junto con referencias a zkML y FIPS 203/204 PQC, pero no se especifican el numero de tokens de entrenamiento, la composicion del dataset, las tecnicas de alineamiento (RLHF/DPO/GRPO) ni innovaciones de inferencia como decodificacion especulativa o atencion lineal.

Los elementos tecnicos que si aparecen en la informacion disponible son de capa de evaluacion y garantia: control de riesgo split-conformal con alpha 0,000001 ("six-nines"), atestacion criptografica PCVC-v22-zkSTARK con 128 bits DEEP-FRI y primitivas FIPS-203 ML-KEM-1024, FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA. Tambien se declara un consumo verificado de 0,85 julios por decision en ejecucion de referencia HPC/edge. Todo ello son afirmaciones del autor no verificadas de forma independiente.

## Capacidades

- Clasificacion de decisiones y veredictos (pipeline `text-classification`).
- Evaluacion como juez externo (LLM-as-a-judge) y modelo de recompensa.
- Razonamiento sobre pruebas formales en TLA+, Coq y Lean 4 (declarado en Wave-21).
- Evaluacion de circuitos y pruebas zkML con EZKL/Halo2 y RISC Zero zkVM (Wave-22).
- Comprobaciones de criptografia post-cuantica FIPS 203/204/205 (Wave-23).
- Alineamiento con marcos normativos KRITIS, NIS2, DORA, EU AI Act y NATO STANAG.
- Control de riesgo split-conformal con nivel declarado de 99,9999 %.
- Multilingue en ingles, aleman y polaco.

## Casos de uso

- Auditoria de cumplimiento NIS2/DORA: el modelo actua como clasificador de veredictos sobre evidencias documentales y emite una decision con atestacion criptografica, adecuado para informes regulatorios reproducibles.
- Control de calidad de pruebas formales: en pipelines de verificacion de sistemas criticos, clasifica si una obligacion TLA+/Coq/Lean 4 esta demostrada o requiere revision, reduciendo el trabajo manual de triaje.
- Validacion de circuitos zkML: en despliegues de inferencia verificable con EZKL/Halo2 o RISC Zero, se usa como juez de conformidad sobre la salida del circuito antes de publicar una prueba.
- Evaluacion de conformidad post-cuantica: verificacion de que parametros y algoritmos declarados cumplen FIPS 203/204/205 antes de un despliegue en infraestructura soberana.
- Gate de decisiones en entornos OTAN/STANAG: el modelo puede actuar como filtro final en flujos de aprobacion multinivel, dado su soporte declarado de reglas STANAG.
- Modelo de recompensa en RL: se emplea como reward model para puntuar candidatos generados en bucles de entrenamiento o seleccion de respuestas, con control conformal sobre el riesgo de error.
- Triaje multilingue en aleman y polaco: clasificacion de documentos regulatorios y evidencias tecnicas en los tres idiomas soportados (en, de, pl).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, no verificados de forma independiente:

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Benchmark Matrix (150 suites / 44.340 evaluaciones) | Mean accuracy (%) | 99,4 |
| Wave-21 TLA+/Coq/Lean-4, Wave-22 EZKL/RISC Zero zkML y Wave-23 FIPS 203/204 PQC | Accuracy (%) | 100,0 |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~8,04 GB en BF16 (dato declarado por el autor como tamano del checkpoint). En FP8 o cuantizacion de 4 bits se situaria en rangos de ~4-5 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: el checkpoint esta marcado como archivado y sin pesos publicados; no obstante, por tamano cabe en GPU de consumo como RTX 4070 Ti, RTX 4080 y RTX 4090, asi como en GPUs de centro de datos (A100, H100, L40S).
- Cabe en consumer GPU: si, para un modelo de 4B en BF16 son necesarios ~8 GB de VRAM mas margen para el contexto.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (si el autor publicase una conversion GGUF, no disponible hoy), `transformers` con `AutoModelForSequenceClassification`.
- Latencia y throughput: no disponibles. Se declara "0,85 J/decision" en ejecucion determinista de referencia HPC/edge, sin datos de latencia en ms/token.

## Comparativa con modelos similares

No hay datos publicados de modelos comparables en el mismo nicho (juez conformal con zkML y PQC). Referencias tecnicas por tamano de contexto no aplicables al no disponerse de contexto ni de resultados en benchmarks estandar.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 4B v22.0 ABSOLUTE-HORIZON | 4B | no disponible | Juez/veredicto con garantia conformal y PQC | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Pesos no publicados (checkpoint archivado) |
| Alternativas generalistas 4B (p. ej. modelos abiertos de rango 3-4B) | ~3-4B | variable | LLM generico, no juez de veredicto | Abierta (varia) | Si |
| Evaluadores/jueces abiertos de tamano medio | variable | variable | LLM-as-a-judge sin atestacion criptografica | Abierta (varia) | Si |

Dado que no hay datos de rendimiento comparable ni pesos publicados, la comparativa cuantitativa no es posible con la informacion disponible.

## Limitaciones y advertencias

- Pesos no publicados: la propia model card indica `weights_published = false`; no es posible ejecutar el modelo desde el hub.
- Metricas no verificadas: todos los resultados (`99,4 %`, `100 %`) son declaraciones del autor, sin evaluacion independiente. La matriz de 150 suites / 44.340 evaluaciones es un benchmark interno del mismo autor.
- Ausencia de datos de arquitectura y entrenamiento: sin contexto, tokenizador, dataset ni proceso de alineamiento publicados, no es posible evaluar riesgos de sesgo, alucinacion o contaminacion de datos.
- Licencia propietaria: cualquier uso comercial o regulatorio requiere revisar los terminos de la SKOPION Sovereign KRITIS Audit License v1.0 y contactar con el autor; no esta claro el permiso de redistribucion.
- Cobertura idiomatica limitada a en, de, pl; no hay evidencia de rendimiento en castellano.
- Etiquetas de tipo think no aplicables: no se documenta modo de razonamiento explicito en la informacion disponible.
- Riesgo de sobreconfianza: la cifra "99,9999 %" de garantia conformal presupone validez de la calibracion; sin una evaluacion externa independiente debe tratarse como no verificado.
- Riesgo de alucinacion: al ser un modelo de clasificacion puede emitir veredictos erroneos cuando la evidencia esta fuera de distribucion, especialmente en dominios no presentes en el dataset interno.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v22.0-absolute-horizon
- Dataset SKOPION-Verdict-Bench-56Suites: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI oficial (CERN/Zenodo): https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Registro v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- ORCID: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
