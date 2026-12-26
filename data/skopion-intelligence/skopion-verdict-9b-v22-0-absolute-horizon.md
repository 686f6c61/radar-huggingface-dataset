# SKOPION-Intelligence/skopion-verdict-9b-v22.0-absolute-horizon

## Resumen

SKOPION Verdict 9B v22.0 ABSOLUTE-HORIZON es un modelo de 9.000 millones de parametros desarrollado por SKOPION-Intelligence, orientado a clasificacion de texto y evaluacion de decisiones ("LLM-as-a-judge") en dominios de verificacion formal, criptografia post-cuantica y cumplimiento regulatorio europeo (KRITIS, NIS2, DORA, EU AI Act). El checkpoint se enmarca en la generacion v22.0 del programa SKOPION Verdict y se publica como tarjeta archivada de una instantanea historica de evaluacion.

La model card declara que los pesos no estan publicados (`weights_published = false`), por lo que el repositorio actua como documentacion de resultados y no como distribucion de un modelo descargable y ejecutable. La arquitectura concreta (familia, atencion, datos de entrenamiento) no se detalla en la informacion disponible; el autor si especifica escala de 9B parametros y formato BF16 / Edge-FP8 en 18,3 GB.

Su relevancia radica en el nicho que cubre: evaluacion auditable de decisiones con control de riesgo conformal y attestation criptografica post-cuantica, un area poco cubierta por modelos generalistas. Los resultados declarados (99,44 % de exactitud media en una matriz de 150 suites y 44.340 evaluaciones) no estan verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tarjeta etiquetada como `transformers` / `text-classification`) |
| Parametros totales | 9B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Edge-FP8 (mencionados en la model card) |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria "other") |
| Formato de pesos | No disponible (pesos no publicados; `weights_published = false`) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, si emplea mezcla de expertos o atencion lineal). La model card solo indica la escala (9B parametros) y las precisiones de referencia (BF16 y Edge-FP8 con un tamano de 18,3 GB), ademas de mencionar tecnicas de entrenamiento como FP-GRPO, aunque sin describir el procedimiento.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Las innovaciones que el autor destaca no son de arquitectura del modelo, sino del marco de evaluacion y attestation: control de riesgo conformal (split-conformal con alpha = 0,000001), attestation criptografica `PCVC-v22-zkSTARK` con DEEP-FRI de 128 bits y primitivas post-cuanticas FIPS 203 (ML-KEM-1024), FIPS 204 (ML-DSA-87) y FIPS 205 (SLH-DSA).

## Capacidades

- Clasificacion de texto y emision de veredictos ("LLM-as-a-judge") sobre decisiones tecnicas y regulatorias.
- Evaluacion en verificacion formal: sintesis y comprobacion en TLA+, Coq y Lean 4 (Wave-21).
- Evaluacion en zkML: circuitos EZKL / Halo2 y RISC Zero zkVM (Wave-22).
- Evaluacion de criptografia post-cuantica FIPS 203/204/205 y marcos KRITIS, NIS2 y DORA (Wave-23).
- Modelo de recompensa y puntuacion para pipelines de evaluacion automatizada.
- Control de riesgo conformal y attestation criptografica zk-STARK de las decisiones emitidas.
- Soporte multilingue limitado a en, de y pl.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo "thinking": no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Auditoria de cumplimiento NIS2/DORA: el modelo actua como evaluador de evidencias y decisiones de seguridad, emitiendo un veredicto clasificado con control de riesgo conformal que permite acotar la tasa de error en entornos regulatorios.
- Revision de politicas y configuraciones KRITIS: clasificacion de documentos y controles tecnicos frente a requisitos de infraestructuras criticas, con attestation zk-STARK para dejar trazabilidad criptografica de cada veredicto.
- Validacion de pruebas formales en TLA+/Coq/Lean 4: uso como juez automatico en pipelines de CI que comprueban si las especificaciones y demostraciones generadas cumplen criterios de correccion antes de fusionar cambios.
- Evaluacion de circuitos zkML (EZKL, RISC Zero): el modelo puntua la correccion y adecuacion de circuitos y pruebas generadas, apoyando revisiones de codigo en proyectos de privacidad y verificacion.
- Revision de esquemas post-cuanticos FIPS 203/204/205: clasificacion de implementaciones y parametros criptograficos para detectar desviaciones respecto a los estandares NIST en procesos de migracion.
- LLM-as-a-judge en pipelines internos de evaluacion: puntuacion automatizada de respuestas de otros modelos en dominios tecnicos, con registro de la decision y su attestation para auditoria posterior.
- Analisis de riesgos para EU AI Act: clasificacion de sistemas y documentacion tecnica segun categorias de riesgo regulatorio, apoyando la elaboracion de expedientes de conformidad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Benchmark Matrix (150 suites / 44.340 evaluaciones) | Exactitud media externa (%) | 99,44 |
| Wave-21 TLA+/Coq/Lean 4, Wave-22 EZKL/RISC Zero zkML, Wave-23 FIPS 203/204 PQC | Exactitud (%) | 100,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se aportan resultados de modelos comparables en la misma matriz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, un modelo de 9B en BF16 ocupa en torno a 18 GB de pesos (la model card indica 18,3 GB), por lo que se necesitarian aproximadamente 20-24 GB de VRAM para inferencia en BF16 con margen para el contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, encajaria en GPUs de 24 GB (RTX 4090, A10G, L4 con cuantizacion) o superiores (A100 40/80 GB, H100) para BF16.
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en BF16/FP8 y en GPUs de 16 GB solo con cuantizacion adicional, dato no confirmado por el autor.
- Opciones de despliegue: no disponible. El repositorio no distribuye pesos (`weights_published = false`), por lo que vLLM, llama.cpp, Ollama o TGI no son aplicables al checkpoint publico tal como esta.
- Latencia y throughput: no disponibles. El autor menciona un consumo verificado de 1,94 julios por decision en una configuracion HPC/edge determinista de referencia, sin detallar latencia ni tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (evaluadores especializados en verificacion formal, zkML y cumplimiento regulatorio), ni resultados de terceros en la misma matriz de evaluacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SKOPION Verdict 9B v22.0 ABSOLUTE-HORIZON | 9B | No disponible | 99,44 % (declarado, no verificado) en Strict-148 | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | No publicados |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pesos no publicados: el checkpoint se documenta como tarjeta archivada; no es posible descargar ni ejecutar el modelo a partir del repositorio.
- Resultados declarados por el autor y marcados como no verificados (`verified: false`) en el model-index; la matriz de evaluacion es propia (SKOPION-Verdict-Bench), lo que limita la comparabilidad externa.
- Ausencia de datos de arquitectura, contexto, dataset y entrenamiento, lo que impide evaluar riesgos tecnicos habituales (alucinacion, saturacion de contexto, sobreajuste al benchmark).
- Cobertura idiomatica limitada a ingles, aleman y polaco; no se declara soporte de castellano.
- Licencia propietaria con posibles restricciones de uso comercial y de redistribucion; debe revisarse el texto completo antes de cualquier despliegue.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; en tareas de veredicto regulatorio conviene combinar el modelo con revision humana y con las garantias conformales declaradas.
- Las afirmaciones de seguridad (attestation zk-STARK, seis nueves conformales, FIPS 203/204/205) provienen unicamente de la documentacion del autor y no cuentan con verificacion independiente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v22.0-absolute-horizon
- Dataset de evaluacion: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI principal: https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- Registro v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- ORCID: https://orcid.org/0009-0002-1713-9490
- Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adapter JevBench: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
