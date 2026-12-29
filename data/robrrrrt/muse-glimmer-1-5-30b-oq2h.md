# robrrrrt/Muse-Glimmer-1.5-30B-oQ2h

## Resumen

Muse-Glimmer-1.5-30B-oQ2h es una cuantizacion de precision mixta del modelo meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario robrrrrt. El checkpoint se ha generado con la herramienta oQ de oMLX (version v0.8.10.dev1) mediante su escritor oQh v2 con codificacion trellis, y esta pensado para ejecutarse sobre la pila MLX en Apple silicon. Se trata de un artefacto marcado explicitamente como beta, derivado de un conversor CUDA independiente que no forma parte de ninguna release oficial de oMLX.

El modelo base tiene 30.000 millones de parametros (30B), y esta cuantizacion almacena las proyecciones del decodificador como codigos trellis de 2 bits con escalas por fila, alcanzando una media efectiva de 2,999 bits por peso en el checkpoint completo. El fichero ocupa 10,4 GB y la ventana de contexto nativa del modelo es de 1024K tokens, con un coste de cache KV de aproximadamente 1,6 GiB por cada 128K tokens en fp16. El checkpoint es solo de texto: no incluye torre de vision ni de audio, ni tampoco la cabeza MTP del modelo original.

La relevancia de esta ficha es practica: muestra hasta donde llega la cuantizacion agresiva sub-3 bits en modelos de 30B para despliegue local en Mac, con cifras concretas de encaje en memoria por configuracion de RAM. Al mismo tiempo, es un caso claro de artefacto con dependencias de codigo no fusionadas upstream, lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base es Muse-Glimmer 1.5; la model card menciona proyecciones de decodificador y una cabeza MTP, sin detallar la arquitectura) |
| Parametros totales | 30B (segun el nombre del modelo base); la tabla de distribucion de bits de la model card esta truncada en la informacion disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1024K tokens (limite nativo del modelo) |
| Tipos de cuantizacion | oQh v2 trellis de 2 bits con escalas por fila; media efectiva de 2,999 bits por peso en el checkpoint completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con layout oQh v2 (codigos trellis `tq_words`, signos de rotacion y escalas por fila); libreria mlx |
| Tamano del repositorio | 10,5 GB (10,4 GB de fichero de pesos) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa, pesos bfloat16) |
| Calibracion | 128 muestras de 512 tokens |
| Pipeline | text-generation / conversational |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. Los datos disponibles indican que Muse-Glimmer-1.5-30B es un modelo multimodal en origen (la model card menciona torres de vision y audio que no se incluyen en este checkpoint) y que posee una cabeza MTP (multi-token prediction) que tampoco se incluye en esta cuantizacion. El checkpoint resultante es exclusivamente de texto.

El proceso de cuantizacion si esta documentado con detalle. Se ejecuto el escritor oQh v2 de oMLX (`omlx_oqh` version 2) sobre Linux con CUDA, no en un Mac: el backend CUDA de MLX calculo las matrices de Gram y el error feedback, un helper CUDA ejecuto la busqueda trellis y las factorizaciones se hicieron en CPU con NumPy. El hardware de construccion fue una NVIDIA H200 de 140 GiB con driver 580.196.07, sobre MLX 0.32.5.dev20261126+a8557f39. Se forzo `MLX_ENABLE_TF32=0` para que todas las matmul en float32 se ejecutaran a precision completa, lo que implica que el resultado no es identico byte a byte a una conversion hecha en Mac (donde las matmul usan TF32 en GPUs de clase M5). El mapa de sensibilidad por capas se midio en Mac (Metal) en nivel 2 y se paso al build como `oq_sensitivity_map.json`, de modo que el plan de bits coincide con el de un build en Mac. El codigo incluye 23 commits sobre upstream `2aa6f365`, varios de ellos correspondientes a pull requests no fusionados en el repositorio upstream de oMLX.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation / conversational).
- Procesamiento de contexto muy largo: hasta 1024K tokens, con un coste de cache KV de aproximadamente 1,6 GiB por cada 128K tokens en fp16.
- Razonamiento multi-paso y uso en tareas de codigo: la unica evaluacion publicada en la model card es Applied Coding Bench, donde pasaron 74 de 76 fixtures en la primera pasada con el drafter de Muse conectado.
- Capacidades de vision o audio: no disponibles en este checkpoint (es solo texto; el modelo base si las tenia).
- Prediccion multi-token (cabeza MTP): no incluida en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistencia a la programacion en local: el checkpoint es un artefacto cuantizado a 2,999 bits por peso pensado para ejecutarse en Apple silicon via MLX; con 74/76 fixtures superados en Applied Coding Bench con el drafter de Muse, es adecuado para autocompletado, refactorizacion y revision de codigo en un portatil con 48 GB de RAM sin salir de la maquina.
- Analisis de repositorios completos en un portatil: con hasta 1024K tokens de contexto en Macs de 48 GB o mas, se pueden cargar varios ficheros de un proyecto en una sola pasada para tareas de auditoria, generacion de documentacion o busqueda semantica sobre el arbol de fuentes.
- Procesamiento de documentos largos (informes, contratos, expedientes): la combinacion de ventana de 1024K y memoria de 1,6 GiB por 128K tokens permite tratar expedientes extensos en una sola inferencia en equipos de 48-128 GB, sin troceado ni recuperacion externa.
- Investigacion sobre cuantizacion sub-3 bits: el checkpoint incluye detalles completos del pipeline (calibracion de 128 muestras de 512 tokens, mapa de sensibilidad por capas, busqueda trellis) y resultados de evaluacion, lo que lo convierte en una referencia reproducible para estudiar el efecto de planes de bits agresivos en modelos de 30B.
- Despliegue de un asistente de codigo interno en estaciones de trabajo Mac sin GPU dedicada: al consumir ~10,4 GB de pesos frente a los ~60 GB en bfloat16 del original, cabe en equipos de 24-36 GB con contexto reducido (309K-889K tokens segun el limite de memoria configurado).
- Validacion de la pila oMLX/oQh v2: al requerir un build concreto de oMLX y los PR jundot/omlx#6999 y jundot/omlx#7172, sirve como caso de prueba para verificar la carga de codigos trellis v2 y la servida de checkpoints solo-texto sobre el motor VLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico resultado reportado es de la evaluacion Applied Coding Bench: 74 de 76 fixtures superados en la primera pasada con el drafter de Muse conectado, probado en un M5 Max de 48 GB con oMLX 0.8.9 y los PR jundot/omlx#6999 y jundot/omlx#7172.

