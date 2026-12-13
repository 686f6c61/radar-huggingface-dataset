# Xylolabs/ETA0-27B-MLX-3bit

## Resumen

ETA0-27B-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo OpenMOSS-Team/ETA0-27B, un modelo de agente encarnado (embodied agent) de 27 000 millones de parametros desarrollado por el equipo OpenETA del Shanghai Innovation Institute. El modelo original es un derivado afinado de Qwen3.8-27B y esta disenado para leer multiples vistas de camara y el estado de un robot, razonar sobre el siguiente paso y emitir llamadas a herramientas estructuradas que el entorno OpenETA ejecuta para devolver observaciones. Esta version cuantizada, publicada por Xylolabs, reduce el peso a 14,57 GB (por debajo de 4,5 bits por peso) para uso en entornos con memoria limitada.

La relevancia de esta ficha reside en que combina dos piezas: por un lado, un modelo de agente encarnado con capacidades de vision y tool calling orientado a manipulacion robotica; por otro, una tecnica de cuantizacion agresiva (Full-Hessian OBS con refit Gauss-Seidel y reconstruccion por bloques) que busca preservar la fidelidad del BF16 original con una penalizacion de calidad medida y documentada. El resultado es un checkpoint que cabe en hardware de consumo y que mantiene las torres de vision en BF16 sin modificar.

