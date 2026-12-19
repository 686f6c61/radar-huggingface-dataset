# Xylolabs/ETA0-27B-Tenstorrent-Tensix

## Resumen

ETA0-27B-Tenstorrent-Tensix es una cuantizacion del modelo OpenMOSS-Team/ETA0-27B (revision 00420b36a47d), un modelo multimodal de 27.000 millones de parametros orientado a agentes encarnados, publicado por el equipo OpenETA del Shanghai Innovation Institute y derivado mediante fine-tuning de Qwen3.8-27B. El modelo original lee multiples vistas de camara y el estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que un bucle de control externo (OpenETA) ejecuta y devuelve como observaciones.

Esta variante, mantenida por Xylolabs como proyecto comunitario independiente, empaqueta los pesos en formato tile-packed para el acelerador Tensix de Tenstorrent (Blackhole y Wormhole), en dos precisiones: `bfloat8_b` (`bfp8-packed/`) y `bfloat4_b` (`bfp4-packed/`). Incluye el codificador de vision de 27 capas (`model.visual.*`, lineales en `bfloat8_b`) y omite los pesos MTP inicializados a cero del modelo original. Es relevante porque permite ejecutar un modelo multimodal de 27B en hardware Tenstorrent con un consumo medido de 77,8 W a 1 chip, algo inedito para este tamano en esa plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (configuracion `Qwen3_5ForConditionalGeneration`), con codificador de vision de 27 capas y pesos MTP (multi-token prediction) |
| Parametros totales | 27B (modelo base ETA0-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens maximos en la configuracion; el contexto usable depende del runtime y de la memoria disponible |
| Tipos de cuantizacion | `bfloat8_b` tile-packed (`bfp8-packed/`, 30,57 GB) y `bfloat4_b` tile-packed (`bfp4-packed/`, 18,41 GB); lineales del vision encoder en `bfloat8_b` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (18 shards numerados en el modelo base mas `model-mtp.safetensors`; en esta variante, carpetas `bfp8-packed/` y `bfp4-packed/` con pesos tile-packed para Tensix) |

## Arquitectura y entrenamiento

El modelo base ETA0-27B es un fine-tuned de Qwen3.8-27B con arquitectura de transformer multimodal (`Qwen3_5ForConditionalGeneration` en Transformers 5.12.1). Procesa multiples vistas de camara junto con el estado del robot y genera llamadas a herramientas estructuradas; el entorno OpenETA ejecuta esas llamadas y devuelve observaciones para que el modelo verifique el resultado y ajuste la siguiente accion. El checkpoint publicado corresponde al paso JSON 2279 e incluye pesos entrenados de prediccion multi-token (MTP) en un fichero separado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La variante de Xylolabs aplica cuantizacion GPTQ con formatos BFP (block floating point) propios de Tenstorrent, empaquetados en tiles para el motor Tensix. La cuantizacion se midio contra BF16 en NVIDIA H200 (PyTorch 2.15.0+cu132, Transformers 5.26.0): `bfp8-packed/` alcanza una KL media de 0,016427 y un 98,74 % de top-1 en WikiText-2, mientras que `bfp4-packed/` obtiene una KL media de 0,182673 y un 93,00 % de top-1 en el mismo conjunto. En la comprobacion de respuestas (answer check) ambas variantes obtienen 39/40. Existe tambien un proceso de desempaquetado a `bf16` mediante `python -m tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`.

## Capacidades

- Razonamiento multimodal: procesa multiples vistas de camara y estado del robot para decidir la siguiente accion.
- Generacion de llamadas a herramientas estructuradas (tool calling), con bucle de ejecucion y observacion externo (OpenETA).
- Razonamiento multi-paso y planificacion de horizonte largo en tareas de manipulacion robotica.
- Capacidad de vision integrada mediante un codificador de 27 capas.
- Prediccion multi-token (MTP) en el modelo base, util para decodificacion especulativa.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Control de robots manipuladores en simulacion: el modelo recibe imagenes de varias camaras y el estado articular, emite llamadas a herramientas y OpenETA las ejecuta en el simulador (LIBERO, LIBERO-Pro, RoboCasa Cosmos) devolviendo observaciones para el siguiente paso. Es el caso de uso principal para el que fue entrenado.
- Evaluacion de politicas de agentes encarnados: sirve como referencia para comparar estrategias de planificacion en tareas de manipulacion de horizonte largo, con una tasa de exito agregada del 79,79 % en 1.638 episodios validos.
- Prototipado en hardware Tenstorrent: con `bfp4-packed/` en un solo chip Blackhole p300c se obtienen 21,13 tokens/s en decodificacion (tg128) con 77,8 W, lo que permite desplegar un modelo de 27B en un entorno de bajo consumo para pruebas de concepto.
- Despliegue en sistemas embebidos o de borde con restricciones termicas: la configuracion de 1 chip y 77,8 W encaja en plataformas con presupuesto de potencia reducido, a costa de una perdida de precision medible (KL media 0,182673 frente a BF16).
- Escalado con paralelismo tensorial: con TP2 o TP4 en TT-QuietBox 2 se alcanzan 31,64 y 48,37 tokens/s respectivamente en `bfp4-packed/`, adecuado para entornos de investigacion que necesitan mayor throughput.
- Investigacion sobre cuantizacion BFP: los datos de KL y top-1 por tamano de fichero permiten estudiar el compromiso entre precision y memoria en formatos de bloque para aceleradores no GPU.
- Generacion de datos sinteticos de trayectorias roboticas: el modelo puede emitir secuencias de llamadas a herramientas que se registran como demostraciones para entrenamiento posterior.

## Benchmarks y rendimiento

Precision de la cuantizacion frente a BF16 (medido en NVIDIA H200, PyTorch 2.15.0+cu132, Transformers 5.26.0):

| Carpeta | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 30,57 GB | 0,000840 | 98,74 % | 0,047487 | 97,47 % | 0,000953 | 98,85 % | 0,016427 | 39/40 |
| `bfp4-packed/` | 18,41 GB | 0,028692 | 93,00 % | 0,467966 | 87,80 % | 0,051361 | 92,66 % | 0,182673 | 39/40 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decodificacion simple, kernels trazados, ttnn 0.83.0, solo ruta de texto; los tokens greedy del dispositivo coinciden con Transformers 32/32 en todas las filas, PCC por capa >= 0,999990):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Vatios | J/token |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007 | 21,13 | 20,68 | 77,8 | 3,593 |
| `bfp4-packed/` | 2 (TP2) | 1.590 | 31,64 | 31,15 | 141,7 | 4,254 |
| `bfp4-packed/` | 4 (TP4) | 2.165 | 48,37 | 47,63 | 262,2 | 5,042 |
| `bfp8-packed/` | 2 (TP2) | 1.351 | 23,06 | 22,79 | 142,8 | 5,957 |
| `bfp8-packed/` | 4 (TP4) | 2.019 | 38,15 | 37,76 | 271,3 | 6,972 |

