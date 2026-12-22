# Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es un paquete cuantizado en formato Basalt v8 STQ del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por Xylolabs. No es un modelo nuevo: es una redistribucion optimizada para estaciones de trabajo con GPU NVIDIA Blackwell, orientada a reducir el peso en disco y en memoria manteniendo la fidelidad respecto al modelo original. El pipeline declarado es image-text-to-text, por lo que conserva la torre de vision en BF16 y el resto del modelo en cuantizaciones mixtas.

El modelo base es una revision de la familia DeepSeek-V4.1-Flash, disenada para tareas de agentes, razonamiento y codigo. Segun la model card del autor, el modelo base rinde a nivel de modelos abiertos varias veces mayores en tamano, aunque sigue por detras de los modelos propietarios lideres. El paquete Basalt combina tronco y cabeza en Q8_0, embeddings en Q6_K, Engram en Q5_K, un drafter DSpark en MXFP8 y expertos enrutados con trellis PAIR1 por experto.

La relevancia practica esta en el tamano: el repositorio ocupa 609,6 GB, pero los packs individuales permiten cargar 188,8 GiB (STQ-2.7bpw) o 127,1 GiB (STQ-1.75bpw) en memoria, algo inabordable para el modelo sin cuantizar en hardware de escritorio. La licencia es MIT, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con expertos enrutados (MoE) y drafter especulativo DSpark; detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE confirmada por la presencia de expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | STQ Basalt v8 con mezcla: Q8_0 (tronco y cabeza), Q6_K (embeddings), Q5_K (Engram), MXFP8 (drafter DSpark), BF16 (vision), PAIR1 trellis (expertos enrutados). Packs de 2,7 bpw y 1,75 bpw; tambien existen GGUF, NVFP4 y MLX 4/3 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt v8 STQ (`.basalt`), un unico fichero por pack |

## Arquitectura y entrenamiento

El paquete hereda la arquitectura del modelo base DeepSeek-V4.1-Flash-1214: un modelo multimodal con torre de vision y una parte de lenguaje basada en mezcla de expertos, con un componente llamado Engram y un drafter especulativo DSpark para decodificacion especulativa. La cuantizacion Basalt aplica precisiones distintas por componente: mantiene el tronco y la cabeza en Q8_0 para preservar la calidad de la salida, comprime los expertos enrutados con trellis PAIR1 por experto y deja la vision en BF16 sin cuantizar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La model card del paquete cuantizado no describe el proceso de entrenamiento, solo la conversion y la evaluacion de fidelidad. La innovacion tecnica destacable del pack es el uso de trellis PAIR1 por experto y la combinacion de cuantizaciones heterogeneas para bajar de 4,5 bits por peso sin degradar de forma apreciable la distribucion de salida.

## Capacidades

- Generacion de texto y razonamiento multi-paso, segun los benchmarks de agentes del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de vision en BF16.
- Codigo y tareas de ingenieria de software: el modelo base reporta resultados en Terminal-Bench y SWE-sweep.
- Razonamiento matematico y de investigacion: el modelo base reporta THU-ResearchMath.
- Uso de agentes y operacion de entornos: OSWorld V2.1 y Terminal-Bench 4.1 en el modelo base.
- Decodificacion especulativa mediante el drafter DSpark incluido en el pack.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de terminal y automatizacion de sistemas: el modelo base obtiene 61,1 en Terminal-Bench 4.1, por lo que el pack cuantizado es adecuado para ejecutar agentes que operan shells y entornos de linea de comandos en estaciones Blackwell.
- Ingenieria de software asistida: el modelo base reporta 13,1 en SWE-sweep; el pack permite desplegar un asistente de parcheo de codigo en local sin depender de APIs externas.
- Automatizacion de escritorio y tareas GUI: con 83,3 en OSWorld V2.1 en el modelo base, el pack sirve para agentes que controlan aplicaciones de escritorio en entornos aislados.
- Razonamiento cientifico y matematico asistido: 65,7 en THU-ResearchMath en el modelo base, util para asistencia a investigacion con contexto de imagenes y texto.
- Analisis de documentos con imagenes: al conservar la torre de vision en BF16, el pack mantiene la capacidad de leer capturas, diagramas y documentos escaneados junto con texto.
- Despliegue en estacion de trabajo Blackwell con un solo fichero: el pack STQ-1.75bpw carga en 127,1 GiB, lo que permite servir el modelo en una workstation con memoria suficiente sin infraestructura de cluster.
- Evaluacion comparativa de cuantizaciones: los packs Basalt incluyen metricas KL frente al upstream, utiles para estudiar el impacto de la cuantizacion en modelos MoE grandes.

