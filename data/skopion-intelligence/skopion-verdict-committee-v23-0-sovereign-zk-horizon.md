# SKOPION-Intelligence/skopion-verdict-committee-v23.0-sovereign-zk-horizon

## Resumen

SKOPION Verdict Committee v23.0 SOVEREIGN-ZK-HORIZON es un sistema de clasificación y evaluacion de decisiones (pipeline `text-classification`) desarrollado por SKOPION Intelligence. No se trata de un modelo de lenguaje generativo al uso, sino de un comite de evaluacion ("committee") orientado a tareas de `llm-as-a-judge` y `reward-model`, con enfasis declarado en verificación formal, seguridad y cumplimiento normativo europeo e internacional (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG, CNSA 2.0).

El checkpoint se presenta como una cascada "System 1.5 BFT-Cascade" compuesta por tres escalas de parametros (4B + 9B + 27B) en precision BF16, con un artefacto declarado de 60,4 GB. Incorpora mecanismos criptograficos propios: compromisos de veredicto con pruebas de conocimiento cero sobre el cuerpo primo Goldilocks (denominado ZK-PCVC) y envolventes de seguridad basadas en funciones de barrera de control (CBF), ademas de primitivas post-cuanticas CNSA 2.0 (ML-KEM-1024 / ML-DSA-87).

Es relevante en el contexto de evaluacion de modelos y auditoria de sistemas de IA en entornos regulados, ya que propone un marco verificable de decisiones con registros item a item y digests SHA-256. Conviene senalar que los pesos entrenados no se publican (permanecen propietarios) y que los resultados de benchmarks son declarados por el autor, no verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada "System 1.5 BFT-Cascade" de tres escalas (4B + 9B + 27B); arquitectura base no detallada, no disponible |
| Parametros totales | 4B + 9B + 27B (cascada); total agregado no disponible |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo y "PQ2_0" (precision nativa declarada); no se detallan otros formatos |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (license: other) |
| Formato de pesos | no disponible (pesos propietarios, no publicados) |

## Arquitectura y entrenamiento

La model card describe el sistema como una cascada de tres modelos (4B, 9B y 27B) bajo un esquema denominado "System 1.5 BFT-Cascade", con tolerancia a fallos bizantinos (BFT) como principio de diseno. Sobre esa base se anaden tres capas tecnicas declaradas: compromisos criptograficos ZK-PCVC basados en el cuerpo primo Goldilocks (p = 2^64 - 2^32 + 1) mediante el algoritmo de Freivalds, envolventes de seguridad CBF (Control Barrier Function) y primitivas post-cuanticas CNSA 2.0 (ML-KEM-1024 y ML-DSA-87). El checkpoint corresponde a las fases 101-120 del linaje SKOPION Verdict.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La evaluacion se declara determinista (temperature = 0.0, precision nativa bfloat16 / PQ2_0) y ejecutada en asignaciones de HPC academicas alemanas y europeas. Los pesos entrenados y los parametros de la cabeza de decision permanecen propietarios; solo se publican los registros de evaluacion (.jsonl con digests SHA-256) y los compromisos ZK-PCVC para verificacion independiente.

## Capacidades

- Clasificacion de texto y emision de veredictos de decision (pipeline `text-classification`).
- Evaluacion tipo `llm-as-a-judge` y modelo de recompensa (`reward-model`) para puntuar salidas de otros modelos.
- Verificacion formal y attestation criptografica de decisiones mediante ZK-PCVC.
- Aplicacion de envolventes de seguridad CBF para acotar decisiones fuera de rango.
- Alineamiento declarado con marcos normativos: KRITIS, NIS2, DORA, EU AI Act, NATO STANAG y CNSA 2.0.
- Prediccion conforme (conformal prediction) segun los tags del modelo.
- Soporte multilingue limitado a ingles, aleman y polaco.
- No se declaran capacidades de generacion abierta, vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Auditoria de decisiones en infraestructuras criticas (KRITIS): el sistema puede clasificar y attestar decisiones operativas con registros verificables y digests SHA-256, adecuado para entornos sujetos a NIS2.
- Evaluacion automatica de salidas de modelos (llm-as-a-judge): util como juez determinista en pipelines de evaluacion, dado su enfoque en consistencia (temperature = 0.0) y trazabilidad criptografica.
- Modelo de recompensa en pipelines de alineamiento: puede puntuar respuestas de candidatos en fases de filtrado o ranking, con attestation de que la puntuacion no fue alterada.
- Cumplimiento del EU AI Act: registro de veredictos con pruebas de conocimiento cero que permiten demostrar el proceso de decision sin revelar los pesos propietarios.
- Verificacion post-cuantica de integridad: uso de ML-KEM-1024 y ML-DSA-87 para proteger los registros de auditoria frente a amenazas de computacion cuantica.
- Evaluacion de riesgo en entidades financieras bajo DORA: clasificacion de eventos y decisiones con envolventes CBF que acotan respuestas fuera de umbral.
- Despliegue en entornos de investigacion HPC: consumo declarado de 8,2 julios por decision, adecuado para ejecucion determinista en infraestructura academica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones) | Precision media (%) | 99,6 | No |
| Empirical Wave-21..26 JSONL Suites (60 suites / 18.000 items) | Precision media (%) | 100,0 | No |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el artefacto declarado ocupa 60,4 GB en BF16; la inferencia completa de la cascada requiere al menos esa cantidad mas overhead, por lo que no cabe en GPUs de consumo convencionales.
- GPU recomendadas: no disponibles de forma explicita; por tamano, se requeririan aceleradores de clase A100 80 GB o H100 para ejecutar la cascada completa.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en modelos inferiores para la cascada completa; no se detalla si las subunidades de 4B o 9B pueden ejecutarse por separado.
- Opciones de despliegue: no se especifican (vLLM, llama.cpp, Ollama o TGI no aparecen en la informacion); la libreria declarada es `transformers`.
- Latencia y throughput: no disponibles; solo se declara un consumo energetico de 8,2 julios por decision en ejecucion determinista de referencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (comites de evaluacion con attestation criptografica y verificacion formal). Los benchmarks del autor mencionan una comparacion con 126 modelos, pero no se detallan sus identidades ni resultados en la informacion disponible.

## Limitaciones y advertencias

- Los pesos entrenados son propietarios y no se publican; no es posible reproducir la inferencia ni auditar el modelo de forma independiente.
- Los resultados de benchmarks (99,6 % y 100 %) son declarados por el autor y no estan verificados de forma independiente.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` es de tipo "other" y no se detallan sus terminos de uso comercial; debe revisarse antes de cualquier despliegue productivo.
- Cobertura linguistica limitada a ingles, aleman y polaco.
- No se especifican la longitud de contexto ni el esquema de cuantizacion, lo que dificulta planificar el despliegue.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; al ser un clasificador, el riesgo se traslada a falsos positivos o negativos en decisiones criticas.
- La terminologia de la model card (ZK-PCVC, CBF, BFT-Cascade) no viene acompanada de papers con revision por pares en la informacion proporcionada; conviene tratar las afirmaciones criptograficas con cautela hasta su validacion externa.
- El checkpoint es de noviembre de 2026 y el autor indica que existen versiones posteriores (v24.0, v33.5.0); esta ficha corresponde a un checkpoint archivistico.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v23.0-sovereign-zk-horizon
- DOI principal: https://doi.org/10.5281/zenodo.24591232
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI v24.0 OMNI-SENTINEL: https://doi.org/10.5281/zenodo.24295340
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Dataset Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- ORCID: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
