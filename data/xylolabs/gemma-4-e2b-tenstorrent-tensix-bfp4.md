# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4` es una cuantizacion del modelo base `google/gemma-4-E2B` realizada por Xylolabs, optimizada especificamente para su ejecucion en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un artefacto de pesos cuantizados en formato de coma flotante por bloques (block floating point, BFP) que emplea los formatos `bfloat4_b` y `bfloat8_b` propios del stack TT-NN de Tenstorrent, almacenados como tiles Tensix.

El repositorio contiene dos carpetas con distintos niveles de cuantizacion: `bfp4-packed/` (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16) y `bfp8-packed/` (atencion y MLP en bfloat8_b, resto en bf16). La variante BFP4 ocupa 8,585 GB empaquetada y presenta una divergencia media de KL de 0,03708 frente a BF16, mientras que BFP8 ocupa 9,364 GB con una KL media de 0,00151.

Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo Gemma 4 de la serie E en hardware NPU de Tenstorrent con rendimiento medido: 8.024 tokens/s en prefill y 45,1 tokens/s en decodificacion sobre un chip Blackhole, con un consumo de 48,6 W en decodificacion. El modelo base pertenece a la familia Gemma 4 (informe tecnico arXiv:2607.02770) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B); pesos almacenados como tiles Tensix con cuantizacion block floating point |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no debe inferirse del tamano) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP en BFP4), bfloat8_b (atencion y MLP en BFP8), bf16 para el resto de capas |
| Idiomas soportados | no disponible en la model card (la evaluacion KL cubre texto en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`tensix_pack.json`, `quant4.json`); safetensors como tag del repo; convertible a bf16 para Transformers |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-4-E2B`, un transformer de la familia Gemma 4 descrito en el informe tecnico arXiv:2607.02770. Esta publicacion no aporta detalles sobre la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion, datos de entrenamiento, tokens vistos o si hubo RLHF/DPO), por lo que esos datos deben consultarse en la model card del modelo original de Google.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion: Xylolabs aplica block floating point (BFP) con los formatos `bfloat4_b` y `bfloat8_b` del stack TT-Metal/TT-NN, almacenando los pesos directamente como bytes de tiles Tensix para su carga sin transformacion adicional en la NPU. La cuantizacion se valida mediante divergencia KL sobre 8.176 posiciones de texto en ingles (WikiText-2 test) y coreano (Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M. La toolchain asociada (`tensix-bfp-gptq`) permite desempaquetar las carpetas a un checkpoint bf16 compatible con Transformers.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Gemma 4.
- Capacidad any-to-any declarada en el pipeline tag del repo, si bien en la NPU Blackhole solo se ejecutan prompts de texto: la torre de vision no funciona todavia en el dispositivo.
- Razonamiento y respuesta a preguntas en texto plano (validado con prompts como "What is the capital of France?").
- Soporte multilingue parcial verificado en la evaluacion: ingles y coreano.
- Ejecucion en NPU Tenstorrent con decodificacion trazada (traced decode) y sin MTP (multi-token prediction) en las mediciones publicadas.
- Conversion a bf16 para su uso en Transformers mediante `tensix_bfp.packed`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo thinking, audio ni vision operativa en dispositivo.

## Casos de uso

- Inferencia de texto en hardware Tenstorrent: el modelo esta disenado para cargarse directamente en NPUs Wormhole o Blackhole mediante `tensix-runner`, lo que permite desplegar generacion de texto en infraestructura no-GPU con consumo medido de 48,6 W en decodificacion.
- Servicio de chat de baja latencia en Blackhole: con 63,8 ms hasta el primer token sobre un prompt de 512 tokens y 45,1 tokens/s en decodificacion, es adecuado para asistentes conversacionales con requisitos de latencia moderados en entornos con NPUs Tenstorrent.
- Procesamiento por lotes de texto en ingles y coreano: la validacion KL sobre WikiText-2 y Wikipedia coreana respalda su uso en tareas de generacion y resumen en esos idiomas con degradacion controlada (KL media 0,03708 en BFP4).
- Evaluacion y prototipado de cuantizacion BFP: investigadores que estudien el impacto de bfloat4_b y bfloat8_b en la calidad de un modelo Gemma 4 pueden comparar ambas carpetas con la referencia BF16 y el limite Q4_K_M.
- Despliegue con restricciones de memoria: la carpeta BFP4 empaquetada ocupa 8,585 GB frente a los 9,364 GB de BFP8, lo que permite ajustar el uso de memoria del dispositivo a costa de mayor divergencia KL.
- Integracion en pipelines de Transformers: el desempaquetado a bf16 con `tensix_bfp.packed` permite reutilizar el modelo en entornos de desarrollo estandar (por ejemplo, para validacion o fine-tuning posterior) antes de desplegarlo en la NPU.
- Benchmarking de hardware Tenstorrent: las cifras de prefill (8.024 tok/s) y decodificacion a profundidad 4.096 (43,9 tok/s) sirven como referencia para comparar configuraciones de placa p300c y versiones de TT-NN.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), un chip p300c, batch 1, decodificacion simple sin MTP, clocks de fabrica, media de 3 ejecuciones con tensix-runner `5fd3503` sobre TT-NN 0.83.0:

| Carpeta | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decodificacion tg128 (tok/s) | Decodificacion a profundidad 4.096 (tok/s) | Potencia en decodificacion (W) |
|---|---:|---:|---:|---:|---:|
| BFP4 `bfp4-packed/` | 8.024 | 63,8 | 45,1 | 43,9 | 48,6 |
| BFP8 `bfp8-packed/` | 7.747 | 66,1 | 42,4 | 41,4 | 54,0 |

Calidad de cuantizacion (divergencia KL media frente a BF16 sobre 8.176 posiciones de ingles y coreano):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4 `bfp4-packed/` | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 8,585 | 0,03708 |
| BFP8 `bfp8-packed/` | Atencion y MLP bfloat8_b; resto bf16 | 9,364 | 0,00151 |

Validacion en dispositivo: 32 tokens greedy en la NPU coinciden con Transformers sobre los mismos pesos, y las capas 0, 17 y 34 presentan un PCC de al menos 0,99996. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole (mediciones sobre un chip Blackhole de una placa p300c, TT-QuietBox 2).
- Memoria: el repo completo ocupa 10,6 GB; las carpetas empaquetadas ocupan 8,585 GB (BFP4) y 9,364 GB (BFP8), dimensionadas para la memoria del dispositivo NPU. No se dispone de estimaciones de VRAM para GPU.
- GPU: no aplica; el modelo esta empaquetado para Tensix y no se documenta ejecucion directa en GPU sin desempaquetar a bf16.
- Consumer GPU: no disponible para el formato empaquetado; solo tras desempaquetar a bf16 con `tensix_bfp.packed` podria cargarse en Transformers, sin datos de VRAM publicados.
- Despliegue: `tensix-runner` version `e4361257` o posterior (requisito explicito), sobre TT-NN 0.83.0, KMD 2.12.0 y firmware 19.15.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token en 63,8 ms (BFP4) y 66,1 ms (BFP8) con prompt de 512 tokens; decodificacion de 45,1 y 42,4 tok/s respectivamente; prefill de 8.024 y 7.747 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E2B Tensix BFP4 (este) | no disponible | no disponible | Tiles Tensix BFP4/BFP8 | Tenstorrent Wormhole/Blackhole | Apache 2.0 |
| google/gemma-4-E2B (base) | no disponible | no disponible | safetensors bf16 | GPU/CPU generico | Apache 2.0 (segun la model card) |
| Xylolabs BFP8 (`bfp8-packed/`, misma publicacion) | no disponible | no disponible | Tiles Tensix BFP8 | Tenstorrent Wormhole/Blackhole | Apache 2.0 |

No se dispone de datos publicados de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision no funciona en el dispositivo: solo se admiten prompts de texto en la NPU, pese a que el pipeline tag declare any-to-any.
- El recuento de parametros del repo no esta verificado; no debe inferirse el tamano del modelo ni los requisitos de VRAM a partir de el.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03708 frente a BF16, aproximadamente 24 veces mayor que la de BFP8 (0,00151); debe evaluarse si ese nivel de degradacion es aceptable para la tarea concreta.
- La validacion de calidad se limita a 8.176 posiciones de ingles y coreano; no hay evaluacion publicada en otros idiomas ni en tareas de codigo o matematicas.
- Dependencia estricta de la toolchain: requiere `tensix-runner` `e4361257` o posterior y TT-NN 0.83.0; versiones anteriores no cargaran los pesos empaquetados.
- Solo se han publicado mediciones en un chip Blackhole p300c con batch 1 y clocks de fabrica; el rendimiento en Wormhole o en configuraciones multi-chip no esta documentado.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; son los heredados del modelo base Gemma 4, que deben consultarse en su model card.
- Licencia Apache 2.0 segun la model card del modelo base; las modificaciones se detallan en el fichero `NOTICE` del repo.
- La publicacion elimino las carpetas desempaquetadas (`bfp4/`, `bfp8/`) el 2026-12-12; solo quedan las empaquetadas, por lo que el desempaquetado a bf16 es un paso obligatorio para usar Transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks del autor: BENCHMARKS.md dentro del repositorio del modelo (https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md)
