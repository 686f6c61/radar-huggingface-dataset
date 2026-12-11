# SKOPION-Intelligence/skopion-verdict-9b-v21.0-omni-prover

## Resumen

SKOPION Verdict 9B v21.0 OMNI-PROVER es un modelo de 9.000 millones de parámetros desarrollado por SKOPION-Intelligence, presentado como un sistema de clasificación de texto y evaluación (llm-as-a-judge) orientado a verificación formal, auditoría de cumplimiento normativo y control de riesgo criptográfico. Se distribuye a través de Hugging Face con la librería transformers y una licencia propia denominada skopion-sovereign-kritis-audit-license-v1.0. El modelo se posiciona como una pieza de infraestructura para decisiones auditables en entornos regulados, con menciones explícitas a KRITIS, NATO STANAG, NIS2 y el EU AI Act.

La propuesta técnica combina un pipeline de text-classification con módulos declarados de demostración formal (Lean-4, Z3, TLA+), pruebas de conocimiento cero zk-STARK y tolerancia a fallos bizantinos (BFT). El autor declara una precisión media del 99,15 % en una matriz externa de 120 suites y 35.340 evaluaciones, y un 100 % en las olas de verificación formal, confidencialidad zk-STARK y BFT. Estos resultados proceden del model-index de la model card y no están verificados de forma independiente.

El modelo es relevante para equipos que necesitan un componente de decisión con atestación criptográfica y control de riesgo conformal, más que un generador de texto generalista. Su alcance lingüístico declarado es inglés, alemán y polaco, y su licencia restringe el uso, por lo que la evaluación para producción debe pasar por revisión legal además de técnica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como transformers; sin detalle de capas ni tipo de transformer en la información proporcionada) |
| Parámetros totales | 9B |
| Parámetros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 y Edge-FP8 declarados; pesos de 18,3 GB |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (other) |
| Formato de pesos | no disponible (no se especifica safetensors ni GGUF en la información proporcionada) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer (número de capas, dimensiones, mecanismo de atención ni si incorpora componentes híbridos). El autor describe el entrenamiento en términos de fases (Phases 76–88) y menciona técnicas de optimización como FP-GRPO y PCVC-v21-zkSTARK, junto con una precisión de trabajo en BF16 y Edge-FP8. No se especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La innovación declarada más destacable es la integración de un pipeline de verificación formal con Lean-4, Z3 y TLA+, junto con atestación criptográfica post-cuántica basada en zk-STARK (128-bit DEEP-FRI) y en los estándares FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA. También se declara un control de riesgo conformal split-conformal con alpha = 0,00001 (99,999 %). Estos componentes se presentan como parte del sistema de decisión, no como detalles de la arquitectura neuronal, y no se aporta documentación técnica que permita reproducir su implementación.

## Capacidades

- Clasificación de texto y emisión de decisiones auditables en el pipeline text-classification.
- Evaluación como juez (llm-as-a-judge) y modelo de recompensa (reward-model) según las etiquetas del autor.
- Verificación formal declarada sobre Lean-4, Z3 y TLA+ en las suites Wave-18.
- Atestación de confidencialidad con zk-STARK en las suites Wave-19.
- Tolerancia a fallos bizantinos (Byzantine BFT) y SLSA L4 en las suites Wave-20.
- Control de riesgo conformal con alpha = 0,00001 declarado por el autor.
- Criptografía post-cuántica declarada (FIPS-204 ML-DSA-87, FIPS-205 SLH-DSA).
- Soporte multilingüe limitado a inglés, alemán y polaco.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Auditoría de cumplimiento KRITIS: el modelo puede clasificar y dictaminar sobre evidencias de infraestructuras críticas, apoyándose en el control de riesgo conformal declarado para acotar la tasa de error en decisiones reguladas.
- Evaluación de conformidad con NIS2 y EU AI Act: uso como juez automático en pipelines de revisión documental, con atestación criptográfica que permite trazar cada decisión.
- Verificación formal de especificaciones: integración en flujos que traducen requisitos a Lean-4, Z3 o TLA+ y necesitan un dictamen clasificado sobre la validez del resultado.
- Validación de pruebas de conocimiento cero: clasificación de evidencias zk-STARK en procesos de auditoría de confidencialidad, apoyándose en las suites Wave-19 declaradas.
- Tolerancia a fallos en sistemas distribuidos: uso como componente de decisión en consensos BFT y verificación de artefactos SLSA L4 en cadenas de suministro de software.
- Preparación para criptografía post-cuántica: clasificación de inventarios y evaluaciones de migración a ML-DSA-87 y SLH-DSA en entornos con requisitos FIPS.
- Evaluación de modelos como juez en pipelines internos de ML: uso como reward-model o evaluador en procesos de selección de respuestas, limitado a los idiomas en, de y pl.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 suites / 35.340 evaluaciones) | Strict-118 External Mean Accuracy (%) | 99,15 |
| Wave-18 Lean-4/Z3/TLA+ Formal Proving, Wave-19 zk-STARK Confidential y Wave-20 Byzantine BFT | Accuracy (%) | 100,00 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,3 GB en BF16 según el tamaño de pesos declarado; en Edge-FP8 el requisito sería menor, aunque no se especifica la cifra exacta.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un modelo de 9B en BF16 encaja en GPUs con 24 GB o más, como A100, H100 o RTX 4090, pero el autor no confirma compatibilidad.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 24 GB o más en BF16, y en configuraciones menores con Edge-FP8; no confirmado por el autor.
- Opciones de despliegue: la librería declarada es transformers; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor declara un consumo de 1,98 julios por decisión en ejecución HPC/edge de referencia, sin detallar latencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (juez, verificación formal o auditoría de cumplimiento) con datos de parámetros, contexto, rendimiento y licencia que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Los resultados de benchmarks proceden del autor y están marcados como no verificados; no deben tratarse como evidencia independiente.
- No se documenta la arquitectura interna, el dataset de entrenamiento ni el proceso de alineación, lo que dificulta la reproducibilidad.
- El alcance lingüístico se limita a inglés, alemán y polaco; no se declara soporte de castellano.
- La licencia skopion-sovereign-kritis-audit-license-v1.0 es de tipo "other" y requiere revisión legal antes de cualquier uso comercial.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de la información, sin validación comunitaria.
- Las capacidades de verificación formal, zk-STARK y BFT se presentan como parte del sistema, pero no se aporta documentación técnica que permita auditarlas de forma independiente.
- Riesgo de alucinación no cuantificado en la información disponible; en un modelo orientado a decisiones reguladas, conviene aplicar validación humana en el bucle.
- No se declara soporte de tool calling ni de agentes multi-paso, lo que limita su integración en pipelines agénticos.
- La fecha de creación declarada (2026-11-06) es posterior a la fecha actual, lo que conviene contrastar antes de adoptar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-9b-v21.0-omni-prover
- DOI del registro: https://doi.org/10.5281/zenodo.24009481
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