| Evaluacion | Resultado | Condiciones |
|---|---|---|
| Applied Coding Bench | 74/76 fixtures superados en la primera pasada | M5 Max 48 GB, oMLX 0.8.9, drafter de Muse conectado, PR #6999 y #7172 |

## Requisitos de hardware

- VRAM/tamano de pesos: 10,4 GB de fichero (10,5 GB de repositorio). El presupuesto de memoria de oMLX cuenta los pesos a 1,05x el tamano de fichero.
- Cache KV: aproximadamente 1,6 GiB por cada 128K tokens en fp16.
- Encaje en Apple silicon segun la model card (limite de memoria balanceado de oMLX, tokens totales entre peticiones concurrentes):
  - Mac de 24 GB: 309K tokens al 2/3 del limite de GPU / 454K al 75%.
  - Mac de 36 GB: 889K al 2/3 / 1024K completo al 75%.
  - Mac de 48 GB: 1024K completo.
  - Mac de 64, 96 y 128 GB: 1024K completo.
- El presupuesto de oMLX es: RAM total menos la reserva balanceada (8% de la RAM, entre 3 y 8 GB), con tope en el limite wired de la GPU, el 92% de ese tope menos 0,5 GB. Elevar `iogpu.wired_limit_mb` amplia el margen.
- GPU recomendadas: Apple silicon (el checkpoint esta en formato MLX). El build se genero en una NVIDIA H200 de 140 GiB, pero el checkpoint resultante es para la pila MLX, no para CUDA.
- Opciones de despliegue: oMLX (obligatorio un build que lea oQh v2, ya que stock mlx-lm y mlx-vlm no pueden cargarlo). Se necesita ademas jundot/omlx#6999 para el soporte trellis de Muse Glimmer y jundot/omlx#7172 para servir este checkpoint solo-texto sobre el motor VLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ2h (este) | 30B | 1024K | oQh v2 trellis 2 bits, media 2,999 bits/peso | Apache 2.0 | Hugging Face, requiere oMLX con soporte oQh v2 |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | 1024K | bfloat16 | Apache 2.0 | Hugging Face, revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa |
| Otros modelos de 30B cuantizados a ~3 bits | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado beta: la model card la describe como beta, construida con el conversor CUDA independiente de oMLX, que no es una release de oMLX. Los resultados solo se han probado en un M5 Max de 48 GB con oMLX 0.8.9 y dos pull requests concretos; el comportamiento en otras configuraciones no esta verificado.
- Dependencia de codigo no fusionado: cargar el checkpoint exige un build de oMLX que lea oQh v2 y los PR jundot/omlx#6999 y jundot/omlx#7172. Stock mlx-lm y mlx-vlm no pueden cargarlo. El soporte trellis de Muse Glimmer no esta fusionado upstream en el momento de publicar esta ficha.
- Recorte de capacidades: el checkpoint es solo texto; no incluye torre de vision ni de audio, ni la cabeza MTP del modelo base. No sirve para tareas multimodales ni para decodificacion especulativa con MTP.
- No equivalencia byte a byte con una conversion en Mac: las matmul se ejecutaron en float32 sin TF32 en CUDA, mientras que una conversion en Mac las haria en TF32; el plan de bits si coincide porque el mapa de sensibilidad se midio en Mac.
- Licencia: Apache 2.0, que permite uso comercial, pero debe respetarse toda condicion adicional del modelo base (tambien Apache 2.0) y de las dependencias de software empleadas.
- Idiomas y sesgos: no hay informacion sobre idiomas soportados ni sobre sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; la evaluacion publicada cubre solo tareas de codigo.
- Hardware: el checkpoint esta pensado para Apple silicon con MLX; no se reportan cifras de encaje ni de latencia para GPUs NVIDIA u otros entornos aunque el build se haya hecho en H200.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/Muse-Glimmer-1.5-30B-oQ2h
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio oMLX: https://github.com/jundot/omlx
- Pull request con soporte trellis de Muse Glimmer: https://github.com/jundot/omlx/pull/6999
- Pull request de servida en motor VLM: https://github.com/jundot/omlx/pull/7172
- Resultados de Applied Coding Bench: https://github.com/robrrrrt/applied-coding-bench-results
- Commit del build oMLX: https://github.com/robrrrrt/omlx/commit/c97324de6cc944bc60fa872bd64b34526c5e47e0
- Rama del build: https://github.com/robrrrrt/omlx/tree/feat/standalone-cuda-muse
