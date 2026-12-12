# nokkela-ai/Nanbeige4.3-33B-FP8

## Resumen

Nanbeige4.3-33B-FP8 es la versión cuantizada en FP8 del modelo Nanbeige4.3-33B, un LLM de tipo transformer denso con 33.118.977.024 parámetros desarrollado por Nanbeige. Este repositorio concreto es un fork independiente publicado por nokkela-ai que redistribuye los pesos cuantizados en formato FP8 bajo licencia Apache 2.0. El modelo se posiciona como el "modelo profesor" (teacher model) de la familia Nanbeige4.3, concebido para anclar posteriormente la destilación de capacidades agénticas avanzadas en modelos más pequeños de la misma serie (como el futuro Nanbeige4.3-3B).

El modelo está orientado a tareas de codificación agéntica y "cowork" profesional: ejecución de comandos en terminal, resolución de issues en repositorios, planificación multi-paso y uso de herramientas. Según la model card, Nanbeige4.3-33B afirma obtener resultados de referencia (state-of-the-art) entre los modelos abiertos de la clase ~30B en benchmarks agénticos, superando a Qwen3.8-27B, Muse-Glimmer-30B y Gemma4-31B en la mayoría de las pruebas reportadas.

La relevancia de esta ficha radica en que la versión FP8 reduce el peso del repositorio a 35,5 GB, lo que facilita el despliegue en hardware con memoria limitada frente a los pesos BF16 originales, manteniendo presumiblemente el rendimiento del modelo base. El modelo soporta únicamente inglés y chino según los metadatos declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama, segun tags) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (compressed-tensors); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP8, compressed-tensors) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de los tags del repositorio, que la encuadran en la familia llama y la describen como un transformer de 33.118.977.024 parametros. No se especifica si emplea atencion lineal, mezcla de expertos u otras innovaciones estructurales; la model card se centra en el posicionamiento del modelo como teacher model para destilacion. Esta version concreta es una cuantizacion FP8 (mediante compressed-tensors) del modelo BF16 original, no un reentrenamiento.

Respecto al entrenamiento, la model card no proporciona el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica referencia tecnica relevante es que las evaluaciones del modelo base se realizaron con `preserve_thinking=true` en la plantilla de chat, lo que indica la existencia de un modo de razonamiento (thinking mode) con etiquetas think conservadas en el contexto. No hay datos publicados sobre la innovacion de decodificacion especulativa ni sobre metodos de atencion alternativos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento complejo con modo de pensamiento (thinking mode), preservado en la plantilla de chat mediante `preserve_thinking=true`.
- Codificacion agéntica: resolucion de tareas en terminal, parcheo de repositorios, generacion de codigo a partir de lenguaje natural (NL2Repo).
- Uso de herramientas (tool calling / function calling), evaluado en Toolathlon-Verified y Tau3-Bench.
- Planificacion multi-paso y razonamiento agéntico de largo horizonte (DeepPlanning, EnterpriseOps-Gym).
- Tareas de "cowork" profesional: automatizacion de flujos de oficina, operaciones empresariales y evaluacion de tareas tipo GDPval.
- Razonamiento matematico y cientifico de nivel avanzado (AIME 2026, GPQA Diamond).
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.

## Casos de uso

- Automatizacion de tareas en terminal: el modelo puede ejecutar y encadenar comandos de shell para tareas de administracion de sistemas, con resultados reportados de 80,9 en Terminal-Bench 2.1, lo que lo hace adecuado para agentes de operaciones.
- Resolucion de issues en repositorios de codigo: integrado en pipelines tipo mini-swe-agent, puede leer un issue, localizar el codigo relevante y proponer un parche (SWE-Bench Pro 60,3), util para triaje automatizado de bugs en CI/CD.
- Generacion de repositorios completos desde especificaciones: la capacidad NL2Repo (53,0) permite convertir descripciones en lenguaje natural en estructuras de proyecto funcionales, adecuado para prototipado rapido.
- Agentes de atencion al cliente con uso de herramientas: su rendimiento en Tau3-Bench (48,8) y Toolathlon-Verified (70,4) lo hace apto para asistentes que consultan APIs y bases de datos en conversaciones multi-turno.
- Automatizacion de flujos de oficina y operaciones empresariales: los resultados en Automation Bench (54,2) y JobBench (44,8) respaldan su uso en agentes que gestionan tareas administrativas repetitivas con herramientas corporativas.
- Planificacion de proyectos y descomposicion de tareas: DeepPlanning (63,3) sugiere utilidad en agentes que elaboran planes de varios pasos antes de ejecutar, por ejemplo en orquestacion de tareas de desarrollo.
- Evaluacion y razonamiento cientifico asistido: GPQA Diamond (89,5) y AIME 2026 (95,2) lo hacen viable como asistente de resolucion de problemas matematicos y cientificos de nivel avanzado.
- Despliegue en infraestructura con memoria limitada: al ser FP8 y ocupar 35,5 GB, puede servirse en GPUs de 48 GB o superiores donde la version BF16 no cabria con holgura.

