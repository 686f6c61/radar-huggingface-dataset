# SKOPION-Intelligence/skopion-verdict-micro-250m-v23.0-sovereign-zk-tactical

## Resumen

SKOPION Verdict Micro-250M v23.0 SOVEREIGN-ZK-HORIZON Tactical es un modelo de clasificación de texto de 250 millones de parámetros desarrollado por SKOPION Intelligence, orientado a la evaluacion automatizada de decisiones ("llm-as-a-judge" y "reward-model") en entornos de cumplimiento normativo y seguridad. Forma parte de la linea de investigacion abierta SKOPION Verdict, que publica checkpoints archivados junto con registros de evaluacion verificables, aunque los pesos entrenados permanecen propietarios.

El modelo se posiciona como un clasificador de bajo consumo energetico (declara 0,072 julios por decision) para despliegue en hardware tactico y de borde: UAV, radios SDR, BMC en air-gap y Raspberry Pi 5. Incorpora mecanismos criptograficos declarados por el autor, como compromisos de veredicto con pruebas de conocimiento cero sobre el campo primo de Goldilocks (ZK-PCVC) y envolventes de seguridad basadas en funciones de barrera de control (CBF), ademas de referencias a criptografia post-cuantica CNSA 2.0.

Es relevante para equipos que necesitan un componente de clasificacion y auditoria de decisiones conforme a marcos como EU AI Act, NIS2, DORA, KRITIS o NATO STANAG, con trazabilidad criptografica. Conviene senalar que el checkpoint es una version archivada (v23.0) dentro de una linea que ya ha publicado versiones posteriores (v24.0 y v33.5.0 bajo Apache-2.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (encoder) para clasificacion de texto; detalles internos no disponibles |
| Parametros totales | 250M |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se menciona precision nativa `bfloat16` / `PQ2_0` en evaluacion |
| Idiomas soportados | en, de, pl |
| Licencia | skopion-sovereign-kritis-audit-license-v1.0 (licencia propia, pesos propietarios) |
| Formato de pesos | no disponible (libreria transformers; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su naturaleza transformer y su tarea de clasificacion de texto. El modelo se presenta como un clasificador de decisiones con una "cabeza de decision" (decision-head) propietaria, cuyos parametros no se publican. El tamano declarado es de 250M de parametros y el checkpoint ocupa 0,48 GB.

En cuanto al entrenamiento, no se especifican el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que las evaluaciones se ejecutaron de forma determinista (temperatura 0,0) en asignaciones de HPC academicas alemanas y europeas, y que se publican los registros de evaluacion a nivel de item con digests SHA-256 junto con los compromisos ZK-PCVC, pero no los pesos. Las innovaciones tecnicas declaradas son los compromisos criptograficos de veredicto (ZK-PCVC con campo de Goldilocks, 0/64 desajustes residuales algebraicos), las envolventes de seguridad CBF y la integracion de primitivas post-cuanticas ML-KEM-1024 y ML-DSA-87.

## Capacidades

- Clasificacion de texto y emision de veredictos de decision en el marco de evaluacion SKOPION Verdict.
- Funcion de juez automatizado ("llm-as-a-judge") y de modelo de recompensa ("reward-model").
- Verificacion formal y comprobacion de cumplimiento normativo (KRITIS, NIS2, DORA, EU AI Act, NATO STANAG, CNSA 2.0).
- Generacion de compromisos criptograficos de veredicto verificables (ZK-PCVC) y aplicacion de envolventes de seguridad CBF.
- Prediccion conforme ("conformal prediction") segun las etiquetas del modelo.
- Soporte multilingue limitado a ingles, aleman y polaco.
- No se declaran capacidades de generacion abierta de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Auditoria de decisiones de IA en entornos regulados: el modelo clasifica y emite veredictos sobre decisiones automatizadas, con compromisos ZK-PCVC que permiten verificar a posteriori que el veredicto no fue alterado, adecuado para expedientes de cumplimiento del EU AI Act.
- Evaluacion de proveedores y modelos en pipelines de "llm-as-a-judge": se usa como clasificador de referencia para puntuar salidas de otros sistemas con criterios deterministas y reproducibles (temperatura 0,0).
- Monitorizacion de cumplimiento NIS2 y DORA en infraestructuras criticas: clasifica eventos y decisiones de seguridad para detectar desviaciones respecto a las envolventes CBF definidas.
- Despliegue en borde tactico: con 0,48 GB y 0,072 J por decision, cabe en Raspberry Pi 5, radios SDR o BMC en air-gap para clasificacion local sin conectividad.
- Modelo de recompensa en bucles de RL o seleccion de respuestas: sirve como componente de puntuacion en sistemas que necesitan una senal de recompensa ligera y auditable.
- Verificacion post-cuantica en comunicaciones seguras: integra primitivas ML-KEM-1024 y ML-DSA-87 para entornos que migran a CNSA 2.0.
- Clasificacion documental multilingue (en/de/pl) en contextos de defensa y administracion publica europea.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Strict-178 External Decision, ZK-PCVC & CBF Safety Benchmark Matrix (180 suites / 53.340 evaluaciones) | Precision media (%) | 98,34 |
| Empirical Wave-21..26 JSONL Suites (60 suites / 18.000 items) | Precision media (%) | 96,65 |

No se han publicado en la informacion disponible resultados en benchmarks estandar de la industria (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en bfloat16 para 250M de parametros; menor con cuantizacion a 8 o 4 bits (no se publican ficheros cuantizados).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor cita despliegue en Raspberry Pi 5, lo que sugiere viabilidad en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU.
- Opciones de despliegue: libreria transformers; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI al no publicarse formatos GGUF.
- Latencia y throughput: el autor declara 0,072 J por decision en hardware tactico, pero no se publican latencias ni tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores de decision con verificacion criptografica y enfoque de cumplimiento normativo), por lo que no es posible establecer una comparativa con datos verificables.

## Limitaciones y advertencias

- Pesos propietarios: aunque la model card se publica abiertamente, los pesos entrenados y la cabeza de decision no se distribuyen, lo que impide reproducir el entrenamiento o hacer ajuste fino.
- Licencia restrictiva: la skopion-sovereign-kritis-audit-license-v1.0 no es una licencia de codigo abierto estandar; debe revisarse antes de cualquier uso comercial.
- Benchmarks no verificados: los resultados (98,34 % y 96,65 %) son declaraciones del autor con `verified: false`; no hay validacion independiente.
- Cobertura linguistica limitada a en, de y pl; no se declara soporte de castellano.
- Riesgo de alucinacion y de falsos positivos/negativos inherente a cualquier clasificador; la ausencia de datos de calibracion publicos impide estimar la fiabilidad fuera de los conjuntos declarados.
- Sesgos desconocidos: no se documentan analisis de sesgo ni composicion del dataset de entrenamiento.
- Checkpoint archivado: existe una version posterior (v33.5.0 bajo Apache-2.0) que probablemente sea preferible para nuevos desarrollos.
- Las afirmaciones sobre criptografia post-cuantica, ZK-PCVC y eficiencia energetica provienen unicamente del autor y no han sido auditadas de forma independiente en la informacion disponible.
- No se especifica la longitud de contexto, lo que limita la planificacion de casos con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SKOPION-Intelligence/skopion-verdict-micro-250m-v23.0-sovereign-zk-tactical
- DOI del checkpoint (Zenodo): https://doi.org/10.5281/zenodo.24591232
- DOI conceptual: https://doi.org/10.5281/zenodo.24005152
- DOI v24.0 OMNI-SENTINEL: https://doi.org/10.5281/zenodo.24295340
- Comunidad Zenodo: https://zenodo.org/communities/skopion-intelligence/
- Dataset de benchmarks en Kaggle: https://www.kaggle.com/datasets/skopionintelligence/skopion-verdict-v20-singularity-benchmarks
- Repositorio GitHub de benchmarks: https://github.com/SKOPION-Intelligence/skopion-verdict-benchmarks
- ORCID del autor: https://orcid.org/0009-0002-1713-9490
- Portal EN: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
- Portal DE: https://skopion.de/de/forschung-innovation/skopion-verdict-ki-forschungsprogramm
- Portal PL: https://skopion.de/pl/badania-innowacje/program-badawczy-ai-skopion-verdict
- Licencia: https://skopion.de/en/research-innovation/skopion-verdict-ai-research-program
