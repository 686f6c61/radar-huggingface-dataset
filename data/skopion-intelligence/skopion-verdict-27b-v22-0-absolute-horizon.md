# SKOPION-Intelligence/skopion-verdict-27b-v22.0-absolute-horizon

## Resumen

SKOPION Verdict 27B v22.0 Absolute-Horizon es un modelo de la familia SKOPION Verdict, desarrollado por SKOPION-Intelligence (Bartosz Joachimiak), orientado a clasificación de texto y evaluacion de decisiones en dominios de verificacion formal, criptografia post-cuantica y cumplimiento normativo europeo. Se presenta como un modelo de 27 000 millones de parametros en precision BF16 (54,8 GB) con pipeline declarado de `text-classification`, pensado como juez automatizado (llm-as-a-judge) y modelo de recompensa para auditorias de sistemas criticos.

El modelo se posiciona en el nicho de la evaluacion de conformidad regulatoria (KRITIS, NIS2, DORA, EU AI Act) y de la verificacion de artefactos formales (TLA+, Coq, Lean 4), asi como de pruebas zkML (EZKL/Halo2, RISC Zero zkVM) y de criptografia post-cuantica segun los estandares FIPS 203/204/205. Incorpora mecanismos declarados de atestacion criptografica (zk-STARK con DEEP-FRI de 128 bits) y control de riesgo conformal con nivel alfa de 1e-6.

Es relevante por su propuesta de combinar clasificacion de decisiones con garantias criptograficas y conformales en un unico artefacto, si bien la informacion publica disponible es escasa: cero descargas, cero likes y ausencia de documentacion tecnica detallada sobre arquitectura, datos de entrenamiento o metodologia de evaluacion. La model card declara resultados de benchmarks propios no verificados externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (declarado transformer en libreria, sin detalle de capas ni atencion) |
| Parametros totales | 27 000 millones (27B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, 54,8 GB) |
| Idiomas soportados | ingles (en), aleman (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, tipo "other") |
| Formato de pesos | no disponible (libreria transformers; no se especifica safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de la etiqueta `transformers` y del tamano de 27B parametros en BF16. Se menciona el uso de "FP-GRPO" como tecnica de ajuste, junto con integracion de Lean 4, TLA+ y Coq, ademas de EZKL/RISC Zero para zkML y FIPS 203/204 para criptografia post-cuantica. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO convencionales.

Como innovaciones declaradas destacan: una capa de atestacion criptografica denominada PCVC-v22-zkSTARK (DEEP-FRI de 128 bits combinado con ML-KEM-1024, ML-DSA-87 y SLH-DSA), un mecanismo de control de riesgo conformal split-conformal con alfa = 1e-6 ("six-nines") y una metrica de energia verificada de 6,55 julios por decision en ejecucion determinista de referencia. No se aporta documentacion tecnica que permita reproducir estos mecanismos.

## Capacidades

- Clasificacion de texto y evaluacion de decisiones (pipeline declarado `text-classification`).
- Evaluacion como juez automatico (llm-as-a-judge) y modelo de recompensa (reward-model).
- Verificacion formal de artefactos en TLA+, Coq y Lean 4 (declarado 100% en las suites Wave-21).
- Pruebas de zkML con EZKL/Halo2 y RISC Zero zkVM (declarado 100% en Wave-22).
- Evaluacion de conformidad con criptografia post-cuantica FIPS 203/204/205 (declarado 100% en Wave-23).
- Auditoria de cumplimiento normativo: KRITIS, NATO STANAG, NIS2, DORA y EU AI Act.
- Atestacion criptografica de decisiones mediante zk-STARK y control de riesgo conformal.
- Soporte multilingue limitado a ingles, aleman y polaco.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Auditoria de conformidad NIS2 y DORA: el modelo clasifica evidencias y decisiones de cumplimiento en entornos financieros e infraestructuras criticas, emitiendo un veredicto con atestacion criptografica asociada.
- Verificacion de artefactos formales en TLA+, Coq y Lean 4: se emplearia como evaluador automatico de pruebas formales en pipelines de desarrollo de software critico, sustituyendo revision manual en fases de pre-merge.
- Validacion de circuitos zkML: clasificacion de resultados de pruebas EZKL/Halo2 y RISC Zero zkVM para determinar si una prueba cumple los criterios de aceptacion antes de su publicacion on-chain.
- Evaluacion de migracion post-cuantica: verificacion de que implementaciones criptograficas cumplen FIPS 203/204/205 en procesos de transicion, con registro de decisiones auditable.
- Modelo de recompensa en pipelines de RL: uso como reward-model para puntuar salidas de otros modelos en dominios regulados, con control de riesgo conformal sobre las puntuaciones.
- Clasificacion de documentacion regulatoria multilingue: procesamiento de expedientes en ingles, aleman y polaco para KRITIS y EU AI Act, generando etiquetas de conformidad trazables.
- Evaluacion de decisiones en sistemas de seguridad digital: como juez automatizado en flujos donde se requiere justificar y atestar cada decision con evidencia criptografica.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados externamente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Benchmark Matrix (150 suites / 44 340 evaluaciones) | Precision media (%) | 99,52 |
| Wave-21 TLA+/Coq/Lean-4 Formal Proving, Wave-22 EZKL/RISC Zero zkML, Wave-23 FIPS 203/204 PQC (%) | Precision (%) | 100,00 |

No se han publicado resultados en benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores proceden de suites propias del autor y no cuentan con verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55 GB solo para pesos, mas overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU (2x A100 40 GB con sharding).
- No cabe en GPU de consumo (RTX 4090 24 GB) en BF16; requeriria cuantizacion, no publicada oficialmente.
- Opciones de despliegue: al no publicarse formatos GGUF ni cuantizaciones, el despliegue viable es transformers con aceleracion (vLLM o TGI) siempre que el formato de pesos sea compatible; llama.cpp y Ollama no estan confirmados.
- Latencia y throughput: no disponibles. El autor declara 6,55 julios por decision en ejecucion de referencia HPC/edge, sin especificar hardware ni batch.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (juez automatico con verificacion formal y atestacion criptografica) ni se dispone de datos de rendimiento en benchmarks estandar que permitan una comparacion rigurosa con alternativas como modelos de clasificacion de 27B o jueces LLM convencionales.

## Limitaciones y advertencias

- Los benchmarks declarados (99,52% y 100%) proceden de suites propias del autor y no estan verificados de forma independiente.
- Ausencia de documentacion tecnica sobre arquitectura, datos de entrenamiento y metodologia de evaluacion, lo que impide reproducir o auditar los resultados.
- Cero descargas y cero likes en Hugging Face: sin validacion por parte de la comunidad.
- Soporte limitado a tres idiomas (en, de, pl); sin cobertura declarada de castellano.
- Licencia propia ("skopion-sovereign-kritis-audit-license-v1.0") de tipo "other": es necesario revisar los terminos antes de cualquier uso comercial o en produccion.
- Riesgo de alucinacion no cuantificado; el uso como juez en dominios regulados exige validacion humana y trazabilidad adicional.
- No se declaran capacidades de tool calling, agentes ni contexto largo, lo que limita su integracion en pipelines complejos.
- Las afirmaciones sobre atestacion zk-STARK, control conformal y eficiencia energetica no incluyen artefactos reproducibles en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v22.0-absolute-horizon
- DOI oficial (Zenodo): https://doi.org/10.5281/zenodo.24009481
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envio a JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- ORCID: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
