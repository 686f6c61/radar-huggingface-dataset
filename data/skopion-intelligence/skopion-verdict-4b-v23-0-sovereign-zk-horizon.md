# SKOPION-Intelligence/skopion-verdict-4b-v23.0-sovereign-zk-horizon

## Resumen
SKOPION Verdict 4B v23.0 SOVEREIGN-ZK-HORIZON es un modelo de 4.000 millones de parametros desarrollado por SKOPION Intelligence, especializado en clasificacion y evaluacion de decisiones (text-classification) con enfasis en verificacion formal, cumplimiento normativo europeo y seguridad criptografica. No es un modelo de chat generalista: actua como verificador o juez (llm-as-a-judge) que emite veredictos sobre otros textos o salidas de modelos dentro de un marco de auditoria. El problema que resuelve es el de disponer de una capa de decision trazable y verificable para entornos regulados (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG), con compromisos criptograficos de conocimiento cero (ZK-PCVC sobre el campo primo Goldilocks) y envolventes de seguridad basadas en Control Barrier Function. Es relevante por su propuesta de auditoria reproducible: aunque los pesos entrenados son propietarios, el autor publica registros de evaluacion item a item con digests SHA-256 y pruebas ZK para verificacion independiente. El checkpoint se distribuye en precision BF16 y ocupa 8,04 GB. La model card no detalla la longitud de contexto ni la arquitectura interna mas alla de la etiqueta transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `transformers`; tipo interno no disponible) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; se menciona `PQ2_0` como precision nativa experimental; no se detallan otros formatos cuantizados |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia `other` propietaria) |
| Formato de pesos | no disponible en la informacion proporcionada (solo se indica biblioteca `transformers` y tamano de 8,04 GB) |

## Arquitectura y entrenamiento
La model card describe un modelo de 4B parametros orientado a clasificacion y veredicto de decisiones, pensado para operar como componente de evaluacion (llm-as-a-judge o reward model adaptado a verificacion). Se anuncia una fase de entrenamiento organizada en "Phases 101-120" y una evaluacion determinista con `temperature = 0.0` en precision `bfloat16` / `PQ2_0` sobre asignaciones de HPC academicas alemanas y europeas. Los detalles de composicion del dataset, numero de tokens y uso de tecnicas como RLHF o DPO no se publican.

La innovacion tecnica declarada gira en torno a dos mecanismos: compromisos ZK-PCVC (Proof-Carrying Verdict Commitments) sobre el campo primo Goldilocks (p = 2^64 - 2^32 + 1) con verificacion Freivalds (se reporta 0/64 discrepancias residuales algebraicas), y envolventes de seguridad basadas en Control Barrier Function (CBF). Adicionalmente se cita soporte de prediccion conforme (conformal prediction) y criptografia post-cuantica CNSA 2.0 con ML-KEM-1024 y ML-DSA-87. Los pesos entrenados y las cabezas de decision son propietarios; solo se liberan registros de evaluacion con digests SHA-256 y las pruebas ZK para verificacion externa.

## Capacidades
- Clasificacion de texto y emision de veredictos estructurados sobre decisiones o salidas de otros modelos.
- Actuacion como llm-as-a-judge y reward model en pipelines de evaluacion automatica.
- Verificacion formal y generacion de compromisos ZK-PCVC sobre la decision emitida.
- Envolventes de seguridad CBF para limitar el espacio de decisiones aceptables.
- Alineacion con marcos normativos citados: KRITIS, NATO STANAG, NIS2, DORA, CNSA 2.0 y EU AI Act.
- Prediccion conforme (conformal prediction) para acotar incertidumbre en la etiqueta emitida.
- Capacidades multilingues en ingles, aleman y polaco.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no descritas como tales; el modelo se presenta como evaluador y no como generador conversacional.
- Capacidades de vision o audio: no disponibles.

## Casos de uso
- Auditoria de decisiones de IA en produccion: el modelo emite un veredicto clasificatorio acompanado de un compromiso ZK-PCVC, lo que permite a un auditor verificar a posteriori que la decision no fue alterada, sin necesidad de exponer los pesos.
- Cumplimiento de DORA y NIS2 en entidades financieras o infraestructuras criticas: se usaria como capa de certificacion de salidas de modelos previos, produciendo registros con digests SHA-256 aptos para informes regulatorios.
- Evaluacion comparativa de modelos (llm-as-a-judge): se emplearia como juez determinista (`temperature = 0.0`) para puntuar respuestas en ingles, aleman y polaco dentro de un banco de evaluacion propio.
- Filtrado de contenido en base a envolventes CBF: util en sistemas donde ciertas decisiones quedan fuera de una region segura predefinida y deben bloquearse antes de ejecutarse.
- Construccion de datasets de conformidad regulatoria: clasificacion masiva de documentos o registros en categorias KRITIS / NIS2 / EU AI Act para generar inventarios auditables.
- Verificacion formal de salidas en cadenas de suministro o logistica: permitiria certificar el veredicto sobre reclamaciones o incidencias con trazabilidad criptografica.
- Evaluacion en entornos de defensa o administracion publica con requisitos NATO STANAG: el uso de criptografia CNSA 2.0 (ML-KEM / ML-DSA) encaja con despliegues post-cuanticos.
- Monitorizacion continua con prediccion conforme: el modelo puede emitir etiquetas con intervalos de confianza formales para disparar alertas en escenarios de riesgo.

