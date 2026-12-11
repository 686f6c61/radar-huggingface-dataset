# SKOPION-Intelligence/skopion-verdict-committee-v22.0-absolute-horizon

## Resumen

SKOPION Verdict Committee v22.0 ABSOLUTE-HORIZON es un sistema de clasificación y evaluacion de decisiones desarrollado por SKOPION Intelligence (Bartosz Joachimiak), orientado a entornos de cumplimiento normativo europeo y verificación formal. Se presenta como un "System 1.5 BFT-Cascade" que combina tres modelos de 4B, 9B y 27B parámetros en una arquitectura de comité con tolerancia a fallos bizantinos, empaquetados en 60,4 GB. El pipeline declarado en Hugging Face es `text-classification`, aunque las etiquetas del modelo apuntan a un uso como juez LLM (llm-as-a-judge) y reward model en contextos de auditoría soberana.

El modelo se posiciona para resolver la evaluación automatizada de conformidad regulatoria (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG), la verificación formal de propiedades (TLA+, Coq, Lean 4), la prueba criptográfica mediante zkML (EZKL Halo2, RISC Zero zkVM) y la validación post-cuántica conforme a FIPS 203/204/205. Incorpora mecanismos de atestación criptográfica con zk-STARK de 128 bits y control de riesgo conformal con alpha de 0,000001.

