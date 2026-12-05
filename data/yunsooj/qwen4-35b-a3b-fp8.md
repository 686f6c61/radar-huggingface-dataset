# yunsooJ/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba), empaquetado y adaptado por el usuario yunsooJ para su despliegue sobre hardware Tenstorrent Blackhole. El checkpoint base, publicado en FP8 con un tamano de 60,2 GB (frente a los 113,6 GB de la version BF16), esta disenado para inferencia de texto de alta eficiencia con un contexto nativo de hasta 1.048.576 tokens.

La relevancia de este paquete reside en su optimizacion especifica para el acelerador Tenstorrent QuietBox 2 (4x P300c, malla TP4/EP4), incluyendo 23 kernels Tensix personalizados, un cargador nativo de checkpoints FP8 y decodificacion especulativa MTP-4 opcional que alcanza hasta 121,2 tok/s en generacion estructurada JSON. No se trata de un modelo nuevo, sino de una distribucion de inferencia optimizada del checkpoint oficial de Qwen.

El modelo esta pensado para chat de un solo usuario, programacion agentica con tool calling, razonamiento y QA sobre documentos largos. Es texto unicamente: la torre de vision del checkpoint original no se sirve en este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion GDN/QSA y cabeza MTP; kernels Tensix personalizados para Blackhole |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | A3B (aproximadamente 3B activos, segun denominacion) |
| Longitud de contexto | Hasta 1.048.576 tokens (perfil `ctx-1m`); 262.144 por defecto |
| Tipos de cuantizacion | FP8 (float8_e4m3fn con escalado por bloques de 128x128); BF4 compacto para expertos MoE |
| Idiomas soportados | No disponible (la model card menciona capacidades en coreano e ingles en benchmarks de decoding) |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint FP8 (60,2 GB); caches convertidas a BF4 en el primer arranque |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y aproximadamente 3B activos por token, segun la nomenclatura A3B. Incorpora mecanismos de atencion denominados GDN (gated delta rule) y QSA (indexer/selection), asi como una cabeza MTP (multi-token prediction) de una capa y profundidad 4 que habilita decodificacion especulativa nativa. El checkpoint FP8 utiliza cuantizacion por bloques de 128x128 con `weight * weight_scale_inv` y un LUT residente en L1 de 512 bytes para las tablas PLE n-gram.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable de este paquete es la implementacion sobre Tenstorrent Blackhole: 23 kernels C++ fusionados (GDN step/scan, QSA, MoE dense/router/shared/post, PLE, sampler en dispositivo), sharding de estado oculto H/4 con `reduce_scatter`, MoE EP4 sin all-to-all y una cache de prefijo con snapshot al final del prompt que acelera el TTFT en contexto largo hasta 36,9x.

## Capacidades

- Generacion de texto y razonamiento con modo thinking configurable (`reasoning_effort`: off, low, high, xhigh), devuelto en `reasoning_content`.
- Programacion y generacion de codigo, con decodificacion especulativa MTP-4 que alcanza 104,5 tok/s en tareas de coding.
- Generacion de JSON estructurado a 121,2 tok/s en el perfil `ctx-32k-mtp`.
- Tool calling y function calling nativo mediante la plantilla `<tool_call><function=...>` de Qwen4, con soporte de `tools` y `tool_calls` en formato OpenAI.
- Razonamiento multi-paso y uso agentico (mencion explicita a OpenCode).
- Procesamiento de documentos largos de hasta 1M tokens con cache de prefijo.
- Capacidades multilingues: la model card menciona rendimiento en coreano e ingles; el resto no disponible.
- Vision: el checkpoint incluye torre de vision, pero no se sirve en este paquete (solo texto).

## Casos de uso