Resultados del modelo base ETA0-27B en simulacion (1.640 episodios, simulacion en CPU e inferencia TP2 con DFlash2 K=7):

| Benchmark | Episodios exitosos / validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75 % | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38 % | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30 % | 19 min 20 s |
| Total | 1.307 / 1.638 | 79,79 % | no disponible |

Desglose en LIBERO: 100/100 en Spatial, 98/100 en Object, 96/100 en Goal y 65/100 en LIBERO-10. Los tiempos incluyen simulacion y esperas de inferencia; los timeouts cuentan como fallos y se excluyeron dos fallos de compresion de contexto clasificados como errores de infraestructura (uno en LIBERO-Pro y otro en RoboCasa Cosmos).

## Requisitos de hardware

- VRAM o memoria de dispositivo: 18,41 GB para `bfp4-packed/` y 30,57 GB para `bfp8-packed/` (tamano de los ficheros de pesos).
- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole y Wormhole). Los benchmarks publicados usan Blackhole p300c en TT-QuietBox 2.
- Configuraciones validadas: 1 chip y 2 chips (TP2) para `bfp4-packed/`; 2 chips (TP2) y 4 chips (TP4) para `bfp8-packed/`. El comando de ejemplo usa `bfp4-packed/` en 1 chip.
- GPU de consumo: no disponible; no se han publicado resultados en GPUs consumer. La medicion de precision en H200 es solo una referencia de calidad, no de despliegue.
- Despliegue: `tensix-runner` (repositorio de Xylolabs) con `--chips 2` o `--chips 4` para `bfp8-packed/`; descarga con `hf download Xylolabs/ETA0-27B-Tenstorrent-Tensix --include "bfp4-packed/*"`. Desempaquetado a `bf16` con `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Throughput y latencia: 21,13 tokens/s (tg128) con 1 chip y `bfp4-packed/`, 31,64 tokens/s con TP2 y 48,37 tokens/s con TP4; prefill pp512 de 1.007, 1.590 y 2.165 respectivamente. Consumo de 77,8 W (1 chip), 141,7 W (TP2) y 262,2 W (TP4) con `bfp4-packed/`, y 142,8 W (TP2) y 271,3 W (TP4) con `bfp8-packed/`. Eficiencia de 3,593 J/token en el caso de 1 chip con `bfp4-packed/`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| ETA0-27B-Tenstorrent-Tensix (`bfp4-packed/`) | 27B | 262.144 | KL media 0,182673; 21,13 tokens/s en 1 chip Blackhole | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| ETA0-27B-Tenstorrent-Tensix (`bfp8-packed/`) | 27B | 262.144 | KL media 0,016427; 23,06 tokens/s en TP2 Blackhole | apache-2.0 | Hugging Face |
| OpenMOSS-Team/ETA0-27B (BF16) | 27B | 262.144 | LIBERO 89,75 %; LIBERO-Pro 82,38 %; RoboCasa Cosmos 52,30 % | apache-2.0 | Hugging Face |
| Qwen3.8-27B (modelo del que deriva) | 27B | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de 27B de proposito general no esta disponible en la informacion proporcionada; las alternativas mas directas son las otras variantes del mismo modelo base.

## Limitaciones y advertencias

- La manipulacion de horizonte largo sigue siendo dificil, especialmente en LIBERO-10, donde la tasa de exito cae al 65 %.
- Los resultados de simulacion describen este checkpoint bajo la configuracion de evaluacion del equipo; no establecen tasas de exito para robots fisicos ni para variantes cuantizadas.
- La cuantizacion `bfp4-packed/` degrada notablemente la precision frente a BF16: KL media de 0,182673 y 87,80 % de top-1 en el conjunto de chat, frente a 0,016427 y 97,47 % de `bfp8-packed/`. Para tareas sensibles a la precision conviene usar `bfp8-packed/` o desempaquetar a `bf16`.
- Los benchmarks de rendimiento en Blackhole solo cubren la ruta de texto; no hay mediciones publicadas de la ruta de vision en Tensix.
- El contexto maximo de 262.144 tokens es una cifra de configuracion; el contexto usable depende del runtime y de la memoria disponible, y en la evaluacion del modelo base se registraron dos fallos de compresion de contexto.
- Los pesos MTP inicializados a cero del modelo base se omiten en esta variante, por lo que las funciones que dependan de ellos no estan disponibles.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo base es un derivado de Qwen3.8-27B cuyas condiciones no se detallan en la informacion proporcionada; conviene revisar la licencia de la cadena de modelos antes de un uso comercial.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion ni de soporte de la comunidad.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- Hay que validar las llamadas a herramientas y el comportamiento de la tarea en simulacion antes de pasar a hardware fisico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto y demos OpenETA: https://openmoss.ai/OpenETA/
- Codigo OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- BENCHMARKS.md del repositorio: ./BENCHMARKS.md (referenciado en la model card)
