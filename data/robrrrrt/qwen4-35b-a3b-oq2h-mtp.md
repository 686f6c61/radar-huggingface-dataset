# robrrrrt/Qwen4-35B-A3B-oQ2h-mtp

## Resumen

Qwen4-35B-A3B-oQ2h-mtp es una cuantización de precisión mixta (aproximadamente 2 bits efectivos) del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario robrrrrt. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 000 millones de parámetros totales y 3000 millones activos por token, según indica el identificador del modelo base. Esta ficha se centra en el checkpoint cuantizado, no en el modelo original.

La relevancia de esta publicación es doble. Por un lado, emplea el escritor oQh v2 de oMLX, un esquema de cuantización con códigos trellis para los expertos enrutados, y demuestra que es posible generar estos checkpoints en Linux con CUDA en lugar de en un Mac. Por otro lado, conserva tanto la cabeza MTP (multi-token prediction) como la torre de visión, lo que permite decodificación especulativa y entrada multimodal.

El checkpoint está en fase beta según su autor, se ha probado únicamente en Apple silicon (M5 Max de 48 GB) con la aplicación oMLX, y no cuenta con benchmarks de calidad publicados. Requiere una build de oMLX que lea el formato oQh v2; ni mlx-lm estándar ni mlx-vlm pueden cargarlo. El tamaño del repositorio es de 27,3 GB, de los cuales 12,8 GB corresponden a la tabla de embeddings n-gram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), segun el identificador del modelo base Qwen4-35B-A3B |
| Parametros totales | 35 000 millones (segun el identificador del modelo base; recuento no verificado por el autor) |
| Parametros activos | 3000 millones (segun el identificador del modelo base) |
| Longitud de contexto | 1024K tokens como limite del modelo; el contexto maximo sostenible depende de la memoria del dispositivo |
| Tipos de cuantizacion | Precision mixta oQh v2 con codigos trellis en los expertos enrutados; media efectiva de 3,180 bits/peso (excluyendo la tabla de embeddings n-gram) o 3,836 bits/peso para el checkpoint completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx); requiere oMLX con soporte de oQh v2 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35 000 millones de parámetros totales y 3000 millones activos, según el identificador del repositorio. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) en la documentación proporcionada.

La contribución técnica de este checkpoint es el proceso de cuantización. Se generó con el escritor oQh v2 de oMLX v0.8.6rc1 (rama `feat/standalone-cuda-oqh`, commit `f7239fd0`), ejecutado en Linux sobre una NVIDIA H200 de 140 GiB. Las matrices de Gram y la retroalimentación de error se calcularon con el backend CUDA de MLX, la búsqueda trellis se ejecutó en un helper CUDA y las factorizaciones en NumPy sobre CPU. La calibración usó 128 muestras de 512 tokens y se forzó precisión completa en float32 (`MLX_ENABLE_TF32=0`). Los expertos enrutados se almacenan como códigos trellis v2 (`tq_words`, signos de rotación y escalas de fila por experto), un formato incompatible con las herramientas estándar. El checkpoint incluye la cabeza MTP actualizada publicada por Qwen el 2026-12-07 y la torre de visión.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B.
- Generación de código: en las pruebas del autor resolvió tareas de programación de pequeño tamaño (8 de 10 tareas con tests propios).
- Entrada multimodal: incluye la torre de visión del modelo base.
- Decodificación especulativa mediante la cabeza MTP incluida, con una tasa de aceptación de tokens redactados del 77-81 % según el autor.
- Capacidad de contexto largo: el modelo base admite hasta 1024K tokens, limitado en la práctica por la memoria del dispositivo.
- Soporte de tool calling y comportamiento de agente: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple silicon con memoria limitada: el checkpoint ocupa 25,98 GB cargado y permite ejecutar un MoE de 35B en un Mac de 48 GB, algo inviable con pesos en bfloat16. Adecuado para desarrolladores que quieren probar modelos grandes en hardware de consumo.
- Generación de código asistida en local: el autor verificó que resuelve tareas de programación con tests propios; encaja en flujos de autocompletado o generación de scripts en entornos sin GPU dedicada.
- Decodificación especulativa con MTP: la cabeza MTP incluida acelera la generación (185-200 tokens/s en M5 Max), útil en aplicaciones interactivas donde la latencia importa.
- Prototipado de aplicaciones multimodales: la torre de visión incluida permite experimentar con entrada de imágenes en local, aunque no hay benchmarks de calidad publicados.
- Investigación sobre cuantización extrema: sirve como referencia para estudiar el impacto de la cuantización a ~2-3 bits efectivos en modelos MoE, comparando con las builds de 3 bits del mismo autor.
- Evaluación de contextos largos: con una caché KV de ~2,5 GiB por 128K tokens en fp16, permite experimentar con ventanas de contexto amplias dentro de los límites de memoria del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta únicamente pruebas cualitativas propias:

