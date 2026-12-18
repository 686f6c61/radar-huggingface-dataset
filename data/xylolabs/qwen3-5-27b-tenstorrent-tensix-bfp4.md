# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo Qwen/Qwen3.5-27B preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El paquete contiene pesos empaquetados en formato de tiles Tensix (`bfp4-packed/`) con cuantizacion en bloque de punto flotante de 4 bits (`bfloat4_b`) aplicada a las capas DeltaNet, atención y MLP, mientras que el resto de tensores permanecen en `bf16`/`float32`.

El objetivo es habilitar la inferencia del modelo base de 27.000 millones de parámetros en hardware NPU de Tenstorrent con una huella de 20,616 GB en disco y una degradacion medida de 0,0254 de KL media frente a BF16. El modelo conserva la modalidad image-text-to-text del original y declara soporte para inglés y coreano.

Su relevancia radica en que es una de las pocas conversiones publicadas de un modelo multimodal de ese tamano a un formato especifico de NPU, con metricas de rendimiento y consumo energetico publicadas para configuraciones de 1, 2 y 4 chips Blackhole.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-27B; la model card menciona capas DeltaNet, atención y MLP) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (block floating point de 4 bits) en DeltaNet, atención y MLP; `bf16`/`float32` en el resto |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); convertible a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen3.5-27B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico que se indica es que la cuantizacion afecta a las capas DeltaNet, de atención y MLP mediante `bfloat4_b`, dejando el resto en `bf16`/`float32`. La cuantizacion se realizo con la herramienta `tensix-bfp-gptq` de Xylolabs y produce tiles Tensix empaquetados para su ejecucion en TT-NN.

La innovacion tecnica principal es el formato de cuantizacion en bloque de punto flotante de 4 bits orientado a la unidad Tensix, con una perdida de calidad medida de 0,0254 de KL media respecto a BF16. El paquete incluye soporte para entrada de imagen y texto (`--image`) en Blackhole a partir de la version `75a66da` de `tensix-runner`.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen3.5-27B (capacidades detalladas no disponibles en la model card).
- Procesamiento multimodal image-text-to-text (pipeline declarado `image-text-to-text`; ejecucion con imagen soportada en Blackhole con `tensix-runner` `75a66da`+).
- Soporte multilingue limitado a ingles y coreano segun los metadatos.
- Inferencia en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN y `tensix-runner`.
- Decodificacion trazada simple (MTP desactivado en las mediciones publicadas).
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole (TT-QuietBox 2): el paquete esta empaquetado para ejecutarse directamente en 1, 2 o 4 chips con `tensix-runner`, alcanzando hasta 2.158 tok/s en prefill pp512 con 4 chips.
- Inferencia multimodal en el borde: al soportar image-text-to-text y ejecutarse en NPUs de bajo consumo (82,9 W en 1 chip), es adecuado para escenarios de vision y texto con restricciones energeticas.
- Servicio de generacion de texto en produccion con requisitos de eficiencia energetica: las mediciones publicadas reportan 3,784 J/token en 1 chip Blackhole, lo que permite estimar coste energetico por peticion.
- Evaluacion e investigacion sobre cuantizacion BFP4: el paquete incluye metricas de KL frente a BF16 (0,0254) y permite desempaquetar a BF16 con `tensix-bfp-gptq` para comparar calidad.
- Prototipado de pipelines multimodal en entornos Tenstorrent: util para validar flujos de imagen y texto antes de pasar a produccion en Wormhole o Blackhole.
- Benchmarking de escalado multi-chip: las configuraciones de 1, 2 y 4 chips con TP2/TP4 permiten medir escalado de throughput y energia en un modelo de 27B.
- Integracion en aplicaciones de chat o asistencia en ingles y coreano, aprovechando el soporte declarado de ambos idiomas.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion trazada simple (MTP desactivado), p300c con limite de placa de 180 W:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.010,02 | 21,28 | 20,72 | 21,90 | 82,9 | 3,784 |
| `bfp4-packed/` | 2 | 1.472,38 | 30,60 | 30,05 | 33,08 | 142,2 | 4,299 |
| `bfp4-packed/` | 4 | 2.158,00 | 51,32 | 50,77 | 51,38 | 234,4 | 4,563 |

Calidad de cuantizacion:

| Carpeta | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | DeltaNet, atención y MLP `bfloat4_b`; resto `bf16`/`float32` | 20,616 | 0,0254 |

Fidelidad: 1 chip y 2 chips con greedy-32 coinciden con transformers (32/32, PCC por capa >= 0,999988). No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: el paquete empaquetado ocupa 20,616 GB (`bfp4-packed/`). El tamano del repo en Hugging Face es de 20,6 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. Las mediciones publicadas corresponden a Blackhole p300c (TT-QuietBox 2) con 1, 2 y 4 chips (TP2 y TP4).
- GPU consumer: no aplica; el formato esta empaquetado como tiles Tensix para TT-NN, no para CUDA. No se indica compatibilidad con GPU NVIDIA o AMD.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0. Versiones de referencia: `ce67aea` (1 chip), `f80b900` (2 chips TP2), `cc93a67` (4 chips TP4); kernels `02d7470`. Para imagen: `tensix-runner` `75a66da`+.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack ...` con `tensix-bfp-gptq`.
- Throughput y latencia estimados: prefill pp512 de 1.010,02 a 2.158,00 tok/s; decode tg128 de 21,28 a 51,32 tok/s segun numero de chips; consumo de 82,9 a 234,4 W y 3,784 a 4,563 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | BFP4 empaquetado Tensix (Wormhole, Blackhole) | apache-2.0 | Hugging Face (91 descargas, 0 likes) |
| Qwen/Qwen3.5-27B (modelo base) | no disponible | no disponible | safetensors BF16 (modelo original) | apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3.5-27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica referencia directa es el modelo base Qwen/Qwen3.5-27B, del que no se detallan parametros, contexto ni benchmarks.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una degradacion medible de 0,0254 de KL media frente a BF16; no es una copia exacta del modelo base.
- El formato esta empaquetado como tiles Tensix y solo es ejecutable en hardware Tenstorrent mediante `tensix-runner` y TT-NN; no es portable a GPU sin desempaquetar a BF16.
- Los idiomas declarados son solo ingles y coreano; el rendimiento en castellano no esta documentado.
- La model card no detalla arquitectura, contexto, datos de entrenamiento ni capacidades de tool calling o agentes; estos datos no estan disponibles.
- Las mediciones de rendimiento se realizaron con decodificacion trazada simple (MTP desactivado) y batch 1; el rendimiento con batching o MTP activado no esta documentado.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones deben anotarse en `NOTICE` y se pide citar Qwen3.5.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- Riesgo de alucinacion y sesgos conocidos del modelo base: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
