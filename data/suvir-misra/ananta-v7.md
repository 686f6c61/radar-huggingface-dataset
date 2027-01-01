# Suvir-Misra/ANANTA-V7

## Resumen

ANANTA-V7 es un sistema neuro-simbolico desarrollado por Suvir Misra (GnosticAI Labs) que acopla un ejecutivo simbolico basado en ontologias a un LLM congelado para convertirlo en un razonador verificable. El LLM actua unicamente como traductor a estados del mundo tipados y con enlace a la fuente, mientras que un motor Z3 de logica de primer orden con tres valores, reparacion mediante unsat-core y seleccion MaxSAT de hechos mutuamente consistentes se encarga de comprobar, reparar y completar esos estados antes de inferir la respuesta.

El sistema es "training-free": no entrena pesos neuronales, sino que estima priors estadisticos a partir de los splits de entrenamiento de nueve benchmarks publicos y ajusta una politica de respuesta sobre splits de desarrollo congelados antes de la evaluacion. Sobre 945 items de test emparejados, con llama3.1:8b pasa del 51,6% de chain of thought al 81,6% (+29,9 pp), y con qwen3.5:9b del 74,2% al 87,9% (+13,8 pp).

El repositorio no contiene codigo fuente: distribuye pesos, checkpoints convertidos, priors aprendidos, resumenes de evaluacion y el articulo de investigacion. Ademas de los priors de V7, incluye checkpoints neuronales de la generacion anterior (ANANTA-V4) de 14,03 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neuro-simbolica: LLM congelado como traductor + ejecutivo simbolico (Z3 FOL de tres valores, MaxSAT, motores espacial y contrafactual) |
| Parametros totales | No disponible (V7 no tiene pesos neuronales entrenados; los checkpoints V4 tienen 14.030.701 parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | PyTorch (`checkpoint.pt`, `pytorch_model.bin`) cargables con `weights_only=True`; tablas JSON de priors y configuracion |

## Arquitectura y entrenamiento

ANANTA-V7 es un ejecutivo neuro-simbolico sobre un LLM congelado. El LLM solo traduce enunciados a estados del mundo tipados y con enlace a la fuente; a partir de ahi, un motor Z3 de logica de primer orden con logica de tres valores realiza comprobaciones, reparacion mediante unsat-core y seleccion MaxSAT de conjuntos de hechos mutuamente consistentes, con verificacion si/no de los hechos en disputa. Se anaden comprobaciones de direccion, motores exactos para razonamiento espacial y contrafactual, y una politica de respuesta ajustada sobre datos de desarrollo y congelada antes del test. Los priors aprendidos se estiman exclusivamente desde los splits de entrenamiento de los benchmarks: un prior espacial de StepGame (422 plantillas de frase y Naive Bayes multinomial sobre 1.028 caracteristicas de n-gramas, con 99,98% de exactitud en held-out a confianza >= 0,9), un lexico nombre-genero de 112 nombres de CLUTRR, una tabla de composicion de parentesco de 62 reglas y un clasificador Naive Bayes de tipo de consulta causal de CLadder (10 clases, 2.348 caracteristicas).

Datos de entrenamiento: no se entrena ningun modelo neuronal en V7; los priors se derivan de los conjuntos tasksource/proofwriter, CLUTRR/v1, causal-nlp/CLadder, opendatalab/ProverQA, tasksource/folio, renma/ProntoQA, lukaemon/bbh, tasksource/stepgame y CounterBench/CounterBench. No se indica numero de tokens ni uso de RLHF o DPO (no disponible). En la generacion V4 si existen checkpoints neuronales de 14,03M de parametros float32 (378 tensores) con los modulos WorldSimulationNetwork, Box2ELSpace, UniversalOntologicalNetwork, CoreIntelligenceNetwork, ParametricKnowledgeNetwork y NeuralAgentFormationNetwork.

## Capacidades

- Razonamiento deductivo de profundidad larga (ProofWriter depth 5), con ganancia de +48,9 pp frente a CoT en llama3.1:8b.
- Razonamiento relacional sobre cadenas de parentesco (CLUTRR, k = 2-10).
- Razonamiento causal: distincion entre consultas intervencionales, contrafactuales y asociacionales (CLadder).
- Razonamiento espacial exacto (StepGame, k = 1-10) y deduccion logica con restricciones de objetos (LogicalDeduction).
- Deteccion de afirmaciones no demostrables mediante logica de tres valores, en lugar de forzar una respuesta.
- Reparacion de base de hechos inconsistente con unsat-core y MaxSAT.
- Verificacion de hechos en disputa con respuestas si/no.
- Razonamiento de primer orden (FOLIO, ProverQA, ProntoQA).
- Integracion con tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ejecutivo simbolico desacoplado del LLM, compatible con modelos con modo thinking (qwen3.5:9b) y sin el (llama3.1:8b).

## Casos de uso

- Verificacion de razonamiento juridico o normativo: el ejecutivo comprueba consistencia de hechos con MaxSAT y reparacion por unsat-core, lo que permite detectar premisas contradictorias antes de responder; adecuado por su motor FOL de tres valores.
- Sistemas de preguntas y respuestas sobre bases de conocimiento con reglas: la tabla de composicion de parentesco (62 reglas) y el lexicon de genero permiten cerrar consultas relacionales de cadena larga donde el LLM pierde el hilo.
- Analisis causal en experimentos y estudios observacionales: el clasificador de tipo de consulta de CLadder (10 clases) ayuda a distinguir preguntas intervencionales y contrafactuales de asociacionales, evitando respuestas erroneas por confusion de regimen causal.
- Razonamiento espacial en robótica o planificacion: el prior espacial de StepGame (422 plantillas, 99,98% de exactitud en held-out a confianza >= 0,9) sirve para interpretar relaciones direccionales en descripciones de entorno.
- Auditoria de cadenas de razonamiento en pipelines de evaluacion: al separar la traduccion (LLM) de la inferencia (Z3), cada respuesta queda enlazada a las premisas fuente y a un nucleo de prueba verificable, lo que facilita la trazabilidad.
- Control de calidad de bases de hechos en produccion: la deteccion de estados no demostrables evita que el modelo invente conclusiones cuando los datos son insuficientes.
- Evaluacion comparativa de LLM en tareas de razonamiento formal: los benchmarks emparejados (945 items) y las metricas publicadas (IC de Wilson, McNemar exacto) permiten reproducir la medicion del ejecutivo sobre distintos modelos base.

## Benchmarks y rendimiento

Evaluacion emparejada de test, n = 945 items. Las columnas de V7 corresponden a la variante V7-tuned.

| Benchmark | n | llama3.1:8b CoT | llama3.1:8b V7 | delta pp | qwen3.5:9b CoT | qwen3.5:9b V7 | delta pp |
|---|---:|---:|---:|---:|---:|---:|---:|
| ProofWriter (depth 5) | 180 | 49,4% | 98,3% | +48,9 | 85,6% | 100,0% | +14,4 |
| CLUTRR (k = 2-10) | 135 | 37,8% | 67,4% | +29,6 | 57,0% | 74,1% | +17,0 |
| CLadder | 150 | 60,0% | 90,0% | +30,0 | 78,0% | 90,7% | +12,7 |
| ProverQA (hard) | 80 | 41,2% | 48,8% | +7,5 | 57,5% | 60,0% | +2,5 |
| FOLIO | 80 | 55,0% | 58,8% | +3,8 | 81,2% | 81,2% | +0,0 |
| ProntoQA | 80 | 91,2% | 100,0% | +8,8 | 100,0% | 100,0% | +0,0 |
| LogicalDeduction (5/7 obj.) | 80 | 52,5% | 68,8% | +16,2 | 92,5% | 92,5% | +0,0 |
| StepGame (k = 1-10) | 80 | 22,5% | 93,8% | +71,2 | 53,0% | (truncado) | (truncado) |

Medias globales publicadas: llama3.1:8b pasa de 51,6% (CoT) a 81,6% (V7), delta +29,9 pp, IC 95% [+26,3, +33,4], p < 0,001; qwen3.5:9b pasa de 74,2% a 87,9%, delta +13,8 pp, IC 95% [+11,0, +16,6], p < 0,001. En 7 de 9 benchmarks la mejora es significativa y en ninguno el resultado V7 queda por debajo de CoT. La fila de StepGame para qwen3.5:9b esta truncada en la model card.

Checkpoints neuronales V4 (14.030.701 parametros cada uno):

| Checkpoint | Acc global | Acc abstracta | Acc world-sim | OWL verdict acc |
|---|---:|---:|---:|---:|
| ananta_v4_specialized | 90,36% | 85,55% | 96,09% | 63,28% |
| ananta_v4_onto | 89,71% | 84,57% | 95,31% | 99,22% |
| ananta_v4_base | 86,98% | 81,05% | 94,53% | 100,00% |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; V7 no incluye pesos neuronales propios y hereda el coste del LLM congelado elegido (llama3.1:8b o qwen3.5:9b).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del LLM base seleccionado.
- Opciones de despliegue: no disponible; la model card indica que el repositorio no incluye codigo fuente, solo checkpoints (`torch.load` con `weights_only=True`), tablas JSON y configuracion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ANANTA-V7 (llama3.1:8b) | Ejecutivo neuro-simbolico + LLM congelado | No disponible (hereda el LLM base) | No disponible | 81,6% en 945 items (9 benchmarks) | cc-by-4.0 | Hugging Face |
| ANANTA-V7 (qwen3.5:9b) | Ejecutivo neuro-simbolico + LLM congelado | No disponible (hereda el LLM base) | No disponible | 87,9% en 945 items (9 benchmarks) | cc-by-4.0 | Hugging Face |
| ANANTA-V4 specialized | Neuronal (6 modulos) | 14.030.701 | No disponible | 90,36% acc global (world-sim 96,09%, OWL 63,28%) | cc-by-4.0 | Hugging Face |
| CoT puro (llama3.1:8b) | LLM base | No disponible | No disponible | 51,6% en los mismos 945 items | Licencia del LLM base | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; los priors se estiman sobre los splits de entrenamiento de los benchmarks, por lo que heredan su distribucion.
- Riesgo de alucinacion: el diseno lo reduce al limitar el LLM a la traduccion a estados tipados y verificar los hechos con Z3/MaxSAT, pero no se cuantifica una tasa residual de error de traduccion.
- Cobertura de contexto: la longitud de contexto del LLM base no se especifica; los resultados se miden en items de benchmark de profundidad acotada (ProofWriter depth 5, CLUTRR k = 2-10, StepGame k = 1-10).
- Idioma: solo ingles; no se reportan resultados en castellano ni en otros idiomas.
- Licencia: cc-by-4.0 (permite uso comercial con atribucion), pero cada LLM base introduce su propia licencia.
- Produccion: el repositorio no incluye codigo fuente, de modo que el pipeline completo (traduccion, comprobacion, reparacion y politica de respuesta) no es directamente desplegable solo con los archivos publicados. Los priors y la politica de respuesta estan ajustados por benchmark y modelo base, lo que limita su generalizacion fuera de esos dominios.
- Los resultados presentados son por benchmark, no sobre tareas abiertas; con qwen3.5:9b, tres benchmarks muestran delta 0,0 pp.
- La evaluacion emplea comparacion emparejada con IC de Wilson y McNemar exacto, pero no se proporcionan datos de latencia ni coste computacional.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/ANANTA-V7
- Articulo: *ANANTA-V7: A Training-Free Ontology-Grounded Executive that Makes Frozen LLMs Verifiable Reasoners across Nine Deductive, Relational, Spatial and Causal Benchmarks* (diciembre de 2026), disponible en el propio repositorio en `paper/ANANTA_V7_Research_Paper.pdf`, `paper/ANANTA_V7_Research_Paper.docx` y `paper/ANANTA_V7_arxiv_main.pdf`
- Datasets citados: tasksource/proofwriter, CLUTRR/v1, causal-nlp/CLadder, opendatalab/ProverQA, tasksource/folio, renma/ProntoQA, lukaemon/bbh, tasksource/stepgame, CounterBench/CounterBench
- Repositorio de codigo: no disponible (la model card indica que no se distribuye codigo fuente)
