# robrrrrt/Qwen4-35B-A3B-oQ2h-v2-mtp

## Resumen
Qwen4-35B-A3B-oQ2h-v2-mtp es una cuantizacion mixta de precision del modelo Qwen4-35B-A3B, publicada por el usuario robrrrrt mediante la herramienta oQ de oMLX (v0.8.6rc1). El checkpoint reduce el modelo original en bfloat16 a un promedio efectivo de 3,180 bits por peso (excluyendo la tabla de embeddings N-gram) o 3,836 bits por peso para el checkpoint completo, con un total de 26.155.405.939 parametros almacenados y un tamano de repositorio de 27,3 GB. El modelo base es un MoE de Qwen con 35B de parametros totales y 3B activos, disenado para generacion de texto.

La relevancia de esta publicacion es doble: por un lado, demuestra la viabilidad de ejecutar un MoE de 35B en hardware de consumo Apple silicon (probado en un M5 Max de 48 GB con decodificacion de 185-200 tokens/s); por otro, introduce el uso de codigos trellis v2 (oQh v2) para almacenar los expertos enrutados, un formato que requiere builds especificos de oMLX y no es compatible con mlx-lm ni mlx-vlm estandar. El checkpoint incluye la cabeza MTP actualizada por Qwen el 2026-12-07 y la torre de vision.

El autor lo marca explicitamente como beta: la conversion se realizo en Linux con CUDA (NVIDIA H200), no en un Mac, y no se han publicado benchmarks de calidad. Es, por tanto, un artefacto experimental orientado a pruebas de despliegue en Apple silicon mas que a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4_moe) con cabeza MTP y torre de vision |
| Parametros totales | 26.155.405.939 (checkpoint cuantizado); modelo base 35B totales |
| Parametros activos | 3B (modelo base A3B) |
| Longitud de contexto | 1024K tokens (limite del modelo); en la practica limitado por memoria del Mac |
| Tipos de cuantizacion | oQ mixta: promedio 3,180 bits/peso sin tabla N-gram; 3,836 bits/peso completo; expertos en oQh v2 trellis |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), requiere build oMLX con soporte oQh v2 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token, lo que permite un coste de inferencia proximo a un modelo denso de 3B. Esta version cuantizada conserva la estructura MoE y aplica cuantizacion mixta oQ: los expertos enrutados se almacenan como codigos trellis oQh v2 (tq_words, signos de rotacion y escalas de fila por experto), mientras que el resto de pesos usa precision mixta. La calibracion se realizo con 128 muestras de 512 tokens.

El proceso de conversion se ejecuto en un NVIDIA H200 (140 GiB) con MLX 0.32.5.dev y matmul en float32 completo (MLX_ENABLE_TF32=0), sobre 22 commits propios del autor anadidos al upstream 8460f8d2 de oMLX. No es byte-identico a una conversion hecha en Mac, cuyos matmuls usan TF32 en GPUs de clase M5. El checkpoint incluye la cabeza MTP actualizada por Qwen el 2026-12-07, que segun Qwen mejora la velocidad de generacion sin alterar los pesos principales, y la torre de vision del modelo base. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades
- Generacion de texto autoregresiva con decodificacion especulativa mediante la cabeza MTP incluida (77-81% de tokens propuestos aceptados en las pruebas del autor).
- Razonamiento y generacion de codigo: en las pruebas del autor resolvio 8 de 10 tareas pequenas de codigo con tests propios.
- Capacidades de vision, al incluir la torre de vision del modelo base.
- Soporte de contexto largo: hasta 1024K tokens segun el modelo, con KV cache de aproximadamente 2,5 GiB por 128K tokens en fp16.
- Compatibilidad con decodificacion greedy y con el muestreo recomendado en `generation_config.json` (temperatura 1.0).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso
- Ejecucion local de un MoE de 35B en Apple silicon: con 48 GB de RAM el modelo carga en 25,98 GB y decodifica a 185-200 tokens/s, lo que permite usarlo como asistente local sin GPU dedicada.
- Generacion de codigo en el editor: las pruebas del autor muestran que resuelve tareas pequenas de programacion con tests, adecuado para autocompletado y generacion de funciones acotadas en un Mac de desarrollo.
- Procesamiento de documentos largos: con hasta 305K tokens de contexto en un Mac de 48 GB (tabla N-gram en RAM) o 946K con la tabla en SSD, permite resumir o consultar corpus extensos en local.
- Prototipado de pipelines multimodales: la torre de vision incluida permite experimentar con tareas imagen-texto en hardware de consumo, aunque sin benchmarks de calidad publicados.
- Pruebas de cuantizacion e investigacion de formatos: sirve como caso de estudio del formato oQh v2 trellis y del flujo de conversion CUDA de oMLX para quienes investigan compresion de MoE.
- Evaluacion de decodificacion especulativa: la cabeza MTP integrada permite medir la tasa de aceptacion de tokens propuestos en distintos escenarios y hardware.
- Despliegue de bajo consumo en estaciones de trabajo: con 64 GB o mas de RAM se alcanza el contexto completo de 1024K, util para asistentes de codigo con repositorios enteros en memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad en la informacion disponible. El autor indica explicitamente "No quality benchmarks yet". Los unicos datos de rendimiento son pruebas funcionales del propio autor:

