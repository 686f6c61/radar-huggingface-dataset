# robrrrrt/Inkling-2-Mini-oQ3.5h-mtp

## Resumen

Inkling-2-Mini-oQ3.5h-mtp es un checkpoint cuantizado del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario robrrrrt. Se trata de una cuantizacion mixta en formato oQh trellis v2 (oQh-trellis), generada con la herramienta oQ de oMLX, que combina capas en 3 y 3.5 bits efectivos con un promedio de 4,154 bits por peso para el checkpoint completo. El modelo esta pensado para ejecutarse en el runtime oMLX (version 0.8.6rc2 o superior) sobre Apple silicon, aunque el proceso de cuantizacion se ejecuto en Linux con CUDA.

El checkpoint incluye la cabeza MTP (multi-token prediction) del modelo base, lo que permite decodificacion especulativa con un drafter empaquetado (DSpark/MTP) que acelera la generacion. No incluye torre de vision ni audio: es un modelo exclusivamente de texto. Su relevancia radica en ofrecer una version de muy bajo peso (13,7 GB en disco) de un modelo con contexto nativo de hasta 1024K tokens, apta para Macs con 24-128 GB de memoria unificada.

Es importante senalar que se trata de una compilacion beta, no oficial de oMLX, sin benchmarks de calidad publicados y con advertencias del propio autor sobre posible perdida de calidad por cuantizacion (bucles de repeticion en decodificacion greedy).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y cabeza MTP; formato oQh trellis v2 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; los pesos logicos suman aproximadamente 16,04B segun la tabla de distribucion de bits) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1024K tokens (limite del modelo); en la practica limitado por la memoria del Mac |
| Tipos de cuantizacion | Mixta: affine 3-bit grupo 64, oQh v2 trellis 3-bit y 3.5-bit; promedio efectivo 4,154 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors con codificacion trellis oQh v2 (no compatible con mlx-lm ni mlx-vlm estandar) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/Inkling-2-Mini, un transformer con mezcla de expertos (MoE) segun los tags y la referencia a "routed experts" en la model card. Esta version concreta es una cuantizacion post-entrenamiento realizada con el planificador oQ de oMLX, que asigna bits por tensor de forma adaptativa. Los expertos enrutados se almacenan como codigos trellis oQh v2 (palabras tq, signos de rotacion y escalas por fila), mientras que la mayoria de los pesos restantes (53,05% del total, 13,999B pesos logicos) usan cuantizacion affine de 3 bits con grupo 64.

El proceso de cuantizacion se ejecuto en una NVIDIA H200 (140 GiB) con Linux y CUDA, usando MLX 0.32.5.dev y un contenedor especifico de oMLX CUDA helper. Se emplearon 128 muestras de calibracion de 512 tokens, con precision completa float32 en las matmul (MLX_ENABLE_TF32=0). El checkpoint incluye la cabeza MTP del modelo base, que permite decodificacion especulativa: en pruebas en Apple M5 Max se aceptaron entre el 76% y el 79% de los tokens redactados por el drafter. No hay informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation).
- Razonamiento y generacion de codigo: en pruebas informales genero un parser de duraciones ISO-8601 que paso sus propios tests en 2 de 4 ejecuciones.
- Decodificacion especulativa mediante cabeza MTP incluida (DSpark/MTP drafter), con ahorro de aproximadamente 1,4 GB al desactivarla.
- Contexto largo nativo de hasta 1024K tokens, con KV cache de aproximadamente 4,0 GiB por cada 128K tokens en fp16.
- Solo texto: no incluye torre de vision ni de audio.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos en local: con hasta 1024K tokens de contexto y 13,7 GB de pesos, un Mac con 64-96 GB puede analizar libros completos, expedientes o bases de codigo extensas en una sola pasada sin fragmentar el contexto.
- Asistente de programacion en Apple silicon: el modelo genera codigo y puede integrarse en flujos de desarrollo local con oMLX, aprovechando la decodificacion especulativa MTP para reducir la latencia percibida.
- Chat conversacional privado sin nube: al ejecutarse integramente en memoria local con oMLX, es adecuado para entornos donde los datos no pueden salir del dispositivo (sanidad, legal, documentacion interna).
- Analisis de repositorios y revision de codigo: el contexto largo permite cargar varios ficheros y mantener coherencia entre ellos en tareas de refactorizacion o explicacion de codigo.
- Generacion de resumenes y extraccion de informacion sobre corpus largos: la ventana de 128K-1024K tokens permite resumir actas, contratos o articulos cientificos sin truncar.
- Prototipado e investigacion de cuantizacion: el checkpoint sirve como caso de estudio del formato oQh trellis v2 y de la combinacion con MTP, util para investigadores que evaluan tecnicas de compresion de modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay benchmarks de calidad y que las pruebas realizadas son solo comprobaciones de carga y generacion.

