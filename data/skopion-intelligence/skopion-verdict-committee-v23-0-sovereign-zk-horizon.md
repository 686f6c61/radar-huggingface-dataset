# SKOPION-Intelligence/skopion-verdict-committee-v23.0-sovereign-zk-horizon

## Resumen

SKOPION Verdict Committee v23.0 SOVEREIGN-ZK-HORIZON es un sistema de clasificacion y evaluacion de decisiones ("LLM-as-a-judge") desarrollado por SKOPION Intelligence, orientado a auditoria de cumplimiento normativo en entornos regulados (KRITIS, NATO STANAG, NIS2, DORA, CNSA 2.0 y EU AI Act). Se distribuye a traves de Hugging Face con pipeline `text-classification`, idiomas ingles, aleman y polaco, y una licencia propietaria propia (`skopion-sovereign-kritis-audit-license-v1.0`).

El checkpoint se presenta como una cascada BFT ("System 1.5 BFT-Cascade") que combina tres escalas de parametros —4B, 9B y 27B— en BF16, con un peso total declarado de 60,4 GB. Su propuesta tecnica anade capas de verificacion criptografica y de seguridad: compromisos de veredicto con pruebas de conocimiento cero sobre el campo primo de Goldilocks (ZK-PCVC), funciones de barrera de control (CBF) para envolventes de seguridad y primitivas post-cuanticas CNSA 2.0 (ML-KEM-1024 y ML-DSA-87).

