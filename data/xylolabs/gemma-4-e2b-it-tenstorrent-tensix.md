# Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix

## Resumen

Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix es una exportacion cuantizada de google/gemma-4-E2B-it empaquetada en mosaicos (tiles) para aceleradores Tenstorrent Tensix mediante `tt-metal`, `ttnn` y `tt-forge`. El proyecto, mantenido por Xylolabs, no tiene afiliacion con Tenstorrent Inc. y convierte el modelo base multimodal (pipeline any-to-any: texto, imagen y audio) en artefactos ejecutables sobre NPUs Blackhole y Wormhole.

La cuantizacion emplea formato de coma flotante por bloques (block floating point) con dos variantes de pesos: `bfloat4_b` para las capas MLP y `bfloat8_b` para la atencion, manteniendo la cabeza de salida, los embeddings y los modulos de vision y audio en `bf16`. El repositorio pesa 10,6 GB y publica dos carpetas empaquetadas (`bfp4-mlp-packed/` de 8,585 GB y `bfp8-packed/` de 9,364 GB) con metricas de divergencia frente al modelo original.

Su relevancia estriba en que permite ejecutar inferencia real en silicio Tenstorrent con trazas estaticas y batch 1, con datos medidos de throughput, potencia y energia por token en chips Blackhole p300c, algo poco habitual en el ecosistema open source de acceleradores alternativos a NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y audio) heredada de google/gemma-4-E2B-it; no se detallan en la informacion disponible el tipo de atencion ni el computo exacto |
| Parametros totales | No disponible |
| Parametros activos | No aplica o no disponible; la informacion disponible no indica que el modelo base sea MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Block floating point: MLP en `bfloat4_b`, atencion en `bfloat8_b`, cabeza, embeddings, audio y vision en `bf16` (carpeta `bfp4-mlp-packed`); atencion y MLP en `bfloat8_b` con resto en `bf16` (carpeta `bfp8-packed`) |
| Idiomas soportados | No disponible (las metricas de destilacion cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (`bfp4-mlp-packed/` y `bfp8-packed/`); desempacables a `bf16` para Transformers |

## Arquitectura y entrenamiento

El modelo es una exportacion cuantizada, no un entrenamiento nuevo. Se parte de google/gemma-4-E2B-it, un modelo multimodal any-to-any que acepta y produce texto ademas de procesar imagen y audio, y se aplica una cuantizacion de coma flotante por bloques orientada a las unidades de ejecucion de Tensix. Los pesos se reorganizan en mosaicos compatibles con `ttnn` y se empaquetan con la herramienta `tensix_bfp.packed` del repositorio `tensix-bfp-gptq`.

La precision se degrada selectivamente: en la variante `bfp4-mlp-packed`, las capas MLP usan `bfloat4_b` (4 bits con exponente compartido por bloque), la atencion usa `bfloat8_b` y las partes sensibles (cabeza, embeddings y torres de vision y audio) permanecen en `bf16`. La variante `bfp8-packed` solo baja a `bfloat8_b` en atencion y MLP. La model card no informa del numero de tokens de entrenamiento ni de si hubo RLHF o DPO, ya que esas fases corresponden al modelo base. La comparativa frente al original se hace con KL y top-1 sobre posiciones de chat.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas de la variante `-it` del modelo base.
- Procesamiento de imagen y audio (pipeline any-to-any), con soporte de las banderas `--image` y `--audio` en `tensix-runner` v0.2.0 o superior en Blackhole.
- Ejecucion de decodificacion autoregresiva traza­da sobre NPUs Tenstorrent con coincidencia exacta 32/32 en tokens greedy frente a `transformers`.
- Desempacado a `bf16` para uso con Transformers en GPU o CPU convencionales.
- Idiomas: no hay listado oficial; las metricas cubren ingles y coreano.
- No se documenta soporte de tool calling, modo de razonamiento explicito ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Despliegue en NPUs Tenstorrent: ejecutar un modelo multimodal en Blackhole o Wormhole sin depender de GPU NVIDIA, usando `tensix-runner` con decodificacion traza­da y batch 1.
- Evaluacion de cuantizacion block floating point: comparar `bfp4-mlp-packed` y `bfp8-packed` frente al modelo original con las metricas KL y top-1 publicadas (7.968 posiciones de chat en ingles y coreano).
- Inferencia de bajo consumo en edge: con 51,0 W medidos en una chip Blackhole p300c y 0,516 J/token en `bfp4-mlp-packed`, es adecuado para escenarios donde importa la energia por token mas que la latencia.
- Asistentes multimodales locales: describir imagenes o transcribir o responder sobre audio con las banderas `--image` y `--audio` de `tensix-runner`.
- Prototipado de pipelines any-to-any: integrar el modelo en aplicaciones Transformers desempacando primero la carpeta `bfp4-mlp-packed` o `bfp8-packed` a `bf16` mediante `python -m tensix_bfp.packed unpack`.
- Investigacion en acceleradores alternativos: reproducir los benchmarks de prefill y decode (pp512, tg128, d0 y d4096) en configuraciones de 1, 2 y 4 chips para estudiar escalado.
- Comparacion de rendimiento por vatio: usar las cifras de W y J/token como referencia en estudios de eficiencia energetica frente a GPU.

## Benchmarks y rendimiento

Calidad de cuantizacion (7.968 posiciones de chat en ingles y coreano, frente al modelo base):

| Carpeta | Precision | Tamano (GB) | KL medio | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mlp-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 8,585 | 0,12669 | 86,22 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,364 | 0,00239 | 98,29 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decode traza­do simple, `ttnn 0.83.0`; 32/32 tokens greedy coincidentes con `transformers`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-mlp-packed/` | 1 | 4.676 | 89,95 | 91,79 | 99,00 | 51,0 | 0,516 |
| `bfp4-mlp-packed/` | 2 | 5.142 | 99,42 | 89,32 | 117,97 | 101,2 | 0,858 |
| `bfp4-mlp-packed/` | 4 | 5.129 | 103,04 | 97,69 | 106,04 | 176,0 | 1,660 |
| `bfp8-packed/` | 1 | 4.527 | 73,05 | 71,25 | 92,22 | 55,0 | 0,597 |
| `bfp8-packed/` | 2 | 4.146 | 93,77 | 91,87 | 113,21 | 101,1 | 0,893 |
| `bfp8-packed/` | 4 | 5.500 | 103,48 | 98,88 | 118,90 | 179,4 | 1,509 |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas estandar en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c en las mediciones; la model card menciona Wormhole como marca registrada de Tenstorrent, pero las cifras corresponden a Blackhole).
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c en TT-QuietBox 2.
- Consumo medido: 51,0 W con 1 chip en `bfp4-mlp-packed`, hasta 179,4 W con 4 chips en `bfp8-packed`.
- Software requerido: `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0` para las metricas; `tt-metal` y `tt-forge` aparecen entre las etiquetas del repositorio.
- Despliegue alternativo: los pesos se pueden desempacar a `bf16` para ejecutar con Transformers; la VRAM necesaria en GPU no esta detallada en la informacion disponible.
- Throughput de referencia: entre 73,05 y 103,48 tokens/s en tg128 segun carpeta y numero de chips; prefill pp512 entre 4.146 y 5.500 tokens/s.
- Latencia: no se publica de forma explicita; puede estimarse a partir del throughput anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix | No disponible | No disponible | 89,95–103,48 tok/s en Blackhole p300c (batch 1) | Apache 2.0 | Hugging Face, requiere `tensix-runner` v0.2.0+ |
| google/gemma-4-E2B-it | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face, modelo base |
| Otras cuantizaciones del mismo modelo base | No disponible | No disponible | No disponible | Dependera del exportador | No disponible |

No hay en la informacion disponible cifras comparables para modelos de la misma categoria en NPUs alternativos.

## Limitaciones y advertencias

- Los exportadores `bfp4-mlp-packed` y `bfp8-packed` pierden fidelidad frente al modelo original: top-1 del 86,22 % y 98,29 % respectivamente sobre posiciones de chat.
- El paquete `bfp4-mlp-packed` es mas ligero y rapido por vatio, pero introduce mas divergencia; su uso en produccion puede degradar la coherencia.
- Las metricas de calidad solo cubren ingles y coreano; el comportamiento en castellano u otros idiomas no esta verificado.
- Rendimiento medido unicamente con batch 1 y decode traza­do; el comportamiento con batching mayor, especulacion o longitudes de contexto altas no esta documentado.
- Requiere `tensix-runner` v0.2.0 o superior; versiones anteriores no pueden ejecutar el paquete.
- El proyecto no esta afiliado ni respaldado por Tenstorrent Inc., pese a usar sus marcas y su stack.
- No hay resultados publicados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K), por lo que la comparacion con otros modelos se limita a KL y top-1.
- Riesgo de alucinacion propio del modelo base, no cuantificado en esta exportacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-tenstorrent-tensix/
- Tabla completa de benchmarks: BENCHMARKS.md dentro del repositorio del modelo
