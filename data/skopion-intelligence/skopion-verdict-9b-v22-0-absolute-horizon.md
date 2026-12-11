# SKOPION-Intelligence/skopion-verdict-9b-v22.0-absolute-horizon

## Resumen

SKOPION Verdict 9B v22.0 ABSOLUTE-HORIZON es un modelo de clasificación de texto de 9.000 millones de parámetros desarrollado por SKOPION Intelligence (Bartosz Joachimiak) dentro de su programa de investigación en seguridad digital. El modelo está diseñado como un "LLM-as-a-judge" y reward model orientado a la verificación formal, la auditoría de cumplimiento normativo europeo (KRITIS, NIS2, DORA, EU AI Act) y la evaluación de pruebas criptográficas post-cuánticas (FIPS 203/204/205) y zkML.

La propuesta del modelo es emitir veredictos de decisión sobre artefactos técnicos (pruebas en TLA+, Coq y Lean 4, circuitos zk-STARK con EZKL Halo2 y RISC Zero zkVM, mecanismos de criptografía post-cuántica) con control de riesgo conformal y atestación criptográfica zk-STARK de 128 bits. Se distribuye en BF16 y Edge-FP8 con un peso total declarado de 18,3 GB, y declara un consumo energético verificado de 1,94 julios por decisión.

