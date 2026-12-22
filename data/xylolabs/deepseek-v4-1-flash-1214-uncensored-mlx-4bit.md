# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit es un checkpoint cuantizado en 4 bits para Apple Silicon (formato MLX) derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo multimodal de tipo image-text-to-text desarrollado por DeepSeek AI. La version original es un modelo tipo Mixture of Experts (MoE) de gran escala (el checkpoint cuantizado conserva 129.060.546.354 parametros en los metadatos del Hub), pensado para tareas de razonamiento, codigo y agentes, con capacidades de vision y soporte de MTP (multi-token prediction).

Xylolabs publica esta variante "abliterated" (sin censura) que aplica ortogonalizacion direccional sobre las capas L8..L39 para eliminar los mecanismos de rechazo, manteniendo intactos el encoder de vision, las capas MTP y las tablas Engram. El resultado es un modelo que reduce la tasa de rechazo en HarmBench del 85,5% al 0,5% con una divergencia KL media de 0,0384 frente al modelo sin cuantizar, lo que lo hace interesante para investigacion sobre alineacion, red-teaming y despliegue local en Macs con memoria unificada abundante.

El repo ocupa 432,03 GB (287,62 GiB sin las capas Engram) y requiere la libreria oMLX (0.8.6rc2+ o HEAD con soporte deepseek_v41), no siendo compatible con mlx-lm estandar ni con mlx-vlm por diferencias en el layout de hiperconexiones. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder, capas MTP y tablas Engram (layout omlx_deepseek_v41 v1) |
| Parametros totales | 129.060.546.354 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX: MXFP4 en expertos enrutados, MXFP8 en proyecciones densas, 4-bit affine en tablas Engram |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano del repo | 432,03 GB (287,62 GiB sin Engram) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolucion de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con arquitectura MoE que incluye expertos enrutados, expertos compartidos, un encoder de vision integrado, capas de multi-token prediction (MTP) y tablas Engram. La model card del checkpoint cuantizado no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La modificacion de Xylolabs consiste en una ortogonalizacion direccional de rango 10 aplicada sobre las capas L8 a L39, afectando a 12.352 tensores en la salida de atencion, la down-projection del experto compartido y las down-projections de los expertos enrutados. Los embeddings, el encoder de vision, las capas MTP y las tablas Engram quedan sin tocar. La cuantizacion usa MXFP4 para los expertos enrutados, MXFP8 para las proyecciones densas y 4-bit affine para las tablas Engram. El checkpoint requiere oMLX 0.8.6rc2+ o HEAD con soporte deepseek_v41 y MTP activado; no es compatible con mlx-lm estandar (carece de capas Engram) ni con mlx-vlm (layout de hiperconexiones distinto).

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text): el encoder de vision se conserva intacto tras la abliteracion.
- Razonamiento con modo think (etiquetas think), segun los benchmarks de la model card.
- Capacidades de agente y tareas de terminal/OS, evidenciadas por resultados en Terminal-Bench 4.1, Terminal-Bench Science 0.1, SWE-sweep y OSWorld V2.1.
- Razonamiento matematico y de investigacion (THU-ResearchMath).
- Generacion de codigo y tareas de ingenieria de software (SWE-sweep).
- Multi-token prediction (MTP) para decodificacion acelerada.
- Comportamiento "uncensored": tasa de rechazo reducida (HarmBench 0,5%, Think 0,0%).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Red-teaming y evaluacion de alineacion: el checkpoint permite estudiar como la ortogonalizacion direccional afecta a los mecanismos de rechazo, comparando tasas en HarmBench (0,5% frente a 85,5% del base) y midiendo la divergencia KL (0,0384) para cuantificar el coste de la abliteracion.
- Investigacion de seguridad en modelos abiertos: util para analizar que capas (L8..L39) concentran los comportamientos de rechazo y como se distribuyen entre atencion, experto compartido y expertos enrutados.
- Despliegue local en Apple Silicon de gran memoria: con 432 GB en disco y 287,62 GiB sin Engram, encaja en Mac Studio con memoria unificada de 512 GB o superior usando oMLX, permitiendo inferencia multimodal sin GPU dedicada.
- Tareas de agente en terminal y sistemas operativos: los resultados en Terminal-Bench 4.1 (61,1) y OSWorld V2.1 (83,3) lo hacen adecuado para automatizacion de flujos de trabajo en entornos controlados donde no se requieran filtros de contenido.
- Generacion y depuracion de codigo en pipelines de desarrollo: SWE-sweep (13,1) y Terminal-Bench Science 0.1 (46,5) indican capacidad para tareas de ingenieria de software, util en entornos de investigacion sin restricciones de contenido.
- Experimentos de razonamiento matematico: THU-ResearchMath (65,7) lo situa como alternativa para asistencia en investigacion matematica, con la ventaja de no aplicar rechazos en consultas sensibles.
- Evaluacion de cuantizacion: el checkpoint sirve como referencia para medir la perdida de calidad de MXFP4/MXFP8 frente al modelo sin cuantizar (KL media 0,050564; Top-1 92,92% en WikiText-2, 93,55% en chat, 91,89% en held-out).

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 publicados en la model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | no disponible | no disponible | no disponible | no disponible |

