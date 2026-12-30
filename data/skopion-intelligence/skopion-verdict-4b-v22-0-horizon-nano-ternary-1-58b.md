# SKOPION-Intelligence/skopion-verdict-4b-v22.0-horizon-nano-ternary-1.58b

## Resumen

SKOPION Verdict 4B v22.0 ABSOLUTE-HORIZON Nano-Ternary 1.58b es un checkpoint archivado de la familia SKOPION Verdict, desarrollada por SKOPION-Intelligence (Bartosz Joachimiak), orientado a clasificacion de decisiones y evaluacion tipo LLM-as-a-judge en dominios regulados: verificacion formal (TLA+, Coq, Lean 4), zkML (EZKL Halo2, RISC Zero zkVM), criptografia post-cuantica (FIPS 203/204/205), cumplimiento KRITIS, NIS2, DORA y EU AI Act, y estandares NATO STANAG.

El modelo se presenta con una escala de 4B parametros en precision ternaria de 1.58 bits ({-1, 0, +1}), lo que reduce el peso en disco a aproximadamente 1,12 GB. Emplea tecnicas declaradas de FP-GRPO, control de riesgo conformal (split-conformal con alpha = 0,000001) y atestacion criptografica mediante zk-STARK. La model card lo etiqueta con el pipeline de text-classification y lo posiciona como "(#7 Global, #1 Ternary)" en su propia matriz de benchmarks de 150 suites y 44.340 evaluaciones sobre 120 modelos.

