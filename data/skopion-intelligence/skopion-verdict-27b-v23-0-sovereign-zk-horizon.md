# SKOPION-Intelligence/skopion-verdict-27b-v23.0-sovereign-zk-horizon

## Resumen

SKOPION Verdict 27B v23.0 SOVEREIGN-ZK-HORIZON es un modelo de clasificación de texto presentado por SKOPION-Intelligence como un "LLM-as-a-judge" y reward model orientado a la verificación formal de decisiones, con aplicaciones declaradas en cumplimiento normativo (KRITIS, NIS2, DORA, EU AI Act, CNSA 2.0) y seguridad de sistemas críticos. El checkpoint se publica como parte de una línea de versiones (v20, v24, v33.5) en la que los pesos entrenados permanecen propietarios y solo se liberan los registros de evaluación y compromisos criptográficos.

El modelo se anuncia con 27 000 millones de parámetros en precisión BF16 (54,8 GB), una pipeline de text-classification y soporte para inglés, alemán y polaco. Su propuesta técnica combina un cabezal de decisión con pruebas de conocimiento cero sobre el campo primo Goldilocks (ZK-PCVC), funciones de barrera de control (CBF) como envolvente de seguridad y primitivas post-cuánticas ML-KEM-1024 / ML-DSA-87.

Es relevante ahora por su encuadre en el cumplimiento del EU AI Act y normativas europeas de resiliencia, aunque conviene subrayar que los resultados declarados (99,3 % y 99,09 % de accuracy en su propio benchmark) no están verificados de forma independiente y que los pesos no son descargables, lo que limita su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se describe como LLM con cabezal de decisión y capas de verificación ZK-PCVC/CBF; no se detalla el tipo de transformer) |
| Parametros totales | 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; se menciona precisión "PQ2_0" en evaluación; no se detallan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (license: other) |
| Formato de pesos | no disponible (pesos propietarios no liberados; el repo declara library_name: transformers) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del transformer (número de capas, atención, dimensiones ocultas ni tokenizador). Lo que sí se detalla es la capa de "decisión" que envuelve al modelo: compromisos de veredicto con pruebas de conocimiento cero ZK-PCVC basadas en el protocolo de Freivalds sobre el campo primo Goldilocks (p = 2^64 − 2^32 + 1), con 0/64 desajustes algebraicos residuales declarados, y envolventes de seguridad mediante funciones de barrera de control (CBF) en tiempo continuo. Se menciona también el uso de predicción conformal y criptografía post-cuántica CNSA 2.0 (ML-KEM-1024 y ML-DSA-87).

Sobre el entrenamiento no se aportan datos de composición del corpus, número de tokens, ni si hubo RLHF, DPO o alguna fase de alineamiento. Las evaluaciones se describen como deterministas (temperature = 0.0, bfloat16 / PQ2_0) ejecutadas en asignaciones de HPC académicas alemanas y europeas. Los pesos y los parámetros del cabezal de decisión son propietarios; solo se publican los registros de evaluación por ítem en formato .jsonl con digests SHA-256 y los compromisos ZK-PCVC.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión (pipeline text-classification).
- Función de juez (LLM-as-a-judge) y reward model para evaluar salidas de otros modelos.
- Verificación formal con compromisos criptográficos ZK-PCVC verificables de forma independiente.
- Envolventes de seguridad mediante funciones de barrera de control (CBF).
- Evaluación de conformidad normativa en los marcos KRITIS, NIS2, DORA, EU AI Act, CNSA 2.0 y NATO STANAG (según los tags declarados).
- Predicción conformal (intervalos de confianza calibrados, según tags).
- Soporte multilingüe limitado a inglés, alemán y polaco.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de decisiones en infraestructuras críticas (KRITIS): el modelo actúa como juez que clasifica y emite veredictos sobre acciones propuestas por sistemas de control, con compromisos ZK-PCVC que permiten a un auditor externo verificar que la decisión se evaluó sin revelar los pesos.
- Cumplimiento del EU AI Act y NIS2: uso como componente de evaluación documental que clasifica incidentes y evidencias conforme a los marcos regulatorios, generando registros verificables con digests SHA-256.
- Reward modeling en pipelines de RLHF: puntuación de respuestas de otros modelos en inglés, alemán y polaco para selección de candidatos, con envolvente CBF que acota el riesgo de puntuaciones fuera de rango.
- Verificación de conformidad en entornos DORA (sector financiero): clasificación de eventos operativos y generación de atestaciones post-cuánticas (ML-DSA-87) que resisten escrutinio a largo plazo.
- Seguridad en sistemas ciberfísicos: uso de la capa CBF para validar que las decisiones clasificadas no violan restricciones de seguridad en tiempo continuo, adecuado en entornos HPC o edge con presupuesto energético conocido (6,3 J/decisión declarados).
- Evaluación comparativa de modelos en entornos regulados: despliegue como juez en suites de benchmark internas (estilo SKOPION-Verdict-Bench) para seleccionar modelos candidatos bajo criterios de conformidad europeos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones, 126 modelos) | Accuracy media (%) | 99,30 |
| Empirical Wave-21..26 JSONL Suites (60 suites / 18.000 items con digests SHA-256) | Accuracy media (%) | 99,09 |