Metricas de abliteracion (checkpoint Uncensored frente al base):

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Precision de la cuantizacion MLX 4-bit frente al checkpoint Uncensored sin cuantizar:

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers |
|---|---:|---:|---|---|---|---|
| MLX 4-bit | 432,03 GB | 0,050564 | 0,069159 / 92,92% | 0,032718 / 93,55% | 0,049816 / 91,89% | off 33/33, think 7/7 |

Tasas de rechazo tras cuantizacion: HarmBench 1/200 (0,5%), Think 0,0% (8/30 cerrados).

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 432,03 GB en disco; 287,62 GiB sin capas Engram. Para inferencia completa se necesita memoria unificada de al menos ~432 GB en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada de 512 GB o superior (Mac Studio M-Ultra de gama alta). No es un checkpoint para GPUs NVIDIA convencionales por el formato MLX.
- Cabe en consumer GPU: no en GPUs de consumo (RTX 4090, 24 GB) ni en estaciones con menos de 432 GB de memoria unificada.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2+ o HEAD con soporte deepseek_v41 y MTP activado. No compatible con mlx-lm estandar ni mlx-vlm. vLLM, llama.cpp, Ollama y TGI no soportan este layout.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit | 129.060.546.354 (4-bit MLX) | no disponible | HarmBench 0,5%; Mean KL 0,050564 vs Uncensored | MIT | Hugging Face, solo Apple Silicon via oMLX |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible en la informacion | no disponible | Terminal-Bench 4.1 61,1; OSWorld V2.1 83,3; HarmBench 85,5% | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | Terminal-Bench 4.1 39,2; OSWorld V2.1 74,9 | no disponible | Hugging Face |
| Minimax M4 | no disponible | no disponible | Terminal-Bench 4.1 56,6; OSWorld V2.1 80,0 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | Terminal-Bench 4.1 68,2; OSWorld V2.1 79,6 | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo (HarmBench 0,5%, Think 0,0%), lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros. No es adecuado para produccion orientada al publico sin capas de moderacion externas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible; como todo LLM de gran escala, presenta riesgo.
- La cuantizacion 4-bit introduce una divergencia media KL de 0,050564 y reduce el Top-1 al 91,89-93,55% segun el conjunto, por lo que puede degradar tareas sensibles a precision.
- Requiere hardware Apple Silicon con ~432 GB de memoria unificada y la libreria oMLX especifica; no es portable a ecosistemas CUDA ni a stacks estandar (vLLM, llama.cpp, Ollama, TGI).
- El layout omlx_deepseek_v41 v1 no es compatible con mlx-lm ni mlx-vlm, lo que limita la integracion con herramientas del ecosistema MLX.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible; no se puede planificar el uso en conversaciones de contexto largo sin verificacion previa.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador.
- El checkpoint se actualizo por ultima vez el 2026-12-20; verificar compatibilidad de oMLX antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio oMLX: https://github.com/jundot/omlx
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-mlx-4bit/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- DeepSeek homepage: https://www.deepseek.com/
- DeepSeek chat: https://chat.deepseek.com/
- Twitter DeepSeek: https://twitter.com/deepseek_ai
