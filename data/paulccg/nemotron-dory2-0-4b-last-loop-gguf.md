# paulccg/Nemotron-Dory2.0-4B-Last-Loop-GGUF

## Resumen

Nemotron-Dory2.0-4B-Last-Loop-GGUF es una cuantizacion comunitaria en formato GGUF del modelo NVIDIA Nemotron-Labs Dory 2.0 4B (BF16), publicada por el usuario paulccg. El modelo base lo desarrolla NVIDIA y emplea una arquitectura recurrente por capas de atencion repetidas: el modelo ejecuta cuatro bucles ("loops") por defecto sobre esas capas, lo que da lugar a un modelo de 4.116.202.816 parametros totales.

La aportacion principal de esta publicacion es doble. Por un lado, una cuantizacion Q4_K_M de 2,49 GB orientada a inferencia en CPU. Por otro, la activacion del modo de cache KV "last_loop", que reutiliza la cache de la ultima pasada por las capas de atencion recurrentes en lugar de mantener una cache separada por cada bucle. Segun la model card, esto reduce el plan de memoria para una ventana de 128K de 10,15 GiB (caches separadas) a 5,65 GiB con caches F16 (4,24 GiB con caches Q8_0).

Es relevante ahora porque permite ejecutar localmente en CPU un modelo de 4B con ventana de contexto anunciada de hasta 256K con un consumo de memoria muy contenido (5,96 GiB en el plan last-loop con Q8_0 para 256K). La publicacion es reciente (23 de diciembre de 2026), tiene 0 descargas y 0 likes, y solo cubre ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion recurrentes ejecutadas en bucles (arquitectura `dory2`); requiere el fork de llama.cpp `shan18/llama.cpp` (commit `c7a2009584dce855eb7dece379010e89f1ceb521`) |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K segun los planes de memoria de la model card (4K, 32K, 64K, 128K, 256K); las pruebas realizadas fueron con 4K |
| Tipos de cuantizacion | Q4_K_M (Q4_K mix); caches KV en F16 o Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW-1.1 (`license: other`) |
| Formato de pesos | GGUF (`Nemotron-Dory2.0-4B-LastLoop-Q4_K_M.gguf`, 2,49 GB) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron-Labs Dory 2.0 4B (BF16). La model card de esta cuantizacion no describe la composicion del dataset de entrenamiento ni si hubo RLHF o DPO; no hay datos disponibles sobre tokens de entrenamiento en la informacion proporcionada.

La innovacion tecnica destacable en esta publicacion es la gestion de la cache KV en la inferencia. El modelo corre cuatro bucles por defecto y, con el modo `dory2.recurrent_kv_cache_mode=str:last_loop`, retiene en la cache KV solo la ultima pasada por las capas de atencion repetidas, en lugar de mantener una cache separada por bucle. El autor advierte que cambiar este ajuste puede cambiar las respuestas. La cuantizacion se obtuvo convirtiendo directamente el GGUF BF16 de NVIDIA, conservando el tokenizer, la plantilla de chat y los 306 tensores F32.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento de aritmetica sencilla validado en las pruebas del autor (respondio `42` a "17 + 25" con temperatura 0 y eligio correctamente el color mas economico de tres).
- Capacidad de controlar el modo de razonamiento (`--reasoning off` en la configuracion capturada del servidor llama.cpp); la model card no detalla si existe modo de razonamiento extendido.
- Ventana de contexto larga anunciada por los planes de memoria (hasta 256K), aunque no se ha validado el recuerdo de informacion en ventanas largas.
- No consta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en CPU: con el servidor llama.cpp del kit precompilado y el archivo Q4_K_M de 2,49 GB, se puede servir un chat en una maquina Linux x86-64 sin GPU usando 2,62 GiB a 4K, adecuado para entornos sin acceso a GPU.
- Prototipado y evaluacion de modelos recurrentes: investigadores interesados en arquitecturas con bucles de atencion pueden comparar el modo `last_loop` frente a `per_loop` con el mismo archivo mediante `--override-kv`.
- Despliegue en portatiles o estaciones modestas: el plan de 4K con caches Q8_0 requiere 2,58 GiB, lo que permite ejecutarlo en equipos con 6 GiB de RAM dejando margen para el sistema operativo.
- Servicio de chat monousuario con ventana media: con 32K y caches Q8_0 se necesitan 2,95 GiB, util para resumir documentos cortos o conversaciones de varias vueltas en local.
- Escenarios de privacidad estricta: el servidor se ejecuta en `127.0.0.1` con `--offline`, sin telemetria ni red, apropiado para entornos donde los datos no pueden salir de la maquina.
- Pruebas de regresion de cuantizaciones: el autor publica checksums SHA-256 y mediciones de perplejidad reproducibles sobre WikiText-2 (510 predicciones), lo que sirve como referencia para validar otras conversiones.

