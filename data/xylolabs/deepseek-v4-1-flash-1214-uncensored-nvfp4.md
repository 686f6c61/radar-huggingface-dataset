# Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 es un checkpoint cuantizado en NVFP4 y "abliterado" (sin mecanismos de rechazo) del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek AI, publicado por Xylolabs. El modelo base es un modelo multimodal image-text-to-text de arquitectura DeepSeek V4.1 con mezcla de expertos (MoE), orientado a tareas de razonamiento, programación, uso de herramientas y agentes de largo horizonte.

La versión de Xylolabs aplica una ortogonalización direccional sobre las capas L8..L39 (rango 10, 12.352 tensores en la proyección de salida de atención, down-projection del experto compartido y down-projections de expertos enrutados) para eliminar los comportamientos de rechazo, manteniendo intactos embeddings, encoder de visión, capas MTP y tablas Engram. La cuantización usa NVFP4 en bloques de 16 para los expertos enrutados, MXFP4 para las tablas Engram y precisión original para proyecciones densas, capas MTP y encoder de visión, con un total de 428,99 GB repartidos en 48 shards.

Es relevante para desarrolladores que necesiten desplegar un modelo de razonamiento y agentes de gran tamaño en hardware NVIDIA Blackwell con CUDA, con pesos FP4 que reducen el coste de memoria frente al checkpoint original, y que requieran un modelo sin filtros de contenido para investigación o aplicaciones donde los rechazos sistemáticos sean un problema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek V4.1) con capas MTP, encoder de visión y tablas Engram |
| Parametros totales | no disponible (el recuento de parámetros no se ha verificado; no inferir tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (bloques de 16 en expertos enrutados), MXFP4 (tablas Engram), precisión original en proyecciones densas, MTP y visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 428,99 GB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una evolución de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con arquitectura de mezcla de expertos (MoE) que incluye expertos enrutados, un experto compartido, capas MTP (multi-token prediction), tablas Engram y un encoder de visión para entrada de imágenes. La model card del modelo base menciona que la evaluación de los benchmarks de agentes de programación se realiza con el harness de Claude Code, y que la versión 1214 reduce el número de rondas de llamadas a herramientas mediante llamadas paralelas, acortando el tiempo de finalización de tareas de extremo a extremo.

La versión de Xylolabs aplica abliteración mediante ortogonalización direccional en las capas L8..L39 con rango 10, afectando a 12.352 tensores (salida de atención, down-projection del experto compartido y down-projections de expertos enrutados). Según la model card, esto reduce la tasa de rechazo en HarmBench del 85,5% (171/200) del modelo base al 0,5% (1/200), y en la prueba Think del 100% (30/30) al 0% (12/30 cerrados), con una divergencia KL media de 0,0384 respecto al checkpoint sin cuantizar. La cuantización NVFP4 se realizó con ModelOpt y está orientada a NVIDIA Blackwell y runtimes CUDA.

## Capacidades

- Generación de texto y razonamiento de nivel investigación (el modelo base reporta 65,7 en THU-ResearchMath, un benchmark privado de 65 problemas de matemáticas de nivel investigación de la Universidad de Tsinghua).
- Programación y agentes de código: 61,1 en Terminal-Bench 4.1, 13,1 en SWE-sweep y 46,5 en Terminal-Bench Science 0.1 según la model card del base.
- Uso de herramientas (tool calling) con llamadas paralelas para reducir rondas de ida y vuelta.
- Modo de razonamiento con esfuerzo numérico configurable (la carpeta `encoding` incluye implementación de referencia para conversaciones multi-turno, tool calling, modo thinking y mensajes de sistema intercalados).
- Capacidad multimodal image-text-to-text: el pipeline es `image-text-to-text` y el encoder de visión se mantiene en precisión original.
- Capacidades de agente de largo horizonte: 83,3 en OSWorld V2.1.
- Comportamiento sin rechazos (abliterado): tasas de rechazo del 0,5% en HarmBench y 0% en Think según la model card.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de programación autónomos: el modelo puede integrarse en harnesses tipo Claude Code para resolver tareas de terminal y edición de código (61,1 en Terminal-Bench 4.1), con llamadas paralelas a herramientas que reducen la latencia de tareas de largo horizonte.
- Automatización de escritorio y navegación (OSWorld V2.1, 83,3): útil para agentes que operan interfaces gráficas y completan flujos multi-paso en entornos controlados.
- Investigación matemática asistida: los 65,7 puntos en THU-ResearchMath lo hacen adecuado para asistencia en problemas de nivel investigación, siempre que se valide la salida.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text con encoder de visión en precisión original, puede procesar capturas, diagramas o páginas escaneadas junto con texto.
- Evaluación de seguridad y estudios de alineación: la versión abliterada permite investigar el comportamiento de modelos sin filtros de rechazo, comparando tasas de rechazo y divergencia KL frente al modelo base.
- Pipelines de generación de código en producción con tool calling: su soporte de llamadas paralelas y modo thinking lo hace apto para integrarse en CI/CD y asistentes de revisión de código, siempre que se acepte la licencia MIT y el riesgo de contenido sin filtrar.
- Despliegue en clústeres NVIDIA Blackwell: los pesos NVFP4/MXFP4 reducen el coste de memoria frente al checkpoint original, facilitando servir el modelo en infraestructura con GPUs Blackwell y CUDA.

## Benchmarks y rendimiento

Resultados del modelo base DeepSeek-V4.1-Flash-1214 según la model card (evaluación con harness Claude Code para los benchmarks de agentes de código):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Métricas de abliteración y fidelidad de la cuantización del checkpoint de Xylolabs:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 (base) | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Divergencia de log-probabilidad de la variante NVFP4 frente a `hletrd/DeepSeek-V4.1-Flash-1214-Uncensored`:

| Variante | Tamano | Mean KL | WikiText-2 KL / Top-1 | Chat KL / Top-1 | Held-out KL / Top-1 | Answers |
|---|---:|---:|---|---|---|---|
| NVFP4 | 428,99 GB | 0,058749 | 0,086294 / 92,07% | 0,033918 / 93,54% | 0,056035 / 91,73% | off 33/33, think 7/7 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 428,99 GB en 48 shards; el checkpoint completo requiere al menos esa capacidad de memoria agregada para cargar los pesos en precisión NVFP4/MXFP4, más overhead de activaciones y KV cache.
- GPU recomendadas: NVIDIA Blackwell (la model card indica explícitamente que está orientado a NVIDIA Blackwell y runtimes CUDA). No se especifican modelos concretos (B200, GB200, etc.).
- Cabe en GPU consumer: no, por el tamaño del checkpoint (428,99 GB).
- Opciones de despliegue: no se detallan en la información disponible; la cuantización NVFP4/MXFP4 con ModelOpt sugiere uso con runtimes CUDA/Blackwell, pero no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Terminal-Bench 4.1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4 (este) | no disponible | no disponible | 61,1 (base) | MIT | Hugging Face, 191 descargas |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | 61,1 | MIT | Hugging Face |
| Minimax M4 | no disponible | no disponible | 56,6 | no disponible | no disponible |
| Kimi K3.1 Pro | no disponible | no disponible | 68,2 | no disponible | no disponible |
| GPT 6.2 Sol | no disponible | no disponible | 61,5 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 66,4 | propietaria | API |

La model card del base indica que DeepSeek-V4.1-Flash-1214 alcanza un rendimiento global a la par de modelos open source varias veces más grandes, aunque por detrás de los modelos propietarios líderes.

## Limitaciones y advertencias

- El modelo está abliterado: elimina los mecanismos de rechazo (HarmBench 0,5%, Think 0%), por lo que puede generar contenido dañino o inapropiado sin filtros. No es apto para aplicaciones orientadas al público sin moderación adicional.
- Riesgo de alucinación: no se han publicado tasas específicas de alucinación en la información disponible; como modelo de razonamiento y agentes, requiere verificación de salidas en producción.
- La cuantización NVFP4 introduce divergencia respecto al checkpoint sin cuantizar (Mean KL 0,058749; Top-1 entre 91,73% y 93,54% en los conjuntos evaluados), lo que puede degradar tareas sensibles a la precisión.
- Requiere hardware NVIDIA Blackwell y runtimes CUDA; no hay soporte documentado para otras plataformas.
- Longitud de contexto e idiomas soportados no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el aviso NOTICE y la licencia deben respetarse; el modelo base es de DeepSeek AI y la modificación es de hletrd/Xylolabs.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo tiene solo 191 descargas y 0 likes en Hugging Face, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Uncensored-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint sin cuantizar de referencia: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored
- DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
- Homepage de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
