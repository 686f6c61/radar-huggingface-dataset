# Xylolabs/ETA0-27B-Tenstorrent-Tensix

## Resumen

ETA0-27B-Tenstorrent-Tensix es una cuantizacion de los pesos de OpenMOSS-Team/ETA0-27B, un modelo multimodal de 27 000 millones de parametros disenado como agente encarnado (embodied agent) por el equipo OpenETA del Shanghai Innovation Institute. El modelo original parte de Qwen3.8-27B y anade lectura de multiples vistas de camara y estado del robot, razonamiento sobre el siguiente paso y emision de llamadas a herramientas estructuradas que OpenETA ejecuta y realimenta con observaciones.

El artefacto publicado por Xylolabs no es el modelo original, sino un empaquetado de pesos en formato tile-packed de Tenstorrent Tensix, con dos variantes de cuantizacion: `bfloat8_b` (`bfp8-packed/`, 30,57 GB) y `bfloat4_b` (`bfp4-packed/`, 18,41 GB). Incluye tambien el codificador de vision de 27 capas (`model.visual.*`) con sus capas lineales en `bfloat8_b`. El modelo base declara una ventana de contexto maxima de 262 144 tokens y un pipeline `image-text-to-text`.

Es relevante porque permite ejecutar un agente encarnado multimodal de 27B sobre aceleradores Tenstorrent Blackhole (p300c) con un coste energetico medido de entre 3,593 y 6,972 J/token segun la variante y el numero de chips, algo que interesa a quien evalua despliegue en hardware no-GPU. La cuantizacion a 4 bits reduce el peso a 18,41 GB con una fidelidad de `top-1` del 87,80 % en chat respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (`Qwen3_5ForConditionalGeneration`) con codificador de vision de 27 capas y pesos de prediccion multi-token (`model-mtp.safetensors`); derivado de Qwen3.8-27B |
| Parametros totales | 27B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262 144 tokens maximos en configuracion; el contexto util depende del runtime y de la memoria disponible |
| Tipos de cuantizacion | `bfloat8_b` tile-packed (`bfp8-packed/`, 30,57 GB) y `bfloat4_b` tile-packed (`bfp4-packed/`, 18,41 GB); pesos desempaquetables a BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards numerados + `model-mtp.safetensors` en el modelo base; empaquetado Tensix tile-packed en este repo) |
| Tamano del repositorio | 48,9 GB |
| Biblioteca | transformers (con `tensix-runner` para ejecucion en Tensix) |
| Pipeline | image-text-to-text |
| Revision del modelo base | `00420b36a47d` |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un transformer multimodal de 27B parametros derivado por ajuste fino de Qwen3.8-27B, publicado como checkpoint BF16 completo del paso JSON Step 2279. Recibe como entrada varias vistas de camara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas. El bucle de control lo cierra OpenETA: ejecuta las llamadas, devuelve las observaciones y el modelo comprueba el resultado y ajusta la siguiente accion. El repositorio incluye 18 shards numerados de Safetensors y un fichero adicional `model-mtp.safetensors` con los pesos entrenados de prediccion multi-token; la evaluacion del equipo utilizo decodificacion especulativa DFlash2 con K=7 y sus pesos borrador se distribuyen como artefacto separado.

La parte publicada por Xylolabs es exclusivamente un artefacto de cuantizacion post-entrenamiento: convierte los pesos lineales a formatos de bloque flotante de Tenstorrent (`bfloat8_b` y `bfloat4_b`) y los empaqueta en tiles para el motor Tensix. La model card no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo indica que los pesos derivan de Qwen3.8-27B y que existe una variante de prediccion multi-token entrenada.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa imagenes (varias vistas de camara) junto con texto y estado estructurado.
- Emision de llamadas a herramientas estructuradas (`tool calling` / `function calling`), que OpenETA ejecuta y devuelve como observaciones.
- Razonamiento multi-paso y bucle de agentes: el modelo planifica, actua, observa y corrige dentro de un ciclo de control de manipulacion robotica.
- Prediccion multi-token entrenada (`model-mtp.safetensors`) y soporte de decodificacion especulativa con borradores DFlash2 (K=7) segun la evaluacion del equipo.
- Capacidades de chat conversacional (la propia model card reporta KL frente a BF16 sobre un conjunto de chat).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: codificador de 27 capas incluido en el paquete cuantizado, con lineales en `bfloat8_b`.