| Prueba | Resultado |
|---|---|
| Carga y generacion en Apple M5 Max (48 GB) | Correcta; tamano cargado 25,98 GB |
| Velocidad de decodificacion | 185-200 tokens/s (batch 1) |
| Parser de duraciones ISO-8601 (temp. 1.0) | 3 de 4 ejecuciones correctas |
| 10 tareas pequenas de codigo con tests propios | 8 de 10 correctas |
| Aceptacion de tokens MTP | 77-81% |

## Requisitos de hardware
- VRAM/RAM estimada: 25,98 GB cargados en el caso probado; el repositorio ocupa 27,2 GB, de los cuales 12,8 GB son la tabla de lookup N-gram.
- GPU recomendadas: el autor lo probo en Apple M5 Max (48 GB). La conversion se hizo en NVIDIA H200, pero no se documenta inferencia en CUDA.
- Cabe en GPU de consumo: si, en Apple silicon con al menos 48 GB de memoria unificada para contexto moderado; con 24 GB no cabe ni con la tabla N-gram en SSD.
- Contexto maximo por memoria del Mac (guarda balanceada de oMLX): 305K con 48 GB y tabla en RAM, 946K con tabla en SSD; 871K/1024K con 64 GB; contexto completo con 96 GB o mas.
- Opciones de despliegue: solo oMLX con soporte de lectura oQh v2 (build local 0.8.6rc1 o superior); mlx-lm y mlx-vlm estandar no pueden cargarlo. Requiere activar Trust remote code y el paquete xgrammar.
- Latencia y throughput: 185-200 tokens/s de decodificacion en M5 Max de 48 GB, batch 1.

## Comparativa con modelos similares
No disponible. La informacion proporcionada no incluye datos de otros modelos comparables ni benchmarks que permitan una comparacion rigurosa. Como referencia estructural, el modelo base Qwen4-35B-A3B (35B totales, 3B activos, licencia del modelo base) seria el punto de partida natural, pero no se dispone de sus especificaciones ni resultados en la informacion facilitada.

## Limitaciones y advertencias
- Estado beta explicito: sin benchmarks de calidad; el autor pide reportar problemas en la pestana Community del repositorio.
- Formato propietario: los expertos en oQh v2 trellis solo los lee un build de oMLX con soporte v2; no funciona en mlx-lm ni mlx-vlm estandar.
- Requiere Trust remote code activado, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo.
- La conversion no es byte-identica a una hecha en Mac (matmul float32 completo frente a TF32), por lo que el comportamiento puede diferir del de otras cuantizaciones oQ2h.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado evaluaciones al respecto.
- Idiomas soportados: no disponible.
- Contexto practico limitado por la memoria del dispositivo: en Macs de 24 GB el modelo no cabe; en 36 GB solo con la tabla N-gram en SSD y contexto reducido.
- La tabla N-gram ocupa 12,8 GB y su ubicacion (RAM o SSD) condiciona fuertemente el contexto disponible.
- Licencia apache-2.0 declarada en el repositorio; conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Qwen4-35B-A3B-oQ2h-v2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ/oMLX: https://github.com/jundot/omlx
- Commit de oMLX usado: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor CUDA helper: jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599
