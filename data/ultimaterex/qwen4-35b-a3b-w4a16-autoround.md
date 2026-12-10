# ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound es una cuantizacion de la familia Qwen4, en concreto del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. El modelo original combina expertos enrutados con mecanismos de atencion lineal tipo DeltaNet y un indexador QSA, y esta pensado para generacion de texto, razonamiento y codigo con un coste de inferencia reducido gracias a su naturaleza MoE. Esta version concreta la publica el usuario ultimaterex en Hugging Face.

La aportacion de esta ficha es la cuantizacion W4A16 (pesos INT4, activaciones BF16) realizada con AutoRound en grupos de 128, que reduce el peso en GPU a unos 19,7 GiB en modo solo texto y permite ejecutar el modelo en una unica tarjeta de 24 GB, algo impensable con los pesos BF16 originales. El autor valida el resultado en una RTX 3090 con vLLM y decodificacion especulativa MTP, alcanzando velocidades de decodificacion de entre 141 y 255 tokens por segundo segun configuracion.

Es relevante ahora porque demuestra que un MoE de gran tamano puede desplegarse en hardware de consumo con perdida de perplejidad muy contenida (+1,4 % frente a una referencia W4A16 con atencion BF16 en dos GPUs), y porque incluye scripts, parches y configuracion de despliegue listos para reproducir. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DeltaNet/QSA e hiperconexiones (familia qwen4_moe) |
| Parametros totales | 6.440.814.743 (segun safetensors del repo cuantizado; el nombre del modelo base indica 35B totales) |
| Parametros activos | 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | 32K por defecto en `launch.sh`; hasta 128K con KV en FP8 y `--max-model-len 131072` |
| Tipos de cuantizacion | W4A16 INT4 (grupo 128, simetrico, AutoRound 200 iteraciones); MTP en INT4 grupo 32; tabla N-gram en FP8; routers, gates, DeltaNet a/b, QSA indexer, hiperconexiones, expertos compartidos y normas en BF16; torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con expertos enrutados y expertos compartidos. Incorpora proyecciones DeltaNet, un indexador QSA para atencion dispersa, hiperconexiones y una capa de decodificacion especulativa MTP (Multi-Token Prediction). Ademas incluye una tabla N-gram (PLE/Engram) que en esta version se conserva en FP8 tal cual la publica Qwen, y una torre de vision en BF16 para entrada de imagenes.

Sobre el entrenamiento original no se aportan datos en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta el autor de la cuantizacion es el proceso de post-entrenamiento: AutoRound con 200 iteraciones y calibracion de 128 x 2048 muestras para los expertos enrutados, atencion y proyecciones DeltaNet; cuantizacion separada de la capa MTP con grupos de 32 y escalas recortadas por MSE; y sujecion de la tabla N-gram FP8 sin modificar desde Qwen/Qwen4-35B-A3B-FP8. La innovacion practica destacable es el parche `vllm-patch/mtp.py`, que crea las proyecciones del borrador MTP en el dispositivo meta para evitar el OOM en 24 GB, y el ajuste `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` para reducir el buffer de prefill del indexador QSA.

## Capacidades

