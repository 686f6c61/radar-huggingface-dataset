# SKOPION-Intelligence/skopion-verdict-4b-v21.0-omni-prover

## Resumen

SKOPION Verdict 4B v21.0 OMNI-PROVER es un modelo de 4.000 millones de parámetros desarrollado por SKOPION-Intelligence y publicado en Hugging Face bajo la librería `transformers` con pipeline de clasificación de texto. Está orientado a tareas de decisión y auditoría: verificación formal (Lean 4, Z3, TLA+), pruebas de conocimiento cero (zk-STARK), evaluación tipo LLM-as-a-judge, modelos de recompensa y cumplimiento normativo (KRITIS, NATO STANAG, NIS2, EU AI Act). Su relevancia radica en que propone un enfoque de decisión auditable combinando verificación formal, control de riesgo conformal y atestación criptográfica.

La model card documenta este checkpoint como una instantánea histórica de evaluación con pesos no publicados (`weights_published = false`), por lo que el repositorio funciona como tarjeta de referencia y no como descarga directa de pesos. El autor declara resultados muy altos en su propio conjunto de evaluación (99,10 % de precisión media en la matriz Strict-118 y 100 % en las olas de prueba formal, zk-STARK y BFT), aunque dichas métricas no están verificadas de forma independiente (`verified: false`).

Los idiomas declarados son inglés, alemán y polaco. La licencia es propia (`skopion-sovereign-kritis-audit-license-v1.0`) y restringe el uso según los términos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; se cita entrenamiento con BF16 + FP-GRPO + PCVC-v21-zkSTARK) |
| Parametros totales | 4B (4.000 millones) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona BF16 y un tamaño de 8,04 GB) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (license: other) |
| Formato de pesos | no disponible; pesos no publicados (`weights_published = false`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que se sirve mediante `transformers` con pipeline `text-classification` y que el entrenamiento emplea BF16 junto a FP-GRPO y un componente denominado PCVC-v21-zkSTARK. Se cita una escala de 4B parámetros y un tamaño de checkpoint de 8,04 GB. No se especifican número de capas, dimensión de atención, mecanismo de atención ni longitud de contexto.

En cuanto a datos de entrenamiento, no se indica el volumen de tokens ni la composición del dataset. El autor menciona innovaciones técnicas asociadas al programa: verificación formal con Lean 4, Z3 y TLA+, atestación zk-STARK (DEEP-FRI de 128 bits con FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA), control de riesgo conformal con alpha = 0,00001 ("five-nines") y soporte para consenso bizantino BFT y SLSA L4. No se documentan detalles de RLHF o DPO más allá de la referencia a FP-GRPO.

## Capacidades

- Clasificación de texto y toma de decisiones auditables (pipeline `text-classification`).
- Verificación formal asistida en Lean 4, Z3 y TLA+ (según la model card).
- Evaluación tipo LLM-as-a-judge y función de modelo de recompensa.
- Soporte declarado para pruebas de conocimiento cero (zk-STARK) y atestación criptográfica post-cuántica (ML-DSA-87, SLH-DSA).
- Control de riesgo conformal con nivel declarado de 99,999 %.
- Cobertura de marcos normativos y de seguridad: KRITIS, NATO STANAG, NIS2, EU AI Act.
- Soporte declarado para consenso bizantino BFT y SLSA L4.
- Capacidades multilingües en inglés, alemán y polaco.
- No se documentan capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Auditoría de decisiones automatizadas en infraestructuras críticas: el modelo se orienta a clasificar y justificar decisiones con trazabilidad formal, encajando en flujos de cumplimiento KRITIS y NIS2 donde se exige evidencia de la lógica de decisión.
- Verificación formal de especificaciones: integrado en pipelines que traducen requisitos a obligaciones en Lean 4, Z3 o TLA+ y comprueban su satisfacción, reduciendo revisiones manuales en sistemas de seguridad.
- Evaluación y filtrado de salidas de otros modelos (LLM-as-a-judge): uso como clasificador de calidad o seguridad dentro de pipelines de despliegue, aprovechando el pipeline de clasificación de texto y el rol de reward model declarado.
- Validación de políticas y reglas normativas: clasificación de documentación o configuraciones frente a requisitos de EU AI Act, NATO STANAG o NIS2 para generar informes de conformidad.
- Atestación de integridad en flujos con pruebas de conocimiento cero: el componente zk-STARK declarado permite acreditar el resultado de una decisión sin revelar los datos subyacentes, útil en entornos con requisitos de confidencialidad.
- Control de riesgo en decisiones de producción: el control conformal con alpha = 0,00001 documentado permitiría acotar empíricamente la tasa de error en aplicaciones donde un fallo tiene consecuencias regulatorias.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (marcados como `verified: false`). El benchmark se describe como "Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 Suites / 35,340 evaluations)" sobre el dataset SKOPION-Verdict-Bench-120Suites.

| Metrica | Valor |
|---|---|
| Strict-118 External Mean Accuracy (%) | 99,10 |
| Wave-18 Lean-4/Z3/TLA+ Formal Proving, Wave-19 zk-STARK Confidential y Wave-20 Byzantine BFT (%) | 100,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (8,04 GB según la model card), más memoria para activaciones y KV cache no especificada.
- GPU recomendadas: no disponibles en la documentación. Por tamaño (4B en BF16), cabría en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB), aunque el autor no confirma esta configuración.
- Opciones de despliegue: `transformers` (pipeline `text-classification`) es la única opción documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El autor cita un consumo de energía verificado de 0,88 J por decisión en un entorno de referencia determinista HPC/edge.
- Nota crítica: los pesos no están publicados (`weights_published = false`), por lo que el despliegue real no es posible desde este repositorio.

## Comparativa con modelos similares

No se dispone de datos suficientes para realizar una comparativa fiable. Los modelos de verificación formal y modelos de recompensa comparables no están documentados en la información proporcionada, y las métricas declaradas por el autor no son directamente equiparables a benchmarks públicos estándar. Se indica: no disponible.

## Limitaciones y advertencias

- Los pesos no están publicados (`weights_published = false`): el repositorio es una tarjeta de evaluación archivada y no permite descargar ni ejecutar el modelo.
- Las métricas del `model-index` están marcadas como `verified: false`: no consta verificación independiente de los resultados del 99,10 % y 100 %.
- El benchmark utilizado es propio del autor (SKOPION-Verdict-Bench-120Suites), lo que limita la comparabilidad con evaluación externa.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversarias independientes.
- La licencia es personalizada (`skopion-sovereign-kritis-audit-license-v1.0`): es necesario revisar los términos completos antes de cualquier uso comercial, ya que no es una licencia estándar aprobada por la OSI.
- No se especifican la longitud de contexto ni la arquitectura interna, lo que impide estimar límites de uso en documentos largos.
- El soporte lingüístico se limita a inglés, alemán y polaco; no se declara castellano.
- Las afirmaciones sobre atestación zk-STARK, control conformal y certificaciones criptográficas provienen exclusivamente de la documentación del autor y no han sido contrastadas de forma independiente en la información disponible.
- El autor no detalla riesgos de alucinación ni comportamientos en dominios fuera de las tareas de clasificación declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v21.0-omni-prover
- Dataset de benchmarks: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI registro principal: https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- DOI versión v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Registro Zenodo actualizado: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envío JevBench / Decision Index: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
