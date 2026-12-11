# SKOPION-Intelligence/skopion-verdict-4b-v22.0-absolute-horizon

## Resumen

SKOPION Verdict 4B v22.0 ABSOLUTE-HORIZON es un modelo de clasificación de texto de 4.000 millones de parámetros desarrollado por SKOPION Intelligence (Bartosz Joachimiak) y publicado en Hugging Face bajo la licencia propietaria "skopion-sovereign-kritis-audit-license-v1.0". Está diseñado como un modelo juez (LLM-as-a-judge) y modelo de recompensa orientado a dominios de cumplimiento normativo y verificación formal: KRITIS, NATO STANAG, NIS2, DORA, EU AI Act, verificación formal en TLA+, Coq y Lean 4, pruebas zkML (EZKL, RISC Zero) y criptografía post-cuántica según FIPS 203/204/205.

El modelo se presenta como la generación v22 de la familia Verdict, con pesos en BF16 (8,04 GB según la model card) y un pipeline declarado de `text-classification`. Su propuesta diferencial no es la generación de texto generalista, sino la emisión de veredictos de decisión con atestación criptográfica (zk-STARK de 128 bits, DEEP-FRI) y control de riesgo conformal con un nivel declarado de seis nueves (alpha = 0.000001). Soporta tres idiomas: inglés, alemán y polaco.

Es relevante ahora porque se posiciona en la intersección de tres tendencias activas: la evaluación automatizada de sistemas de IA para cumplimiento del EU AI Act, la verificación formal asistida por modelos y la trazabilidad criptográfica de decisiones. No obstante, todas las métricas publicadas son declaradas por el autor y no están verificadas de forma independiente, lo que exige cautela antes de cualquier adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformers; no se detalla si es transformer denso, MoE o híbrido) |
| Parametros totales | 4B (según model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16, 8,04 GB) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria, "other") |
| Formato de pesos | no disponible (librería transformers; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que se sirve mediante la librería `transformers` y que los pesos están en BF16. No se especifica si se trata de un transformer denso, un MoE, un modelo híbrido con capas de atención lineal u otra variante, ni se documenta el número de capas, dimensión oculta o mecanismo de atención. Tampoco se publica la longitud de contexto soportada.

En cuanto al entrenamiento, la información disponible menciona "FP-GRPO" como técnica de optimización (una variante de GRPO, el algoritmo de optimización de política usado habitualmente en modelos con razonamiento), junto con componentes de zkML y criptografía post-cuántica FIPS 203/204. No se indica el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO adicionales. Las innovaciones destacadas por el autor son el control de riesgo conformal split-conformal con alpha = 0.000001, la atestación zk-STARK (PCVC-v22, DEEP-FRI de 128 bits) y la integración de primitivas PQC (ML-KEM-1024, ML-DSA-87, SLH-DSA). No hay información sobre decodificación especulativa ni sobre optimizaciones de atención.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión en dominios de cumplimiento normativo (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG).
- Evaluación LLM-as-a-judge y función de modelo de recompensa (reward model) para pipelines de evaluación automatizada.
- Verificación formal asistida: generación y comprobación de especificaciones en TLA+, Coq y Lean 4 (según el autor, olas 21).
- Pruebas en circuitos zkML: EZKL/Halo2 y RISC Zero zkVM (olas 22).
- Validación de criptografía post-cuántica conforme a FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) y FIPS 205 (SLH-DSA) (olas 23).
- Control de riesgo conformal con atestación criptográfica de la decisión (zk-STARK).
- Capacidades multilingües limitadas a inglés, alemán y polaco.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo "thinking" explícito, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de cumplimiento del EU AI Act: el modelo puede clasificar documentación técnica y evidencias de sistemas de IA de alto riesgo, emitiendo un veredicto etiquetado con el artículo correspondiente y adjuntando una atestación criptográfica que permita demostrar la integridad de la decisión ante un auditor externo.
- Evaluación automatizada de modelos (LLM-as-a-judge): integrado en pipelines de evaluación, actúa como juez binario o multiclase sobre respuestas de otros modelos, con control de riesgo conformal que acota la tasa de error declarada.
- Verificación formal en entornos de ingeniería de software crítico: dado que cubre TLA+, Coq y Lean 4, puede usarse para clasificar y validar obligaciones de prueba generadas por herramientas de verificación en pipelines de CI, señalando si una especificación cumple los criterios formales exigidos.
- Cumplimiento NIS2 y DORA en entidades financieras: clasificación de incidentes, políticas y evidencias de control para determinar si cumplen los requisitos de notificación y gestión de riesgo TIC, con trazabilidad criptográfica de cada veredicto.
- Validación de implementaciones post-cuánticas: en procesos de migración a FIPS 203/204/205, el modelo puede clasificar artefactos criptográficos y determinar su conformidad con los estándares, útil en auditorías de seguridad previas a la migración.
- Atestación de decisiones en entornos regulados (KRITIS, infraestructuras críticas): generación de veredictos con prueba zk-STARK que permite a un operador demostrar a un regulador que una decisión se tomó conforme a una política sin revelar los datos subyacentes.
- Evaluación de proveedores y terceros: clasificación de cuestionarios de seguridad y documentación de proveedores en alemán, inglés y polaco, con salida estructurada apta para sistemas de gestión de riesgo de terceros.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index de la model card. No están verificados de forma independiente (`verified: false`).

