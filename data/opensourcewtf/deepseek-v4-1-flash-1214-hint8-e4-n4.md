# OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8-E4-N4

## Resumen

DeepSeek-V4.1-Flash-1214-HINT8-E4-N4 es un pack cuantizado del modelo mixture-of-experts DeepSeek-V4.1-Flash-1214, publicado por OpensourceWTF el 15 de diciembre de 2026 y actualizado el 22 de diciembre del mismo ano. El pack esta disenado para ejecutarse en Apple Silicon mediante el servidor mlx-serve y el plugin ds41_hint8 (antes nvfp4_ds41), y ocupa 424 GB en disco, por lo que requiere un Mac con chip M5 Ultra y 512 GB de memoria unificada.

El pack ofrece dos rutas de ejecucion: Zero-MLX, que usa el runtime Quicksilver sobre Metal 4 y es la via mas rapida, y la ruta estandar de MLX con la libreria de Apple. Ambas son lossy (con perdida) respecto a los pesos originales. La relevancia de este lanzamiento radica en que demuestra inferencia de un MoE de gran escala en hardware de consumo profesional de Apple, con velocidades de prefill superiores a 8.000 tokens por segundo y decodificacion en torno a 100-140 tokens por segundo segun el escenario.

El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214, una de las dos releases de DeepSeek-V4.1-Flash identificadas por fecha (1017 y 1214). El pack incorpora decodificacion especulativa mediante DSpark, el drafter integrado de DeepSeek, activado por defecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), segun la model card del pack |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens en las pruebas del pack (1.032.192 tokens en la fila de 1M); `--ctx-size 32768` como ejemplo de configuracion |
| Tipos de cuantizacion | HINT8, int8, MXFP8, MXFP4 (etiquetas del repo); kernels int8 sobre aceleradores neuronales del GPU M5 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 424,0 GB |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Runtime | mlx-serve con plugin ds41_hint8 (Zero-MLX / Quicksilver o ruta MLX estandar) |

## Arquitectura y entrenamiento

La model card del pack no detalla la arquitectura interna del modelo base, solo indica que DeepSeek-V4.1-Flash-1214 es un modelo mixture-of-experts de DeepSeek. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se documenta la arquitectura exacta del transformer subyacente.

La innovacion tecnica destacable del pack es su esquema de cuantizacion: combina formatos int8, MXFP8 y MXFP4 con kernels int8 que aprovechan los aceleradores neuronales del GPU del M5. El pack incluye DSpark, el drafter integrado de DeepSeek para decodificacion especulativa, activado por defecto; en las pruebas del autor consigue unos 4,8 tokens de salida por ronda en un prompt y unos 2,8 en tres prompts de codigo. La distancia KLD frente a los pesos nativos (medida en Wikitext-2 reservado) es de 0,0191 en Zero-MLX y 0,0175 en la ruta MLX estandar, valores que indican una perdida de calidad moderada pero no despreciable.

## Capacidades

- Generacion de texto y codigo: el pack reporta tasas de aprobacion de HumanEval del 98,8 % y MBPP del 97,9 % (pass@1, greedy, EvalPlus 0.3.1).
- Contexto largo: soporta prompts de hasta 1M tokens con prefill de 6.217 tok/s y decodificacion de 136,8 tok/s en esa longitud.
- Decodificacion especulativa integrada (DSpark) con ganancia de velocidad dependiente del texto.
- Servicio concurrente: soporta hasta cuatro peticiones simultaneas con un total de 194,4 tok/s en greedy y 153,3 tok/s con los ajustes de muestreo de la model card (temperatura 1,0, top-p 0,95).
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion local en estacion de trabajo Apple: el pack alcanza un 98,8 % en HumanEval y un 97,9 % en MBPP, por lo que es adecuado para autocompletado y generacion de funciones en un Mac con M5 Ultra sin depender de la nube.
- Analisis de repositorios completos: con contexto de hasta 1M tokens y un prefill de 6.217 tok/s a esa longitud, permite cargar codebases extensas y responder preguntas sobre ellas en una sola pasada.
- Servidor de inferencia para equipos pequenos: con cuatro peticiones concurrentes a 194,4 tok/s en greedy, puede atender a un equipo de desarrollo interno con un unico Mac Studio.
- Revision de codigo automatizada en pipelines: las tasas de aprobacion en HumanEval+ (93,9 %) y MBPP+ (84,4 %) lo hacen util para generar y validar parches antes de integrarlos en CI/CD.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens y el soporte de concurrencia permiten mantener el estado de conversaciones o tareas multi-paso extensas.
- Evaluacion comparativa de cuantizaciones: el pack publica KLD frente a los pesos nativos (0,0191 en Zero-MLX, 0,0175 en MLX), lo que lo convierte en una referencia practica para medir el impacto de HINT8 en un MoE grande.
- Investigacion sobre decodificacion especulativa: la integracion de DSpark con metricas de tokens por ronda (4,8 y 2,8 segun el prompt) facilita experimentos reproducibles sobre aceleracion de decodificacion.

## Benchmarks y rendimiento

Rendimiento del pack en Mac Studio con M5 Ultra y 512 GB de memoria:

| Medicion | Zero-MLX | Ruta MLX estandar |
|---|---:|---:|
| Prefill, prompts de ~17.600 tokens | 8.236,0 tok/s | 6.366,9 tok/s |
| Decode, DSpark activado | 100,93 tok/s | 96,57 tok/s |
| Decode, DSpark desactivado | 61,33 tok/s | No medido |
| Tiempo hasta el primer token | 2,15 s | 2,77 s |
| Memoria pico con `--ctx-size 32768` | 446,2 GB | 447,9 GB |
| KLD medio frente a nativo (Wikitext-2) | 0,0191 | 0,0175 |

