# SKOPION-Intelligence/skopion-verdict-27b-v21.0-omni-prover

## Resumen

SKOPION Verdict 27B v21.0 OMNI-PROVER es un modelo de 27.000 millones de parámetros desarrollado por SKOPION-Intelligence, orientado a tareas de clasificación de texto y evaluación como juez (LLM-as-a-judge) en entornos de verificación formal, criptografía y cumplimiento normativo. Se presenta como un checkpoint archivado de la generación v21.0 (fases 76-88) del programa de investigación SKOPION Verdict, con etiquetas que apuntan a verificación formal en Lean 4, Z3 y TLA+, pruebas de conocimiento cero zk-STARK, normas KRITIS, NIS2, EU AI Act y criptografía post-cuántica.

El modelo se distribuye en formato BF16 con un tamaño declarado de 54,8 GB y se asocia a un pipeline de `text-classification`. Su propuesta central es emitir decisiones binarias o categorizadas con control de riesgo conformal (alpha = 0,00001) y atestación criptográfica PCVC-v21-zkSTARK, además de servir como reward model o evaluador de otros modelos. Los idiomas declarados son inglés, alemán y polaco.

Es relevante ahora porque el autor publica métricas muy altas en su matriz externa Strict-118 (99,27% de precisión media sobre 120 suites y 35.340 evaluaciones), aunque conviene tratar esos números con cautela: el propio card indica que los pesos son propietarios (`weights_published = false`) y que las métricas del `model-index` están marcadas como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante ni número de capas) |
| Parametros totales | 27B |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el checkpoint se documenta en BF16 |
| Idiomas soportados | Inglés (en), alemán (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (license: other) |
| Formato de pesos | No disponible (`weights_published = false` en el card; tamaño declarado 54,8 GB en BF16) |

## Arquitectura y entrenamiento

El card describe el modelo como un transformer de 27B parámetros entrenado con BF16 y un procedimiento denominado FP-GRPO, combinado con módulos de verificación formal Lean-4/Z3/TLA+ y un esquema de atestación criptográfica PCVC-v21-zkSTARK. No se especifican el número de capas, la dimensión de los estados ocultos, el número de cabezas de atención ni la longitud de contexto soportada. Tampoco se detalla la composición del dataset de entrenamiento, el volumen de tokens, ni si se aplicaron fases de RLHF, DPO o refuerzo con recompensa verificable más allá de la mención a FP-GRPO.

Las innovaciones destacadas en la documentación del autor son tres: verificación formal de las salidas mediante Lean 4, Z3 y TLA+ (Wave-18), pruebas de conocimiento cero zk-STARK para confidencialidad de las decisiones (Wave-19) y consenso bizantino BFT junto con SLSA L4 para integridad del pipeline de decisión (Wave-20). Se menciona también un control de riesgo conformal dividido con nivel "cinco nueves" (99,999%, alpha = 0,00001) y primitivas criptográficas post-cuánticas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA con DEEP-FRI de 128 bits. No hay información pública sobre cómo se integran estos componentes en la inferencia estándar de `transformers`.

## Capacidades

- Clasificación de texto y emisión de veredictos (pipeline `text-classification`).
- Evaluación como juez (LLM-as-a-judge) y modelo de recompensa (reward model).
- Verificación formal declarada con Lean 4, Z3 y TLA+.
- Atestación criptográfica zk-STARK y control de riesgo conformal.
- Soporte multilingüe limitado a inglés, alemán y polaco.
- Etiquetado asociado a cumplimiento normativo: KRITIS, NATO STANAG, NIS2 y EU AI Act.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Auditoría de cumplimiento normativo: el modelo puede clasificar evidencias y emitir veredictos etiquetados frente a requisitos de NIS2, KRITIS o EU AI Act, con control de riesgo conformal declarado al 99,999%.
- Evaluación automática de salidas de otros LLM: como juez o reward model, permite puntuar respuestas en pipelines de evaluación continua sin exponer los datos a terceros.
- Verificación formal asistida: generación y comprobación de obligaciones en Lean 4, Z3 o TLA+ integradas en flujos de validación de contratos inteligentes o protocolos distribuidos.
- Decisiones con atestación criptográfica: en entornos donde se requiere trazabilidad verificable de cada decisión (por ejemplo, selección de proveedores o scoring regulatorio), el esquema PCVC-v21-zkSTARK permite adjuntar una prueba de integridad.
- Filtrado y clasificación en infraestructuras críticas: clasificación de eventos o incidentes en alemán o polaco para operadores sujetos a KRITIS.
- Scoring de riesgo en procesos financieros o de seguros: clasificación de solicitudes con umbrales de error controlados mediante predicción conformal.
- Moderación de contenido multilingüe en en, de y pl: clasificación de texto con etiquetas de veredicto en entornos europeos.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` declarado por el autor y están marcados como no verificados (`verified: false`).

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones) | Strict-118 External Mean Accuracy (%) | 99,27 | No |
| Wave-18 Lean-4/Z3/TLA+ Formal Proving, Wave-19 zk-STARK Confidential y Wave-20 Byzantine BFT | Accuracy (%) | 100,00 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 27B parámetros en BF16, el peso ocupa unos 54,8 GB según el propio card, por lo que se requiere hardware de gama alta para carga completa en precisión nativa.
- GPU recomendadas: no especificadas por el autor; por tamaño, un despliegue en BF16 requiere GPUs de clase A100 80 GB, H100 80 GB o múltiples RTX 4090 (24 GB) con sharding.
- Cabe en GPU de consumo: no de forma directa en BF16 en una sola unidad; solo sería viable con cuantización, cuya disponibilidad no se documenta.
- Opciones de despliegue: el card declara `library_name: transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y los pesos no están publicados (`weights_published = false`).
- Latencia y throughput: no disponibles. El autor declara un consumo de 6,65 julios por decisión en un entorno HPC/edge de referencia, sin más detalle.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor frente a modelos de la misma categoría. La matriz Strict-118 menciona 108 modelos evaluados, pero no se listan sus nombres ni resultados en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SKOPION Verdict 27B v21.0 OMNI-PROVER | 27B | No disponible | skopion-sovereign-kritis-audit-license-v1.0 | No publicados |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos no están publicados (`weights_published = false`): el checkpoint es una tarjeta archivada y no puede ejecutarse ni auditarse desde Hugging Face.
- Las métricas del `model-index` están marcadas como no verificadas y proceden únicamente del autor; no hay replicación independiente disponible.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` no es una licencia open source estándar; debe revisarse el texto completo antes de cualquier uso comercial o en producción.
- No se documentan la longitud de contexto, la arquitectura interna ni el dataset de entrenamiento, lo que impide evaluar riesgos de sesgo y de alucinación con rigor.
- El soporte lingüístico se limita a inglés, alemán y polaco; no se contempla castellano.
- Las afirmaciones sobre verificación formal, zk-STARK y primitivas post-cuánticas no vienen acompañadas de especificaciones técnicas públicas que permitan reproducirlas.
- La ausencia de descargas y de interacciones en el repositorio sugiere que el modelo no ha sido validado por la comunidad.
- Riesgo de sesgo y alucinación: no disponible en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v21.0-omni-prover
- Dataset de benchmarks: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- Portal del programa (EN): https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal del programa (DE): https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal del programa (PL): https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- DOI oficial: https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- DOI v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