Datos de rendimiento medidos por el autor en un Apple M5 Max (48 GB, macOS 27.2.1) con oMLX:

| Metrica | Valor |
|---|---|
| Tamano cargado | 13,74 GB (12,33 GB sin drafter MTP) |
| Velocidad de decodificacion | Aproximadamente 100-115 tokens/s |
| Tasa de aceptacion del drafter MTP | 76-79% |
| Parser ISO-8601 generado | Paso sus tests en 2 de 4 ejecuciones a temperatura 1.0 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 13,7 GB de pesos en disco (13,74 GB cargados con MTP) mas aproximadamente 4,0 GiB de KV cache por cada 128K tokens en fp16.
- GPU recomendadas: no requiere GPU dedicada; esta disenado para Apple silicon (probado en M5 Max de 48 GB). El proceso de conversion se hizo en NVIDIA H200, pero la inferencia documentada es en Mac.
- Cabe en GPU consumer: si, en Macs con memoria unificada. Segun la tabla del autor con el guard de memoria balanceado de oMLX: 24 GB permite 21K-80K tokens de contexto; 36 GB permite 256K-345K; 48 GB permite 610K; 64 GB permite 963K; 96 GB y 128 GB permiten el maximo de 1024K.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o superior. No es cargable con mlx-lm ni mlx-vlm estandar (requiere lector de oQh v2).
- Latencia y throughput: aproximadamente 100-115 tokens/s en Apple M5 Max con batch 1; la decodificacion es unos pocos por ciento mas lenta que el formato oQe segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-oQ3.5h-mtp (este) | No disponible (aprox. 16,04B pesos logicos) | 1024K | oQh trellis v2, 4,154 bits/peso | Apache 2.0 | Hugging Face, requiere oMLX 0.8.6rc2+ |
| thinkingmachines/Inkling-2-Mini (original) | No disponible | 1024K | bfloat16 | Apache 2.0 (segun este repo) | Hugging Face |
| Version NVFP4 del modelo base | No disponible | 1024K | NVFP4 | Apache 2.0 | No disponible en la informacion |

La comparativa con otros modelos de la misma categoria (MoE de contexto largo) no esta disponible en la informacion proporcionada. El unico punto de comparacion documentado es el modelo original NVFP4, que en las pruebas del autor no entro en bucles con decodificacion greedy y paso sus tests en 4 de 4 ejecuciones, frente a 2 de 4 de esta cuantizacion.

## Limitaciones y advertencias

- Checkpoint beta: generado con un conversor CUDA independiente que no forma parte de una release oficial de oMLX; el autor pide reportar problemas en la pestana Community.
- Sin benchmarks de calidad: no hay evaluaciones formales de MMLU, HumanEval u otros; las pruebas son anecdoticas.
- Perdida de calidad por cuantizacion: en decodificacion greedy (temperatura 0) el modelo entro en un bucle de repeticion; con temperatura 1.0 fallo un parser en 2 de 4 ejecuciones. El autor atribuye el bucle a la cuantizacion, no al runtime, y la model card original ya lista el razonamiento repetitivo como limitacion conocida.
- Requiere muestreo: hay que usar la configuracion de generation_config.json; no se recomienda decodificacion greedy.
- Compatibilidad restringida: no carga en mlx-lm ni mlx-vlm estandar; necesita oMLX 0.8.6rc2 o superior con soporte de oQh v2.
- Solo texto: sin vision ni audio.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- Licencia Apache 2.0: permite uso comercial, pero al ser una cuantizacion derivada conviene verificar los terminos del modelo base thinkingmachines/Inkling-2-Mini.
- Contexto practico limitado por RAM: en Macs de 24 GB el contexto real baja a 21K-80K tokens, muy lejos del maximo de 1024K.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/robrrrrt/Inkling-2-Mini-oQ3.5h-mtp
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Commit del conversor CUDA standalone: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor CUDA helper: https://hub.docker.com/r/jundot/omlx-cuda-helper (referencia sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599)
