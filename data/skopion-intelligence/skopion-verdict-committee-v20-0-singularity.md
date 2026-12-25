# SKOPION-Intelligence/skopion-verdict-committee-v20.0-singularity

## Resumen

SKOPION Verdict Committee v20.0 Singularity es un sistema de clasificación y evaluacion de decisiones publicado por SKOPION-Intelligence, una iniciativa centrada en seguridad digital y cumplimiento normativo europeo. Segun la model card, el modelo combina una "cascada System 1.5" de checkpoints de 4B, 9B y 27B parametros en precision BF16, con un total de 60,4 GB de pesos, y esta orientado a tareas de "LLM-as-a-judge", modelos de recompensa y clasificacion de texto con requisitos de auditoria regulatoria (KRITIS, NIS2, EU AI Act, NATO STANAG).

La propuesta tecnica destaca por incorporar control de riesgo mediante prediccion conforme (con una cobertura declarada del 99,99 %, equivalentes a cuatro nueves con alpha = 0,0001), inferencia causal mediante operaciones do(X) y certificados criptograficos de veredicto con prueba adjunta (PCVC-v20). El autor reporta una precision media del 99,13 % en una matriz externa Strict-118 de 120 suites y 35.340 evaluaciones.

Conviene destacar que se trata de un checkpoint archivado: la propia model card indica que los pesos no son publicos (`weights_published = false`) y que el modelo ha sido superado por la version v21.0 OMNI-PROVER. Por tanto, su interes practico hoy es fundamentalmente documental y de evaluacion, no de despliegue directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada "System 1.5" de tres componentes (4B + 9B + 27B); arquitectura base no detallada |
| Parametros totales | 40B (4B + 9B + 27B) |
| Parametros activos | No disponible (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16) |
| Idiomas soportados | Ingles, aleman, polaco |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia `other` personalizada) |
| Formato de pesos | No disponible (los pesos no estan publicados) |

## Arquitectura y entrenamiento

La model card describe el sistema como una "cascada System 1.5" que encadena tres modelos de 4B, 9B y 27B parametros en BF16, con un tamano total de pesos de 60,4 GB. Sobre esa base se anaden dos componentes propietarios: inferencia causal con operaciones do(X), orientadas a estimar efectos contrafactuales, y un mecanismo de certificados criptograficos de veredicto denotado PCVC-v20. El control de riesgo se realiza mediante prediccion conforme dividida (split-conformal), con una garantia declarada de cobertura del 99,99 % (alpha = 0,0001).

No se detallan en la informacion disponible la arquitectura interna de cada componente (transformer denso u otra variante), el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras de alineamiento. Tampoco se especifica el procedimiento de entrenamiento del modulo causal ni el esquema criptografico exacto de PCVC-v20. El autor enlaza una bateria de evaluacion (waves 15, 16 y 17) que cubre dominios militares STANAG, escenarios adversarios y pruebas causales, pero no se publica la metodologia de entrenamiento asociada.

## Capacidades

- Clasificacion de texto y emision de veredictos binarios o etiquetados, con la etiqueta de pipeline `text-classification`.
- Evaluacion de respuestas como juez automatico (LLM-as-a-judge) y modelo de recompensa para pipelines de entrenamiento o evaluacion.
- Razonamiento causal en el sentido de estimar efectos bajo intervenciones do(X), segun la descripcion del autor.
- Certificacion de decisiones con certificados criptograficos (PCVC-v20) que permiten auditar el veredicto.
- Control de riesgo con garantia de cobertura conforme (99,99 % declarado).
- Soporte multilingue limitado a ingles, aleman y polaco.
- Orientacion a marcos regulatorios: KRITIS, NIS2, EU AI Act y NATO STANAG.
- No se documentan capacidades de generacion libre, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Audicion de decisiones automatizadas en infraestructuras criticas KRITIS: el modelo puede clasificar y certificar cada veredicto con un certificado PCVC-v20, permitiendo trazar la decision ante un regulador o auditoria interna.
- Cumplimiento del EU AI Act para sistemas de alto riesgo: el mecanismo de prediccion conforme con cobertura del 99,99 % encaja en los requisitos de gestion de riesgos y monitorizacion continua que exige el reglamento para sistemas de clasificacion.
- Deteccion de incidentes y triaje NIS2: dado que el modelo emite veredictos clasificatorios y opera en aleman, ingles y polaco, resulta adecuado para entornos europeos donde el operador debe documentar la clasificacion de incidentes con evidencia auditable.
- Evaluacion de respuestas de otros LLM en pipelines de benchmarking: su rol como LLM-as-a-judge permite sustituir evaluadores humanos en conjuntos de validacion, reduciendo coste por evaluacion (el autor declara 9,10 J por decision en la configuracion de referencia).
- Modelo de recompensa para RLHF o DPO: la salida de veredicto puede actuar como senal de recompensa en entrenamiento, aunque su licencia personalizada debe revisarse antes de incorporarlo a un pipeline comercial.
- Analisis adversarial y pruebas OMEGA: la model card reporta 100 % en la wave 16 (Adversarial Omega), lo que lo hace candidato para evaluar robustez de otros sistemas frente a entradas manipuladas.
- Validacion causal en estudios de politica publica o simulacion contrafactual: la capacidad do(X) puede emplearse para estimar el efecto de una intervencion sobre un indicador cuando se dispone de datos historicos bien etiquetados.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-118 External Decision & Judge Benchmark Matrix (120 suites, 35.340 evaluaciones) | Precision media (%) | 99,13 |
| Strict-98 External Mean Accuracy | Precision media (%) | 98,95 |
| Wave-15 Military STANAG + Wave-16 Adversarial Omega + Wave-17 Singularity Causal do(X) | Precision media (%) | 100,00 |