- Asistente de programacion agentica: integrado en herramientas como OpenCode, el modelo usa tool calling nativo y decodificacion especulativa MTP-4 para responder a 104,5 tok/s, lo que lo hace adecuado para bucles de edicion de codigo interactivos.
- QA sobre documentos muy largos: con contexto nativo de hasta 1M tokens y cache de prefijo (TTFT de 30k tokens en ~482 ms), permite consultar contratos, informes o bases de codigo extensas sin trocear.
- Generacion de JSON estructurado en pipelines: a 121,2 tok/s en el perfil `ctx-32k-mtp`, es util para extraccion de datos, clasificacion y rellenado de formularios en produccion.
- Chat de un solo usuario con razonamiento: el modo thinking configurable permite alternar entre respuestas rapidas y razonamiento profundo segun la consulta.
- Automatizacion de atencion al cliente multi-turno: el soporte de roles system, developer, user, assistant y tool en `/v1/chat/completions` facilita conversaciones con historial y llamadas a herramientas.
- Prototipado e investigacion en hardware alternativo: sirve como referencia para evaluar el rendimiento de modelos MoE de 35B sobre aceleradores Tenstorrent frente a GPU convencionales.

## Benchmarks y rendimiento

Los datos disponibles son de rendimiento de inferencia sobre QuietBox 2 (p300x2), no de benchmarks academicos.

| Perfil | Contexto | Decode (tok/s) | Prefill (tok/s) | TTFT cacheado 30k |
|---|---|---|---|---|
| `ctx-256k` (por defecto) | 262.144 | 52,5 | 1.726 | ~482 ms |
| `ctx-256k-mtp` | 262.144 | 66-91 (79 en coding/coreano) | 1.480 | no disponible |
| `ctx-32k-mtp` | 32.768 | 88-121 (104,5 en coding) | 2.755 | no disponible |
| `ctx-32k` | 32.768 | no disponible | no disponible | no disponible |
| `ctx-1m` | 1.048.576 | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 con 2x P300c (p300x2), malla (1, 4) TP4/EP4. No es un modelo desplegable en GPU convencional tal como se empaqueta.
- Disco: ~60,2 GB para el checkpoint FP8 mas ~27 GB para caches BF4 convertidas en el primer arranque.
- RAM de host: 64 GB recomendados (las tablas PLE n-gram FP8 ocupan ~20 GB de page cache).
- Tiempo de arranque: ~5,5 min en frio, ~1,2 min en caliente.
- Despliegue: mediante `tt serve` (Tenstorrent CLI) o `tt-model serve`; el servidor HTTP propio escucha en el puerto 20000.
- VRAM en GPU: no aplica; no se proporcionan estimaciones para A100, H100 o RTX 4090.
- Latencia y throughput: ver tabla de perfiles de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8 (este paquete) | 35B totales / ~3B activos | hasta 1M | Apache-2.0 | Tenstorrent p300x2 | Optimizado para Blackhole, MTP-4 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B totales / ~3B activos | no disponible | Apache-2.0 | GPU convencional | Checkpoint oficial sin optimizaciones Tenstorrent |
| changh95/Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | Apache-2.0 | Tenstorrent | Motor tt-metal/TTNN del que deriva este paquete |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la torre de vision del checkpoint no se sirve en este paquete.
- El servidor expone la API propia del modelo en el puerto 20000, no una API compatible con OpenAI en sentido estricto; las formas de peticion y respuesta son las del modelo.
- Requiere hardware Tenstorrent especifico (p300x2); no es desplegable en GPU estandar sin adaptacion.
- El primer arranque compila kernels y tarda varios minutos; el primer arranque en frio puede superar los 5 minutos.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o limitaciones idiomaticas mas alla de las menciones a coreano e ingles.
- Licencia Apache-2.0 permite uso comercial, pero el empaquetado depende de componentes de Tenstorrent y del modelo base de Qwen; conviene revisar las condiciones de cada capa.
- Modelo publicado por un usuario individual (yunsooJ) con 0 descargas y 0 likes en el momento de la consulta; no es una distribucion oficial de Qwen.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/yunsooJ/Qwen4-35B-A3B-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio del motor derivado: https://huggingface.co/changh95/Qwen4-35B-A3B
- Tenstorrent tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
