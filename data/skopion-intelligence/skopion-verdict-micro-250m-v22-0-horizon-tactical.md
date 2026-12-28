# SKOPION-Intelligence/skopion-verdict-micro-250m-v22.0-horizon-tactical

## Resumen

skopion-verdict-micro-250m-v22.0-horizon-tactical es un modelo de clasificación de texto de 250 millones de parámetros desarrollado por SKOPION-Intelligence. Pertenece a la generación v22.0 ABSOLUTE-HORIZON del programa SKOPION Verdict, orientada a la emisión de veredictos y evaluaciones de decisión en dominios de verificación formal (TLA+, Coq, Lean 4), zkML (EZKL Halo2, RISC Zero zkVM), criptografía post-cuántica (FIPS 203/204/205) y cumplimiento normativo europeo (KRITIS, NIS2, DORA, EU AI Act).

El modelo se posiciona como un evaluador de bajo consumo energético (0,08 J por decisión) para despliegue en hardware táctico y periférico: UAV, radios SDR, BMC en air-gap y Raspberry Pi 5. Según la model card, su arquitectura incorpora FP-GRPO, control de riesgo conformal con nivel de confianza de "seis nueves" (99,9999 %, alpha = 0,000001) y atestación criptográfica mediante zk-STARK de 128 bits (DEEP-FRI) combinada con ML-KEM-1024, ML-DSA-87 y SLH-DSA.

Es relevante ahora porque los casos de uso que declara (auditoría de cumplimiento regulatorio europeo, verificación de pruebas formales y atestación criptográfica de decisiones) son áreas donde las organizaciones necesitan modelos pequeños, auditables y desplegables en entornos aislados. No obstante, debe advertirse que la model card indica explícitamente que es un checkpoint archivado con pesos no publicados (`weights_published = false`), por lo que no es posible ejecutarlo ni reproducir sus resultados a partir del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no detalla la arquitectura interna; se cita FP-GRPO y control conformal, pero no la topología de red) |
| Parametros totales | 250M |
| Parametros activos | No aplica (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica un tamano de despliegue de 0,48 GB, sin detallar formatos de cuantizacion) |
| Idiomas soportados | Ingles, aleman, polaco |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propietaria "other") |
| Formato de pesos | No disponible; la model card indica `weights_published = false` (los pesos no estan publicados) |
| Libreria | transformers |
| Pipeline | text-classification |
| Tamano de despliegue declarado | 0,48 GB |
| Consumo energetico declarado | 0,08 J por decision (en UAV tactico, radio SDR, BMC air-gap y Raspberry Pi 5) |
| Control de riesgo | Conformal split con confianza del 99,9999 % (alpha = 0,000001) |
| Atestacion criptografica | PCVC-v22-zkSTARK (128-bit DEEP-FRI) + FIPS-203 ML-KEM-1024, FIPS-204 ML-DSA-87, FIPS-205 SLH-DSA |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de transformer, numero de capas, dimension de atencion ni mecanismo de atencion). La model card si menciona componentes de entrenamiento y verificacion: FP-GRPO (una variante de optimizacion por politica con recompensa, presumiblemente aplicada a un modelo de veredicto o reward model), control de riesgo conformal con nivel alpha = 0,000001, y una capa de atestacion criptografica basada en zk-STARK con parametros post-cuanticos FIPS 203/204/205.

Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO mas alla de la mencion a FP-GRPO. El modelo se evalua sobre SKOPION-Verdict-Bench-150Suites (150 suites, 44.340 evaluaciones, 120 modelos comparados), segun los datos del model-index. No se ha publicado informacion sobre datos de preentrenamiento ni sobre la procedencia de las etiquetas de clasificacion.

## Capacidades

- Clasificacion de texto orientada a la emision de veredictos y decisiones auditables (`pipeline_tag: text-classification`).
- Evaluacion en dominios de verificacion formal: sintesis y comprobacion en TLA+, Coq y Lean 4 (Wave-21, 10 suites).
- Evaluacion en dominios zkML: EZKL Halo2 y RISC Zero zkVM (Wave-22, 10 suites).
- Evaluacion en criptografia post-cuantica y cumplimiento: FIPS 203/204/205, KRITIS, NIS2, DORA (Wave-23, 10 suites).
- Capacidad declarada de operar como LLM-as-a-judge y reward model (etiquetas `llm-as-a-judge` y `reward-model`).
- Control de riesgo conformal con garantia estadistica declarada del 99,9999 %.
- Atestacion criptografica de decisiones mediante zk-STARK de 128 bits y algoritmos post-cuanticos.
- Soporte multilingue limitado a ingles, aleman y polaco.
- No se declaran capacidades de generacion de texto abierto, codigo general, matematicas fuera del ambito de evaluacion, vision, audio, tool calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Auditoria de cumplimiento NIS2 y DORA: el modelo puede clasificar artefactos de evidencia (controles, registros, politicas) y emitir un veredicto con nivel de riesgo conformal declarado, adecuado para flujos de auditoria donde se requiere trazabilidad estadistica de la decision.
- Verificacion de pruebas formales en TLA+, Coq y Lean 4: segun la model card, alcanza el 100 % en las 10 suites de Wave-21, por lo que se propone como filtro previo o posterior a un probador formal para detectar artefactos invalidos antes de invertir tiempo de computo.
- Validacion de circuitos y pruebas zkML: con el 100 % declarado en las suites EZKL Halo2 y RISC Zero zkVM, puede usarse como compuerta de calidad en pipelines de generacion de pruebas criptograficas.
- Comprobacion de parametros post-cuanticos: evaluacion de configuraciones FIPS 203/204/205 en procesos de migracion criptografica, clasificando si una configuracion cumple o no los requisitos declarados.
- Despliegue en entornos air-gap y hardware tactico: el consumo declarado de 0,08 J por decision y el tamano de 0,48 GB lo hacen apto, segun el autor, para BMC aislados, radios SDR y Raspberry Pi 5 donde no es viable un modelo de mayor tamano.
- Evaluacion automatizada de respuestas de otros modelos (LLM-as-a-judge): puede emplearse como reward model o juez en pipelines de evaluacion interna, siempre que se disponga de los pesos (no publicados en este checkpoint).
- Filtrado de decisiones en sistemas de defensa con estandares NATO STANAG: la model card incluye la etiqueta `nato-stanag`, lo que sugiere uso en clasificacion de artefactos conforme a dichos estandares, aunque no se detalla el procedimiento.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-148 External Decision, Formal Proving, zkML & PQC Benchmark Matrix (150 suites / 44.340 evaluaciones, 120 modelos) | Strict-148 External Mean Accuracy (%) | 99,3 |
| Wave-21 TLA+/Coq/Lean 4 (10 suites), Wave-22 EZKL/RISC Zero zkML (10 suites), Wave-23 FIPS 203/204/205 PQC & KRITIS/NIS2/DORA (10 suites) | Accuracy (%) | 100,0 |

