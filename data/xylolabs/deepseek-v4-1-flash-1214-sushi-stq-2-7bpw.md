# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw es un empaquetado cuantizado en formato Sushi STQ (trellis) del modelo multimodal DeepSeek-V4.1-Flash-1214, publicado por Xylolabs. El modelo base, desarrollado por DeepSeek AI, es un modelo de lenguaje y vision de tipo image-text-to-text con arquitectura deepseek_v41, disenado para tareas de codigo, razonamiento de largo horizonte y uso agéntico. Esta version cuantizada reduce el peso medio a 2,7 bits por peso (bpw), por debajo de 4,5 bits, lo que permite ejecutar el modelo en Macs Apple Silicon de 256 GB de memoria unificada manteniendo 183,1 GiB residentes y transmitiendo desde SSD las tablas FP8 Engram sin modificar.

La relevancia de este empaquetado radica en que hace accesible un modelo de gran tamano en hardware de consumo de gama alta (Apple Silicon) mediante cuantizacion agresiva con trellis y decodificacion especulativa (incluye el drafter DSpark de 3 etapas y la torre de vision en BF16). El repo ocupa 399,7 GB e incluye pesos en safetensors bajo la libreria trellis. La licencia es MIT, lo que facilita su uso comercial, aunque el modelo base y los datos de entrenamiento no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (transformer multimodal image-text-to-text; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Sushi STQ trellis a 2,7 bpw (peso medio); tablas FP8 Engram sin cuantizar transmitidas desde SSD; torre de vision en BF16; drafter DSpark de 3 etapas |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria trellis); empaquetado Sushi STQ |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una version mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, orientada a tareas de codigo, agentes y razonamiento de largo horizonte. La model card del modelo base menciona mejoras en el uso de tool calling paralelo para reducir el numero de rondas de llamadas a herramientas y el tiempo de espera, asi como una mejora sustancial en la frontera de Pareto entre rendimiento y tiempo de reloj en tareas de codigo (DeepSWE v1.1) y de largo horizonte (Terminal-Bench 4.1). No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El empaquetado de Xylolabs aplica cuantizacion trellis STQ a 2,7 bpw sobre los pesos del modelo, manteniendo las tablas FP8 Engram sin tocar y transmitiendolas desde SSD, e incluye un drafter DSpark de 3 etapas para decodificacion especulativa y una torre de vision en BF16. La evaluacion de precision se realizo en 2x NVIDIA H200 frente a la referencia FP8/MXFP4 upstream, midiendo KL y top-1 en WikiText-2, chat y texto reservado (8.176 tokens predichos por split, 40 prompts greedy).

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text, tag conversational).
- Procesamiento de imagen y texto (torre de vision en BF16 incluida en el pack).
- Razonamiento de largo horizonte y tareas agénticas (evaluado en Terminal-Bench 4.1, Terminal-Bench Science 0.1, OSWorld V2.1).
- Generacion y edicion de codigo en entornos agénticos (SWE-sweep, DeepSWE v1.1, evaluado con el harness Claude Code).
- Razonamiento matematico de nivel investigacion (THU-ResearchMath).
- Tool calling paralelo para reducir rondas de llamadas a herramientas.
- Decodificacion especulativa mediante drafter DSpark de 3 etapas.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo autonomos: el modelo puede ejecutar tareas de edicion y resolucion de incidencias en repositorios (SWE-sweep 13.1, Terminal-Bench 4.1 61.1) integrándose en harnesses como Claude Code para pipelines de desarrollo asistido.
- Automatizacion de escritorio y navegacion: con OSWorld V2.1 de 83.3, es adecuado para agentes que operan interfaces graficas y flujos de trabajo multi-paso en entornos controlados.
- Razonamiento matematico avanzado: THU-ResearchMath de 65.7 lo hace util para asistencia en problemas de investigacion y verificacion de derivaciones, con la cautela de que es un benchmark privado.
- Asistente multimodal en local: al ejecutarse en Macs Apple Silicon de 256 GB con 183,1 GiB residentes, permite prototipar aplicaciones de vision-lenguaje sin depender de la nube.
- Investigacion sobre cuantizacion extrema: el pack sirve como referencia reproducible para estudiar el impacto de 2,7 bpw en calidad (KL 0,095 en WikiText-2, top-1 90,80%) frente a FP8/MXFP4.
- Evaluacion de agentes de largo horizonte: Terminal-Bench Science 0.1 (46.5) y la mejora en la frontera rendimiento-tiempo lo hacen apto para tareas cientificas y de terminal de varios pasos.
- Despliegue en entornos con restricciones de memoria: la transmision de tablas Engram desde SSD reduce la huella residente, util en estaciones de trabajo con memoria unificada limitada.

