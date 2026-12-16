# scasella91/Inkling-2-Mini-GT-VQ4D-WebGPU

## Resumen

Inkling-2-Mini-GT-VQ4D-WebGPU es una exportación cuantizada del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `scasella91`. Se trata de un transformer con arquitectura MoE y capas repetidas en bucle (looped transformer): 24 capas físicas que se ejecutan hasta 48 visitas, con 128 expertos enrutados y enrutamiento top-8. El checkpoint reduce los 26,4B parámetros del modelo original a un núcleo de texto de 26,18B parámetros efectivos almacenados en 6,7084 GiB (2,201 bits por peso efectivos), mediante cuantización vectorial de red 4D (`D4/SO(4)`), rotación ortogonal por bloques `R_128` y escalado de expertos MoE que preserva la varianza.

El objetivo de esta exportación es ejecutar el modelo en el navegador mediante WebGPU y también en MLX sobre Apple Silicon, con un presupuesto de memoria reducido (2,78 GiB de buffers GPU en modo `hot_lru` con caché LRU de expertos fríos y KV cache cuantizada a 4 bits en `SO(4)`). La relevancia actual reside en que demuestra inferencia de un MoE de más de 26B parámetros en hardware de consumo y en navegador, con paridad verificada frente a la referencia MLX en decodificación greedy (`72/72` en el conjunto de paridad WebGPU).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas repetidas en bucle (24 capas físicas, 48 visitas), 128 expertos enrutados, top-8 |
| Parametros totales | 26,4B (modelo base); 26,18B en el núcleo de texto exportado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la KV cache se gestiona con 1.024 slots globales en el runtime WebGPU) |
| Tipos de cuantizacion | Cuantización vectorial 4D `D4/SO(4)` (`vq8`), rotación ortogonal por bloques `R_128`, KV cache 4-bit `SO(4)`; 2,201 bpw efectivos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (35 shards, máximo 228 MiB por shard), librería MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con mecanismo de bucle: las mismas 24 capas se visitan dos veces (48 visitas totales), lo que multiplica la profundidad efectiva sin aumentar el número de parámetros. Cada capa contiene 128 expertos enrutados con enrutamiento top-8. La exportación `GT-VQ4D` aplica una rotación ortogonal por bloques de tamaño 128 (`R_128`) antes de la cuantización vectorial sobre una red 4D `D4/SO(4)`, con un codebook antipodal de 4 dimensiones (`s127_beta`). El proceso de cuantización combina un Hessian por capa compartido con Block-CDQ y un problema MILP de doble mochila resuelto con HiGHS para asignar bits por bloque, más un escalado por fila de los expertos MoE que preserva la varianza sin coste en bytes.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si el modelo base empleó RLHF o DPO. La model card describe únicamente el proceso de cuantización y exportación, no el entrenamiento del modelo original. Como innovación técnica destacable, la exportación incluye una variante `HighIQ v2` (commit `25cefac`) que reduce la KL frente al profesor un 35,55% respecto a la v1 (`0,0928` frente a `0,1441` nats) y alcanza un 88,25% de acuerdo top-1 con el profesor, cerrando el 74,2% de la brecha de KL respecto a una referencia MLX de 2 bits de 9,06 GiB.

## Capacidades