Es relevante en el contexto de la creciente demanda de sistemas de evaluación automatizada para pipelines de verificación formal y cumplimiento regulatorio en la UE. No obstante, conviene señalar que el modelo cuenta con 0 descargas y 0 likes en Hugging Face en el momento de la consulta, y que sus resultados de benchmark no están verificados de forma independiente (el campo `verified` es `false` en el model-index).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no especifica transformer, MoE ni SSM; se infiere transformer por el tag `transformers`) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Edge-FP8 (declarados en la model card) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria "other") |
| Formato de pesos | no disponible (no se especifica safetensors, GGUF ni otros; la libreria es `transformers`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que se usa con la librería `transformers` y que el modelo opera en BF16 y Edge-FP8. Se mencionan técnicas de entrenamiento como FP-GRPO (presumiblemente una variante de GRPO con precisión reducida), integración con zkML y alineación con criptografía post-cuántica FIPS 203/204. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO convencionales.

El modelo declara innovaciones técnicas destacables: control de riesgo conformal split-conformal con un nivel de confianza del 99,9999% (alpha = 0,000001), atestación criptográfica PCVC-v22-zkSTARK con DEEP-FRI de 128 bits y combinación de ML-KEM-1024 (FIPS 203), ML-DSA-87 (FIPS 204) y SLH-DSA (FIPS 205). Estas capacidades se presentan como parte del pipeline de decisión, no necesariamente como parte del modelo neuronal en sí. No se especifica si el modelo incorpora mecanismos de atención lineal, decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión sobre artefactos técnicos (pipeline `text-classification`).
- Evaluación de pruebas formales en TLA+, Coq y Lean 4 (Wave-21 de su benchmark).
- Evaluación de circuitos zkML con EZKL Halo2 y RISC Zero zkVM (Wave-22).
- Verificación de conformidad con criptografía post-cuántica FIPS 203/204/205 (Wave-23).
- Auditoría de cumplimiento normativo KRITIS, NIS2, DORA y EU AI Act.
- Actúa como LLM-as-a-judge y reward model para pipelines de evaluación automatizada.
- Soporte multilingüe limitado a inglés, alemán y polaco.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Auditoría de cumplimiento NIS2 y DORA: el modelo puede clasificar evidencias técnicas y emitir veredictos de conformidad sobre controles de seguridad, aprovechando su entrenamiento específico en marcos regulatorios europeos y su control de riesgo conformal para cuantificar la incertidumbre de cada decisión.
- Verificación de pruebas formales en pipelines CI/CD: integrado como juez automático que evalúa si las pruebas en TLA+, Coq o Lean 4 generadas por otros sistemas cumplen los criterios de corrección, reduciendo la revisión manual en proyectos de software crítico.
- Validación de circuitos zkML: evaluación automática de circuitos generados con EZKL Halo2 o RISC Zero zkVM antes de su despliegue en producción, comprobando que las restricciones y la lógica de testigos son correctas.
- Revisión de migración a criptografía post-cuántica: clasificación de implementaciones y configuraciones frente a los estándares FIPS 203/204/205, útil para equipos que planifican la transición PQ en infraestructuras críticas.
- Evaluación de sistemas de IA conforme al EU AI Act: uso como componente de un pipeline de auditoría que clasifica documentación técnica y evidencias de conformidad, con atestación criptográfica del veredicto emitido.
- Reward model en entrenamiento por refuerzo: servir como modelo de recompensa para alinear generadores de código formal o de pruebas criptográficas, dado su rol declarado de reward model y su integración con FP-GRPO.

## Benchmarks y rendimiento

Los siguientes resultados son los declarados por el autor en el model-index; ninguno está verificado de forma independiente (`verified: false`).

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-148 External Decision (150 suites / 44.340 evaluaciones sobre 120 modelos) | Precision media (%) | 99,44 |
| Wave-21 TLA+/Coq/Lean 4 (10 suites) + Wave-22 EZKL/RISC Zero zkML (10 suites) + Wave-23 FIPS 203/204/205 PQC y KRITIS/NIS2/DORA (10 suites) | Precision (%) | 100,00 |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El benchmark declarado es propietario (SKOPION-Verdict-Bench-150Suites) y no es comparable directamente con evaluaciones externas consolidadas.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,3 GB según el peso declarado en la model card, lo que exige al menos 20-24 GB de VRAM para margen operativo.
- VRAM estimada en Edge-FP8: no disponible con precisión; por el peso declarado de 18,3 GB, se infiere que la variante FP8 no reduce sustancialmente el tamaño total o que el dato corresponde a la versión BF16.
- GPU recomendadas: no especificadas por el autor. Por tamaño, encaja en A100 40GB, H100, L40S y, en el límite, en RTX 4090 (24 GB) en BF16 con cuantización adicional no documentada.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en BF16 ajustado; en RTX 3090 (24 GB) con margen muy limitado. No confirmado por el autor.
- Opciones de despliegue: la librería declarada es `transformers`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor declara 1,94 julios por decisión en un entorno de referencia HPC/edge determinista, pero no ofrece latencias ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la categoría de "LLM-as-a-judge para verificación formal y cumplimiento regulatorio" con la que contrastar directamente. Como referencia de tamaño, se incluyen alternativas genéricas de 7-9B, aunque no son equivalentes en tarea:

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 9B v22.0 | 9B | no disponible | Clasificación / veredictos formales y regulatorios | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Hugging Face (0 descargas) |
| Llama 3.1 8B | 8B | 128K | Generación general, razonamiento, código | Llama 3.1 Community License | Amplia |
| Mistral 7B | 7B | 32K | Generación general | Apache 2.0 | Amplia |
| Qwen2.5 7B | 7B | 128K | Generación general, código, matemáticas | Apache 2.0 (mayoría de variantes) | Amplia |

La comparación es solo orientativa: SKOPION Verdict está especializado en una tarea de clasificación/veredicto muy concreta y no se documenta su rendimiento en tareas generativas generales.

## Limitaciones y advertencias

- Resultados de benchmark no verificados de forma independiente: el model-index marca `verified: false` en todas las métricas.
- Cero tracción en la comunidad: 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que limita la validación por terceros.
- Licencia propietaria "skopion-sovereign-kritis-audit-license-v1.0": es necesario revisar los términos en el enlace oficial antes de cualquier uso comercial; no es una licencia open source.
- Idiomas limitados a inglés, alemán y polaco; no se documenta soporte de castellano.
- No se especifican la longitud de contexto, la arquitectura exacta ni el formato de pesos, lo que dificulta la planificación de despliegue.
- El benchmark declarado es propietario y no comparable con evaluaciones estándar de la industria; las cifras de 99,44% y 100% deben interpretarse con cautela.
- Riesgo de alucinación en veredictos: al ser un modelo de clasificación/juez, un falso positivo en una auditoría de cumplimiento o en la validación de una prueba formal puede tener consecuencias graves; se recomienda validación humana en decisiones críticas.
- Las capacidades de atestación zk-STARK y criptografía post-cuántica se declaran como parte del pipeline, pero no se documenta su implementación ni se ofrecen artefactos verificables en la información disponible.
- Sesgos conocidos: no documentados por el autor; al entrenarse en marcos regulatorios europeos concretos, puede presentar sesgo hacia interpretaciones específicas de dichas normativas.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido, lo que limita su uso en pipelines agénticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v22.0-absolute-horizon
- DOI oficial (Zenodo): https://doi.org/10.5281/zenodo.24009481
- DOI conceptual (Zenodo): https://doi.org/10.5281/zenodo.24005152
- DOI versión v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- ORCID: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