## Casos de uso

- Manipulacion robotica en simulacion: el modelo lee varias camaras y el estado del robot y emite acciones como llamadas a herramientas; en el benchmark LIBERO alcanza un 89,75 % de exito (359/400 episodios) y 82,38 % en LIBERO-Pro (823/999), con 52,30 % en RoboCasa Cosmos.
- Control de brazos manipuladores en bucle cerrado: integrado con el bucle de OpenETA, ejecuta la accion, recibe la observacion y reajusta la siguiente, gracias al contexto de hasta 262 144 tokens que permite mantener historial largo de acciones y observaciones.
- Investigacion en agentes encarnados: sirve como referencia reproducible al publicar tanto el checkpoint BF16 como variantes cuantizadas BFP8/BFP4 con metricas de divergencia KL frente a BF16.
- Despliegue sobre hardware Tenstorrent: el paquete `bfp4-packed/` permite servir el modelo en un unico chip Blackhole p300c con 77,8 W y 21,13 tokens/s en decodificacion a batch 1, util para entornos de laboratorio con restricciones termicas y de potencia.
- Evaluacion de calidad de cuantizacion: `bfp8-packed/` (30,57 GB) ofrece 0,016427 de KL media y 98,74 % de `top-1` en WikiText-2, adecuado como configuracion de referencia cuando se compara contra `bfp4-packed/`.
- Escalado por tensor parallelism: con 4 chips (TP4) la variante `bfp4-packed/` alcanza 2 165 tokens/s de prefill (pp512) y 48,37 tokens/s de generacion, util para servir multiples sesiones de simulacion en un TT-QuietBox 2.
- Prototipado de pipelines de vision-lenguaje-accion: el pipeline `image-text-to-text` y la libreria transformers permiten cargar tokenizer, processor y chat template del checkpoint para prototipos fuera del runtime Tensix tras desempaquetar a BF16.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a BF16 (medido en NVIDIA H200, PyTorch 2.15.0+cu132, `transformers 5.26.0`):

| Carpeta | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 30,57 GB | 0,000840 | 98,74 % | 0,047487 | 97,47 % | 0,000953 | 98,85 % | 0,016427 | 39/40 |
| `bfp4-packed/` | 18,41 GB | 0,028692 | 93,00 % | 0,467966 | 87,80 % | 0,051361 | 92,66 % | 0,182673 | 39/40 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, `--kernels` trazados, `ttnn 0.83.0`, solo ruta de texto; los tokens greedy del dispositivo coinciden con Transformers 32/32 y PCC por capa >= 0,999990):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1 007 | 21,13 | 20,68 | 77,8 | 3,593 |
| `bfp4-packed/` | 2 (TP2) | 1 590 | 31,64 | 31,15 | 141,7 | 4,254 |
| `bfp4-packed/` | 4 (TP4) | 2 165 | 48,37 | 47,63 | 262,2 | 5,042 |
| `bfp8-packed/` | 2 (TP2) | 1 351 | 23,06 | 22,79 | 142,8 | 5,957 |
| `bfp8-packed/` | 4 (TP4) | 2 019 | 38,15 | 37,76 | 271,3 | 6,972 |

Resultados de simulacion del modelo base ETA0-27B (1 640 episodios, simulacion en CPU, inferencia TP2 con DFlash2 K=7):

| Benchmark | Episodios validos / exito | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Global | 1 307 / 1 638 | 79,79 % | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Los timeouts cuentan como fallos y se excluyeron dos fallos de compresion de contexto por errores de infraestructura (uno en LIBERO-Pro y otro en RoboCasa Cosmos).

## Requisitos de hardware