Rendimiento por longitud de prompt (Zero-MLX, greedy, DSpark activado):

| Tokens de prompt | Prefill (tok/s) | Decode (tok/s) | Primer token (s) | Memoria pico (GB) |
|---|---:|---:|---:|---:|
| 1K | 2.253 | 139,7 | 0,46 | 438,3 |
| 2K | 4.336 | 141,3 | 0,48 | 438,8 |
| 4K | 5.809 | 143,9 | 0,71 | 440,1 |
| 8K | 7.232 | 138,9 | 1,14 | 441,9 |
| 16K | 8.140 | 140,0 | 2,02 | 442,9 |
| 32K | 8.400 | 139,8 | 3,91 | 443,9 |
| 64K | 8.549 | 137,6 | 7,68 | 446,6 |
| 128K | 8.387 | 140,8 | 15,64 | 453,1 |
| 256K | 8.073 | 134,4 | 32,49 | 452,2 |
| 512K | 7.342 | 137,1 | 71,45 | 455,2 |
| 1M | 6.217 | 136,8 | 166,10 | 457,9 |

Calidad en EvalPlus 0.3.1 (greedy, pass@1, Zero-MLX):

| Benchmark | Resultado |
|---|---:|
| HumanEval | 162 de 164 (98,8 %) |
| HumanEval+ | 154 de 164 (93,9 %) |
| MBPP | 370 de 378 (97,9 %) |
| MBPP+ | 319 de 378 (84,4 %) |

El autor advierte de que estas pruebas no se ejecutaron sobre los pesos propios de DeepSeek, por lo que no aislatan el efecto de la cuantizacion. La comparativa de velocidad frente al pack de la release 1017 muestra un +54 % en decodificacion total con cuatro peticiones concurrentes y greedy; con una sola peticion, el cambio es de +2,9 % en greedy y -2,0 % con muestreo.

## Requisitos de hardware

- VRAM/memoria: requiere un Mac con M5 Ultra y 512 GB de memoria unificada. La memoria pico medida oscila entre 438,3 GB (prompt de 1K) y 457,9 GB (prompt de 1M).
- GPU recomendadas: exclusivamente Apple M5 Ultra; los kernels int8 usan los aceleradores neuronales del GPU M5. El autor indica que no ha probado otros chips.
- GPU de consumo (NVIDIA/AMD): no soportado segun la informacion disponible; el pack esta orientado a Apple Silicon.
- Opciones de despliegue: mlx-serve con el plugin ds41_hint8, en modo Zero-MLX (runtime Quicksilver sobre Metal 4) o en la ruta MLX estandar.
- Latencia y throughput: tiempo hasta el primer token de 0,46 s con 1K tokens de prompt y 166,10 s con 1M; decodificacion entre 134,4 y 143,9 tok/s en Zero-MLX con DSpark; 194,4 tok/s totales con cuatro peticiones concurrentes en greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-HINT8-E4-N4 (este pack) | no disponible (MoE) | hasta 1M tokens | MIT | Hugging Face, 424 GB | Cuantizado HINT8 para Apple Silicon |
| DeepSeek-V4.1-Flash-1017 (pack previo de OpensourceWTF) | no disponible (MoE) | hasta 1M tokens | no disponible | Hugging Face | Release anterior; origen NVIDIA NVFP4; decodificacion total con 4 streams y muestreo de 126,1 tok/s frente a 153,3 de este pack |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (modelo base) | no disponible | no disponible | no disponible | Hugging Face | Pesos nativos de referencia; KLD del pack frente a ellos: 0,0191 (Zero-MLX) y 0,0175 (MLX) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ambas rutas de ejecucion (Zero-MLX y MLX estandar) son lossy respecto a los pesos nativos; la KLD medida es de 0,0191 y 0,0175 respectivamente, lo que implica degradacion de calidad frente al modelo original.
- Requiere hardware muy especifico (Mac con M5 Ultra y 512 GB); no hay pruebas en otros chips, lo que limita la portabilidad.
- La licencia MIT del pack no garantiza que el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 tenga la misma licencia; debe verificarse antes de uso comercial.
- El pack no documenta sesgos conocidos, idiomas soportados ni riesgo de alucinacion; estos aspectos deben evaluarse empiricamente.
- Las tasas de HumanEval y MBPP se midieron sobre el pack, no sobre los pesos nativos, por lo que no permiten cuantificar la perdida debida a la cuantizacion.
- La velocidad de DSpark depende del texto generado y las dos rutas producen texto distinto, lo que complica comparaciones directas de rendimiento.
- La memoria pico supera los 457 GB con prompts de 1M tokens, muy cerca del limite de 512 GB del sistema, dejando poco margen para otras cargas.
- La model card no detalla la arquitectura interna del MoE, el numero de parametros ni el proceso de entrenamiento, lo que dificulta evaluar su idoneidad para tareas fuera de codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpensourceWTF/DeepSeek-V4.1-Flash-1214-HINT8-E4-N4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- mlx-serve: https://github.com/ddalcu/mlx-serve
- Plugin ds41_hint8: https://github.com/CommunityServe/plugins/tree/main/plugins/ds41_hint8
- Changelog del plugin: https://github.com/CommunityServe/plugins/blob/main/plugins/ds41_hint8/CHANGELOG.md
- Runtime Quicksilver: https://github.com/quicksilver-ai/quicksilver