- Generación de texto autoregresiva con razonamiento multi-paso gracias a las 48 visitas de capa en bucle.
- Generación de código y resolución de problemas matemáticos (evaluado en GSM8K y MBPP).
- Soporte de tool calling / function calling en formato JSON (100% de acierto en el conjunto Tool-JSON de 40 casos).
- Razonamiento de tipo ARC-Challenge y STEM (72,5% en el conjunto combinado de 160 casos).
- Ejecución en navegador vía WebGPU con streaming HTTP Range desde Hugging Face Hub y caché opcional en OPFS.
- Ejecución en Apple Silicon vía MLX/Metal.
- Capacidades de interpretabilidad mecánica en el estudio asociado: Causal Diff de 48 visitas, Direct Logit Attribution, clamping de 1.152 neuronas, activation patching entre dos prompts y overlays de pesos FP32 sin pérdida.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia en navegador sin servidor: el checkpoint se ejecuta en Chrome con WebGPU (probado en Apple Silicon M4 Pro) con 2,78 GiB de buffers GPU en modo `hot_lru` y streaming de pesos desde Hugging Face Hub mediante peticiones HTTP 206 Range, lo que permite demos interactivas sin infraestructura backend.
- Asistentes con tool calling en aplicaciones web: el 100% de acierto en Tool-JSON (40/40) lo hace adecuado para agentes que generan llamadas a funciones estructuradas en JSON desde el cliente.
- Estudio de interpretabilidad mecánica: el espacio de Hugging Face `Inkling-Atlas` permite ejecutar el checkpoint en el navegador con Causal Diff de 48 visitas, Direct Logit Attribution y clamping de neuronas, útil para investigación sobre circuitos internos de MoE.
- Evaluación de técnicas de cuantización: con 2,201 bpw efectivos y métricas de KL frente al profesor, sirve como banco de pruebas para comparar esquemas de cuantización vectorial y asignación de bits por bloque.
- Prototipado de agentes multi-paso en local: las 48 visitas de capa y el enrutamiento top-8 sobre 128 expertos permiten razonamiento iterativo en hardware de consumo sin GPU dedicada.
- Educación y demos de arquitecturas MoE en bucle: el modelo ilustra el patrón looped transformer con pesos compartidos entre visitas, útil para explicar eficiencia paramétrica en cursos y talleres.
- Validación de paridad entre backends: la paridad verificada entre WebGPU y MLX (72/72 en greedy) permite usar el checkpoint para testear implementaciones de kernels WebGPU y Metal.

## Benchmarks y rendimiento

Evaluación MLX/Metal con N = 400 y KL frente al profesor sobre 32 × 512:

| Modelo (eval MLX/Metal) | Disco GiB (% VI-2b) | bpw efectivos | KL profesor (nats) | GSM8K (N=120) | MBPP (N=80) | ARC+STEM (N=160) | Tool-JSON (N=40) | Pooled-400 |
|---|---|---|---|---|---|---|---|---|
| GT-VQ4D Act II (Hot-36+LRU-6 + GT-KV) | 6,708 (74,0%) | 2,201 | 0,14509 | 80,00% (96/120) | 65,00% (52/80) | 72,50% (116/160) | 100,00% (40/40) | no disponible en el extracto |
| GT-VQ4D HighIQ v2 (main, commit 25cefac) | 6,7084 | no disponible | 0,0928 | 73,3% (GSM8K-120) | no disponible | 90,0% (ARC-Challenge-80) | 100% (40/40) | no disponible |
| VI_Uniform_2bit (referencia) | 9,0633 | no disponible | 0,1093 | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas de la evaluación: la puerta preregistrada `W20-2` fue falsada; `Full-128` no alcanzó el suelo de 78% en GSM8K (72,50%) y ambos modos superaron el techo de 0,12 nats de KL (`Full-128 = 0,1441`, `Hot-36+GT-KV = 0,1451` frente a `VI_Uniform_2bit = 0,1093`; menor KL es mejor).

Rendimiento en Chrome WebGPU (Apple Silicon M4 Pro, media de 3 prompts de 32, 32 y 8 tokens generados):

| Modo | Prefill (tok/s) | Decode (tok/s) | submits/passes/mapAsync por token |
|---|---|---|---|
| hot_lru | 14,58 | 6,51 | 49/97/49, 50/98/49, 53/101/49 |
| full_gpu | 17,21 | 14,29 | 1/1/1 |

Paridad WebGPU: ambos modos coincidieron con la referencia greedy MLX GT-KV en 72/72 tokens generados. Frente a la referencia MLX exact-KV, el acuerdo fue de 56/72 (16/32 en el prompt de GSM8K, cuyo extracto de 32 tokens termina antes de la respuesta final). La compatibilidad con Safari no está verificada.