Dataset declarado: SKOPION-Verdict-Bench-150Suites (tipo referenciado: SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites). No se han publicado en la informacion disponible resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) ni comparativas detalladas por modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El tamano de despliegue declarado es de 0,48 GB, lo que sugiere que el modelo cabe en GPUs consumer de gama baja y en hardware integrado, pero no se especifica la precision de los pesos.
- GPU recomendadas: no disponible. La model card menciona despliegue en Raspberry Pi 5, BMC air-gap, radios SDR y UAV tactico, lo que implica que no requiere GPU dedicada en esos escenarios.
- Cabe en GPU consumer: si, segun el tamano declarado de 0,48 GB; no se detallan modelos concretos.
- Opciones de despliegue: la libreria declarada es `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato de eficiencia es el consumo de 0,08 J por decision en el hardware citado.
- Nota critica: al no estar publicados los pesos (`weights_published = false`), estos requisitos son teoricos y no permiten ejecucion real del checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| skopion-verdict-micro-250m-v22.0-horizon-tactical | 250M | No disponible | 99,3 % media Strict-148; 100 % en Wave 21-23 (datos del autor, no verificados) | skopion-sovereign-kritis-audit-license-v1.0 (propietaria) | No publicados (`weights_published = false`) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de modelos comparables de clasificacion de veredictos con las mismas caracteristicas (verificacion formal, zkML y PQC). La model card cita una matriz de 120 modelos evaluados en 150 suites, pero no se incluyen los nombres ni los resultados de esos modelos en los datos disponibles.

## Limitaciones y advertencias

- Pesos no publicados: la model card indica explicitamente `weights_published = false` y describe el repositorio como un "Archived Checkpoint Card". No es posible descargar ni ejecutar el modelo; solo existe la documentacion y las cifras declaradas.
- Resultados no verificados: las metricas del model-index tienen `verified: false` y proceden del propio autor. No hay evaluacion independiente disponible.
- Sesgos conocidos: no disponible. No se documenta analisis de sesgos ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no disponible de forma especifica; al ser un modelo de clasificacion, el riesgo principal seria la clasificacion erronea, pero no se aportan tasas de error fuera del benchmark del autor.
- Cobertura linguistica limitada: solo ingles, aleman y polaco. No se declara soporte de castellano.
- Longitud de contexto: no disponible, lo que impide evaluar su viabilidad en documentos largos.
- Restricciones de licencia: la licencia `skopion-sovereign-kritis-audit-license-v1.0` es propietaria ("other"); no se detallan en la informacion disponible los terminos de uso comercial, redistribution ni auditoria. Es necesario revisar el enlace de licencia antes de cualquier uso en produccion.
- Caveat de produccion: las afirmaciones de "100 %" en suites de verificacion formal, zkML y PQC, junto con el control conformal de "seis nueves", son cifras declaradas por el autor y no verificadas; no deben tomarse como garantia en entornos regulados sin una evaluacion independiente.
- Ausencia de informacion sobre arquitectura y entrenamiento: no se puede auditar la procedencia de los datos ni el metodo de entrenamiento con la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-micro-250m-v22.0-horizon-tactical
- Dataset SKOPION-Verdict-Bench-56Suites: https://huggingface.co/datasets/SKOPION-Intelligence/SKOPION-Verdict-Bench-56Suites
- DOI (registro CERN/Zenodo): https://doi.org/10.5281/zenodo.24009481
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- DOI v20.0.0: https://doi.org/10.5281/zenodo.24005153
- Comunidad Zenodo SKOPION Intelligence: https://zenodo.org/communities/skopion-intelligence/
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- GitHub: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- JevBench / Decision Index 0.4 Adapter: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks/blob/main/docs/JEVBENCH_DECISION_INDEX_SUBMISSION.md
- Dataset en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- ORCID: https://orcid.org/0009-0002-1713-9490
