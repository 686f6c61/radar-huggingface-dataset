# ProprietaryLegal/dsv41-async-hostflag-handoff

## Resumen

`dsv41-async-hostflag-handoff` es un repositorio de codigo e ingenieria de inferencia publicado por PLI Labs (Proprietary Legal Intelligence) en Hugging Face, no un modelo con pesos. Documenta un mecanismo de "handoff" asincrono mediante flags en memoria host mapeada que permite solapar rondas remotas de un drafter (DSpark) con el trabajo del motor de inferencia en DGX Spark (GB10) y en configuraciones x86 con RTX 3090, sin invocar CUDA desde el proceso proxy.

El problema que resuelve es el bloqueo de la CPU del motor en rondas sincronas de red, asi como los interbloqueos (deadlocks) detectados en GB10 cuando un hilo auxiliar que llama a CUDA compite con la carga de modulos del kernel (`cuModuleLoadData`, carga perezosa de modulos CUDA, kernels JIT de Triton). La solucion sustituye el handshake por contadores de 32 bits en memoria pinned host-mapped, con `cuStreamWriteValue32` y `cuStreamWaitValue32` en el lado del motor y atomicos acquire/release en una pequena libreria C sin CUDA (`hostflag.c`) en el lado del proxy.

El estado del proyecto es **retirado**: la model card indica que forma parte de un build que ya no se ejecuta y se conserva como registro del metodo. El modelo al que se asocia el tag `deepseek-v4` es un DeepSeek-V4.1-Flash en formato EXL3 de terceros (PLI Labs), no un modelo propio entrenado por el autor del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de mecanismo de handoff asincrono para inferencia (no contiene pesos de modelo). El drafter remoto sobre el que se prueba se identifica como DSpark, asociado al tag `deepseek-v4` / `deepseek-v4.1-flash` |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el mecanismo; el modelo objetivo en la coleccion asociada se distribuye en EXL3 (segun el nombre del build de referencia) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | No aplica (repositorio de codigo); los builds asociados referencian formato EXL3 |
| Libreria declarada | vllm |
| Hardware objetivo | NVIDIA DGX Spark (GB10) y GPUs x86 (RTX 3090) |
| Primitivas CUDA empleadas | `cuStreamWaitValue32`, `cuStreamWriteValue32`, `cuMemcpyHtoDAsync` |
| Timeout watchdog | 200 ms por ronda |

## Arquitectura y entrenamiento

No hay entrenamiento asociado: el repositorio implementa un protocolo de sincronizacion entre dos procesos. El motor de inferencia (proceso principal, con la stream de GPU) y un proceso proxy separado se comunican mediante una region `memfd` compartida que contiene flags, descriptores, filas preparadas y respuestas. El flujo del motor es: gather de filas, copia D2H a memoria pinned, escritura de `gathered = t` mediante `cuStreamWriteValue32` sobre una palabra host-mapped, espera de `released >= t` con `cuStreamWaitValue32`, y copia de la respuesta. El proxy hace spin sobre `gathered` con atomicos acquire/release implementados en `hostflag.c` (sin llamadas a CUDA ni a torch, con un test que falla si detecta alguna), realiza la ronda de red, escribe la respuesta en memoria pinned y publica `released = t`.

El diseño incluye gestion acotada de fallos: timeout, breaker, error de encolado y desconexion liberan igualmente la stream sin llamar a CUDA; un watchdog nativo reclama rondas vencidas (deadline de 200 ms) y publica cero drafts, de modo que la decodificacion cae a modo solo-target. Un solo publicador puede ganar cada ronda, y la GPU confirma el consumo antes de reutilizar el buffer de respuesta. Ante perdida del proxy, el motor recolecta el proceso antiguo, drena la stream y reinicia una sesion de worker con flags reseteados. El arranque ejecuta un self-test con todos los kernels prelanzados y rechaza el modo asincrono si el dispositivo no admite punteros host para operaciones de memoria de stream.

## Capacidades

- Solapamiento de rondas remotas de drafter con el trabajo del motor de inferencia, evitando el bloqueo de la CPU por latencia de red.
- Handoff sin CUDA entre la stream de GPU y un proceso proxy externo mediante flags en memoria host mapeada.
- Recuperacion acotada ante fallos del proxy (timeout, breaker, errores de encolado, desconexiones) con liberacion garantizada de la stream.
- Modo de degradacion a decodificacion solo-target cuando una ronda vence el deadline de 200 ms.
- Watchdog nativo con publicacion de cero drafts para rondas reclamadas y garantia de publicador unico por ronda.
- Supervisado con drills especificos para GB10; requiere su propia verificacion de ordenacion en otras imagenes y GPUs.
- Reproduccion del deadlock de carga perezosa de modulos CUDA en RTX 3090 (`repro.py`), con solucion via `CUDA_MODULE_LOADING=EAGER` o prelanzado de kernels.
- No es un modelo de texto: no ofrece generacion, tool calling ni capacidades multilingues por si mismo.

## Casos de uso