- Generacion de texto en modo conversacion y en modo prosa larga.
- Razonamiento y matematicas: el autor reporta ~250 tok/s en decodificacion para cargas de matematicas con MTP_N=3.
- Generacion de codigo: ~255 tok/s en decodificacion para codigo con MTP_N=3 y KV en FP8.
- Vision: soporta entrada de imagenes con la torre de vision en BF16; probado con una PNG sintetica (circulo rojo, cuadrado azul, numero 43) descrita correctamente. Video no probado.
- Decodificacion especulativa MTP con aceptacion de borrador del ~58 % en la version actualizada de la capa MTP.
- Contexto largo: recuperacion tipo needle 5/5 a ~59K y ~117K tokens con KV en FP8.
- Capacidades multilingues: no disponible (la model card no las detalla).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el autor recomienda MTP_N=3 para trabajo de codigo y agentes.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con una RTX 3090 y MTP_N=3 se obtienen ~255 tok/s en codigo, suficiente para autocompletado interactivo y refactorizacion en IDE sin depender de la nube.
- Agentes de codigo multi-paso: el modo MTP_N=3 con KV en FP8 mantiene 172K tokens de pool KV y 128K de contexto maximo, lo que permite cadenas largas de llamadas a herramientas y lectura de repositorios completos.
- Razonamiento matematico asistido: ~250 tok/s en tareas de matematicas con MTP_N=3, adecuado para resolver problemas paso a paso con verificacion.
- Procesamiento de documentacion tecnica extensa: con 128K de contexto y necesidad de recuperacion a ~117K tokens verificada 5/5, sirve para resumir y consultar manuales o expedientes largos en una sola pasada.
- Analisis de imagenes puntual: activando la torre de vision con `--limit-mm-per-prompt '{"image":1,"video":0}'` y ajustando el presupuesto KV a ~900 MB, se pueden describir capturas o diagramas simples en local.
- Servicio OpenAI-compatible en laboratorio: `launch.sh` expone la API en el puerto 8017, lo que permite integrar el modelo en pipelines internos de evaluacion o prototipos sin infraestructura dedicada.
- Cache de prefijos en RAM: con `OFFLOAD_GIB=8` un prefijo de 59K tokens se recupera en 0,34 s en lugar de 7,9 s, util para sesiones de chat largas con contexto repetido.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perplejidad (32K tokens de docs + codigo), referencia W4A16 g32 con atencion BF16 en 2x24 GB | 3,4645 |
| Perplejidad, este modelo en 1x24 GB | 3,5142 (+1,4 %) |
| Perplejidad, mismo layout con round-to-nearest simple en 1x24 GB | 3,6172 (+4,4 %) |
| Perplejidad con KV en FP8 | 3,508 |
| Decodificacion MTP=1, codigo | ~200 tok/s |
| Decodificacion MTP=1, prosa | ~168 tok/s |
| Decodificacion MTP=1, aceptacion de borrador | ~80 % |
| Decodificacion MTP_N=3 con KV FP8, codigo | ~255 tok/s |
| Decodificacion MTP_N=3 con KV FP8, matematicas | ~250 tok/s |
| Decodificacion MTP_N=3 con KV FP8, prosa | ~141 tok/s |
| Prefill (prompts de 2K a 28K) | 4,4K-7,2K tok/s |
| Decodificacion sin MTP | ~129 tok/s |
| Needle retrieval con KV FP8 | 5/5 a ~59K y ~117K tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,7 GiB de pesos en GPU en modo solo texto; 20,5 GiB con imagenes activadas.
- GPU probada: 1x RTX 3090 (24 GB, Ampere). Requiere Ampere o superior; Turing (2080 Ti) no funciona porque Marlin MoE necesita FP16 y QSA de Qwen4 necesita BF16.
- Caben en GPU de consumo de 24 GB (3090, 4090). En tarjetas con pantalla conectada hay que reducir `--kv-cache-memory` porque los ajustes maximos dejan solo ~120 MiB libres.
- Despliegue: vLLM con la imagen day-0 `vllm/vllm-openai:qwen4` y runtime NVIDIA de Docker. El soporte upstream (vllm-project/vllm#71659) aun no esta fusionado.
- Presupuestos KV: `launch.sh` usa BF16 KV con 1,3 GB (pool 34,8K, contexto 32K); `KV=bf16max` sube a 2,67 GB (pool 88K, contexto 64K); `KV=fp8` usa 2,67 GB con FP8 (pool 172K, contexto 128K).
- Latencia y throughput: ver tabla de benchmarks; el prefill oscila entre 4,4K y 7,2K tok/s y la decodificacion entre 129 y 255 tok/s segun configuracion.
- Opcion de offload: `OFFLOAD_GIB=8` mantiene prefijos evacuados en 8 GiB de RAM host, con recuperacion de 0,34 s para un prefijo de 59K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound (este) | 35B totales / 3B activos | 32K por defecto, 128K con FP8 KV | W4A16 INT4 + MTP INT4 + N-gram FP8 | Apache 2.0 | Hugging Face, vLLM day-0 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible en la informacion | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible en la informacion | FP8 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16 introduce una perdida de perplejidad del +1,4 % frente a la referencia W4A16 con atencion BF16; en tareas sensibles a precision conviene validar con la version BF16 o FP8.
- Requiere una imagen Docker day-0 de vLLM y un parche propio (`vllm-patch/mtp.py`) para caber en 24 GB; el soporte upstream aun no esta fusionado, lo que complica el mantenimiento en produccion.
- El ajuste `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` es necesario para evitar OOM en el primer prompt largo; sin el, el buffer por defecto de 512 MiB no se contabiliza al arrancar.
- Turing (2080 Ti) no es compatible por la combinacion de requisitos FP16 de Marlin MoE y BF16 de QSA.
- Los ajustes maximos de KV dejan ~120 MiB libres en una 3090 sin pantalla; con display conectado hay que reducir el presupuesto y el contexto efectivo baja.
- El offload de prefijos en RAM no puede convivir con `expandable_segments`; el script lo desactiva y reduce el pool KV a 147K tokens.
- La torre de vision solo se ha probado con una imagen sintetica; el soporte de video esta sin probar.
- No hay informacion sobre sesgos, riesgo de alucinacion ni cobertura idiomatica en la model card; se recomienda evaluacion propia antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B enlazada en la model card.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Pull request de soporte upstream en vLLM: vllm-project/vllm#71659
