# SKOPION-Intelligence/skopion-verdict-committee-v21.0-omni-prover

## Resumen

SKOPION Verdict Committee v21.0 OMNI-PROVER es una tarjeta de checkpoint archivada de SKOPION-Intelligence que documenta un sistema de evaluacion y clasificacion de decisiones orientado a verificacion formal, auditoria regulatoria y attestation criptografica. El autor lo describe como una cascada BFT (Byzantine Fault Tolerant) de tres escalas (4B + 9B + 27B) sobre una arquitectura de tipo comite, con pesos no publicados (`weights_published = false`).

El modelo se enmarca en el programa de investigacion SKOPION Verdict y su propuesta de valor es triple: por un lado, actua como juez/verificador de decisiones con control de riesgo conforme (split-conformal con `alpha = 0.00001`); por otro, integra prover formal en Lean-4, Z3 y TLA+ junto con pruebas zk-STARK (DEEP-FRI de 128 bits) y firmas post-cuanticas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA; por ultimo, se posiciona contra marcos regulatorios como KRITIS, NATO STANAG, NIS2 y EU AI Act.

La relevancia practica es limitada para la comunidad open source: aunque la model card publica metricas muy altas y enlaces a registros Zenodo, Kaggle y GitHub, no se distribuyen pesos, no hay pipeline de inferencia disponible y la licencia es una licencia propietaria propia (`skopion-sovereign-kritis-audit-license-v1.0`). El checkpoint debe tratarse como material de referencia documental, no como un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada BFT de comite con tres escalas (4B + 9B + 27B); detalles internos (transformer, MoE, hybrid) no disponibles |
| Parametros totales | No disponible de forma exacta; el autor declara escalas de 4B, 9B y 27B dentro de la cascada |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se cita BF16 y FP-GRPO como referencia de entrenamiento/precision, no como formatos de cuantizacion publicados) |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria; enlace en la model card) |
| Formato de pesos | No disponible; el autor indica `weights_published = false`, por lo que no hay artefactos de pesos descargables |
| Tarea (pipeline) | Text classification |
| Tamano del paquete declarado | 60.4 GB (segun la model card) |
| Libreria | Transformers |
| Fecha de creacion | 2026-11-06 |
| Fecha de actualizacion | 2026-12-23 |

## Arquitectura y entrenamiento

La model card describe un sistema denominado "System 1.5 BFT-Cascade" que combina tres escalas de parametros (4B, 9B y 27B) en una estructura de comite con tolerancia a fallos bizantinos. Sobre esa base se anaden componentes de verificacion formal con Lean-4, Z3 y TLA+, pruebas de conocimiento cero zk-STARK (`PCVC-v21-zkSTARK`, DEEP-FRI de 128 bits), firmas post-cuanticas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA, y control de riesgo conformal con `alpha = 0.00001`.

El autor indica que el entrenamiento emplea BF16 y "FP-GRPO" (no se detalla el algoritmo detras de esa etiqueta) y que la evaluacion actual corresponde a las fases 76-88 del programa. No se publican el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni detalles de decodificacion especulativa o atencion lineal. Tampoco se explica la arquitectura interna de cada escala (transformer denso, MoE, SSM o hibrido): esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Clasificacion y evaluacion de decisiones (pipeline `text-classification`), orientada a juicio automatizado tipo LLM-as-a-Judge y reward model.
- Verificacion formal en Lean-4, Z3 y TLA+, segun las olas Wave-18 citadas por el autor.
- Pruebas de conocimiento cero zk-STARK para confidencialidad de inferencias/decisiones (Wave-19).
- Tolerancia a fallos bizantinos y controles SLSA L4 (Wave-20), segun la model card.
- Atestacion criptografica post-cuantica con firmas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA.
- Control de riesgo conforme con cobertura declarada de 99.999 % (`alpha = 0.00001`).
- Soporte multilingue limitado a ingles, aleman y polaco.
- Alineacion declarada con marcos KRITIS, NATO STANAG, NIS2 y EU AI Act.
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni thinking mode.

## Casos de uso

- Auditoria de decisiones en entornos regulados (KRITIS, NIS2): el modelo se plantea como clasificador/verificador de decisiones con trazas de attestation y firmas post-cuanticas, pensado para documentar por que una decision automatizada cumple un requisito regulatorio. Es adecuado porque el propio autor lo vincula explicitamente a esos marcos.
- Evaluacion LLM-as-a-Judge en pipelines de investigacion: su tarea declarada es `text-classification`, por lo que encaja como juez de respuestas generadas por otros modelos con control de riesgo conformal para acotar falsos positivos/negativos.
- Prover formal asistido en Lean-4/Z3/TLA+: el autor declara evaluacion en 7 suites de proving formal (Wave-18), lo que apunta a escenarios de verificacion de invariantes o contratos antes de pasar a codigo.
- Verificacion de artefactos con confidencialidad (zk-STARK): util si la decision debe demostrarse sin exponer la entrada original; el modelo se orienta a ese flujo segun Wave-19.
- Simulacion de protocolos Bizantinos y evaluacion de resistencias a fallos (Wave-20): escenario de investigacion para estudiar comportamiento de comites BFT bajo condiciones adversariales documentadas en las suites del autor.
- Soporte multilingue aleman/polaco/ingles en clasificacion regulatoria: util para clasificar documentacion tecnica o de seguridad en esos tres idiomas, que son los unicos declarados.