Es relevante ahora porque el autor publica el checkpoint como referencia archival dentro de una linea de versiones mas reciente (v24.0 y v34.5.0 con licencia Apache-2.0), y porque propone un modelo de auditoria donde los pesos permanecen propietarios pero los registros de evaluacion a nivel de item y los compromisos criptograficos se liberan publicamente para verificacion independiente. Los pesos entrenados no se distribuyen abiertamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada BFT "System 1.5 BFT-Cascade" (4B + 9B + 27B); tipo exacto de capas no disponible |
| Parametros totales | No disponible como cifra unica; componentes de 4B, 9B y 27B (peso total declarado de 60,4 GB) |
| Parametros activos | No disponible (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; se menciona PQ2_0 como precision nativa de evaluacion; no se listan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | Ingles (en), aleman (de), polaco (pl) |
| Licencia | `skopion-sovereign-kritis-audit-license-v1.0` (propietaria, "other") |
| Formato de pesos | No disponible (los pesos entrenados no se publican; el checkpoint se describe como BF16) |

## Arquitectura y entrenamiento

La arquitectura declarada es una cascada de tres modelos de 4B, 9B y 27B bajo un esquema BFT (Byzantine Fault Tolerant) denominado "System 1.5 BFT-Cascade", con precision BF16 y un peso conjunto de 60,4 GB. Sobre esa base se anaden dos mecanismos de verificacion: compromisos ZK-PCVC sobre el campo primo de Goldilocks (p = 2^64 - 2^32 + 1) mediante pruebas de Freivalds, y funciones de barrera de control (CBF) en tiempo continuo para envolventes de seguridad. El sistema se describe como compatible con criptografia post-cuantica CNSA 2.0 (ML-KEM-1024 y ML-DSA-87), conformal prediction y verificacion formal.

No se dispone de informacion sobre el corpus de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que las evaluaciones se ejecutaron de forma determinista (temperature = 0.0, bfloat16 / PQ2_0) en asignaciones de HPC academicas alemanas y europeas, y que los pesos y cabezas de decision permanecen propietarios. Se declara una energia verificada de 8,2 julios por decision en ejecucion determinista de referencia HPC/edge.

## Capacidades

- Clasificacion de texto y emision de veredictos de decision (pipeline `text-classification`).
- Evaluacion como juez automatico (LLM-as-a-judge) y como reward model.
- Auditoria de cumplimiento normativo en marcos KRITIS, NATO STANAG, NIS2, DORA, CNSA 2.0 y EU AI Act.
- Verificacion formal de decisiones mediante compromisos ZK-PCVC y envolventes de seguridad CBF.
- Prediccion conformal para cuantificar incertidumbre en las decisiones.
- Multilingue limitado a ingles, aleman y polaco.
- No se documentan capacidades de vision, audio, tool calling ni uso agentico.

## Casos de uso

- Auditoria de cumplimiento NIS2 y DORA: el modelo actua como juez automatico para clasificar y verificar evidencias de cumplimiento normativo de un operador critico, emitiendo un veredicto con compromiso ZK-PCVC verificable.
- Evaluacion de decisiones en infraestructuras KRITIS: clasificacion de eventos y alertas de seguridad generadas por sistemas OT/IT, con envolventes CBF para limitar decisiones fuera de rango seguro.
- Revisión de cumplimiento EU AI Act: uso como sistema de evaluacion de segundo nivel sobre output de otros modelos, generando registros de auditoria con los `.jsonl` y digests SHA-256 que el autor publica.
- Verificacion post-cuantica: validacion de operaciones o decisiones en entornos que exigen CNSA 2.0 (ML-KEM-1024, ML-DSA-87) donde se requiere trazabilidad criptografica del veredicto.
- Investigacion academica sobre juicio automatico: comparacion de veredictos de modelos sobre el benchmark SKOPION-Verdict-Bench con resultados reproducibles y deterministas (temperature = 0.0).
- Scoring de recompensa en pipelines de RL: uso como reward model en tareas multilingues en en/de/pl donde se necesita un score de decision calibrado con conformal prediction.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` declarado por el autor, sin verificacion independiente (`verified: false`). No hay resultados de MMLU, HumanEval ni GSM8K.

| Metrica | Valor | Conjunto | Verificado |
|---|---|---|---|
| Strict-178 External Mean Accuracy (%) | 99,6 | SKOPION-Verdict-Bench-180Suites (180 suites / 53.340 evaluaciones) | No |
| Empirical Wave-21..26 JSONL Suites Mean Accuracy (%) | 100,0 | SKOPION-Verdict-Bench-180Suites (60 suites / 18.000 items) | No |

Adicionalmente, el autor declara: "#1 global across 126 models" y 100,00% en 60/60 suites JSONL Wave-21..26; 0/64 discrepancias residuales algebraicas en ZK-PCVC; y 8,2 julios por decision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El peso total declarado es de 60,4 GB en BF16 para los componentes 4B + 9B + 27B, lo que situa la inferencia completa por encima de 64 GB de VRAM antes de contar con buffers de activacion.
- GPU recomendadas: no especificadas por el autor. Por tamano declarado, encajan GPU de datacenter tipo H100 80 GB o A100 80 GB; el submodelo de 27B podria ejecutarse en configuraciones multi-GPU consumer o en una RTX 4090 (24 GB) solo con cuantizacion agresiva, que no se documenta.
- Cabe en consumer GPU: no disponible para la cascada completa en BF16; no se documentan caminos de cuantizacion para GPUs de 24 GB.
- Opciones de despliegue: se indica compatibilidad con `transformers` y `endpoints_compatible`; no se almacenan los pesos, por lo que no consta despliegue directo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta un consumo de 8,2 julios por decision en ejecucion determinista HPC/edge.

## Comparativa con modelos similares

No se dispone de comparativas independientes fiables. El autor situa el modelo como referencia frente a 126 modelos evaluados en su propio benchmark, pero no se publican resultados individuales de los modelos de comparacion. Como alternativas generales de la misma categoria (juez automatico / reward model multilingue) podrian citarse modelos tipo Llama Guard o evaluadores de la familia Qwen 2.5 como juez, si bien no hay datos comparativos medidos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Resultados comparados |
|---|---|---|---|---|
| SKOPION Verdict v23.0 | 4B + 9B + 27B (cascada) | No disponible | Propietaria | 99,6% Strict-178 / 100% Wave-21..26 (declarado) |
| Alternativas de juez automatico | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos entrenados son propietarios y no se publican; el checkpoint no es reejecutable por terceros aunque los registros de evaluacion y los compromisos ZK-PCVC si esten disponibles.
- Los resultados del model-index estan marcados como `verified: false`. Las cifras de 99,6% y 100,0% se miden en un benchmark propio del autor (SKOPION-Verdict-Bench), lo que supone un riesgo elevado de sobreajuste al propio banco de pruebas.
- Licencia propia `skopion-sovereign-kritis-audit-license-v1.0`: las condiciones de uso comercial no se detallan en la informacion disponible; es imprescindible revisar la licencia en el enlace publicado antes de cualquier despliegue.
- Cobertura linguistica limitada a ingles, aleman y polaco; no se documenta comportamiento fuera de esos idiomas.
- No hay informacion sobre sesgos, tasa de alucinacion en texto generativo (el pipeline es de clasificacion, no de generacion), ni comportamiento en dominios fuera del normativo.
- No se especifica arquitectura de capas, ventana de contexto ni requisitos exactos de memoria; estas ausencias complican la planificación de despliegue en produccion.
- El checkpoint se describe como "archival" y convive con versiones posteriores (v24.0 y v34.5.0, esta ultima con licencia Apache-2.0); para nuevos desarrollos conviene revisar esas versiones.

## Enlaces

- [Hugging Face: SKOPION-Intelligence/skopion-verdict-committee-v23.0-sovereign-zk-horizon](https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v23.0-sovereign-zk-horizon)
- DOI Zenodo (record actual): https://doi.org/10.5281/zenodo.25422892
- DOI Zenodo (Concept DOI): https://doi.org/10.5281/zenodo.24005152
- DOI Zenodo (v24.0 OMNI-SENTINEL 240-Suite Baseline): https://doi.org/10.5281/zenodo.24295340
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio de benchmarks en GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Contacto: kontakt@skopion.de / kontakt@skopion.pl