La model card reporta una divergencia KL media de 0,168206 frente a la referencia BF16 y un 88,83 % de acuerdo top-1, con una comprobacion de respuestas de 38/40 frente a 38/40 del BF16. No se han publicado resultados de benchmarks del modelo base en la informacion disponible, solo los resultados de simulacion del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.8-27B), con torre de vision y modulo MTP; cuantizacion MLX |
| Parametros totales | 27 356 728 560 (27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX, Full-Hessian OBS, Gauss-Seidel refit, reconstruccion por bloques); torre de vision en BF16 sin modificar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con `model-vision.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal derivado de Qwen3.8-27B, con una torre de vision (`vision_tower.*`, 27 capas en BF16) que procesa multiples vistas de camara junto con el estado del robot. El checkpoint original incluye un modulo MTP (multi-token prediction), aunque en el repositorio upstream `OpenMOSS-Team/ETA0-27B@00420b36a47d` los pesos `mtp.layers.0.*` estan a cero (`min=0, max=0, std=0`), por lo que esta version cuantizada los omite. El modelo original fue afinado a partir de Qwen3.8-27B; la model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni si hubo RLHF o DPO.

La cuantizacion aplicada por Xylolabs emplea Full-Hessian OBS (Optimal Brain Surgeon), refit Gauss-Seidel y reconstruccion por bloques para minimizar la perdida de fidelidad a 3 bits. La torre de vision se mantiene en BF16 sin tocar (333 tensores en `model-vision.safetensors`). Las mediciones de precision se realizaron en una NVIDIA H200 con el backend CUDA de MLX (mlx 0.32.5, mlx-lm 0.32.3.dev27+g7b35ab571), no en Apple Silicon. La inferencia con entrada de imagen no fue ejecutada segun la model card.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) activable.
- Procesamiento de imagen y texto (`image-text-to-text`): lectura de multiples vistas de camara junto con estado del robot.
- Emision de llamadas a herramientas estructuradas en XML (tool calling verificado en la model card).
- Razonamiento encarnado: el modelo propone el siguiente paso, OpenETA ejecuta la llamada y devuelve observaciones para que el modelo compruebe el resultado y ajuste la accion siguiente.
- Capacidades conversacionales multi-turno.
- Capacidades multilingues: no especificadas en la informacion disponible.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo lee varias vistas de camara y el estado del robot, razona el siguiente paso y emite tool calls que el bucle de control OpenETA ejecuta; encaja por su entrenamiento especifico en LIBERO, LIBERO-Pro y RoboCasa Cosmos.
- Evaluacion de agentes encarnados en entornos de investigacion: permite reproducir el bucle percepcion-razonamiento-accion con un checkpoint que cabe en memoria limitada, util para iterar sobre politicas sin acceso a GPUs de gran capacidad.
- Prototipado de pipelines de vision-lenguaje-accion en estaciones de trabajo: al ocupar 14,57 GB, se puede cargar en equipos con VRAM moderada para pruebas de integracion con el repositorio OpenETA.
- Generacion de llamadas a herramientas estructuradas: el soporte de XML tool-call verificado permite integrarlo en orquestadores que esperan salidas parseables para ejecutar acciones.
- Razonamiento con modo de pensamiento para tareas de planificacion: los 7 prompts de razonamiento con thinking habilitado de la comprobacion de respuestas sugieren uso en cadenas de decision multi-paso.
- Investigacion sobre cuantizacion: el checkpoint sirve como caso de estudio de cuantizacion a 3 bits con metricas KL y acuerdo top-1 publicadas frente a BF16, 4, 6 y 8 bits.

## Benchmarks y rendimiento

Resultados de simulacion del checkpoint original (OpenMOSS-Team/ETA0-27B), no del cuantizado:

| Benchmark | Episodios validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Total | 1307 / 1638 | 79,79 % | no disponible |

Desglose LIBERO: 100/100 Spatial, 98/100 Object, 96/100 Goal, 65/100 LIBERO-10.

Metricas de fidelidad de la cuantizacion (referencia BF16 en GPU, MLX CUDA):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 3-bit | 14,57 GB | 0,063745 | 89,20 % | 0,332308 | 88,61 % | 0,108564 | 88,83 % | 0,168206 | 38/40 |
| MLX 4-bit | 17,382 GB | 0,016921 | 94,48 % | 0,165136 | 93,16 % | 0,034248 | 93,95 % | 0,072102 | 38/40 |
| MLX 6-bit | 23,419 GB | 0,001730 | 97,81 % | 0,050398 | 97,08 % | 0,002776 | 98,05 % | 0,018302 | 38/40 |
| MLX 8-bit | 29,704 GB | 0,000693 | 98,39 % | 0,031664 | 98,08 % | 0,000685 | 98,81 % | 0,011014 | 39/40 |

La comprobacion de respuestas consta de 40 items (33 prompts normales y 7 de razonamiento con thinking, decodificacion greedy). El 3-bit pierde 1 de 38 respecto a BF16 y no registra regresiones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,57 GB de pesos en 3 bits; el uso real depende de la longitud de contexto y del backend.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de KL con MLX CUDA); cualquier GPU con al menos ~16 GB de VRAM para cargar los pesos.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (por ejemplo RTX 4080/4090 de 16-24 GB), siempre que el contexto no sea muy largo.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`, carga con `strict=True`); el backend CUDA de MLX es el usado en las mediciones. No se documentan otras opciones como vLLM, llama.cpp u Ollama para este formato MLX.
- Latencia y throughput: no disponibles. Los tiempos de la tabla de simulacion incluyen simulacion e inferencia y no aíslan el coste del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-MLX-3bit | 27,36 B | no disponible | MLX safetensors 3-bit | apache-2.0 | Hugging Face |
| Xylolabs/ETA0-27B-MLX-4bit | 27,36 B | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face |
| Xylolabs/ETA0-27B-MLX-6bit | 27,36 B | no disponible | MLX safetensors 6-bit | apache-2.0 | Hugging Face |
| Xylolabs/ETA0-27B-MLX-8bit | 27,36 B | no disponible | MLX safetensors 8-bit | apache-2.0 | Hugging Face |
| OpenMOSS-Team/ETA0-27B (BF16) | 27,36 B | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |

No se dispone de comparacion con modelos de agente encarnado de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una divergencia KL media de 0,168206 frente a BF16, notablemente superior a la de 4 bits (0,072102) y muy superior a la de 8 bits (0,011014); para tareas sensibles a la fidelidad conviene valorar 4 bits o superior.
- La inferencia con entrada de imagen no fue ejecutada por el autor de la cuantizacion; solo se verifico la carga y generacion de texto. El comportamiento real con vision no esta validado en esta version.
- Las metricas de fidelidad se midieron en NVIDIA H200 con MLX CUDA, no en Apple Silicon; el rendimiento en hardware Apple no esta caracterizado.
- Los pesos MTP del modelo upstream estan a cero y se omiten; cualquier funcionalidad que dependiera de MTP no esta disponible.
- Los resultados de simulacion (79,79 % global) corresponden al checkpoint original en el setup del equipo y no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un derivado de Qwen3.8-27B, hereda los sesgos del modelo base, no cuantificados aqui.
- La licencia apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion al modelo base OpenMOSS-Team/ETA0-27B.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-4bit
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-6bit
- Cuantizacion MLX 8-bit: https://huggingface.co/Xylolabs/ETA0-27B-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-27B-MLX-3bit/blob/main/BENCHMARKS.md
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
