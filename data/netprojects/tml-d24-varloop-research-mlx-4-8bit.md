# netprojects/TML-d24-varloop-research-MLX-4-8bit

## Resumen

TML-d24-varloop-research-MLX-4-8bit es una cuantizacion en formato MLX para Apple Silicon del modelo de investigacion TML-d24-varloop-research de Thinking Machines. Se trata de una variante "variable-loop" de su modelo Inkling 2 Mini: un transformer de mezcla de expertos (MoE) de 26.400 millones de parametros en el que las doce capas centrales pueden ejecutarse entre 1 y 5 veces por token en inferencia (3 pasadas por defecto). Esta cuantizacion conserva los expertos enrutados exactamente como se publicaron: NVFP4 de 4 bits en las capas 0-19 y MXFP8 de 8 bits en las capas 20-23, reempaquetados en los formatos nativos nvfp4/mxfp8 de MLX sin alterar ningun valor. La atencion, los embeddings, la capa de salida y el codificador visual se mantienen en bf16.

El modelo es multimodal (image-text-to-text) e incluye un borrador MTP/DSpark para decodificacion especulativa. Su interes reside en que permite ajustar el coste computacional por token en tiempo de inferencia: menos pasadas reducen la latencia y mas pasadas mejoran el recuerdo en contextos largos, con un pico de rendimiento en tareas de recuperacion de agujas multiples a 256K-1M tokens. Thinking Machines lo publica como artefacto de investigacion y recomienda Inkling 2 Mini para produccion. El repositorio ocupa 20,2 GB (19,5 GB de pesos mas 0,64 GB del borrador).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle variable (inkling2_loop), 12 capas centrales repetibles de 1 a 5 pasadas |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks cubren hasta 1M tokens) |
| Tipos de cuantizacion | Expertos enrutados: NVFP4 (4 bits) en capas 0-19 y MXFP8 (8 bits) en capas 20-23; atencion, embeddings, capa de salida y codificador visual en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX nativo), mas borrador MTP en mtp.safetensors |
| Libreria | mlx (requiere inkling2-mlx v0.2.9) |
| Modelo base | thinkingmachines/TML-d24-varloop-research (revision 91a57fe) |
| Tamano del repositorio | 20,2 GB (19,5 GB + 0,64 GB de borrador) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con un mecanismo de bucle variable: las doce capas intermedias pueden ejecutarse un numero configurable de pasadas por token (de 1 a 5, con 3 como valor por defecto). El numero de pasadas se controla mediante la variable de entorno `INKLING2_LOOP_PASSES` o mediante `loop_num_passes` en `text_config` de `config.json`. Incluye un codificador visual para entrada de imagen y un borrador MTP/DSpark entrenado con 3 pasadas, que solo carga con ese numero de pasadas. La cuantizacion de los expertos es sin perdida: los valores NVFP4 y MXFP8 publicados por el autor se mantienen identicos tras el reempaquetado a los formatos nativos de MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona que el borrador MTP/DSpark fue entrenado con 3 pasadas y que el codigo del bucle se verifico contra la implementacion de Transformers de Thinking Machines (5.24.1) en un modelo aleatorio pequeno, con una diferencia maxima de logits de 3,6e-6 en 1, 2, 3, 4 y 5 pasadas, tanto en prompts completos como en generacion con cache.

## Capacidades