- Tamanos de pesos: 30,57 GB en `bfp8-packed/` y 18,41 GB en `bfp4-packed/`; el repositorio completo ocupa 48,9 GB. El modelo base en BF16 se distribuye en 18 shards Safetensors mas `model-mtp.safetensors`.
- Hardware objetivo: Tenstorrent Blackhole p300c (configuracion medida en TT-QuietBox 2). No hay datos de ejecucion en GPU ni en Wormhole en la informacion disponible.
- Configuraciones validadas: 1 chip con `bfp4-packed/`; 2 chips (TP2) y 4 chips (TP4) tanto con `bfp4-packed/` como con `bfp8-packed/`.
- Consumo medido: de 77,8 W (1 chip, BFP4) a 271,3 W (4 chips, BFP8), con eficiencia de 3,593 a 6,972 J/token.
- Throughput: 21,13 tokens/s con un chip en BFP4 a d0 y 20,68 tokens/s a d4096; hasta 48,37 tokens/s con cuatro chips. Prefill pp512 de 1 007 a 2 165 tokens/s.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) para ejecucion en Tensix; transformers para inspeccion o evaluacion tras desempaquetar a BF16 con `python -m tensix_bfp.packed unpack` de tensix-bfp-gptq. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para estos pesos tile-packed.
- Requisitos adicionales: tokenizer, processor y chat template deben cargarse desde el checkpoint; hay que mantener juntos los 18 shards y `model-mtp.safetensors` en el modelo base. Los pesos borrador de DFlash2 y los pesos NVFP4 son artefactos separados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| ETA0-27B-Tenstorrent-Tensix (`bfp4-packed/`) | 27B | 262 144 tokens (base) | Apache 2.0 | Hugging Face, ejecucion via `tensix-runner` | 21,13 tok/s en 1 p300c; KL media 0,182673 frente a BF16 |
| ETA0-27B-Tenstorrent-Tensix (`bfp8-packed/`) | 27B | 262 144 tokens (base) | Apache 2.0 | Hugging Face, ejecucion via `tensix-runner` | 23,06 tok/s en 2 p300c; KL media 0,016427 frente a BF16 |
| OpenMOSS-Team/ETA0-27B (BF16) | 27B | 262 144 tokens | Apache 2.0 | Hugging Face, 19 ficheros Safetensors | LIBERO 89,75 %; LIBERO-Pro 82,38 %; RoboCasa Cosmos 52,30 % |
| Qwen3.8-27B | 27B | no disponible | no disponible | modelo del que deriva el ajuste fino | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Las tasas de exito de LIBERO, LIBERO-Pro y RoboCasa Cosmos corresponden a este checkpoint BF16 bajo el montaje de evaluacion del equipo; la propia model card advierte de que no establecen tasas de exito para robots fisicos ni para las variantes cuantizadas.
- La cuantizacion a BFP4 degrada la fidelidad de forma notable en chat: `top-1` del 87,80 % y KL de 0,467966 frente a 97,47 % y 0,047487 en BFP8. Para tareas sensibles conviene validar con BFP8 o BF16.
- El contexto maximo declarado es de 262 144 tokens, pero el contexto util depende del runtime de servicio y de la memoria disponible; en la evaluacion se registraron dos fallos de compresion de contexto clasificados como errores de infraestructura.
- Los benchmarks de hardware solo cubren la ruta de texto del modelo; no hay mediciones publicadas de la ruta de vision en Blackhole.
- Los resultados de simulacion incluyen tiempos de espera de simulacion e inferencia; los timeouts se contabilizan como fallos, lo que puede infravalorar el rendimiento en tareas de horizonte largo.
- No hay informacion disponible sobre sesgos conocidos, idiomas soportados ni datos de entrenamiento del modelo base, por lo que no puede evaluarse el riesgo de sesgo ni la cobertura linguistica.
- La evaluacion original se realizo con TP2 y decodificacion especulativa DFlash2 (K=7); los numeros de Tensix usan decodificacion simple, no son directamente comparables.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y las notas de marcas. El proyecto es comunitario e independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio usa un formato de pesos propietario tile-packed que no carga en transformers sin desempaquetado previo; el despliegue en produccion queda restringido al ecosistema `tensix-runner`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-tenstorrent-tensix/
- Runner tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion OpenETA en Hugging Face: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
