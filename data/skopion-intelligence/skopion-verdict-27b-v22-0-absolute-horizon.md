# SKOPION-Intelligence/skopion-verdict-27b-v22.0-absolute-horizon

## Resumen

SKOPION Verdict 27B v22.0 Absolute-Horizon es un modelo de 27 000 millones de parámetros desarrollado por SKOPION-Intelligence (Bartosz Joachimiak) y orientado a clasificación de texto y evaluación como juez (LLM-as-a-judge) en ámbitos de verificación formal, criptografía post-cuántica y cumplimiento normativo europeo (KRITIS, NIS2, DORA, EU AI Act). La model card lo presenta como un checkpoint archivado de la generación v22.0, con los pesos no publicados (`weights_published = false`) y con una licencia propietaria denominada skopion-sovereign-kritis-audit-license-v1.0.

El modelo declara haberse entrenado en BF16 con FP-GRPO y con integración de asistentes de demostración en TLA+, Coq y Lean 4, además de zkML sobre EZKL Halo2 y RISC Zero zkVM y primitivas post-cuánticas FIPS 203/204/205. La relevancia declarada por el autor se apoya en una matriz de evaluación propia de 150 suites y 44 340 evaluaciones, con una precisión media externa del 99,52 % y un control de riesgo conformal de seis nueves (alpha = 0,000001).

La información pública disponible es escasa y procede casi íntegramente de la propia model card: no se detalla la arquitectura interna, la longitud de contexto, los datos de entrenamiento ni los formatos de pesos, y los resultados de benchmarks no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura; el pipeline declarado es text-classification con librería transformers) |
| Parametros totales | 27B (27 000 millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se describe en BF16, 54,8 GB) |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria, "other") |
| Formato de pesos | No disponible (pesos no publicados: `weights_published = false`) |

## Arquitectura y entrenamiento

La model card no especifica la arquitectura del transformer ni el número de capas, cabezas de atención o dimensión del modelo. Lo que sí declara es que el checkpoint se entrenó en precisión BF16 y que el proceso incluyó FP-GRPO, junto con módulos o asistentes de síntesis formal para TLA+, Coq y Lean 4 y verificación de circuitos zkML (EZKL Halo2 y RISC Zero zkVM). También menciona la incorporación de primitivas criptográficas post-cuánticas conforme a FIPS 203 (ML-KEM-1024), FIPS 204 (ML-DSA-87) y FIPS 205 (SLH-DSA).

No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni detalles sobre innovaciones de inferencia como decodificación especulativa o atención lineal. El autor añade una capa de atestación criptográfica denominada PCVC-v22-zkSTARK basada en DEEP-FRI de 128 bits y un control de riesgo conformal split-conformal con alpha = 0,000001 ("seis nueves"), aunque no se describe cómo se integra esa capa en el modelo.

## Capacidades

- Clasificación de texto y evaluación como juez (LLM-as-a-judge) y reward model, según las etiquetas y el pipeline declarados.
- Verificación formal asistida en TLA+, Coq y Lean 4 (Wave-21 de su matriz de evaluación).
- Integración con pipelines zkML basados en EZKL Halo2 y RISC Zero zkVM (Wave-22).
- Evaluación de cumplimiento criptográfico post-cuántico según FIPS 203/204/205 (Wave-23).
- Evaluación de cumplimiento normativo en KRITIS, NATO STANAG, NIS2, DORA y EU AI Act, según las etiquetas.
- Soporte multilingüe limitado a inglés, alemán y polaco.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Auditoría de cumplimiento NIS2 y DORA: el modelo está etiquetado específicamente para marcos normativos europeos y puede usarse como clasificador de evidencias o decisiones regulatorias, siempre que se disponga de acceso a los pesos bajo licencia.
- Revisión de especificaciones formales en TLA+, Coq o Lean 4: el autor declara un 100 % en las 10 suites de la Wave-21, por lo que sería adecuado como asistente de validación de pruebas formales, aunque sin verificación independiente.
- Evaluación de implementaciones criptográficas post-cuánticas: las suites FIPS 203/204/205 sugieren su uso para clasificar o juzgar conformidad de esquemas ML-KEM, ML-DSA y SLH-DSA.
- Juez automático en pipelines de RLHF o evaluación de modelos: su rol declarado como LLM-as-a-judge y reward model permitiría usarlo como evaluador de respuestas en procesos de entrenamiento, con cautela por la falta de datos de calibración pública.
- Verificación de circuitos zkML: en escenarios de prueba de inferencia verificable con EZKL o RISC Zero, el modelo declara capacidad para evaluar corrección de circuitos y pruebas.
- Clasificación de documentos regulatorios multilingües (inglés, alemán y polaco): útil en entornos centroeuropeos con documentación en esos tres idiomas.
- Control de riesgo con garantías conformales: el autor declara control split-conformal con alpha de 10^-6, aplicable a sistemas donde se requiera cota de error estadística, aunque no se detalla el procedimiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Matrix (150 suites / 44 340 evaluaciones, 120 modelos) | Precisión media externa (%) | 99,52 |
| Wave-21 TLA+/Coq/Lean 4 + Wave-22 EZKL/RISC Zero zkML + Wave-23 FIPS 203/204 PQC (30 suites) | Precisión (%) | 100,00 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los dos valores anteriores proceden de una matriz de evaluación propia del autor y figuran como no verificados (`verified: false`).

