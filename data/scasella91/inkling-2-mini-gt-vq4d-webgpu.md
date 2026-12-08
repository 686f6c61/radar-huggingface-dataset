# scasella91/Inkling-2-Mini-GT-VQ4D-WebGPU

## Resumen

Inkling-2-Mini-GT-VQ4D-WebGPU es una cuantizacion extrema del modelo thinkingmachines/Inkling-2-Mini, un transformer con arquitectura de mezcla de expertos (MoE) y passes en bucle (looped transformer) de 26.400 millones de parametros totales. El autor del artefacto, scasella91, aplica una tecnica propia denominada Geometry-Tuned VQ4D que combina una rotacion ortogonal por bloques de rango 128, cuantizacion vectorial sobre reticulos 4D (D4/SO(4)) y un esquema de cache por capas (Hot-36 / Cold-92) para reducir el checkpoint a 6,71 GiB, un 26% menos que la cuantizacion uniforme de 2 bits de MLX, manteniendo una calidad notablemente superior.

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo de 26.400 millones de parametros en un navegador mediante WebGPU, con un consumo de VRAM activa de 2,78 GiB en configuracion compatible con Safari y 6,77 GiB en modo GPU completa. El checkpoint esta disenado para Apple Silicon y para entornos WebGPU (Chrome y Safari), con un runtime propio que gestiona los expertos enrutados entre RAM del host, OPFS del navegador y VRAM de la GPU.

El modelo base es un MoE con 128 expertos enrutados, enrutamiento top-8 y 24 a 48 passes en bucle, orientado a razonamiento, generacion de codigo y llamadas a herramientas (tool calling). La cuantizacion preserva estas capacidades con una perdida de calidad medida y documentada frente a alternativas de 2 y 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con passes en bucle (looped transformer), 128 expertos enrutados, top-8 |
| Parametros totales | 26.400 millones (modelo base); checkpoint cuantizado de 7.203.037.126 bytes |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GT-VQ4D (vq8): rotacion ortogonal R_128 + cuantizacion vectorial 4D D4/SO(4) + 4-bit GT-KV; 2,20 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (35 shards, maximo 228 MiB por shard), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con 128 expertos enrutados y enrutamiento top-8, organizada en un esquema de passes en bucle que recorre las capas logicas entre 24 y 48 veces. Esta estructura de "looped transformer" reutiliza los mismos pesos en multiples iteraciones, lo que permite aumentar la profundidad efectiva sin incrementar el numero de parametros. El checkpoint cuantizado mantiene esta topologia y aplica sobre ella una rotacion ortogonal por bloques de rango 128 seguida de cuantizacion vectorial sobre el reticolo D4/SO(4) de 4 dimensiones, con un esquema de cuantizacion adicional de 4 bits para la cache KV (GT-KV).

El autor no documenta los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO); esa informacion corresponde a la model card de thinkingmachines/Inkling-2-Mini, que no se ha proporcionado. La innovacion tecnica del artefacto es la cuantizacion Geometry-Tuned: la calibracion se realizo con 64 secuencias de 512 tokens (32.768 tokens en total, incluyendo 6 dialogos con la etiqueta de invocacion de herramienta en JSON), con verificacion de cero solapamiento SHA-256 y cero solapamiento de subcadenas de 32 caracteres contra los conjuntos de evaluacion y de destilacion del profesor. El runtime WebGPU agrupa todas las visitas a capas logicas en una sola pasada de computo y un solo `queue.submit()` por token decodificado, sin sincronizaciones intermedias.

## Capacidades

