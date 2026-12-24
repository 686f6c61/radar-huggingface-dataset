# SKOPION-Intelligence/skopion-verdict-4b-v21.0-omniprover-nano-ternary-1.58b

## Resumen

SKOPION Verdict 4B v21.0 OMNI-PROVER Nano-Ternary 1.58b es un modelo de clasificación de texto y evaluación de decisiones desarrollado por SKOPION-Intelligence, orientado a tareas de verificación formal, auditoría regulatoria (KRITIS, NIS2, EU AI Act, NATO STANAG) y evaluación automática de respuestas (LLM-as-a-judge y reward model). Se publica como un checkpoint archivado: la model card indica explícitamente que los pesos son propietarios (`weights_published = false`), por lo que el repositorio documenta una instantánea histórica de evaluación y no ofrece descarga de parámetros.

El modelo se presenta con 4.000 millones de parámetros en precisión ternaria de 1,58 bits sobre el conjunto {-1, 0, +1}, lo que según el autor equivale a un tamaño de pesos de 1,12 GB. Combina FP-GRPO y un esquema denominado PCVC-v21-zkSTARK, con atestación criptográfica basada en DEEP-FRI de 128 bits y firmas post-cuánticas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA. Soporta tres idiomas (inglés, alemán y polaco) y se enmarca en un programa de investigación con registros en CERN/Zenodo y un dataset de benchmarks publicado en Kaggle y Hugging Face.

