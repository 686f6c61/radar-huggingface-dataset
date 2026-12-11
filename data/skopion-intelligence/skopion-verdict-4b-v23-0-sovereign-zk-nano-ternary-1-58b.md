# SKOPION-Intelligence/skopion-verdict-4b-v23.0-sovereign-zk-nano-ternary-1.58b

## Resumen

SKOPION Verdict 4B v23.0 SOVEREIGN-ZK-HORIZON Nano-Ternary 1.58b es un modelo de clasificación de texto (pipeline `text-classification`) desarrollado por SKOPION-Intelligence, orientado a la evaluacion formal de decisiones en entornos regulados. Se presenta como un "LLM-as-a-judge" y reward model especializado en marcos normativos como KRITIS, NATO STANAG, NIS2, DORA, CNSA 2.0 y el EU AI Act. El checkpoint pertenece a la generacion v23.0 de la linea SKOPION Verdict y se distribuye como pieza archival de una familia que ya cuenta con versiones posteriores (v24.0 y v33.5.0).

El modelo declara 4B parametros con cuantizacion ternaria de 1.58 bits (valores {-1, 0, +1}), lo que reduce el peso del checkpoint a 1,12 GB. Incorpora mecanismos declarados de verificacion criptografica (ZK-PCVC sobre el campo primo Goldilocks), envelopes de seguridad mediante Control Barrier Functions (CBF) y criptografia post-cuantica CNSA 2.0 (ML-KEM-1024 / ML-DSA-87). Su propuesta diferencial es emitir veredictos de decision acompanados de compromisos criptograficos verificables.

Es relevante ahora por su encaje declarado en requisitos de auditoria y cumplimiento normativo europeo (EU AI Act, NIS2, DORA) y por su perfil de consumo energetico declarado de 0,62 julios por decision en hardware edge (HP ZGX Nano AI, Jetson Orin NX). No obstante, los pesos entrenados son 100% propietarios y la licencia es custom, lo que limita su evaluacion independiente y su uso comercial sin acuerdo previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cuantizacion ternaria 1.58-bit; incluye cabezal de decision, ZK-PCVC y CBF (detalle de capas no disponible) |
| Parametros totales | 4B |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 1.58-bit {-1, 0, +1}; se menciona `PQ2_0` como precision nativa de evaluacion; no se detallan otras opciones (GGUF, AWQ, GPTQ, etc.) |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (custom, "other"); pesos propietarios |
| Formato de pesos | no disponible (libreria `transformers`; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer de 4B parametros con cuantizacion ternaria de 1.58 bits, en la que cada peso toma valores en {-1, 0, +1}. Sobre esa base se anaden componentes declarados de atestacion criptografica: compromisos Zero-Knowledge Proof-Carrying Verdict Commitments (ZK-PCVC) sobre el campo primo Goldilocks (p = 2^64 - 2^32 + 1) con verificacion de Freivalds, envelopes de seguridad mediante Control Barrier Functions (CBF) en tiempo continuo y primitivas post-cuantucas CNSA 2.0 (ML-KEM-1024, ML-DSA-87). Se menciona tambien "Photonic MZI" en la descripcion del checkpoint, sin detalle tecnico adicional.

No se publica informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o similar. La evaluacion se realizo de forma determinista (temperature = 0.0, precision bfloat16 / PQ2_0) en asignaciones HPC academicas alemanas y europeas. Los pesos entrenados y los parametros del cabezal de decision permanecen propietarios; solo se liberan los registros de evaluacion item a item (.jsonl con digests SHA-256) y los compromisos ZK-PCVC para verificacion independiente.

## Capacidades

- Clasificacion de texto y emision de veredictos de decision binarios o multiclase en dominios regulados.
- LLM-as-a-judge y reward modeling: evaluacion de respuestas o decisiones de otros sistemas.
- Razonamiento normativo sobre marcos KRITIS, NATO STANAG, NIS2, DORA, CNSA 2.0 y EU AI Act.
- Emision de compromisos criptograficos ZK-PCVC verificables sobre cada veredicto.
- Aplicacion de envelopes de seguridad CBF declarados para acotar decisiones fuera de rango.
- Capacidades multilingues limitadas a ingles, aleman y polaco.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Auditoria de cumplimiento NIS2 y DORA: el modelo puede clasificar decisiones o configuraciones de sistemas criticos y emitir un veredicto acompanado de compromiso ZK-PCVC, permitiendo que un auditor verifique la integridad del juicio sin acceso a los pesos.
- Evaluacion de decisiones en infraestructuras KRITIS: aplicable como capa de validacion sobre sistemas de control en sectores criticos alemanes, con envelopes CBF que acotan decisiones fuera de umbrales de seguridad.
- Triaje de incidentes en SOC (Security Operations Center): clasificacion automatizada de eventos con trazabilidad criptografica de cada veredicto para cumplir requisitos de evidencia regulatoria.
- Evaluacion de respuestas de otros LLM en pipelines de QA: uso como reward model o judge en procesos de seleccion de respuestas en entornos con requisitos de auditabilidad.
- Verificacion de conformidad con el EU AI Act: clasificacion de casos de uso de IA en categorias de riesgo con registro verificable de cada evaluacion.
- Despliegue en edge con restricciones energeticas: el consumo declarado de 0,62 J/decision en Jetson Orin NX o HP ZGX Nano AI permite integrarlo en dispositivos de campo sin infraestructura de centro de datos.
- Validacion de cumplimiento en cadenas de suministro reguladas (NATO STANAG): clasificacion de documentacion o configuraciones con veredictos atestados.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones, 126 modelos) | Precision media (%) | 98,64 |
| Empirical Wave-21..26 JSONL Suites (60 suites / 18.000 items con digests SHA-256) | Precision media (%) | 97,62 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los valores anteriores corresponden a suites propietarias del autor y no son comparables con benchmarks publicos de proposito general.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 1,12 GB en cuantizacion ternaria 1.58-bit; con overhead de runtime y cabezal de decision se puede estimar un rango de 2 a 4 GB, si bien no se publica una cifra oficial.
- GPU recomendadas: se mencionan HP ZGX Nano AI, Jetson Orin NX y Edge IPC como plataformas de referencia; no se detallan GPU de centro de datos.
- Cabe en GPU consumer: si, dado el tamano del checkpoint (1,12 GB), es compatible con GPUs de gama media y baja; no se especifican modelos concretos.
- Opciones de despliegue: libreria `transformers`; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Se declara un consumo energetico de 0,62 J/decision en hardware edge, pero no latencia por token ni throughput.