- Generacion de texto y razonamiento con modo de "thinking" configurable mediante `reasoning_effort` (valores: none, minimal, low, medium, high por defecto, xhigh, max, o un numero de 0.0 a 0.99).
- Comprension de imagenes (pipeline image-text-to-text) mediante codificador visual en bf16.
- Generacion de codigo y resolucion de tareas de ingenieria de software (SWE-bench Verified y SWE-bench Pro v2 Hard en los benchmarks del autor).
- Razonamiento matematico (GSM8K) y cientifico (GPQA Diamond).
- Recuerdo en contexto largo, con rendimiento creciente al aumentar las pasadas en MRCR v2 8-needle a 256K-1M tokens y GraphWalks BFS 1M.
- Soporte de tool calling y function calling (verificado en la build: el modelo nombro el cuadrado rojo y el circulo azul de una imagen de prueba y el borrador MTP cargo y genero con un prompt de codigo).
- Decodificacion especulativa mediante borrador MTP/DSpark (solo a 3 pasadas), con `draft_block_size` configurable.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Recuperacion de informacion en documentos extensos: con 4 pasadas, el modelo alcanza un 93,4% en MRCR v2 8-needle a 256K-512K tokens y un 81,4% a 512K-1M, lo que lo hace adecuado para tareas de "needle in a haystack" sobre corpus de cientos de miles de tokens en equipos Apple Silicon.
- Analisis de grafos y recorridos sobre contexto de 1M tokens: GraphWalks BFS 1M sube del 5,7% con 1 pasada al 57,8% con 5 pasadas, por lo que puede emplearse en tareas de navegacion de estructuras de datos extensas donde la precision depende del numero de pasadas.
- Agentes de ingenieria de software: con 3 pasadas obtiene 78,7% en SWE-bench Verified (solo bash) y 78,9% en SWE-bench Pro v2 Hard, lo que permite integrarlo en pipelines de resolucion automatica de incidencias y parches sobre repositorios.
- Procesamiento de documentos con imagenes (OCR y extraccion estructurada): OmniDocBench v1.6 alcanza 92,1% con 3 pasadas, adecuado para digitalizacion de facturas, formularios y documentos tecnicos en local.
- Asistente multimodal en local para Apple Silicon: al ejecutarse con MLX sobre memoria unificada, permite desplegar un modelo de 26,4B con vision y tool calling en un MacBook Pro sin GPU dedicada, usando `mlx_vlm.server` como servidor compatible con API.
- Prototipado de investigacion sobre bucle variable: permite comparar el efecto del numero de pasadas (1 a 5) sobre calidad y latencia sin cambiar de modelo, util para estudiar el equilibrio entre coste y rendimiento en arquitecturas recurrentes.
- Generacion de codigo asistida con decodificacion especulativa: el borrador MTP/DSpark a 3 pasadas acelera la generacion en prompts de codigo, integrable en editores o herramientas de autocompletado locales.

## Benchmarks y rendimiento

Resultados publicados por Thinking Machines (arneses y ajustes propios del autor):

| Benchmark | Inkling 2 Mini | 1 pasada | 2 pasadas | 3 pasadas | 4 pasadas | 5 pasadas |
|---|---|---|---|---|---|---|
| SWE-bench Verified (solo bash) | 79,2% | 56,3% | 76,5% | 78,7% | 79,3% | 79,6% |
| SWE-bench Pro v2 Hard | 77,9% | 39,7% | 69,1% | 78,9% | 76,0% | 78,4% |
| GPQA Diamond | 86,6% | 69,6% | 79,2% | 84,2% | 81,9% | 83,1% |
| MMMU Pro | 74,9% | 63,6% | 69,8% | 71,4% | 72,1% | 73,2% |
| OmniDocBench v1.6 | 92,8% | 86,6% | 90,5% | 92,1% | 91,8% | 92,5% |
| MRCR v2 8-needle, 256K-512K | 46,4% | 26,2% | 65,2% | 89,2% | 93,4% | 92,1% |
| MRCR v2 8-needle, 512K-1M | 37,7% | 20,6% | 49,7% | 72,3% | 81,4% | 79,9% |
| GraphWalks BFS 1M | 50,0% | 5,7% | 39,4% | 52,1% | 56,2% | 57,8% |

Verificaciones de la cuantizacion realizadas por el autor de la build:

| Prueba | Resultado |
|---|---|
| Mismo siguiente token que la build 4-bit (3 pasadas) | 93,2% de posiciones, KL media 0,014 |
| GSM8K, 20 preguntas fijas (reasoning none, greedy) | 4/8-bit: 15/20 a 2 pasadas, 16/20 a 3 pasadas, 16/20 a 5 pasadas; 4-bit: 14/20 a 3 pasadas |
| Repack sin perdida | Valores NVFP4/MXFP8 de los expertos sin cambios respecto a la publicacion original |
| Codigo del bucle frente a Transformers 5.24.1 | Diferencia maxima de logits 3,6e-6 en 1-5 pasadas |

Velocidad medida en MacBook Pro M5 Max (128 GB), 26 de noviembre de 2026, prueba corta (dos prompts, 128 tokens, greedy, reasoning none; indicativa, no es un benchmark en maquina inactiva):

