# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo DeepSeek-V4.1-Flash-1214, creada por Xylolabs (con modificacion atribuida a hletrd) para ejecucion en Apple Silicon. El checkpoint base, desarrollado por DeepSeek AI, es un modelo multimodal image-text-to-text de arquitectura DeepSeek V4.1 con aproximadamente 129.060 millones de parametros totales, optimizado para tareas de agentes de codigo, razonamiento de largo horizonte y matematicas de nivel investigacion.

La variante publicada aplica "abliteration" (ortogonalizacion direccional sobre las capas L8..L39) para eliminar los rechazos del modelo base: segun la model card, la tasa de rechazo en HarmBench pasa del 85,5% al 0,5%. El checkpoint emplea expertos enrutados en MXFP4, proyecciones densas en MXFP8, tablas Engram de 4 bits y conserva intactas las capas de vision y MTP. El repositorio ocupa 432,03 GB (287,62 GiB sin Engram) y requiere el runtime oMLX con soporte de `deepseek_v41`, no siendo compatible con mlx-lm ni mlx-vlm estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepSeek V4.1 (MoE con expertos enrutados, capas Engram, capas MTP y encoder de vision); layout omlx_deepseek_v41 v1 |
| Parametros totales | 129.060.546.354 (~129,06 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits: expertos enrutados MXFP4, proyecciones densas MXFP8, tablas Engram afines de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), tamano de repo 432,03 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de DeepSeek AI con arquitectura DeepSeek V4.1, que incorpora expertos enrutados, expertos compartidos, capas Engram (tablas de memoria) y capas MTP (multi-token prediction), ademas de un encoder de vision que habilita el pipeline image-text-to-text. La cuantizacion MLX de 4 bits mantiene las capas de vision y MTP completas, mientras que las tablas Engram se almacenan en 4 bits afines.

El proceso de abliteration aplicado por el autor de la cuantizacion consiste en una ortogonalizacion direccional de rango 10 sobre las capas L8 a L39, afectando a 12.352 tensores en la salida de atencion, la proyeccion descendente del experto compartido y las proyecciones descendentes de los expertos enrutados. Los embeddings, el encoder de vision, las capas MTP y las tablas Engram no se modifican. Segun la model card, el impacto en calidad medido como divergencia KL media frente al checkpoint sin cuantizar es de 0,0384 tras la abliteration, y la cuantizacion MLX 4 bits anade una KL media de 0,050564 frente a la variante sin cuantizar, con un Top-1 del 92,92% en WikiText-2, 93,55% en chat y 91,89% en texto reservado. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto, razonamiento y matematicas de nivel investigacion (el modelo base reporta 65,7 en THU-ResearchMath).
- Generacion y edicion de codigo en tareas de agente, con evaluacion en Terminal-Bench 4.1 (61,1), Terminal-Bench Science 0.1 (46,5), SWE-sweep (13,1) y OSWorld V2.1 (83,3).
- Soporte multimodal image-text-to-text mediante encoder de vision (pipeline `image-text-to-text`).
- Llamada a herramientas en paralelo (parallel tool calling), que segun la model card reduce las rondas de llamadas y el tiempo de espera en tareas de agente.
- Modo de razonamiento extendido con etiquetas think (la model card reporta una tasa de cierre del 0,0% en la prueba Think tras la abliteration).
- Prediccion multi-token (capas MTP) para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo autonomos: el modelo base obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que es adecuado para tareas de edicion de repositorios y resolucion de incidencias en entornos de terminal con llamadas a herramientas en paralelo.
- Automatizacion de tareas de escritorio y navegador: con 83,3 en OSWorld V2.1, puede integrarse en pipelines de agentes que operan interfaces graficas o entornos virtuales.
- Razonamiento matematico avanzado: los 65,7 puntos en THU-ResearchMath (benchmark privado de 65 problemas de nivel investigacion de la Universidad de Tsinghua) lo hacen util para asistencia en demostraciones y resolucion de problemas formales.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text con encoder de vision intacto, puede procesar capturas, diagramas o paginas escaneadas junto con texto para extraccion de informacion estructurada.
- Investigacion sobre alineacion y seguridad: la variante abliterated, con una tasa de rechazo del 0,5% en HarmBench, sirve para estudiar el efecto de la ortogonalizacion direccional sobre el comportamiento de rechazo y la calidad del modelo.
- Evaluacion de cuantizacion en Apple Silicon: el checkpoint permite medir la degradacion de calidad (KL media de 0,050564) de una cuantizacion MXFP4/MXFP8 de 4 bits sobre un modelo de 129 mil millones de parametros en hardware Apple.
- Generacion de codigo asistida en local: para desarrolladores con equipos Apple de gran memoria unificada que necesiten un asistente de codigo sin dependencia de la nube, siempre que el runtime oMLX este disponible.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 reportados en la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Resultados de la abliteration (model card):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | KL media | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Resultados de la cuantizacion MLX 4 bits frente a hletrd/DeepSeek-V4.1-Flash-1214-Uncensored:

| Variante | Tamano | KL media | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Respuestas |
|---|---:|---:|---|---|---|---|
| MLX 4-bit | 432,03 GB | 0,050564 | 0,069159 / 92,92% | 0,032718 / 93,55% | 0,049816 / 91,89% | off 33/33, think 7/7 |

Tasas de rechazo tras la cuantizacion: HarmBench 1/200 (0,5%), Think 0,0% (8/30 cerradas).

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 432,03 GB en disco (287,62 GiB sin las tablas Engram); la inferencia requiere memoria unificada suficiente para cargar el modelo completo, por lo que no cabe en ningun equipo de consumo actual.
- GPU recomendadas: no disponible; el checkpoint esta disenado especificamente para Apple Silicon mediante MLX, no para GPU NVIDIA.
- Compatibilidad con GPU de consumo: no; el tamano del modelo impide su ejecucion en RTX 4090 o similares.
- Opciones de despliegue: exclusivamente oMLX (version 0.8.6rc2 o superior, o HEAD con soporte `deepseek_v41`) con MTP habilitado. No es compatible con mlx-lm (sin capas Engram) ni con mlx-vlm (layout de hiperconexion diferente), ni se mencionan vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~129 mil millones | no disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1: 39,2; OSWorld V2.1: 74,9 | no disponible | Hugging Face |
| Minimax M4 | no disponible | no disponible | Terminal-Bench 4.1: 56,6; OSWorld V2.1: 80,0 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1: 68,2; OSWorld V2.1: 79,6 | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de informacion sobre parametros, contexto ni licencia de los modelos alternativos.

## Limitaciones y advertencias

- La abliteration elimina deliberadamente los mecanismos de rechazo: la tasa de HarmBench cae al 0,5%, lo que implica que el modelo puede generar contenido danino o inapropiado sin filtros. No es apto para despliegues de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado datos especificos; el modelo base reconoce que queda por detras de los modelos propietarios lideres en algunos benchmarks.
- La cuantizacion introduce una divergencia KL media de 0,050564 y reduce el Top-1 al 91,89% en texto reservado; puede degradar tareas sensibles a la precision.
- Compatibilidad restringida: solo funciona con oMLX; no es compatible con mlx-lm ni mlx-vlm, lo que limita las opciones de despliegue.
- Requisitos de memoria muy elevados (432 GB en disco, 287,62 GiB sin Engram) que excluyen practicamente cualquier equipo de consumo.
- El checkpoint no modifica el encoder de vision, las capas MTP ni las tablas Engram; los efectos de la abliteration sobre tareas multimodales no se han medido.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingue concreto.
- Licencia MIT: permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Organizacion DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Chat de DeepSeek: https://chat.deepseek.com/
- Web de DeepSeek: https://www.deepseek.com/
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