## Benchmarks y rendimiento

Fidelidad de los packs Basalt respecto al modelo base, medida en 2x NVIDIA H200 sobre WikiText-2, chat y texto reservado (8.176 tokens por split, 40 prompts greedy):

| Pack | Fichero | Tamano en disco | Cargado | WikiText-2 KL | Chat KL | Held-out KL | Answer check |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | `DeepSeek-V4.1-Flash-1214-STQ-2.7bpw.basalt` | 337,92 GB | 188,8 GiB | 0,095238 | 0,053625 | 0,075499 | 40/40 |
| Xylolabs STQ-1.75bpw | `DeepSeek-V4.1-Flash-1214-STQ-1.75bpw.basalt` | 271,72 GB | 127,1 GiB | 0,285300 | 0,162303 | 0,172852 | 40/40 |

Rendimiento del modelo base DeepSeek-V4.1-Flash-1214 reportado en su model card:

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

## Requisitos de hardware

- VRAM estimada: 188,8 GiB para el pack STQ-2.7bpw y 127,1 GiB para el pack STQ-1.75bpw, segun los datos de carga publicados.
- GPU recomendadas: NVIDIA Blackwell (estaciones de trabajo), que es el objetivo declarado del pack. La evaluacion de fidelidad se realizo en 2x NVIDIA H200.
- Cabe en GPU de consumo: no disponible; los requisitos de memoria publicados superan la VRAM de cualquier GPU de consumo actual.
- Opciones de despliegue: servidor `basalt` del repositorio jesdga95/basalt, con soporte de una o varias GPU (`--gpu 0,1 --gpu-mode split`). Existen formatos alternativos GGUF, NVFP4 y MLX para otros entornos.
- Latencia y throughput: no disponibles. El pack incluye un drafter DSpark de decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | Terminal-Bench 4.1: 61,1; OSWorld V2.1: 83,3 | MIT | Hugging Face |
| Xylolabs Basalt STQ-2.7bpw | no disponible | no disponible | KL WikiText-2 0,095; answer check 40/40 | MIT | Hugging Face |
| Xylolabs Basalt STQ-1.75bpw | no disponible | no disponible | KL WikiText-2 0,285; answer check 40/40 | MIT | Hugging Face |
| Xylolabs GGUF / NVFP4 / MLX | no disponible | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita a variantes del mismo modelo base y a los formatos alternativos publicados por el mismo autor; no hay datos suficientes para comparar con modelos de otros desarrolladores en cuanto a parametros o contexto.

## Limitaciones y advertencias

- El pack STQ-1.75bpw introduce una divergencia KL mayor que el de 2.7bpw (0,285 frente a 0,095 en WikiText-2); en tareas sensibles conviene usar el pack de mayor precision.
- El modelo base reconoce en su propia model card que sigue por detras de los modelos propietarios lideres en varios benchmarks.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- El despliegue esta orientado a NVIDIA Blackwell; en otras GPU puede requerir los formatos alternativos (GGUF, NVFP4, MLX).
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base y de las dependencias del servidor `basalt`.
- El pack incluye un drafter especulativo DSpark en MXFP8; su comportamiento fuera de Blackwell no esta documentado.
- No se publican cifras de latencia ni throughput, por lo que la planificacion de capacidad en produccion requiere medicion propia.

## Enlaces

- Hugging Face del pack: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- DeepSeek-V4.1-Flash-1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-basalt/
- Servidor basalt: https://github.com/jesdga95/basalt
- Formato GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Formato NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Formato MLX-4bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Formato MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Sushi-STQ-2.7bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Sushi-STQ-1.75bpw: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-1.75bpw
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