## Benchmarks y rendimiento
Datos declarados por el autor (no verificados de forma independiente, campo `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones sobre 126 modelos) | Strict-178 External Mean Accuracy | 98,91 % |
| SKOPION-Verdict-Bench-180Suites (Wave-21..26, 60 suites / 18.000 items con digests SHA-256) | Empirical Wave-21..26 Mean Accuracy | 98,33 % |

Otros datos reportados por el autor: 100,00 % en Wave-21..23 (#5 global segun la propia model card) y consumo verificado de 0,82 julios por decision en un entorno HPC/edge de referencia. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 8,04 GB solo de pesos, mas overhead de activaciones; el propio autor indica 8,04 GB para el checkpoint BF16.
- GPU recomendadas: no especificadas por el autor; por tamano de 4B en BF16 encajan A100 40/80 GB, H100, L40S o L4 en despliegue servidor.
- GPU de consumo: por debajo de 10 GB de pesos entra en tarjetas con 12-16 GB (RTX 4070/4080/4090) o 16-24 GB para margen amplio; la precision `PQ2_0` reduciria el requisito, pero no se publican cifras.
- Opciones de despliegue: la model card solo indica biblioteca `transformers`; compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada (el formato de pesos no se especifica, por lo que la conversion a GGUF no esta garantizada).
- Latencia y throughput: no disponibles; solo se cita el dato energetico de 0,82 J por decision en una referencia HPC/edge.

## Comparativa con modelos similares
No se dispone de modelos comparables dentro de la misma categoria exacta (clasificador/verificador con compromisos ZK y CBF de SKOPION). A titulo orientativo por tamano o funcion, la informacion disponible no detalla datos de terceros que permitan una comparativa rigurosa; se marca "no disponible". La model card referencia 126 modelos evaluados en su matriz externa, pero no se aportan sus resultados individuales.

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SKOPION Verdict 4B v23.0 | 4B | no disponible | Clasificacion / veredicto con ZK-PCVC | Propietaria (skopion-sovereign-kritis-audit-license-v1.0) | Pesos propietarios; logs de evaluacion publicos |
| Alternativas genericas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Pesos entrenados y cabezas de decision propietarios: no se puede reentrenar, auditar internamente ni inspeccionar el modelo mas alla de los logs publicados.
- Licencia `skopion-sovereign-kritis-audit-license-v1.0` con restricciones de uso comercial y de auditoria; es imprescindible revisar el texto completo antes de produccion.
- Los resultados de los benchmarks (98,91 % y 98,33 %) estan marcados como `verified: false` y se evaluan sobre datasets propios del autor (SKOPION-Verdict-Bench), por lo que no son extrapolables a tareas genericas.
- Solo se declaran tres idiomas (en, de, pl); cualquier otro idioma reduce la fiabilidad.
- La model card es fundamentalmente material promocional del programa; datos como contexto, arquitectura interna o formato de pesos no estan documentados, lo que complica una evaluacion tecnica independiente.
- Riesgo de alucinacion o sobreconfianza: al ser un clasificador con veredicto ZK, un veredicto "verificado criptograficamente" acredita integridad del registro, no correccion semantica de la etiqueta.
- No se informa de longitud de contexto; no apto para tareas que requieran ventanas largas sin verificacion adicional.
- Las referencias a marcos regulatorios (NIS2, DORA, EU AI Act, NATO STANAG) son declaraciones del autor; no constituyen certificacion oficial reconocida.
- Se indica un numero reducido de descargas y likes (0 / 0) en el momento de la ficha, con creacion el 2026-11-08 y actualizacion el 2026-12-19, lo que sugiere un lanzamiento muy reciente sin validacion de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v23.0-sovereign-zk-horizon
- DOI Zenodo principal: https://doi.org/10.5281/zenodo.25422892
- DOI Zenodo del baseline v24.0 OMNI-SENTINEL: https://doi.org/10.5281/zenodo.24295340
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo SKOPION: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- Portal EN del programa: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Pagina de licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