Es relevante como documento de evaluacion de un enfoque de cuantizacion extrema (ternaria) aplicado a tareas de verificacion y compliance, pero conviene senalar que la model card indica explicitamente `weights_published = false`: este checkpoint es una tarjeta de evaluacion historica y los pesos no estan publicados, por lo que no es directamente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante concreta; no disponible) |
| Parametros totales | 4B (declarado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria de 1.58 bits ({-1, 0, +1}); peso total declarado de 1,12 GB |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | SKOPION Sovereign KRITIS Audit License v1.0 (licencia "other", no estandar) |
| Formato de pesos | No disponible (weights_published = false; el checkpoint archivado no publica pesos) |
| Pipeline | text-classification |
| Libreria | transformers |
| Region | us |

## Arquitectura y entrenamiento

La informacion disponible describe un modelo de 4B parametros entrenado con cuantizacion ternaria de 1,58 bits, un esquema que reduce drasticamente el coste de memoria y energia a cambio de precision numerica. La model card menciona "FP-GRPO" como metodo de optimizacion (una variante de Group Relative Policy Optimization con precision flotante/FP), asi como el uso de control de riesgo conformal split-conformal con nivel de error alpha = 0,000001 y atestacion criptografica zk-STARK (128-bit DEEP-FRI) combinada con primitivas post-cuanticas FIPS-203 ML-KEM-1024, FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA.

No se detalla la arquitectura interna concreta (si es un transformer estandar, un modelo denso o hibrido), ni el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases especificas de RLHF o DPO mas alla de la mencion a FP-GRPO. Tampoco se especifica la longitud de contexto ni la estrategia de tokenizacion. La model card se presenta como un registro empirico de evaluacion (v22.0 ABSOLUTE-HORIZON, fases 89-100) y remite a packs de verificacion posteriores (v34.5.0) con DOI en Zenodo.

## Capacidades

- Clasificacion de texto y toma de decisiones binarias o multietiqueta en dominios de compliance (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG).
- Evaluacion tipo LLM-as-a-judge y modelo de recompensa (reward-model) segun los tags declarados.
- Verificacion formal asistida en lenguajes TLA+, Coq y Lean 4 (Wave-21).
- Soporte conceptual a pipelines de zkML: EZKL Halo2 y RISC Zero zkVM (Wave-22).
- Evaluacion en criptografia post-cuantica FIPS 203/204/205 (Wave-23).
- Razonamiento con control de riesgo conformal (garantia estadistica declarada sobre la tasa de error).
- Capacidades multilingues limitadas a ingles, aleman y polaco.
- Atestacion criptografica mediante zk-STARK de las decisiones (propuesta por el autor).

## Casos de uso

- Auditoria de decisiones en sistemas de compliance europeo: el modelo clasifica y emite un "veredicto" sobre artefactos tecnicos y normativos (KRITIS, NIS2, DORA, EU AI Act) aprovechando el pipeline de text-classification y su politica de control conformal para mantener la tasa de error acotada.
- Evaluacion de demostraciones formales en Lean 4, Coq o TLA+: puede utilizarse como juez automatico que valida si una prueba o especificacion cumple un conjunto de criterios, dado el rendimiento declarado del 100% en las waves 21 de verificacion formal.
- Validacion de artefactos zkML generados por EZKL Halo2 o RISC Zero: como clasificador que verifica la coherencia de pruebas zero-knowledge antes de propagarlas en pipelines de puesta en produccion.
- Revision de conformidad post-cuantica: clasificar reportes de criptografia frente a FIPS 203/204/205 en procesos de migracion de organizaciones reguladas.
- Modelo de recompensa en entrenamiento de agentes: por sus tags de reward-model y LLM-as-a-judge, sirve de senal de evaluacion para sistemas RL que requieren un evaluador rapido y ligero (1,12 GB en disco) en nodos de borde.
- Evaluacion en entornos de borde con restricciones energeticas: la model card declara 0,66 J por decision en plataformas tipo HP ZGX Nano AI, Jetson Orin NX o IPC industrial, lo que encaja con escenarios desplegados en campo (sensores, gateways industriales, equipos embebidos).
- Clasificacion documental multilingue (en, de, pl): util para clientes en Alemania, Polonia y contexto anglosajon con la misma ventana de tres idiomas declarados.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index de la model card, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Benchmark Matrix (150 suites / 44.340 evaluaciones / 120 modelos) | Strict-148 External Mean Accuracy (%) | 99,37 |
| Wave-21 TLA+/Coq/Lean-4 Formal Proving, Wave-22 EZKL/RISC Zero zkML y Wave-23 FIPS 203/204 PQC | Accuracy (%) | 100,00 |

Las metricas aparecen con `verified: false` en el model-index. No se han publicado resultados comparativos con benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card tambien declarada 0,66 J/decision como consumo energetico verificado en hardware de borde.

## Requisitos de hardware

- VRAM estimada: no disponible para pesos completos, ya que los pesos no estan publicados (`weights_published = false`). Segun el autor, el modelo ternario de 1,58 bits ocupa 1,12 GB en disco, lo que en una implementacion ternaria razonable cabe en GPU de consumo de 8 GB o menos.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card menciona HPE/Dell HP ZGX Nano AI, Jetson Orin NX y edge IPC como plataformas donde se midio el consumo energetico.
- GPU de consumo: previsiblemente compatible con RTX 30/40 de 8 GB o mas si se implementan las capas ternarias de forma eficiente; no hay confirmacion en la documentacion.
- Opciones de despliegue: la model card usa `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. Dado que los pesos no se publican, no hay rutas de despliegue disponibles actualmente.
- Latencia y throughput: no disponibles. El unico dato de eficiencia energetica es 0,66 J por decision medido por el autor en hardware de borde.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SKOPION Verdict 4B v22.0 nano-ternary | 4B (1,58 bits, 1,12 GB) | No disponible | SKOPION Sovereign KRITIS Audit License v1.0 | No (weights_published = false) |
| BitNet b1.58 2B4T (Microsoft) | 2B activos / 4B total, ternario 1,58 bits | 4.096 tokens (R1) | MIT | Si |
| Llama 3.2 3B Instruct | 3B | 128k tokens | Llama 3.2 Community License | Si |
| Qwen2.5 3B Instruct | 3B | 32.768 tokens | Apache 2.0 | Si |

La comparativa con BitNet b1.58 2B4T es la mas pertinente por la cuantizacion ternaria de 1,58 bits y el tamano. La licencia del SKOPION Verdict es una licencia propietaria personalizada cuyo termino exacto ("skopion-sovereign-kritis-audit-license-v1.0") debe consultarse en la URL del autor; no se dispone de un resumen oficial de permisos de uso comercial. Otros modelos comparables en tareas de LLM-as-a-judge (Prometheus 2, Mistral 7B como evaluador) no aparecen en la informacion disponible.

## Limitaciones y advertencias

- Pesos no publicados: `weights_published = false`. Este checkpoint es una tarjeta archivada de evaluacion; no se puede desplegar ni reproducir los resultados sin acceso al pack del autor.
- Datos de benchmark con `verified: false`: los valores 99,37% y 100% son declarados por el autor y no estan verificados externamente.
- Etiqueta "(#7 Global, #1 Ternary)" y afirmaciones como "Six-Nines" o "FP-GRPO" proceden de la model card y no se acompanan de metodologia reproducible en la informacion proporcionada.
- Contexto no publicado: sin longitud de contexto declarada no es posible planificar tareas de razonamiento multicapa o documentos largos.
- Idiomas restringidos a ingles, aleman y polaco; no hay soporte declarado para espanol.
- Licencia propietaria: la "SKOPION Sovereign KRITIS Audit License v1.0" no es OSI; hay que verificar en el enlace del autor si permite uso comercial, redistribucion o auditoria.
- Riesgo de alucinacion: como cualquier modelo generativo con clasificacion, el 100% declarado en dominios muy especificos no implica robustez fuera de la distribucion de entrenamiento.
- Cero descargas y cero "likes" en el momento de redactar esta ficha, y publicacion con un unico autor research independiente; conviene contextualizar el nivel de evidencia.
- La atestacion zk-STARK y la garantia conformal con alpha = 0,000001 son afirmaciones fuertes: sin codigo verificable abierto, no deberian usarse como garantia de produccion en entornos regulados.
- No se proporcionan datos de sesgos, composicion del dataset de entrenamiento, ni evaluaciones de seguridad/red-teaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v22.0-horizon-nano-ternary-1.58b
- Dataset de benchmarks: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI principal (v22.0): https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- Registro v20.0.0: https://doi.org/10.5281/zenodo.24005153
- DOI v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envio JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Dataset en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Enlace de licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
