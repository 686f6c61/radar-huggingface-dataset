# SKOPION-Intelligence/skopion-verdict-committee-v21.0-omni-prover

## Resumen

SKOPION Verdict Committee v21.0 OMNI-PROVER es un sistema de clasificación y evaluacion de decisiones orientado a verificación formal y cumplimiento normativo, publicado por SKOPION-Intelligence. Se presenta como un "System 1.5 BFT-Cascade" que combina tres componentes de distinto tamano (4B, 9B y 27B parametros) en una cascada tolerante a fallos bizantinos, con soporte declarado para demostración formal en Lean 4, Z3 y TLA+, pruebas criptograficas zk-STARK y control de riesgo conformal.

El modelo esta disenado para actuar como juez automatizado (llm-as-a-judge) y reward model en entornos regulados: auditoria KRITIS, cumplimiento de la directiva NIS2, el reglamento europeo de IA (EU AI Act) y estandares NATO STANAG. Combina clasificación de texto con capacidades de verificación formal, lo que lo situa en una categoria distinta a la de los modelos generativos convencionales.

La relevancia del modelo radica en su propuesta de integrar atestacion criptografica post-cuantica (FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA) y control de riesgo conformal con garantias de "cinco nueves" (alpha = 0.00001) en un unico pipeline de decision. No obstante, la informacion publicada es limitada y la mayoria de las metricas declaradas no estan verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | System 1.5 BFT-Cascade (cascada de tres modelos: 4B + 9B + 27B) |
| Parametros totales | 40B agregados (4B + 9B + 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia); no se detallan otras cuantizaciones |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, "other") |
| Formato de pesos | no disponible (tamano declarado del artefacto: 60,4 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es una cascada de tres modelos de 4B, 9B y 27B parametros denominada "System 1.5 BFT-Cascade", con tolerancia a fallos bizantinos (Byzantine Fault Tolerance, BFT) entre componentes. El entrenamiento combina BF16 con FP-GRPO (una variante de optimización por politica con gradiente) y modulos de demostración formal en Lean 4, Z3 y TLA+, junto con un esquema criptografico denominado PCVC-v21-zkSTARK. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO convencionales.

Las innovaciones tecnicas destacadas por el autor incluyen: demostración formal automatica en Lean 4, Z3 y TLA+ (Wave-18), pruebas de conocimiento cero zk-STARK con 128-bit DEEP-FRI (Wave-19), consenso bizantino y SLSA L4 (Wave-20), control de riesgo conformal split con alpha = 0.00001 y atestacion post-cuantica mediante FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA. Estos elementos se presentan como parte del pipeline de decision, aunque no se aportan detalles de implementacion ni artefactos reproducibles en la informacion disponible.

## Capacidades

- Clasificación de texto y evaluacion de decisiones (pipeline `text-classification`).
- Actuacion como juez automatizado (llm-as-a-judge) y reward model.
- Verificación formal declarada en Lean 4, Z3 y TLA+.
- Generación de pruebas criptograficas zk-STARK con esquema DEEP-FRI de 128 bits.
- Consenso bizantino (BFT) y cumplimiento SLSA L4 declarados.
- Control de riesgo conformal con garantia de cinco nueves (alpha = 0.00001).
- Atestacion post-cuantica con FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA.
- Soporte multilingue limitado a ingles, aleman y polaco.
- Orientacion a marcos normativos: KRITIS, NIS2, EU AI Act, NATO STANAG.
- No se declaran capacidades de generación de texto general, codigo, matematicas, vision ni audio.

## Casos de uso

- Auditoria de cumplimiento NIS2: el modelo puede clasificar y evaluar evidencias de cumplimiento en infraestructuras criticas, emitiendo veredictos con atestacion criptografica y control de riesgo conformal.
- Verificación formal de politicas de seguridad: uso de los modulos Lean 4, Z3 y TLA+ para comprobar propiedades de sistemas antes de su despliegue en entornos regulados.
- Evaluacion automatizada de modelos (llm-as-a-judge): empleo como juez en pipelines de evaluacion interna, con la ventaja de generar atestaciones verificables de cada decision.
- Reward modeling en entornos regulados: uso como reward model en procesos de ajuste donde se requiere trazabilidad y resistencia a manipulacion por parte de componentes bizantinos.
- Cumplimiento del EU AI Act: clasificación de sistemas de IA por nivel de riesgo y generación de evidencia auditable para autoridades de supervision.
- Auditoria KRITIS en operadores de infraestructura critica: evaluacion de decisiones operativas con garantias conformales y registro criptografico post-cuantico.
- Verificación de documentacion NATO STANAG: clasificación y validacion de documentos conforme a estandares de la OTAN en ingles, aleman y polaco.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones) | Precision media externa Strict-118 (%) | 99,28 |
| Wave-18 Lean-4/Z3/TLA+ Formal Proving, Wave-19 zk-STARK Confidential & Wave-20 Byzantine BFT (%) | Precision (%) | 100,00 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores proceden exclusivamente del model-index del autor y no cuentan con verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desagregada; el artefacto declarado ocupa 60,4 GB en BF16, lo que requiere al menos 64 GB de memoria de GPU para cargar la cascada completa.
- GPU recomendadas: no especificadas por el autor; por tamano, la cascada completa en BF16 requiere GPUs de clase A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: no para la cascada completa; los componentes individuales de 4B y 9B podrian ejecutarse en GPUs de consumo (por ejemplo, RTX 4090 de 24 GB) si se dispusiera de pesos en cuantizacion reducida, dato no confirmado.
- Opciones de despliegue: la model card indica compatibilidad con `transformers` y `endpoints_compatible`; no se detallan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor declara un consumo energetico de 8,65 julios por decision en ejecucion determinista de referencia HPC/edge, sin especificar la plataforma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict Committee v21.0 OMNI-PROVER | 40B (4B + 9B + 27B) | no disponible | Cascada BFT + verificación formal + zk-STARK | skopion-sovereign-kritis-audit-license-v1.0 | Hugging Face (0 descargas) |
| Alternativas de clasificación/judge de proposito general | no disponible | no disponible | Clasificación de texto estandar | variable | no disponible |
| Alternativas de verificación formal asistida por LLM | no disponible | no disponible | Demostración formal (Lean, Z3, TLA+) | variable | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con modelos de la misma categoria. La propuesta del autor (cascada BFT con verificación formal y atestacion criptografica) no tiene equivalencias publicas claras en el momento de redactar esta ficha.

## Limitaciones y advertencias

- Las metricas declaradas (99,28 % y 100 %) no estan verificadas de forma independiente; el campo `verified` del model-index es `false`.
- No se publican detalles de arquitectura interna, datos de entrenamiento, numero de tokens ni proceso de alineacion.
- La licencia es propietaria ("skopion-sovereign-kritis-audit-license-v1.0"); es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Soporte limitado a tres idiomas (ingles, aleman y polaco); no se declara castellano.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin evidencia de adopcion o validacion por parte de la comunidad.
- No se declaran capacidades generativas generales, de codigo, matematicas o vision; su uso esta acotado a clasificación y evaluacion de decisiones.
- El consumo energetico declarado (8,65 J/decision) y las garantias conformales (alpha = 0.00001) no incluyen metodologia de medicion reproducible.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- No se especifican requisitos de contexto maximo ni limites de longitud de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v21.0-omni-prover
- DOI principal (Zenodo): https://doi.org/10.5281/zenodo.24009481
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