- Generacion de texto y razonamiento multi-paso, incluyendo modo de pensamiento (etiquetas think) heredado del modelo base.
- Generacion de codigo, con resultados medidos en MBPP del 65,00% en la suite de evaluacion del autor.
- Razonamiento matematico, con un 80,00% en GSM8K (N=120) en la configuracion Hot-36+LRU-6.
- Tool calling y function calling: el modelo maneja la etiqueta de invocacion de herramienta en JSON y obtiene un 100,00% en la prueba Tool-JSON (N=40).
- Razonamiento cientifico y STEM, con un 72,50% en ARC+STEM (N=160).
- Ejecucion en navegador mediante WebGPU, con streaming de shards a OPFS y recarga sin trafico de red.
- Soporte de dos modos de ejecucion: Safari-Safe (VRAM activa <= 2,80 GiB) y Desktop Turbo (GPU completa, 6,77 GiB).

## Casos de uso

- Demos interactivas en navegador sin backend: el checkpoint se carga directamente en Chrome o Safari mediante WebGPU y OPFS, lo que permite ofrecer una demo publica de un modelo de 26.400 millones de parametros sin servidor GPU ni coste de inferencia en la nube.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden comparar GT-VQ4D frente a cuantizacion uniforme de 2 y 3 bits de MLX usando la suite de 400 ejemplos documentada, con resultados de significacion estadistica pareada (McNemar).
- Prototipado de agentes con tool calling en local: el 100% en Tool-JSON y el soporte de dialogos con invocacion de herramienta permiten probar flujos de agente en un portatil Apple Silicon sin infraestructura adicional.
- Asistencia de codigo en entornos con recursos limitados: el 65% en MBPP y el formato MLX permiten integrar el modelo en editores o pipelines locales en macOS con 16 GB o mas de RAM.
- Educacion e investigacion sobre arquitecturas MoE con passes en bucle: el checkpoint sirve para estudiar el comportamiento de un looped transformer de 128 expertos en hardware de consumo, con metricas de paridad frente a MLX.
- Inferencia en el borde (edge) con presupuesto de VRAM reducido: el modo Safari-Safe con 2,78 GiB de VRAM activa y los expertos frios en RAM del host permite desplegar el modelo en equipos con GPU integrada y 16 GB de memoria unificada.

## Benchmarks y rendimiento

Resultados de la suite bloqueada N=400 del autor (32 x 512 de destilacion del profesor, KL en nats):

| Modelo | Disco (GiB) | bpw ef. | VRAM activa | KL profesor | GSM8K (N=120) | MBPP (N=80) | ARC+STEM (N=160) | Tool-JSON (N=40) | Pooled-400 |
|---|---|---|---|---|---|---|---|---|---|
| GT-VQ4D High-IQ (Hot-36+LRU-6 + GT-KV, FP32 QMV) | 6,708 | 2,20 | 2,78 GiB WebGPU | 0,1451 | 80,00% | 65,00% | 72,50% | 100,00% | 76,00% |
| GT-VQ4D High-IQ (Full-128, BF16 gather_mm) | 6,708 | 2,20 | 6,77 GiB WebGPU | 0,1441 | 72,50% | 65,00% | 75,00% | 100,00% | 74,75% |
| VI_Uniform_2bit (MLX 2-bit estandar) | 9,063 | 2,97 | 9,06 GiB | 0,1093 | 39,17% | 63,75% | 73,75% | 100,00% | 64,00% |
| VI_Uniform_3bit (MLX 3-bit estandar) | 11,911 | 3,91 | 11,91 GiB | 0,0230 | 65,83% | 66,25% | 78,75% | 100,00% | 74,50% |
| Act I GT-VQ4D vq5 (Hot-64+LRU / Full-128) | 4,384 | 1,44 | 2,60 / 4,27 GiB | 0,8068 | 27,50% / 23,33% | 23,75% / 21,25% | 45,62% / 40,62% | 87,50% / 90,00% | 40,00% / 36,50% |

Rendimiento de decodificacion medido en Chrome WebGPU sobre Apple Silicon M4 Pro (media de 3 prompts, paridad greedy del 100% frente a MLX):

| Modo | Prefill | Decode |
|---|---|---|
| hot_lru (<= 2,80 GiB, compatible con Safari) | 14,58 tok/s | 6,51 tok/s |
| full_gpu (Desktop Turbo, Zero-IPC) | 17,21 tok/s | 14,29 tok/s |

