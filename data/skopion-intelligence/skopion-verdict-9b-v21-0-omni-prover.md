# SKOPION-Intelligence/skopion-verdict-9b-v21.0-omni-prover

## Resumen

SKOPION Verdict 9B v21.0 OMNI-PROVER es un checkpoint archivado de un modelo de clasificación de texto y juicio automatizado (LLM-as-a-judge) de 9.000 millones de parámetros, desarrollado por SKOPION-Intelligence. Su propósito declarado es emitir veredictos auditables en escenarios de verificación formal (Lean 4, Z3, TLA+), control de cumplimiento normativo (KRITIS, NIS2, EU AI Act, STANAG de la OTAN) y atestación criptográfica con zk-STARK y criptografía post-cuántica.

El modelo se presenta en precisión BF16 / Edge-FP8 con un tamaño de artefacto de 18,3 GB y declara una media del 99,15 % de acierto en el banco externo Strict-118 (120 suites, 35.340 evaluaciones) y un 100 % en las olas Wave-18, Wave-19 y Wave-20. La model card indica explícitamente que los pesos no están publicados (`weights_published = false`) y que se trata de un snapshot histórico de evaluación, no de un checkpoint desplegable.

Su relevancia actual es limitada para desarrolladores: al no publicarse pesos, no puede ejecutarse localmente ni integrarse en producción. El material útil es la documentación de evaluación, el dataset de benchmarks asociado y las referencias Zenodo y Kaggle del programa de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformers; estructura interna no detallada) |
| Parametros totales | 9B |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Edge-FP8 |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria; pesos no publicados) |
| Formato de pesos | No disponible (`weights_published = false`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de indicar la librería `transformers` y el pipeline `text-classification`. Se declaran técnicas de entrenamiento y control como FP-GRPO (GRPO con precisión flotante) y un mecanismo propietario denominado PCVC-v21-zkSTARK, junto con control de riesgo conformal split-conformal con `alpha = 0.00001` (99,999 %, "five-nines") y atestación criptográfica con 128-bit DEEP-FRI más los esquemas post-cuánticos FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA.

No se especifican el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni la configuración de atención o decodificación. Las referencias a las olas Wave-18 (proving formal con Lean 4/Z3/TLA+), Wave-19 (confidencialidad zk-STARK) y Wave-20 (Byzantine BFT y SLSA L4) pertenecen al protocolo de evaluación declarado, no a una descripción de arquitectura.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión auditables (pipeline `text-classification`).
- Razonamiento orientado a verificación formal: demostraciones descritas sobre Lean 4, Z3 y TLA+.
- Modo juez (LLM-as-a-judge) y función de modelo de recompensa (reward model) según las etiquetas del modelo.
- Atestación criptográfica de decisiones con zk-STARK y criptografía post-cuántica (ML-DSA-87, SLH-DSA).
- Evaluación de cumplimiento normativo: KRITIS, NIS2, EU AI Act y STANAG de la OTAN.
- Control de riesgo estadístico mediante predicción conformal.
- Multilingüe limitado a inglés, alemán y polaco.
- Compatible con endpoints inferidos por la etiqueta `endpoints_compatible`.
- No se declaran capacidades de visión, audio, tool calling ni razonamiento multi-paso en modo agente.

## Casos de uso

- Auditoría de cumplimiento NIS2 y EU AI Act: se usaría como clasificador de veredictos sobre documentación de sistemas, aprovechando los descriptores específicos de la normativa citados en la model card. Aplicabilidad práctica limitada mientras no se publiquen pesos.
- Verificación de contratos inteligentes y protocolos criptográficos: la declaración de 100 % en pruebas zk-STARK y verificación formal sugiere un uso como árbitro de pruebas, pero requiere acceso al modelo o a un servicio alojado, hoy no disponible.
- Revisión de pruebas formales en pipelines de software crítico (Lean 4, TLA+): el modelo está entrenado para emitir veredictos sobre obligaciones de prueba y trazas de modelo, un paso de triaje que reduciría la carga de revisión humana.
- Sistemas de decisión en infraestructuras críticas (KRITIS): el perfil de licencia soberana y las referencias STANAG encajan con entornos con requisitos de trazabilidad y auditoría, aunque no se ofrecen pesos ni SLA.
- Evaluación de terceros como juez automático: los datos y el banco (Strict-118, 120 suites, 35.340 evaluaciones) permiten reproducir comparativas de modelos en tareas de clasificación, incluso sin el checkpoint.
- Investigación académica sobre predicción conformal aplicada a LLM: la declaración de cobertura de 99,999 % con `alpha = 0.00001` ofrece un punto de partida para validar metodología, aunque los resultados no están verificados (`verified: false`).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card. Todos figuran con `verified: false`.

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones) | Mean Accuracy (%) | 99,15 |
| Wave-18 (Lean 4/Z3/TLA+) + Wave-19 (zk-STARK) + Wave-20 (Byzantine BFT) | Accuracy (%) | 100,00 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9B parámetros, aproximadamente 18 GB en BF16 y alrededor de 9-10 GB en FP8; no se proporciona una medición real por parte del autor.
- GPU recomendadas: no especificadas. Para un modelo de 9B en BF16 se requieren tarjetas con 24 GB o más (RTX 4090, A6000, L40S, A100, H100).
- Encaje en GPU de consumo: viable en RTX 4090 (24 GB) en BF16 según estimación por tamaño; no confirmado por el autor.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama en teoría, pero al no publicarse pesos (`weights_published = false`) ninguna de ellas es aplicable a este checkpoint.
- Latencia y throughput: no disponibles. La model card declara 1,98 J por decisión en una ejecución determinista de referencia HPC/edge, sin indicar hardware.

## Comparativa con modelos similares

No se identifican modelos comparables en la información proporcionada. La categoría declarada (juez LLM y modelo de recompensa especializado en verificación formal y cumplimiento europeo) no cuenta con equivalentes de datos públicos en este documento, y los pesos propietarios impiden una comparación reproducible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skopion-verdict-9b-v21.0-omni-prover | 9B | No disponible | 99,15 % Strict-118 (declarado, no verificado) | Propietaria SKOPION KRITIS Audit v1.0 | Pesos no publicados |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pesos no publicados (`weights_published = false`): el checkpoint no es ejecutable ni desplegable por terceros; la tarjeta es un registro histórico.
- Todos los resultados del `model-index` están marcados como `verified: false`; proceden del propio autor sin verificación independiente.
- Licencia propietaria `skopion-sovereign-kritis-audit-license-v1.0`: las condiciones de uso comercial no se detallan en la información disponible y deben consultarse en el enlace de licencia.
- No se aporta información sobre sesgos, alucinación, longitud de contexto ni robustez fuera de los idiomas declarados (en, de, pl).
- La declaración de cobertura conformal a 99,999 % y los resultados del 100 % en las olas Wave-18 a Wave-20 son afirmaciones del autor sin publicación de metodología detallada en el material disponible.
- La ausencia de datos de arquitectura, entrenamiento y hardware limita cualquier evaluación técnica independiente.
- El modelo se distribuye para `text-classification`; no debe asumirse capacidad generativa o conversacional sin evidencia adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v21.0-omni-prover
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Registro Zenodo (DOI): https://doi.org/10.5281/zenodo.24009481
- Concept DOI Zenodo: https://doi.org/10.5281/zenodo.24005152
- Registro Zenodo v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo SKOPION: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Dataset Kaggle (matriz 120 suites): https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal en inglés: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal en alemán: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal en polaco: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Banner oficial: https://raw.githubusercontent.com/SKOPION-Intelligence/.github/main/profile/skopion-official-banner.png
