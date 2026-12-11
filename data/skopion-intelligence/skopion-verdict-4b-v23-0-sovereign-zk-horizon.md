# SKOPION-Intelligence/skopion-verdict-4b-v23.0-sovereign-zk-horizon

## Resumen

SKOPION Verdict 4B v23.0 SOVEREIGN-ZK-HORIZON es un modelo de clasificación de texto de 4.000 millones de parámetros desarrollado por SKOPION Intelligence, orientado a la evaluación automatizada de decisiones (llm-as-a-judge y reward modeling) en entornos regulados. El checkpoint se presenta como parte de una línea de investigación abierta de la compañía, con publicaciones en Zenodo, aunque los pesos entrenados permanecen propietarios y solo se liberan los registros de evaluación.

El modelo se posiciona específicamente para auditoría de cumplimiento normativo (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG, CNSA 2.0) y para verificación formal de decisiones mediante compromisos criptográficos Zero-Knowledge (ZK-PCVC) y funciones de barrera de control (CBF). Esta combinación de clasificación de texto con atestación criptográfica es poco habitual en el ecosistema open source y busca dar trazabilidad verificable a las decisiones del modelo.

La relevancia actual del checkpoint es limitada: registra 0 descargas y 0 likes, la model card incluye afirmaciones de rendimiento no verificadas de forma independiente y el propio autor indica que existe una versión posterior (v24.0 OMNI-SENTINEL y v33.5.0 con licencia Apache-2.0). Se trata, por tanto, de un checkpoint archivístico dentro de una línea evolutiva más amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, PQ2_0 (precisión nativa declarada) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (license: other) |
| Formato de pesos | no disponible (pesos propietarios, no liberados) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta `transformers` y el pipeline de clasificación de texto. El modelo se describe con un tamaño de 4B parámetros y precisión BF16 con un tamaño de checkpoint declarado de 8,04 GB, coherente con pesos en bfloat16 (4B × 2 bytes). Se mencionan componentes adicionales propios de la línea SKOPION: cabezas de decisión (decision-head parameters) propietarias, compromisos ZK-PCVC basados en el campo primo Goldilocks (p = 2^64 − 2^32 + 1) con verificación de Freivalds, y envolventes de seguridad CBF en tiempo continuo.

No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO o ajuste por preferencias. Tampoco se documenta la innovación arquitectónica (attention linear, decodificación especulativa, etc.). La evaluación se declara ejecutada de forma determinista (temperature = 0.0, bfloat16 / PQ2_0) en asignaciones de HPC académicas alemanas y europeas. Los pesos y parámetros de las cabezas de decisión son propietarios; solo se publican los registros de evaluación en formato JSONL con digests SHA-256 y los compromisos ZK-PCVC.

## Capacidades