## Benchmarks y rendimiento

El autor publica una comparacion de perplejidad sobre las mismas 510 predicciones de siguiente token de WikiText-2, con cuatro bucles en todas las ejecuciones:

| Archivo | F16, por bucle | F16, last loop | Q8_0, last loop | F16 last / per loop |
|---|---:|---:|---:|---:|
| Last Loop, 2,49 GB | 10,3592 | 10,3144 | 10,3327 | 0,9957 |
| maternion Q4_K_M, 2,76 GB | 10,2039 | 10,2389 | 10,2317 | 1,0034 |

El cambio a cache last-loop con F16 redujo la perplejidad un 0,43 % en el archivo de 2,49 GB y la aumento un 0,34 % en el de 2,76 GB; el archivo mayor obtuvo mejor puntuacion en los tres ajustes. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- Inferencia en CPU (unico escenario probado por el autor; no se ha probado inferencia en GPU).
- La caja precompilada de Linux x86-64 requiere SSE4.2, AVX, AVX2, BMI2, F16C y FMA.
- Memoria de CPU planificada para un slot de chat (pesos, contexto y computo):

| Ventana | Caches separadas, F16 | Last loop, F16 | Last loop, Q8_0 |
|---:|---:|---:|---:|
| 4K | 2,76 GiB | 2,62 GiB | 2,58 GiB |
| 32K | 4,43 GiB | 3,30 GiB | 2,95 GiB |
| 64K | 6,34 GiB | 4,09 GiB | 3,38 GiB |
| 128K | 10,15 GiB | 5,65 GiB | 4,24 GiB |
| 256K | 17,77 GiB | 8,77 GiB | 5,96 GiB |

- El autor recomienda reservar memoria adicional para el sistema operativo y otros procesos; un plan de 6 GiB no garantiza encajar en una maquina de 6 GiB.
- Configuracion de servidor usada en las pruebas a 4K: `-ngl 0 -fa on -t 2 -tb 2 -c 4096 -b 512 -ub 512 --parallel 1 --cache-ram 0 -ctk f16 -ctv f16 --jinja --reasoning off`, con `--load-mode mmap --no-repack --fit off --no-context-shift`.
- No se proporcionan cifras de latencia ni throughput (tokens por segundo).

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Ventana | Perplejidad WikiText-2 (F16, last loop) | Licencia |
|---|---|---|---|---|---|
| paulccg Dory 2.0 4B Last Loop | 2,49 GB | Q4_K_M | hasta 256K (planes) | 10,3144 | OpenMDW-1.1 |
| maternion Dory 2.0 4B GGUF | 2,76 GB | Q4_K_M | no disponible en la fuente | 10,2389 | no disponible en la fuente |
| nvidia Dory 2.0 4B BF16 (`NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`) | no disponible en la fuente | BF16 | no disponible en la fuente | no disponible | no disponible en la fuente |

No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo esta cubierto el ingles; no se reportan capacidades multilingues.
- Las pruebas de generacion son cortas (respuestas a una suma y a una eleccion de color); el autor advierte de que no se ha llenado una ventana de 256K ni se ha evaluado el recuerdo de detalles en conversaciones largas.
- La perplejidad se calculo sobre dos fragmentos cortos de ingles; no predice el comportamiento en contexto largo.
- Cambiar `dory2.num_loops` o `dory2.recurrent_kv_cache_mode` puede alterar las respuestas del modelo.
- El script `chat.sh` del kit selecciona dos bucles con caches separadas; hay que lanzar el servidor directamente para usar cuatro bucles y cache last-loop.
- La arquitectura `dory2` no esta soportada por llama.cpp upstream; requiere el fork indicado por NVIDIA, lo que limita el soporte de herramientas de terceros.
- No hay pruebas de inferencia en GPU.
- La licencia es OpenMDW-1.1 (etiquetada como "other"); conviene revisar los terminos del enlace de licencia antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paulccg/Nemotron-Dory2.0-4B-Last-Loop-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Cuantizacion alternativa de maternion: https://huggingface.co/maternion/Nemotron-Labs-Dory2.0-4B-GGUF
- Comparador de archivos y ajustes (Space): https://huggingface.co/spaces/paulccg/nemotron-dory2-gguf
- Kit de CPU para Linux: https://github.com/paul-cch/which-gguf/releases/tag/dory-v1.0
- Construccion desde fuentes: https://github.com/paul-cch/which-gguf/tree/main/tools/dory/last_loop
- Fork de llama.cpp recomendado: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