## Requisitos de hardware

- VRAM/buffers GPU en modo `hot_lru`: 2,7781 GiB de `GPUBuffer` rastreados (Dense 572,34 MiB, Hot-36 1.738,97 MiB, LRU 343,35 MiB, KV 173,06 MiB, Scratch 17,05 MiB) más 4,34 GiB de memoria host en CPU para shards fríos y 114,26 MiB de embeddings.
- VRAM/buffers GPU en modo `full_gpu`: 6,7695 GiB de `GPUBuffer` rastreados, sin readbacks intermedios por token.
- Tamaño total del checkpoint en disco: 6,7084 GiB en 35 shards, con shard máximo de 228 MiB.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada (probado en M4 Pro); no se han publicado pruebas en GPUs NVIDIA o AMD.
- Opciones de despliegue: MLX/Metal en Apple Silicon, WebGPU en Chrome (flags experimentales de WebGPU), y streaming desde Hugging Face Hub con HTTP Range y caché OPFS.
- Latencia y throughput: 14,58 tok/s de prefill y 6,51 tok/s de decode en `hot_lru`; 17,21 tok/s de prefill y 14,29 tok/s de decode en `full_gpu` (Chrome WebGPU, M4 Pro).
- Memoria JS reportada por Chrome: 9.038,98 MiB de heap tras la carga y 4.614,58 MiB en la muestra final (muestras de heap, no RSS del proceso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-GT-VQ4D-WebGPU | 26,18B texto (26,4B base) | no disponible | GSM8K 80,00%, MBPP 65,00%, ARC+STEM 72,50%, Tool-JSON 100% (Act II); HighIQ v2: GSM8K 73,3%, ARC-Challenge 90,0% | Apache 2.0 | Hugging Face, WebGPU, MLX |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face |
| VI_Uniform_2bit (referencia de cuantización) | no disponible | no disponible | KL profesor 0,1093 nats (mejor que GT-VQ4D Act II) | no disponible | no disponible |
| VI_Uniform_3bit (referencia de cuantización) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada; la comparativa se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- La puerta preregistrada `W20-2` fue falsada: `Full-128` no alcanzó el suelo de 78% en GSM8K (72,50%) y ambos modos superaron el techo de 0,12 nats de KL frente al profesor.
- El modo `hot_lru` degrada el rendimiento frente a `full_gpu` (6,51 frente a 14,29 tok/s de decode) y requiere 4,34 GiB adicionales de memoria host para shards fríos.
- La compatibilidad con Safari no está verificada; las pruebas se realizaron en Chrome headless con flags experimentales de WebGPU.
- La paridad frente a la referencia MLX exact-KV es parcial (56/72 tokens), con desacuerdo concentrado en el prompt de GSM8K cuyo extracto termina antes de la respuesta final.
- Las métricas de precisión (N = 400) y KL se midieron en MLX/Metal, no en WebGPU; el rendimiento en navegador puede diferir.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene licencia no disponible en la información proporcionada; conviene verificar las restricciones del modelo original antes de uso en producción.
- El checkpoint está cuantizado a 2,201 bpw efectivos, con pérdida de calidad medible frente al profesor (KL de 0,0928 a 0,1451 nats según variante).
- El tamaño de shard máximo (228 MiB) y los límites de `maxBufferSize` y `maxStorageBufferBindingSize` del adaptador WebGPU condicionan la viabilidad en GPUs con límites reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/scasella91/Inkling-2-Mini-GT-VQ4D-WebGPU
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Inkling Atlas (studio de interpretabilidad): https://huggingface.co/spaces/scasella91/Inkling-Atlas
- App standalone de Inkling Atlas: https://scasella91-inkling-atlas.static.hf.space/
- Inkling-2-Mini GT-VQ4D WebGPU Studio: https://huggingface.co/spaces/scasella91/Inkling-2-Mini-WebGPU-Studio