## Benchmarks y rendimiento

Precision del empaquetado (medida en 2x NVIDIA H200 frente a la referencia FP8/MXFP4 upstream, 8.176 tokens predichos por split, 40 prompts greedy):

| Pack | Tamano | Residente | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | 399,68 GB | 183,1 GiB | 0,095238 | 90,80% | 0,053625 | 90,94% | 0,075499 | 89,15% | 40/40 |

Rendimiento del modelo base DeepSeek-V4.1-Flash-1214 frente a alternativas (segun la model card del modelo base):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

Nota: los benchmarks de codigo agéntico se evaluaron con el harness Claude Code; THU-ResearchMath es un benchmark privado de la Universidad de Tsinghua con 65 problemas de matematicas de nivel investigacion.

## Requisitos de hardware

- VRAM/memoria estimada: 183,1 GiB residentes en memoria unificada para el pack STQ-2.7bpw; el repo completo ocupa 399,7 GB en disco, con las tablas FP8 Engram transmitidas desde SSD.
- GPU recomendadas: el empaquetado esta disenado para Macs Apple Silicon de 256 GB de memoria unificada. La evaluacion de precision se realizo en 2x NVIDIA H200, pero el formato Sushi STQ no esta pensado para GPU NVIDIA.
- GPU de consumo: no cabe en GPUs consumer convencionales (RTX 4090, etc.) por la huella de memoria; requiere Apple Silicon de gama alta.
- Opciones de despliegue: servidor `sushi` (repositorio beamivalice/sushi) en Apple Silicon con el comando `sushi serve Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw`. Existen formatos alternativos del mismo autor: GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-1.75bpw y Basalt.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparacion con otros empaquetados del mismo modelo base publicados por Xylolabs (mismos parametros de origen, distinta cuantizacion):

| Pack | Tamano | Residente | Notas |
|---|---:|---:|---|
| Sushi-STQ-2.7bpw | 399,68 GB | 183,1 GiB | Objeto de esta ficha; 2,7 bpw |
| Sushi-STQ-1.75bpw | no disponible | no disponible | Cuantizacion mas agresiva |
| MLX-4bit | no disponible | no disponible | Formato MLX |
| MLX-3bit | no disponible | no disponible | Formato MLX |
| NVFP4 | no disponible | no disponible | Formato NVFP4 |
| GGUF | no disponible | no disponible | Formato GGUF |
| Basalt | no disponible | no disponible | Formato alternativo |

Comparacion del modelo base con alternativas de la misma categoria (datos de la model card del modelo base):

| Modelo | Terminal-Bench 4.1 | SWE-sweep | OSWorld V2.1 | Licencia |
|---|---:|---:|---:|---|
| DS-V4.1-Flash-1214 | 61,1 | 13,1 | 83,3 | MIT |
| Minimax M4 | 56,6 | 3,9 | 80,0 | no disponible |
| Kimi K3.1 Pro | 68,2 | 2,9 | 79,6 | no disponible |
| GPT 6.2 Sol | 61,5 | 11,6 | 75,5 | propietaria |
| Claude Opus 5.5 | 66,4 | 10,1 | 87,2 | propietaria |

## Limitaciones y advertencias

- La cuantizacion a 2,7 bpw introduce perdida de precision medible: KL de 0,095 en WikiText-2 y top-1 de 89,15% en texto reservado, inferior al modelo original FP8/MXFP4.
- El empaquetado depende de la libreria trellis y del servidor sushi; no es compatible con vLLM, llama.cpp ni TGI en su forma actual.
- Requiere hardware Apple Silicon de 256 GB de memoria unificada; el rendimiento en otras plataformas no esta documentado.
- El recuento de parametros del repo no esta verificado y no debe inferirse el tamano del modelo a partir de el.
- Riesgo de alucinacion: no se han publicado tasas especificas para este empaquetado; el modelo base reconoce que aun queda por detras de los modelos propietarios lideres.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue.
- La licencia MIT aplica al empaquetado, pero las condiciones del modelo base y de los datos de entrenamiento no estan detalladas en la informacion disponible; conviene verificar antes de uso comercial.
- El modelo base tiene un rendimiento inferior a GPT 6.2 Sol y Claude Opus 5.5 en THU-ResearchMath (65,7 frente a 86,2 y 81,3), por lo que no es adecuado para tareas matematicas de maxima exigencia sin verificacion humana.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Formato GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Formato MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Formato Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Formato Basalt: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Servidor sushi: https://github.com/beamivalice/sushi
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek AI: https://twitter.com/deepseek_ai