- Decodificacion especulativa con drafter remoto en DGX Spark: el motor deja la stream aparcada en un flag y el proxy hace la ronda de red, lo que recupera el solapamiento que se perdia con rondas sincronas en configuraciones donde el drafter no corre en la misma GPU.
- Inferencia multi-GPU con offload a x86: el build asociado documenta 2x DGX Spark con drafter en x86 (RTX 3090), y este mecanismo elimina la penalizacion de prefill medida en el proxy de hilos anterior.
- Servicios de generacion en GB10 con latencia de red variable: el watchdog de 200 ms garantiza que una ronda lenta no bloquea la stream y que la respuesta se produce en modo solo-target.
- Investigacion de ordenacion de operaciones CUDA: el repositorio documenta con gdb y con una reproduccion minima los interbloqueos entre carga de modulos CUDA, kernels JIT de Triton y `cuMemcpyHtoDAsync`, util para diagnosticar fallos similares en otros pipelines.
- Integracion en entornos legales con requisitos de trazabilidad: PLI Labs orienta sus sistemas a trabajo juridico propio del despacho y este mecanismo forma parte de la infraestructura de inferencia de sus builds.
- Recuperacion ante fallos en produccion: supervision de un proxy separado que puede morir o colgarse sin dejar la GPU bloqueada, con reapertura de sesion y reseteo de flags.
- Prototipado de mecanismos de espera en stream para fetches remotos cuyo completado debe liberar una stream aparcada, sin exponer al proceso auxiliar a llamadas CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona cualitativamente una eliminacion de la penalizacion de prefill del proxy de hilos anterior y un self-test que pasa en 0,02 s con `CUDA_MODULE_LOADING=EAGER` o con kernels prelanzados, pero no aporta tablas de latencia o throughput.

## Requisitos de hardware

- GPUs objetivo: NVIDIA DGX Spark (GB10) y, en modo x86, RTX 3090 como drafter o proxy.
- El dispositivo debe admitir punteros host para operaciones de memoria de stream (`cuStreamWaitValue32` / `cuStreamWriteValue32` sobre memoria host mapeada); el self-test rechaza el modo asincrono en caso contrario.
- VRAM: no disponible; depende del modelo servido (DeepSeek-V4.1-Flash en EXL3 en los builds de la coleccion).
- Configuraciones asociadas: 1x RTX 3090 (desde el 23 de octubre de 2026), 2x DGX Spark con TP=2, y 2x DGX Spark mas 2x RTX 3090 como drafter x86.
- Despliegue: el repositorio se etiqueta con `vllm`; no se documentan integraciones con llama.cpp, Ollama o TGI.
- Requisito de memoria del sistema: region `memfd` compartida para flags, descriptores, filas preparadas y respuestas, mas buffers en memoria pinned.
- Latencia/throughput: no disponibles; el deadline configurable del watchdog es de 200 ms.

## Comparativa con modelos similares

| Repositorio | Tipo | Hardware objetivo | Mecanismo | Estado | Licencia |
|---|---|---|---|---|---|
| dsv41-async-hostflag-handoff | Repositorio de codigo | DGX Spark GB10 y x86 RTX 3090 | Handoff asincrono con flags en memoria host (sin CUDA en el proxy) | Retirado | apache-2.0 |
| DGX 2X AmPLIfy (DeepSeek-V4.1-Flash 1214 EXL3 2xDGX-Spark TP2) | Build/modelo | 2x DGX Spark | TP=2 | Build actual de referencia | No disponible en la informacion |
| DGX sPLIce (DeepSeek-V4.1-Flash 2xDGX-Spark + 2xRTX3090 drafter x86) | Repositorio/build | 2x DGX Spark y 2x RTX 3090 | Drafter remoto en x86 | No especificado | No disponible en la informacion |
| vLLM (upstream) | Motor de inferencia | Multiples GPUs | Servidor de inferencia | Activo | Apache-2.0 |

No hay modelos comparables en sentido estricto, ya que el repositorio no distribuye pesos.

## Limitaciones y advertencias

- Repositorio retirado: la model card lo declara explicitamente parte de un build que ya no se ejecuta; se conserva solo como registro del metodo.
- No contiene pesos de modelo, pipeline ni configuracion de inferencia; los tags `deepseek-v4`, `speculative-decoding` y `rtx-3090` describen el contexto de prueba, no capacidades del repositorio.
- El handshake y las rutas de recuperacion solo estan cualificados en la imagen y el modelo probados; cualquier otra imagen o GPU requiere sus propias comprobaciones de ordenacion.
- Requiere punteros host para operaciones de memoria de stream; si el dispositivo o driver no lo admiten, el modo asincrono se rechaza en el self-test.
- El proceso proxy debe evitar cualquier llamada a CUDA o torch: la model card indica que cualquier llamada CUDA en ese lado entre la espera del motor y la liberacion puede causar un deadlock contra una carga de modulo.
- Sin datos de benchmarks, latencias, throughput ni consumo de VRAM publicados.
- Sin informacion sobre sesgos, idiomas o limites de contexto aplicables, al no ser un modelo de lenguaje.
- Se desaconseja el uso directo como dependencia de produccion dado su estado retirado; el build vigente es DGX 2X AmPLIfy.
- La licencia apache-2.0 cubre el codigo del repositorio; los builds y modelos de terceros referenciados tienen sus propias condiciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-async-hostflag-handoff
- Build actual de referencia: https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Coleccion completa: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Codigo y documentacion: https://github.com/ProprietaryLegal/dsv41-async-hostflag-handoff
- DGX sPLIce: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Archivo fuente del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Arnés de medicion: https://github.com/ProprietaryLegal/dsv41-window-harness
- Drafting con muestreo: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe de proyecto del 27 de octubre: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