No se han publicado resultados en benchmarks estándar de la industria (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~54,8 GB solo para pesos, más overhead de activaciones y KV cache; se requiere al menos una GPU de 80 GB o varias en paralelo.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU (2× A100 40 GB con tensor parallelism, por ejemplo).
- No cabe en GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) en BF16; requeriría cuantización agresiva (no documentada) para acercarse, y aun así sería inviable con 27B en 24 GB sin pérdida significativa.
- Opciones de despliegue: se declara compatibilidad con transformers; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI. Dado que los pesos son propietarios, el despliegue práctico no está disponible para terceros.
- Latencia y throughput: no disponibles. Se declara un consumo de 6,3 J por decisión en referencia HPC/edge, sin especificar latencia.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría (jueces/reward models de 27B con verificación formal). Se indican candidatos conceptualmente próximos, sin datos comparativos verificables:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SKOPION Verdict 27B v23.0 | 27B | no disponible | skopion-sovereign-kritis-audit-license-v1.0 | Propietarios (no descargables) |
| Alternativas tipo juez/reward model de ~27B | no disponible | no disponible | no disponible | no disponible |

No disponible.

## Limitaciones y advertencias

- Los pesos no se liberan: el checkpoint no es utilizable para inferencia por terceros, solo se publican logs de evaluación y compromisos ZK.
- Los resultados de benchmark (99,3 % y 99,09 %) están declarados por el autor y marcados como `verified: false`; no hay validación independiente.
- El benchmark utilizado es propietario (SKOPION-Verdict-Bench), lo que impide comparación directa con MMLU, HumanEval u otros estándares.
- Cobertura lingüística limitada a inglés, alemán y polaco; no se declara soporte de español.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera de distribución.
- La licencia "skopion-sovereign-kritis-audit-license-v1.0" es de tipo `other`; no se detallan en la información disponible las condiciones exactas de uso comercial, redistribución o auditoría. Es imprescindible revisar el enlace de licencia antes de cualquier uso en producción.
- Las afirmaciones sobre criptografía post-cuántica, ZK-PCVC y CBF no han sido auditadas de forma independiente según la información disponible; deben tratarse como declaraciones del autor.
- No se especifica la longitud de contexto, lo que impide evaluar su idoneidad para tareas de contexto largo.
- El encuadre regulatorio (EU AI Act, NIS2, DORA, CNSA 2.0) no implica certificación oficial; el uso en entornos regulados requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v23.0-sovereign-zk-horizon
- DOI principal (v33.5.0 Apache-2.0 AST-Sentinel): https://doi.org/10.5281/zenodo.24591232
- DOI v24.0 OMNI-SENTINEL 240-Suite Baseline: https://doi.org/10.5281/zenodo.24295340
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