Nota: al no publicarse pesos ni codigo de inferencia, estos casos de uso describen el proposito declarado por el autor, no un uso desplegable hoy. Cualquier aplicacion real exige contactar con SKOPION-Intelligence.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Metrica | Valor | Conjunto |
|---|---|---|
| Strict-118 External Mean Accuracy | 99.28 % | 120 suites / 35,340 evaluaciones / 108 modelos |
| Wave-18 Lean-4/Z3/TLA+ Formal Proving | 100.00 % | 7 suites |
| Wave-19 zk-STARK Confidential | 100.00 % | 7 suites |
| Wave-20 Byzantine BFT & SLSA L4 | 100.00 % | 6 suites |

Todas las metricas figuran con `verified: false` en el `model-index`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El resto de cifras (99.999 % de cobertura conformal, 8.65 J/decision) proviene tambien de la model card y no se acompanan de metodologia reproducible en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El autor declara un paquete de 60.4 GB, lo que en BF16 orientaria a un minimo de ~120 GB de VRAM si se carga completo; sin pesos publicados no es posible confirmar ni medir despliegues reales.
- GPU recomendadas: no disponibles; por el tamano declarado, un despliegue serio requeriria hardware de clase A100 80 GB / H100 80 GB en configuracion multi-GPU, pero no hay informacion del autor al respecto.
- Compatibilidad con GPU de consumo: no confirmada; improbable con una carga de 60.4 GB en BF16.
- Opciones de despliegue: no disponibles (no hay pesos ni scripts; vLLM, llama.cpp, Ollama o TGI no pueden usarse sin artefactos publicados).
- Latencia y throughput: no disponibles. El autor cita "8.65 Joules / decision" como coste energetico en una "referencia determinista HPC/edge", sin detallar hardware, lote, ni latencia.

## Comparativa con modelos similares

No disponible. La model card reivindica ser "#1 Global across 108 Models" en su matriz de suites propia, pero no se identifican modelos comparables con los que contrastar parametros, contexto, rendimiento y licencia sobre benchmarks publicos. Alternativas del dominio (verificadores formales asistidos por LLM, clasificadores regulatorios o judges de evaluacion) no se especifican en la informacion disponible.

## Limitaciones y advertencias

- Pesos no publicados: `weights_published = false` se indica de forma explicita en la model card. Este repositorio es documental, no un modelo ejecutable.
- Metricas no verificadas: el `model-index` marca todas las metricas como `verified: false`. Los valores 99.28 % y 100.00 % proceden de suites propias del autor (SKOPION-Verdict-Bench), no de benchmarks estandarizados de terceros.
- Licencia propietaria: la licencia es `skopion-sovereign-kritis-audit-license-v1.0`, vinculada al programa SKOPION Verdict. No se puede asumir uso comercial libre; hay que consultar los terminos en el enlace indicado.
- Arquitectura no detallada: no se especifica si cada escala (4B, 9B, 27B) es transformer denso, MoE o hibrida, ni la longitud de contexto. Cualquier estimacion tecnica al respecto seria especulativa.
- Idiomas limitados: solo ingles, aleman y polaco; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no cuantificado en la documentacion. El autor propone control conformal pero no aporta tasas de falsos positivos medidas de forma independiente.
- Trazabilidad de la investigacion: las referencias a DOI (Zenodo 10.5281/zenodo.24009481, concept DOI 10.5281/zenodo.24005152) y dataset de Kaggle son auto-referenciadas por el autor; conviene verificarlas directamente antes de citar el modelo.
- Fecha de creacion muy reciente (2026-11-06) y actualizacion 2026-12-23: la documentacion puede seguir cambiando.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v21.0-omni-prover
- Dataset de benchmarks (Hugging Face): https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Dataset de benchmarks (Kaggle): https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub del programa: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Documento JevBench / Decision Index: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- DOI del registro oficial (CERN/Zenodo): https://doi.org/10.5281/zenodo.24009481
- Concept DOI del programa: https://doi.org/10.5281/zenodo.24005152
- DOI de version anterior (v20.0.0): https://doi.org/10.5281/zenodo.24005153
- Registro Zenodo v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Portal oficial EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal oficial DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal oficial PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Landing page del programa (licencia y contacto): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