## Comparativa con modelos similares

No se dispone de informacion suficiente para establecer una comparativa rigurosa con alternativas de la misma categoria. Los modelos de clasificacion o judge de proposito general no emplean cuantizacion ternaria con atestacion ZK-PCVC ni licencias custom de este tipo, y los benchmarks declarados son propietarios y no comparables con suites publicas. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| SKOPION Verdict 4B v23.0 | 4B (ternario 1.58-bit) | no disponible | custom (propietaria) | no (pesos propietarios) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Pesos propietarios: la model card indica explicitamente que los pesos entrenados y el cabezal de decision son 100% propietarios; solo se liberan registros de evaluacion, lo que impide auditoria independiente del modelo.
- Licencia custom (skopion-sovereign-kritis-audit-license-v1.0): requiere revision legal antes de cualquier uso comercial; no es una licencia open source reconocida por OSI.
- Benchmarks no verificados: los valores de 98,64% y 97,62% corresponden a suites propietarias del autor y no han sido validados por terceros.
- Cobertura linguistica limitada a ingles, aleman y polaco; no hay soporte declarado de castellano.
- Longitud de contexto no publicada: no se puede evaluar su idoneidad para documentos largos o conversaciones multi-turno.
- Riesgo de alucinacion: no se documenta en la model card; al ser un modelo de clasificacion, el riesgo se traslada a falsos positivos o negativos en los veredictos.
- Sesgos: no se documentan evaluaciones de sesgo ni de robustez frente a entradas adversarias.
- Afirmaciones tecnicas no estandar (ZK-PCVC, CBF, "Photonic MZI", ranking "#8 Global") que no cuentan con validacion externa en la informacion disponible.
- Checkpoint archival: la propia model card indica que existen versiones posteriores (v24.0, v33.5.0); conviene evaluar la version mas reciente antes de adoptar esta.
- Fecha de creacion declarada en 2026, sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-4b-v23.0-sovereign-zk-nano-ternary-1.58b
- DOI principal (v33.5.0): https://doi.org/10.5281/zenodo.24591232
- DOI v24.0 OMNI-SENTINEL: https://doi.org/10.5281/zenodo.24295340
- Concept DOI: https://doi.org/10.5281/zenodo.24005152
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