## Benchmarks y rendimiento

Resultados reportados en la model card para el modelo base BF16 (no especificos de la version FP8), comparados con modelos de clase ~30B:

| Categoria | Benchmark | Nanbeige4.3-33B | Qwen3.8-27B | Muse-Glimmer-30B | Gemma4-31B |
|---|---|---|---|---|---|
| Coding agentico | Terminal-Bench 2.1 | 80,9 | 73,0 | 61,8 | 47,2 |
| Coding agentico | Terminal-Bench 4.0 | 23,8 | 6,3 | 1,6 | 0,0 |
| Coding agentico | DeepSWE | 65,5 | 42,5 | 4,4 | 2,7 |
| Coding agentico | SWE-Bench Pro | 60,3 | 61,7 | 51,2 | 36,9 |
| Coding agentico | SWE-Atlas-QnA | 50,8 | 41,9 | 17,7 | 3,3 |
| Coding agentico | NL2Repo | 53,0 | 48,3 | 27,4 | 33,8 |
| Coding agentico | Scicode | 52,6 | 46,7 | 44,9 | 45,5 |
| Coding agentico | SkillsBench | 61,1 | 56,4 | 39,7 | 28,9 |
| Cowork agentico | Automation Bench | 54,2 | 38,3 | 15,2 | 9,7 |
| Cowork agentico | JobBench | 44,8 | 34,5 | 16,6 | 9,0 |
| Cowork agentico | GDPval | 84,8 | 86,4 | 75,8 | 71,4 |
| Cowork agentico | Claw-Eval (pass^3) | 78,3 | 75,2 | 57,3 | 44,2 |
| Cowork agentico | Toolathlon-Verified | 70,4 | 68,5 | 47,2 | 27,8 |
| Cowork agentico | DeepPlanning | 63,3 | 49,2 | 21,4 | 19,4 |
| Cowork agentico | EnterpriseOps-Gym | 41,0 | 40,2 | 30,5 | 27,3 |
| Cowork agentico | YC-bench | 1.025.437 USD | 641.290 USD | 513.978 USD | 265.152 USD |
| Cowork agentico | Tau3-Bench | 48,8 | 48,5 | 33,7 | 18,6 |
| Razonamiento | GPQA Diamond | 89,5 | 89,2 | 83,5 | 91,3 |
| Razonamiento | AIME 2026 | 95,2 | 94,5 | 94,7 | 89,2 |
| Razonamiento | AA-LCR | 84,0 | 82,0 | 83,3 | 72,0 |

No se han publicado resultados especificos de la version FP8 en la informacion disponible; los datos anteriores corresponden al modelo base BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 35,5 GB solo para pesos en FP8; con overhead de activaciones y cache KV se recomienda 48 GB o mas.
- GPUs recomendadas: A100 80 GB, H100 80 GB, L40S 48 GB o GPUs con 48 GB+ de memoria para despliegue holgado.
- Cabe en GPU consumer: posiblemente en RTX 4090 (24 GB) solo con cuantizaciones adicionales mas agresivas (no incluidas en este repositorio); los pesos FP8 de 35,5 GB no caben en 24 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`); vLLM y llama.cpp no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-FP8 | 33,1B | no disponible | Terminal-Bench 2.1: 80,9; AIME 2026: 95,2 | Apache 2.0 | Hugging Face (fork nokkela-ai) |
| Qwen3.8-27B | 27B (aprox.) | no disponible | SWE-Bench Pro: 61,7; GPQA: 89,2 | no disponible | no disponible |
| Muse-Glimmer-30B | 30B (aprox.) | no disponible | GPQA: 83,5; AIME 2026: 94,7 | no disponible | no disponible |
| Gemma4-31B | 31B (aprox.) | no disponible | GPQA: 91,3; GDPval: 71,4 | no disponible | no disponible |

Los datos de rendimiento de los competidores provienen de la propia model card; no se dispone de informacion independiente sobre sus parametros exactos, contexto o licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se declara soporte de castellano, lo que puede degradar la calidad en tareas en espanol.
- No se han publicado resultados de benchmarks para la version FP8; el rendimiento puede diferir del BF16 reportado.
- La model card no detalla sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto; deben asumirse los riesgos habituales de los LLM en produccion.
- La longitud de contexto no esta documentada, lo que impide planificar despliegues con ventanas largas sin validacion previa.
- Es un fork independiente de nokkela-ai; la trazabilidad y el soporte dependen del repositorio original Nanbeige/Nanbeige4.3-33B-FP8.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de desplegar en produccion.
- El tag `region:eu` sugiere alojamiento en la UE, pero no garantiza cumplimiento normativo adicional.
- El modelo esta disenado como teacher model para destilacion; su uso como modelo de produccion directo no esta explicitamente validado por el autor.

## Enlaces

- Repositorio Hugging Face (fork): https://huggingface.co/nokkela-ai/Nanbeige4.3-33B-FP8
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Version FP8 original: https://huggingface.co/Nanbeige/Nanbeige4.3-33B-FP8
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