Notas de significacion: frente a VI_Uniform_2bit, la configuracion Hot-36+LRU-6 mejora GSM8K en +40,83 pp (McNemar bilateral exacto, p = 1,54e-12) y Pooled-400 en +12,00 pp (p = 1,33e-07). La configuracion Full-128 mejora GSM8K en +33,33 pp (p = 4,62e-10) y Pooled-400 en +10,75 pp (p = 4,09e-07). La ventaja de Hot-36+LRU-6 sobre Full-128 en GSM8K (80,00% frente a 72,50%, p = 0,022) se atribuye a la acumulacion en float32 del kernel LRU frente a la acumulacion en bfloat16 de `mx.gather_mm`.

## Requisitos de hardware

- VRAM activa en WebGPU: 2,78 GiB en modo Safari-Safe (Dense 572,34 MiB, Hot-36 1.738,97 MiB, LRU 343,35 MiB, KV 173,06 MiB, scratch 17,05 MiB, embeddings offloaded a CPU).
- VRAM activa en modo Desktop Turbo: 6,77 GiB, con todos los buffers por debajo de 230 MiB.
- RAM del host: 16 GB o mas para el modo con expertos frios en RAM (Cold-92 ocupa 4,34 GiB); en equipos con menos RAM se recurre a OPFS mediante `File.slice()` o HTTP 206 Range.
- GPU compatibles: Apple Silicon (M4 Pro medido), con soporte de WebGPU en Chrome y Safari; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo con memoria unificada de 16 GB o mas; el limite de buffer de 228 MiB cumple la restriccion de Safari (maxBufferSize de 256 MiB).
- Opciones de despliegue: runtime WebGPU propio del autor (via Hugging Face Spaces), MLX en macOS (por la libreria del checkpoint) y navegador con WebGPU habilitado.
- Throughput medido: 6,51 tok/s en decodificacion con expertos frios en RAM y 14,29 tok/s en modo GPU completa sobre M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-GT-VQ4D-WebGPU | 26,4B (MoE, 128 expertos, top-8) | no disponible | Apache-2.0 | Hugging Face (7,2 GB) | Cuantizacion 2,20 bpw, ejecutable en navegador |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | no disponible | Apache-2.0 | Hugging Face | Pesos sin cuantizar; referencia de calidad |
| VI_Uniform_2bit (MLX 2-bit estandar) | 26,4B | no disponible | Apache-2.0 | MLX | 9,06 GiB, Pooled-400 del 64,00% |
| VI_Uniform_3bit (MLX 3-bit estandar) | 26,4B | no disponible | Apache-2.0 | MLX | 11,91 GiB, Pooled-400 del 74,50% |

## Limitaciones y advertencias

- La informacion de benchmarks procede exclusivamente del autor del checkpoint; no se han publicado resultados independientes que validen la suite N=400 ni las cifras de latencia.
- La cuantizacion a 2,20 bpw introduce perdida de calidad respecto al modelo base: el KL frente al profesor es de 0,1451 nats, superior al 0,0230 de la cuantizacion de 3 bits, aunque con mejor rendimiento agregado en la suite medida.
- El checkpoint esta disenado para MLX y WebGPU; no se documenta compatibilidad con llama.cpp, vLLM, TGI ni con GPUs NVIDIA.
- El modo Safari-Safe depende de mantener los expertos frios en RAM del host; en equipos con menos de 16 GB el rendimiento cae al acceso a OPFS o HTTP Range, con latencia no cuantificada.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base en la documentacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del checkpoint cuantizado en produccion.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 8 de diciembre de 2026; se trata de un artefacto reciente sin validacion de la comunidad.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/scasella91/Inkling-2-Mini-GT-VQ4D-WebGPU
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo en navegador (WebGPU Studio): https://huggingface.co/spaces/scasella91/Inkling-2-Mini-WebGPU-Studio