| Prueba | Resultado |
|---|---|
| Parser de duraciones ISO-8601 (4 ejecuciones) | 3 de 4 correctas |
| Conjunto de 10 tareas de código con tests propios | 8 de 10 correctas |
| Comparación con build oQ2h hecha en Mac | 1 de 4 y 7 de 10 |
| Comparación con build oQ3e (unos 3,5 GB mayor) | 2 de 4 y 8 de 10 |
| Comparación con build oQ3h | 1 de 4 y 8 de 10 |
| Tasa de aceptación de tokens MTP | 77-81 % |
| Velocidad de decodificación (M5 Max, 48 GB) | 185-200 tokens/s |

El propio autor advierte que cuatro ejecuciones por build constituyen una muestra pequeña y que estos datos son indicativos, no un benchmark.

## Requisitos de hardware

- Tamaño del repositorio: 27,3 GB; tamaño cargado en memoria: 25,98 GB (medido en oMLX).
- VRAM/RAM estimada: al menos 26 GB libres para los pesos, más la caché KV (~2,5 GiB por 128K tokens en fp16) y el overhead del runtime.
- Probado en Apple M5 Max de 48 GB con macOS 27.2.1 y la aplicación oMLX 0.8.6rc1 (build local), mlx 0.32.5, mlx-lm 0.32.3.dev8 y mlx-vlm 0.8.1.
- La cuantización se generó en una NVIDIA H200 de 140 GiB con driver 580.196.07, pero no se documenta la inferencia en GPU CUDA.
- Cabe en GPUs de consumo con 32 GB o más de memoria unificada o VRAM; no se especifican modelos concretos de GPU de consumo probados.
- Opciones de despliegue: exclusivamente oMLX con soporte de oQh v2 y el paquete `xgrammar`; es necesario activar «Trust remote code». No es compatible con mlx-lm ni mlx-vlm estándar, ni se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 185-200 tokens/s de decodificación en M5 Max con lote de 1 y guardia de memoria agresiva. Desactivar MTP ahorra unos 0,7 GB a costa de velocidad, sin cambiar la calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2h-mtp (este) | 35B totales / 3B activos | 1024K (limite del modelo) | oQh v2, ~3,18 bits/peso efectivos | Apache 2.0 | MLX, requiere oMLX con oQh v2 |
| Build oQ2h hecha en Mac (mismo autor) | 35B / 3B | 1024K | oQh, ~2 bits | Apache 2.0 | MLX con oMLX |
| Build oQ3e (mismo autor) | 35B / 3B | 1024K | oQh, ~3 bits, unos 3,5 GB mayor | Apache 2.0 | MLX con oMLX |
| Build oQ3h (mismo autor) | 35B / 3B | 1024K | oQh, ~3 bits | Apache 2.0 | MLX con oMLX |

No se dispone de datos sobre alternativas de otros autores con los que comparar parámetros, rendimiento y disponibilidad.

## Limitaciones y advertencias

- Estado beta: el autor indica que el conversor CUDA independiente no es una release de oMLX y que no hay benchmarks de calidad.
- Compatibilidad restringida: solo carga en builds de oMLX que lean oQh v2; mlx-lm y mlx-vlm estándar fallan. Requiere «Trust remote code» y el paquete `xgrammar`.
- Muestra de pruebas muy pequeña (cuatro ejecuciones por build), por lo que los resultados cualitativos no son concluyentes.
- La cuantización a ~2-3 bits efectivos puede degradar la calidad frente a los pesos en bfloat16; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- El recuento de parámetros no está verificado por el autor; no deben inferirse tamaños de pesos ni VRAM a partir de él.
- La inferencia solo se ha validado en Apple silicon; el soporte en CUDA para ejecución no está documentado.
- Licencia Apache 2.0, que permite uso comercial, pero el requisito de ejecutar código remoto y una build no oficial de oMLX introduce riesgos de seguridad y mantenimiento en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ2h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Commit de la build usada: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor del helper CUDA: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