La relevancia del modelo radica en su propuesta de combinar razonamiento tipo comité, verificación formal y criptografía post-cuántica en un único artefacto auditable, algo poco habitual en el ecosistema open source. No obstante, todos los resultados declarados son autodeclarados (`verified: false`), el modelo no cuenta con descargas ni interacciones públicas, y la licencia es propietaria, lo que limita su reproducibilidad y uso comercial sin autorización expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | System 1.5 BFT-Cascade (comite de tres modelos: 4B + 9B + 27B) con tolerancia a fallos bizantinos |
| Parametros totales | 40B agregados (4B + 9B + 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (entrenamiento base); no se detallan otras cuantizaciones |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (propietaria, `license: other`) |
| Formato de pesos | no disponible (tamano declarado del paquete: 60,4 GB) |

## Arquitectura y entrenamiento

El sistema se describe como una cascada de tres modelos (4B, 9B y 27B parámetros) organizados bajo un esquema de tolerancia a fallos bizantinos (BFT-Cascade), lo que sugiere un mecanismo de votación o consenso entre submodelos para producir una decisión final verificable. La model card menciona entrenamiento en BF16 con FP-GRPO (presumiblemente una variante de GRPO con precisión flotante) y una fase de síntesis formal que integra TLA+, Coq y Lean 4, además de circuitos zkML (EZKL Halo2 y RISC Zero zkVM) y primitivas post-cuánticas FIPS 203/204/205.

No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO más allá de la mención a FP-GRPO. Tampoco se detalla la arquitectura interna de cada submodelo (transformer denso, MoE, híbrido, etc.). La innovación técnica declarada más destacable es la atestación criptográfica PCVC-v22-zkSTARK con DEEP-FRI de 128 bits y el control de riesgo conformal split-conformal con alpha de 0,000001, orientados a ofrecer garantías formales sobre las decisiones emitidas.

## Capacidades

- Clasificación de decisiones en contextos de cumplimiento normativo (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG).
- Verificación formal de propiedades mediante TLA+, Coq y Lean 4 (declarada al 100% en las suites Wave-21).
- Generación y verificación de pruebas zkML con EZKL Halo2 y RISC Zero zkVM (Wave-22).
- Validación de primitivas post-cuánticas FIPS 203 (ML-KEM-1024), FIPS 204 (ML-DSA-87) y FIPS 205 (SLH-DSA) (Wave-23).
- Actuación como juez LLM (llm-as-a-judge) y reward model en pipelines de evaluación.
- Emisión de atestaciones criptográficas zk-STARK con control de riesgo conformal.
- Soporte multilingüe limitado a inglés, alemán y polaco.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking explícito.

## Casos de uso

- Auditoría de conformidad NIS2/DORA: el sistema puede clasificar evidencias documentales y emitir veredictos con atestación criptográfica, adecuado por su enfoque en normativa europea y su control de riesgo conformal.
- Verificación formal de contratos inteligentes: integración de TLA+ y Lean 4 para comprobar propiedades de seguridad antes del despliegue, aprovechando la cascada BFT para reducir falsos positivos.
- Evaluación de modelos de IA conforme al EU AI Act: uso como juez LLM en procesos de evaluación de riesgo y documentación técnica, con trazabilidad criptográfica de cada decisión.
- Validación de infraestructuras críticas (KRITIS): clasificación de incidentes y decisiones operativas en sectores regulados, con garantías post-cuánticas para el registro de auditoría.
- Pruebas zkML en pipelines de privacidad: generación de pruebas EZKL o RISC Zero para demostrar que una inferencia se ejecutó correctamente sin revelar los datos de entrada.
- Migración a criptografía post-cuántica: validación de implementaciones FIPS 203/204/205 antes de sustituir primitivas clásicas en sistemas en producción.
- Evaluación comparativa de modelos (reward modeling): uso del comité como referencia para puntuar respuestas de otros LLM en dominios técnicos y regulatorios.

## Benchmarks y rendimiento

Los resultados son autodeclarados por el autor (`verified: false`) y no han sido replicados de forma independiente.

| Benchmark | Metrica | Resultado |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Benchmark Matrix (150 suites / 44.340 evaluaciones) | Precision media (%) | 99,53 |
| Wave-21 TLA+/Coq/Lean-4 Formal Proving + Wave-22 EZKL/RISC Zero zkML + Wave-23 FIPS 203/204 PQC (%) | Precision (%) | 100,00 |

No se han publicado resultados en benchmarks estándar ampliamente reconocidos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete declarado ocupa 60,4 GB en BF16, por lo que se requiere al menos 64 GB de VRAM para cargar el sistema completo sin cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x RTX 4090 de 24 GB con paralelismo de tensor) para alojar los tres submodelos.
- No cabe en una única GPU de consumo (RTX 4090, 3090, 4080) sin cuantización agresiva, que no está documentada.
- Opciones de despliegue: no se especifican; la librería declarada es `transformers`, por lo que cabría esperar compatibilidad con vLLM o TGI, pero no está confirmado.
- Latencia y throughput: no disponibles. La model card menciona 8,50 julios por decisión en una referencia HPC/edge determinista, pero no ofrece métricas de latencia ni tokens por segundo.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con alternativas de la misma categoría. El modelo se posiciona como un sistema de comité con verificación formal y atestación criptográfica, una combinación para la que no hay equivalentes públicos directos documentados en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SKOPION Verdict Committee v22.0 | 40B agregados (4B+9B+27B) | no disponible | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todos los benchmarks declarados están marcados como `verified: false`; no hay replicación independiente.
- El modelo no registra descargas ni interacciones públicas, lo que impide validar su comportamiento real.
- La licencia es propietaria y específica para auditoría soberana KRITIS; el uso comercial requiere revisión legal expresa.
- Idiomas soportados limitados a inglés, alemán y polaco; no hay soporte documentado para castellano.
- No se especifican la longitud de contexto ni los detalles de cuantización, lo que dificulta planificar el despliegue.
- Riesgo de alucinación no evaluado en la información disponible; el uso como juez en contextos regulatorios exige validación humana.
- La terminología de la model card (cascada BFT, zk-STARK, conformal) no viene acompañada de documentación técnica detallada que permita reproducir el sistema.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a entradas adversariales.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v22.0-absolute-horizon
- DOI principal (Zenodo): https://doi.org/10.5281/zenodo.24009481
- DOI conceptual (Zenodo): https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Adaptador JevBench / Decision Index 0.4: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