El autor tambien declara una cobertura conforme del 99,99 % (alpha = 0,0001) y un consumo de 9,10 J por decision en ejecucion HPC/edge de referencia. No se han publicado resultados comparativos con modelos externos en la informacion disponible.

## Requisitos de hardware

- Los pesos no estan publicados (`weights_published = false`), por lo que no es posible ejecutar el modelo localmente con el checkpoint descrito.
- Tamano de pesos segun la model card: 60,4 GB en BF16 (suma de los tres componentes 4B + 9B + 27B).
- VRAM estimada para inferencia completa en BF16: al menos 65-70 GB, lo que exige GPU de clase A100 80 GB, H100 80 GB o H200. No cabe en GPUs de consumo como la RTX 4090 (24 GB) salvo hipotetica cuantizacion a 4 bits no documentada.
- Opciones de despliegue: la libreria declarada es `transformers`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y sin pesos publicos carecen de utilidad practica.
- Latencia y throughput: no disponibles. El autor menciona una "configuracion HPC/edge determinista" para el dato de 9,10 J por decision, sin detallar hardware.

## Comparativa con modelos similares

No se han publicado comparativas con modelos comparables en la informacion disponible. Los modelos que ocupan el mismo nicho (LLM-as-a-judge o modelos de recompensa para evaluacion y cumplimiento normativo) no vienen referenciados por el autor, y sin pesos publicos no es posible reproducir el benchmark de forma independiente contra alternativas como los modelos de la familia de evaluadores abiertos, Llama Guard o clasificadores de riesgo regulatorio.

| Modelo | Parametros | Contexto | Licencia | Pesos publicos |
|---|---|---|---|---|
| SKOPION Verdict v20.0 Singularity | 40B (4+9+27) | No disponible | Proprietaria (SKOPION Sovereign KRITIS Audit v1.0) | No |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos no son publicos: el checkpoint es una tarjeta de evaluacion historica y no se puede desplegar directamente.
- El modelo esta marcado por el propio autor como superado por la version v21.0 OMNI-PROVER; cualquier evaluacion nueva deberia referirse a esa version.
- Los resultados de benchmarks estan declarados por el autor con el campo `verified: false`; no han sido reproducidos de forma independiente.
- Solo se declaran idiomas ingles, aleman y polaco; no hay garantia de comportamiento fiable en castellano ni en otras lenguas.
- La licencia `skopion-sovereign-kritis-audit-license-v1.0` es personalizada y no se ha detallado en la informacion disponible; debe revisarse antes de cualquier uso comercial o en produccion.
- No se documentan riesgos de alucinacion, sesgos concretos ni evaluaciones de robustez externas a las suites del propio autor.
- El modulo de inferencia causal do(X) y la certificacion criptografica PCVC-v20 son propietarios y sin especificacion publica detallada; su correccion no es verificable a partir de la model card.
- El dato de 9,10 J por decision depende de una configuracion HPC/edge no publicada, por lo que no es reproducible.

## Enlaces

- [Hugging Face: SKOPION-Intelligence/skopion-verdict-committee-v20.0-singularity](https://huggingface.co/SKOPION-Intelligence/skopion-verdict-committee-v20.0-singularity)
- [Dataset SKOPION-Verdict-Bench-56Suites](https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites)
- [Portal EN del programa SKOPION Verdict](https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program)
- [Portal DE del programa](https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm)
- [Portal PL del programa](https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict)
- [DOI v20.0.0 (Zenodo)](https://doi.org/10.5281/zenodo.24005153)
- [DOI v21.0.0 (Zenodo)](https://doi.org/10.5281/zenodo.24009481)
- [Concept DOI (Zenodo)](https://doi.org/10.5281/zenodo.24005152)
- [DOI pack empirico v34.5.0 (Zenodo)](https://doi.org/10.5281/zenodo.25422892)
- [Comunidad Zenodo SKOPION-Intelligence](https://zenodo.org/communities/skopion-intelligence/)
- [Dataset de benchmarks en Kaggle](https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks)
- [Repositorio GitHub skopion-verdict-benchmarks](https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks)
- [Submission JevBench / Decision Index 0.4](https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md)
- [Licencia SKOPION Sovereign KRITIS Audit v1.0](https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program)