Su relevancia ahora es principalmente documental y de evaluación: el autor declara un 99,06 % de precisión media en la matriz externa Strict-118 (120 suites, 35.340 evaluaciones sobre 108 modelos) y un 100 % en las olas de verificación formal, zk-STARK y consenso bizantino BFT. El modelo se comercializa bajo una licencia propia de auditoría soberana, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cuantización ternaria de 1,58 bits (detalles internos no disponibles) |
| Parametros totales | 4B (según el nombre del checkpoint) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria 1,58 bits {-1, 0, +1}; pesos en 1,12 GB |
| Idiomas soportados | Inglés (en), alemán (de), polaco (pl) |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, licencia `other` en HF) |
| Formato de pesos | No disponible; pesos no publicados (`weights_published = false`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer de 4B parámetros con pesos ternarios de 1,58 bits sobre el alfabeto {-1, 0, +1}, una técnica de compresión que reduce el pie de memoria a 1,12 GB y que el autor asocia a un consumo energético verificado de 0,68 julios por decisión sobre hardware de borde (HP ZGX Nano AI, Jetson Orin NX e IPC de borde). El entrenamiento se declara mediante FP-GRPO (likely fine-tuned GRPO con preciïon reducida) y un esquema propietario PCVC-v21-zkSTARK que incorpora pruebas de conocimiento cero (DEEP-FRI de 128 bits) y firmas post-cuánticas FIPS-204 ML-DSA-87 y FIPS-205 SLH-DSA.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO convencionales. Sí se menciona control de riesgo conformal con nivel cinco nueves (alpha = 0,00001) y una integración con benchmarks de verificación formal Lean-4, Z3 y TLA+, además de las olas Wave-18 (proving formal), Wave-19 (zk-STARK confidencial) y Wave-20 (Byzantine BFT y SLSA L4). Todos estos datos son declaraciones del autor no verificadas de forma independiente (`verified: false` en el model-index).

## Capacidades

- Clasificación de texto y evaluación de decisiones (pipeline oficial `text-classification`).
- Verificación formal de enunciados y pruebas con Lean-4, Z3 y TLA+ según los resultados de la Wave-18.
- LLM-as-a-judge y reward model para pipelines de evaluación automática de respuestas.
- Atestación criptográfica de decisiones mediante PCVC-v21-zkSTARK, DEEP-FRI de 128 bits y firmas post-cuánticas ML-DSA-87 y SLH-DSA.
- Control de riesgo conformal con alpha = 0,00001 (declarado).
- Capacidades orientadas a cumplimiento normativo: KRITIS, NATO STANAG, NIS2, EU AI Act.
- Consenso bizantino BFT y verificación de integridad de cadena de suministro SLSA L4 (según la Wave-20).
- Multilingüe en inglés, alemán y polaco.
- Soporte de tool calling / function calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de cumplimiento regulatorio europeo: el modelo puede clasificar documentos y decisiones respecto a requisitos KRITIS, NIS2 y EU AI Act, con atestación criptográfica post-cuántica que permite conservar una prueba verificable de cada veredicto en auditorías externas.
- Evaluación automática de respuestas de otros LLM (LLM-as-a-judge): su métrica declarada de 99,06 % en 35.340 evaluaciones lo posiciona como filtro de calidad en pipelines de destilación o RLHF, sustituyendo anotadores humanos en fases de cribado.
- Verificación formal de contratos inteligentes y especificaciones críticas: la precisión declarada del 100 % en Lean-4, Z3 y TLA+ (Wave-18) encaja en revisiones previas a despliegue de lógica financiera o protocolos on-chain.
- Generación de pruebas de conocimiento cero para privacidad: la integración declarada con zk-STARK y DEEP-FRI de 128 bits permite emitir atestaciones de que una decisión cumple una política sin revelar los datos subyacentes.
- Despliegue en borde con restricciones energéticas: los 1,12 GB de pesos y los 0,68 julios por decisión declarados sobre Jetson Orin NX y HP ZGX Nano AI lo hacen apto para inspección embarcada en instalaciones industriales o infraestructura OT.
- Clasificación multilingüe de informes en inglés, alemán y polaco: útil para triaje de documentación regulatoria en centroeuropa y en el entorno industrial polaco-alemán de KRITIS.
- Consenso bizantino y cadena de suministro de software: la Wave-20 declarada con BFT y SLSA L4 permite integrarlo en validación de artefactos de compilación y en quorum de firmas antes de promover un release.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` (`verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-118 External Decision, Formal Proving & Judge Benchmark Matrix (120 suites, 35.340 evaluaciones, 108 modelos) | Strict-118 External Mean Accuracy (%) | 99,06 |
| Wave-18 Lean-4/Z3/TLA+ Formal Proving, Wave-19 zk-STARK Confidential y Wave-20 Byzantine BFT (%) | Accuracy | 100,00 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,12 GB de pesos según la model card, más overhead de activaciones y KV cache (no disponible).
- GPU recomendadas: no especificadas en la información disponible; la model card menciona despliegue sobre HP ZGX Nano AI, Jetson Orin NX y edge IPC.
- Cabe en GPU de consumo: por tamaño de pesos sí cabría en cualquier GPU con 4 GB o más, pero los pesos no están publicados, por lo que no es ejecutable en la práctica.
- Opciones de despliegue: la model card indica `transformers` como librería y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint.
- Latencia y throughput: no disponibles. El autor declara 0,68 J por decisión en hardware de borde, pero no publica latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| SKOPION Verdict 4B v21.0 OMNI-PROVER Nano-Ternary 1.58b | 4B (ternaria 1,58 bits) | No disponible | 99,06 % en Strict-118 (autor, no verificado) | skopion-sovereign-kritis-audit-license-v1.0 | No publicados |
| Modelos de categoría (evaluador de jueces / clasificador ternario) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de alternativas comparables con datos suficientes en la información proporcionada.

## Limitaciones y advertencias

- Los pesos no están publicados (`weights_published = false`): el repositorio es un checkpoint archivado y no puede ejecutarse localmente.
- Los resultados del `model-index` llevan la marca `verified: false`; no existe validación independiente de los 99,06 % y 100 % declarados.
- El catálogo de tags (KRITIS, NATO STANAG, NIS2, EU AI Act, zk-STARK, BFT, FIPS-204/205) es amplio y heterogéneo, y no viene acompañado de detalles de entrenamiento ni de composición del dataset, lo que dificulta reproducir los resultados.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` es propietaria y de auditoría soberana: conviene revisar el enlace de licencia antes de cualquier uso comercial.
- Solo se declaran inglés, alemán y polaco; el comportamiento en castellano u otros idiomas no está documentado.
- No se detalla la longitud de contexto, por lo que no puede garantizarse el rendimiento en documentos regulatorios extensos.
- El sesgo no se evalúa en la información disponible y no hay informes de alucinación específicos para esta versión.
- Para uso en producción conviene tratar el modelo como un componente de evaluación, no como oráculo de cumplimiento, y prever revisión humana en decisiones de alto impacto.

## Enlaces

- [Hugging Face — SKOPION-Intelligence/skopion-verdict-4b-v21.0-omniprover-nano-ternary-1.58b](https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v21.0-omniprover-nano-ternary-1.58b)
- [Dataset SKOPION-Verdict-Bench-56Suites en Hugging Face](https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites)
- [Kaggle — SKOPION Verdict v20 Singularity Benchmarks](https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks)
- [GitHub — SKOPION-Intelligence/skopion-verdict-benchmarks](https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks)
- [JevBench Decision Index 0.4 — envio](https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md)
- [DOI Zenodo v21.0 (10.5281/zenodo.24009481)](https://doi.org/10.5281/zenodo.24009481)
- [Concept DOI (10.5281/zenodo.24005152)](https://doi.org/10.5281/zenodo.24005152)
- [Record DOI v34.5.0 (10.5281/zenodo.25422892)](https://doi.org/10.5281/zenodo.25422892)
- [Zenodo Community — skopion-intelligence](https://zenodo.org/communities/skopion-intelligence/)
- [Portal en ingles — SKOPION Verdict AI Research Program](https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program)
- [Portal en aleman — SKOPION Verdict KI-Forschungsprogramm](https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm)
- [Portal en polaco — Program badawczy AI SKOPION Verdict](https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict)
- [Enlace de licencia](https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program)