- Clasificación de texto y evaluación de decisiones (llm-as-a-judge, reward model) en dominios de cumplimiento normativo.
- Verificación formal asistida: integración declarada de compromisos ZK-PCVC y funciones de barrera de control (CBF) para atestación de decisiones.
- Auditoría de cumplimiento frente a marcos KRITIS, NIS2, DORA, EU AI Act, NATO STANAG y CNSA 2.0.
- Criptografía post-cuántica declarada: ML-KEM-1024 y ML-DSA-87.
- Predicción conforme (conformal prediction) según las etiquetas del modelo.
- Soporte multilingüe limitado a inglés, alemán y polaco.
- No se documentan capacidades de generación libre, tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Auditoría de decisiones en infraestructuras críticas (KRITIS): clasificación y atestación de decisiones operativas con registros verificables mediante digests SHA-256, adecuado por su orientación explícita a este marco regulatorio.
- Evaluación de cumplimiento NIS2 y DORA: uso como juez automático para clasificar evidencias y decisiones de terceros, con la ventaja de que los registros de evaluación son reproducibles de forma determinista.
- Verificación de decisiones en pipelines de IA regulada (EU AI Act): el modelo puede actuar como capa de clasificación con compromisos ZK-PCVC que permiten a un auditor comprobar la integridad de la decisión sin acceso a los pesos.
- Evaluación de modelos (reward modeling) en entornos con requisitos de trazabilidad: útil cuando se necesita justificar por qué una respuesta se clasifica como aceptable o no, con evidencia criptográfica adjunta.
- Procesamiento multilingüe EN/DE/PL en contextos de defensa y administración pública: clasificación de documentos y comunicaciones en los tres idiomas soportados, alineado con el perfil europeo del proyecto.
- Investigación en criptografía aplicada a IA: el checkpoint sirve como referencia para estudiar la integración de pruebas Zero-Knowledge (Freivalds sobre campo Goldilocks) en pipelines de clasificación.
- Entornos con restricciones de consumo energético: el autor declara 0,82 julios por decisión en ejecución de referencia, lo que puede interesar en despliegues edge con presupuesto energético estricto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones) | Mean Accuracy (%) | 98,91 |
| Empirical Wave-21..26 JSONL Suites (60 suites / 18.000 items) | Mean Accuracy (%) | 98,33 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y cabezas de decisión (no cuantificado en la model card).
- En cuantización de 4 bits (no declarada oficialmente): estimación orientativa de 2-3 GB, sujeta a que existan artefactos compatibles, que no se documentan.
- GPU recomendadas: no especificadas. Por tamaño, cabría en GPUs de consumo con 12-16 GB o más (RTX 4080, RTX 4090) en BF16, y en GPUs de datacenter (A100, H100) para despliegues de mayor throughput.
- Despliegue: se declara compatibilidad con `transformers` y endpoints; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. Dado que los pesos son propietarios, la inferencia local puede no ser posible sin acceso autorizado.
- Latencia y throughput: no disponibles. El autor declara 0,82 julios por decisión en una ejecución de referencia HPC/edge no especificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 4B v23.0 | 4B | no disponible | Clasificación y auditoría con atestación ZK | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Pesos no liberados |
| SKOPION Verdict v33.5.0 AST-Sentinel | no disponible | no disponible | Versión posterior de la misma línea | Apache-2.0 (según la model card) | Referenciada vía Zenodo |
| Modelos jueces open source de 3-8B (p. ej., familias tipo reward model) | 3-8B | 4K-32K típicamente | Clasificación y evaluación | Apache-2.0 / MIT habitualmente | Pesos públicos |

No se dispone de datos de benchmarks comparables de terceros en la información proporcionada; la comparación de rendimiento con alternativas no está disponible.

## Limitaciones y advertencias

- Los resultados de benchmarks (98,91 % y 98,33 %) están declarados por el autor y marcados como `verified: false`; no hay verificación independiente.
- Los pesos entrenados y las cabezas de decisión son propietarios: no es posible la inferencia local ni la reproducción de resultados sin acceso autorizado, pese a la etiqueta `transformers`.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` es de tipo "other": es imprescindible revisar sus términos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Cobertura idiomática limitada a inglés, alemán y polaco; no se declara soporte de castellano.
- No se documentan sesgos conocidos, pero un modelo entrenado para dominios de defensa y cumplimiento regulatorio puede heredar sesgos de esos corpus.
- Riesgo de alucinación no evaluado en la información disponible; al ser un clasificador, el riesgo se traslada a falsos positivos/negativos en decisiones de cumplimiento.
- Las afirmaciones sobre criptografía post-cuántica, ZK-PCVC y CBF no están auditadas de forma independiente en la información proporcionada.
- Existen versiones posteriores (v24.0 y v33.5.0 con licencia Apache-2.0); este checkpoint v23.0 es archivístico y probablemente no sea la opción recomendada para nuevos despliegues.
- El modelo registra 0 descargas y 0 likes, lo que sugiere ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v23.0-sovereign-zk-horizon
- DOI principal: https://doi.org/10.5281/zenodo.24591232
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI v24.0 OMNI-SENTINEL: https://doi.org/10.5281/zenodo.24295340
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