## Requisitos de hardware

- El checkpoint se describe en BF16 con un tamaño de 54,8 GB, lo que implica al menos 60 GB de VRAM para cargarlo completo sin cuantizar.
- GPU recomendadas para BF16 completo: A100 80 GB, H100 80 GB o H200; no cabe en GPUs de consumo en BF16.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ) ni formatos alternativos, por lo que no es posible estimar requisitos en GPUs de consumo como RTX 4090 (24 GB) sin información adicional.
- Opciones de despliegue: la model card declara compatibilidad con transformers y endpoints_compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- El autor declara un consumo verificado de 6,55 julios por decisión en un entorno de referencia HPC/edge, sin detallar latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa: el modelo emplea una matriz de evaluación propia y no publica resultados en benchmarks estándar. A continuación se incluye una comparativa estructural mínima con alternativas de escala similar, marcando como "no disponible" los campos sin datos públicos comparables.

| Modelo | Parametros | Contexto | Licencia | Pesos publicados |
|---|---|---|---|---|
| SKOPION Verdict 27B v22.0 | 27B | No disponible | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | No |
| Gemma 2 27B | 27B | 8 192 tokens | Gemma Terms of Use | Si |
| Qwen2.5 32B | 32B | 131 072 tokens | Apache 2.0 (variantes) | Si |
| Mistral Small 3 (24B) | 24B | 32 768 tokens | Apache 2.0 | Si |

La comparativa de rendimiento entre estos modelos y SKOPION Verdict no está disponible porque no comparten benchmarks públicos.

## Limitaciones y advertencias

- Los pesos no están publicados (`weights_published = false`): el modelo no es desplegable por terceros sin acuerdo con el autor.
- La licencia es propietaria (skopion-sovereign-kritis-audit-license-v1.0) y las condiciones de uso comercial no están detalladas en la información disponible; debe consultarse el enlace de licencia antes de cualquier uso.
- Los benchmarks declarados (99,52 % y 100 %) proceden de una matriz propia del autor y figuran como no verificados; no hay validación independiente.
- No se dispone de información sobre sesgos, tasa de alucinación ni evaluación en dominios fuera de los declarados.
- El soporte multilingüe se limita a inglés, alemán y polaco; no hay datos sobre el comportamiento en castellano.
- No se documentan arquitectura, contexto, datos de entrenamiento ni cuantizaciones, lo que impide evaluar riesgos técnicos habituales (deriva de contexto, robustez ante prompt injection, etc.).
- Las afirmaciones sobre atestación zkSTARK, control conformal de seis nueves y cumplimiento FIPS no incluyen metodología reproducible en la información disponible.
- El modelo se presenta como checkpoint archivado de la generación v22.0; el autor remite a la versión v34.5.0 para la verificación empírica más reciente.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-27b-v22.0-absolute-horizon
- Dataset de benchmarks: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI del registro (v22): https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- Registro v34.5.0: https://doi.org/10.5281/zenodo.25422892
- Registro v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Dataset en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- ORCID: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