| Pasadas | Pasadas de capa por token | Generacion 4/8-bit (tok/s) | Generacion 4-bit (tok/s) |
|---|---|---|---|
| 1 | 24 | 97,7 | no disponible |
| 2 | 36 | 69,3 | 117,3 |
| 3 (por defecto) | 48 | 51,6 | 85,5 |
| 4 | 60 | 42,2 | no disponible |
| 5 | 72 | 35,3 | 54,2 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,5 GB de pesos mas 0,64 GB de borrador MTP, a los que hay que sumar la cache KV y el codificador visual; en la practica se midio en un MacBook Pro M5 Max con 128 GB de memoria unificada.
- GPU recomendadas: exclusivamente Apple Silicon con MLX (el repositorio esta etiquetado con apple-silicon y usa la libreria mlx); no hay soporte indicado para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se proporcionan requisitos minimos exactos de memoria.
- Opciones de despliegue: `mlx_vlm.server` para servidor HTTP, `mlx_vlm.load` y `generate` en Python, y la libreria fork `inkling2-mlx` v0.2.9 (MLX-VLM con soporte de Inkling; la version estandar de MLX-VLM rechaza checkpoints de bucle variable). Requiere instalar torch y torchvision (solo para el procesador de imagen en CPU).
- Latencia y throughput: 51,6 tok/s a 3 pasadas (configuracion por defecto) y 97,7 tok/s a 1 pasada en M5 Max con la build 4/8-bit; la build 4-bit alcanza 85,5 tok/s a 3 pasadas. La decodificacion especulativa con el borrador MTP solo esta disponible a 3 pasadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research-MLX-4-8bit (esta ficha) | 26,4B MoE, bucle variable 1-5 pasadas | no disponible (benchmarks hasta 1M) | SWE-bench Verified 78,7% a 3 pasadas; MRCR v2 256K-512K 89,2% a 3 pasadas | Apache 2.0 | Hugging Face, formato MLX |
| TML-d24-varloop-research-MLX-4bit | 26,4B MoE, bucle variable | no disponible | Mismo siguiente token en 93,2% de posiciones; GSM8K 14/20 a 3 pasadas | Apache 2.0 | Hugging Face, formato MLX (16,5 GB + 0,64 GB) |
| Inkling 2 Mini | no disponible (misma familia) | no disponible | SWE-bench Verified 79,2%; GPQA Diamond 86,6%; MMMU Pro 74,9%; MRCR v2 256K-512K 46,4% | no disponible | Recomendado por Thinking Machines para produccion |
| thinkingmachines/TML-d24-varloop-research (original) | 26,4B MoE, bucle variable | no disponible | Igual que la tabla de resultados del autor | Apache 2.0 | Hugging Face, formato original (NVFP4/MXFP8) |

## Limitaciones y advertencias

- Es un artefacto de investigacion: Thinking Machines recomienda Inkling 2 Mini para uso en produccion, por lo que no debe asumirse estabilidad de API ni soporte a largo plazo.
- La decodificacion especulativa con el borrador MTP/DSpark solo funciona a 3 pasadas; con otro numero de pasadas hay que desactivarla.
- La libreria estandar MLX-VLM rechaza los checkpoints de bucle variable; es obligatorio usar `inkling2-mlx` v0.2.9, lo que anade una dependencia de un fork mantenido por el autor de la cuantizacion.
- El rendimiento depende fuertemente del numero de pasadas: con 1 pasada, SWE-bench Pro v2 Hard cae al 39,7% y GraphWalks BFS 1M al 5,7%; con 5 pasadas la generacion baja a 35,3 tok/s.
- Las mediciones de velocidad son indicativas (dos prompts, 128 tokens, maquina no inactiva) y no constituyen un benchmark reproducible.
- No se dispone de informacion sobre sesgos, idiomas soportados, composicion del dataset de entrenamiento ni riesgos de alucinacion especificos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero al ser un modelo de investigacion no se garantiza la idoneidad para entornos regulados sin evaluacion adicional.
- Las etiquetas think del modo de razonamiento pueden generar respuestas largas; es necesario fijar `max_tokens` para evitar generaciones excesivas.
- El repositorio ocupa 20,2 GB, por lo que el espacio en disco y la memoria unificada disponible son factores limitantes en equipos Apple Silicon de gama baja.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/netprojects/TML-d24-varloop-research-MLX-4-8bit
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Build 4-bit alternativa: https://huggingface.co/netprojects/TML-d24-varloop-research-MLX-4bit
- Inkling 2 Mini (MLX 4/8-bit): https://huggingface.co/netprojects/Inkling-2-Mini-MLX-4-8bit
- Repositorio inkling2-mlx: https://github.com/internet-projects/inkling2-mlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
