# SKOPION-Intelligence/skopion-verdict-4b-v21.0-omni-prover

## Resumen

SKOPION Verdict 4B v21.0 OMNI-PROVER es un modelo de 4.000 millones de parámetros desarrollado por SKOPION-Intelligence, presentado como un clasificador de texto especializado en veredictos de decisión, verificación formal y evaluación automática (llm-as-a-judge). El modelo se posiciona dentro de un programa de investigación propio orientado a auditoría de cumplimiento normativo europeo (EU AI Act, NIS2, KRITIS) y a la emisión de dictámenes con atestación criptográfica. Según la model card, integra componentes de prueba formal (Lean 4, Z3, TLA+), pruebas de conocimiento cero zk-STARK y control de riesgo conformal.

La relevancia declarada del modelo radica en su enfoque hacia la soberanía digital y la auditabilidad: cada decisión se acompaña, según el autor, de una atestación criptográfica post-cuántica (FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA) y de una cota de riesgo conformal de cinco nueves (alpha = 0,00001). Se distribuye bajo una licencia propia, la SKOPION Sovereign KRITIS Audit License v1.0, y declara soporte para inglés, alemán y polaco.

El modelo se publica en Hugging Face con pipeline de clasificación de texto y pesos en BF16 (8,04 GB). No obstante, la información pública disponible es escasa: cero descargas, cero valoraciones y una model card que mezcla especificaciones técnicas con afirmaciones de rendimiento no verificadas. Los datos que se presentan a continuación proceden exclusivamente de la información proporcionada por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el autor no detalla la arquitectura base; se infiere un transformer de 4B parámetros, sin confirmar) |
| Parámetros totales | 4B |
| Parámetros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (pesos publicados); no se detallan otras cuantizaciones |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, categoría "other") |
| Formato de pesos | safetensors (librería transformers); no se confirma GGUF ni otros formatos |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura interna del modelo más allá de indicar que emplea transformers, BF16 y un componente denominado FP-GRPO junto con PCVC-v21-zkSTARK. No se detalla el número de capas, la dimensión oculta, el mecanismo de atención ni si se trata de un transformer denso convencional. Tampoco se documenta el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; la referencia a "FP-GRPO" sugiere un ajuste con GRPO (Group Relative Policy Optimization) en precisión flotante, pero el autor no aporta detalles.

Las innovaciones técnicas declaradas incluyen la integración de pruebas formales en Lean 4, Z3 y TLA+, un esquema de atestación criptográfica zk-STARK con DEEP-FRI de 128 bits, firmas post-cuánticas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA, y control de riesgo conformal split-conformal con alpha = 0,00001. El autor también menciona un consumo verificado de 0,88 julios por decisión en ejecución determinista de referencia. Ninguno de estos extremos está verificado de forma independiente en la información disponible.

## Capacidades

- Clasificación de texto y emisión de veredictos de decisión (pipeline declarado: text-classification).
- Evaluación automática tipo llm-as-a-judge y modelo de recompensa (reward-model).
- Verificación formal mediante Lean 4, Z3 y TLA+, según el autor.
- Atestación criptográfica con zk-STARK y firmas post-cuánticas (FIPS-204, FIPS-205).
- Control de riesgo conformal con cota declarada de cinco nueves.
- Soporte multilingüe limitado a inglés, alemán y polaco.
- Alineación declarada con marcos normativos: EU AI Act, NIS2, KRITIS y NATO STANAG.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Auditoría de cumplimiento normativo: el modelo se usaría para clasificar y dictaminar sobre evidencias de cumplimiento de EU AI Act, NIS2 o KRITIS, emitiendo un veredicto acompañado de atestación criptográfica según el autor.
- Evaluación automática de respuestas de otros modelos (llm-as-a-judge): serviría como juez o modelo de recompensa en pipelines de evaluación, aprovechando su orientación a clasificación de decisiones.
- Verificación formal de especificaciones: en entornos de ingeniería de software crítico, se emplearía para asistir en pruebas Lean 4, Z3 o TLA+, si bien la integración real no está documentada.
- Triaje de incidentes de ciberseguridad: clasificación de eventos y decisiones de escalado en centros de operaciones de seguridad con trazabilidad criptográfica declarada.
- Documentación regulatoria multilingüe: clasificación y dictamen de documentos en inglés, alemán y polaco para organismos y empresas con obligaciones en la UE.
- Registro de decisiones auditables: generación de veredictos con attestación post-cuántica para archivo y auditoría posterior en entornos de infraestructura crítica.
- Filtrado y moderación de contenido con criterios formales: clasificación de textos según reglas verificables, si el modelo rinde como se declara.

## Benchmarks y rendimiento

Los siguientes resultados proceden del model-index de la model card y no están verificados de forma independiente (verified: false).

| Benchmark | Métrica | Resultado declarado |
|---|---|---|
| Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones) | Precisión media (%) | 99,1 |
| Wave-18 Lean-4/Z3/TLA+ Formal Proving, Wave-19 zk-STARK Confidential y Wave-20 Byzantine BFT (%) | Precisión (%) | 100,0 |

No se han publicado en la información disponible resultados de benchmarks estándar ampliamente reconocidos (MMLU, HumanEval, GSM8K, etc.) ni comparaciones independientes con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y contexto; en la práctica, se recomienda al menos 12-16 GB para margen.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo con 16 GB o más (por ejemplo, RTX 4080/4090) y en GPUs de datacenter (A100, H100) para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 16 GB o más en BF16; con cuantización a 8 bits o 4 bits (no publicada) cabría en GPUs de 8 GB.
- Opciones de despliegue: transformers (librería declarada); no se confirman vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF limita el despliegue en llama.cpp/Ollama.
- Latencia y throughput: no disponibles. El autor declara 0,88 julios por decisión en ejecución determinista de referencia, sin especificar hardware.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con modelos alternativos de la misma categoría (clasificación de texto, verificación formal o llm-as-a-judge), y las características declaradas (atestación zk-STARK, control conformal, licencia propia) no permiten un emparejamiento fiable con modelos públicos conocidos sin datos verificables.

## Limitaciones y advertencias

- Los resultados de benchmarks (99,1 % y 100 %) son declaraciones del autor marcadas como no verificadas; no hay validación independiente.
- Cero descargas y cero valoraciones en Hugging Face en la fecha de la información: no hay evidencia de uso real por la comunidad.
- La model card mezcla especificaciones técnicas con afirmaciones de marketing (por ejemplo, "#6 Global", "Five-Nines") sin metodología reproducible.
- No se documentan sesgos conocidos, pero al estar entrenado presumiblemente con datos normativos europeos, puede presentar sesgos hacia marcos regulatorios de la UE y hacia los idiomas declarados.
- Riesgo de alucinación inherente a un modelo de 4B parámetros; la emisión de veredictos con apariencia de autoridad criptográfica exige validación humana en producción.
- Idiomas limitados a inglés, alemán y polaco; sin soporte declarado de castellano.
- Licencia propia (skopion-sovereign-kritis-audit-license-v1.0): las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el enlace de licencia antes de cualquier despliegue.
- No se especifican la longitud de contexto ni la arquitectura, lo que impide evaluar su idoneidad para tareas de contexto largo.
- La atestación criptográfica y el control conformal declarados no están documentados con reproducibilidad técnica en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v21.0-omni-prover
- DOI principal (Zenodo): https://doi.org/10.5281/zenodo.24009481
- Concept DOI (Zenodo): https://doi.org/10.5281/zenodo.24005152
- DOI versión v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Envío JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Enlace de licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