| Benchmark | Métrica | Resultado |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Benchmark Matrix (150 suites / 44.340 evaluaciones) | Precisión media (%) | 99,4 |
| Wave-21 TLA+/Coq/Lean-4 Formal Proving, Wave-22 EZKL/RISC Zero zkML & Wave-23 FIPS 203/204 PQC | Precisión (%) | 100,0 |

No se han publicado resultados de benchmarks estándar ampliamente aceptados (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan 8,04 GB según la model card, por lo que se necesita al menos esa cantidad más el overhead de activaciones y KV cache; una estimación conservadora sitúa el mínimo en torno a 10-12 GB en BF16. No se dispone de datos de cuantización a 8 o 4 bits.
- GPU recomendadas: no disponibles de forma explícita. Por tamaño, una GPU con 16 GB o más (RTX 4090, A100 40 GB, H100) permitiría inferencia en BF16; una GPU de 8-12 GB requeriría cuantización, no documentada.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en BF16; en GPUs de 8-12 GB solo con cuantización, cuya disponibilidad no se confirma.
- Opciones de despliegue: al ser un modelo de `transformers`, es compatible con el ecosistema Hugging Face (Transformers, TGI, vLLM si el pipeline de clasificación lo soporta). No se confirma soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: la model card declara 0,85 julios por decisión en una referencia determinista de HPC/edge, pero no se publican latencias ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (modelos jueces o de clasificación de 4B parámetros). Los modelos jueces abiertos habituales (por ejemplo, familias tipo RewardBench) no aparecen referenciados en la información proporcionada, y el benchmark propio del autor no es comparable con estándares públicos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SKOPION Verdict 4B v22.0 | 4B | no disponible | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todas las métricas de rendimiento (99,4 % y 100 %) son declaradas por el autor y marcadas como no verificadas; no hay evaluación independiente publicada.
- El benchmark utilizado (SKOPION-Verdict-Bench-150Suites) es propiedad del propio autor, lo que introduce un sesgo de selección y dificulta la comparación con el estado del arte.
- La arquitectura, el contexto y el proceso de entrenamiento no están documentados, lo que impide evaluar riesgos técnicos como la degradación en contextos largos o el comportamiento fuera de distribución.
- Cobertura lingüística limitada a inglés, alemán y polaco; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Licencia propietaria "skopion-sovereign-kritis-audit-license-v1.0": es imprescindible revisar los términos en el enlace oficial antes de cualquier uso comercial; no es una licencia de código abierto.
- Riesgo de alucinación en la clasificación de normativa compleja (EU AI Act, DORA, NIS2): un veredicto incorrecto con atestación criptográfica puede dar una falsa sensación de fiabilidad, ya que la prueba zk certifica la integridad del cómputo, no la corrección de la etiqueta.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni validación externa documentada.
- No se especifican sesgos conocidos ni mecanismos de mitigación; la ausencia de documentación al respecto es en sí misma un riesgo para despliegues en producción.
- Las afirmaciones sobre atestación zk-STARK, control conformal con alpha = 0.000001 y eficiencia energética (0,85 J/decisión) no cuentan con replicación independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v22.0-absolute-horizon
- DOI del registro Zenodo: https://doi.org/10.5281/zenodo.24009481
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envío JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- ORCID: https://orcid.org/0009-0002-1713-9490
- Portal oficial (EN): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal oficial (DE): https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal oficial (PL): https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
