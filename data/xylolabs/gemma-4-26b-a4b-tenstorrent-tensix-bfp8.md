# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8` es un paquete de pesos cuantizados en formato block floating point (BFP8) de `google/gemma-4-26B-A4B`, preparado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: es una redistribucion cuantizada del modelo base de Google, con pesos empaquetados en `bfloat8_b` para atencion, MLP y expertos enrutados, manteniendo el resto en `bf16`.

El modelo base es multimodal (pipeline `image-text-to-text`) y de arquitectura Mixture-of-Experts con 26B parametros totales y 4B activos, segun el nombre del modelo. La variante BFP8 ocupa 30,168 GB empaquetada (frente a 17,926 GB de la variante BFP4) y presenta una divergencia media de KL de 0,00268 sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, lo que indica una degradacion muy baja respecto al modelo original.

Su relevancia radica en que habilita la inferencia de un modelo MoE multimodal de gran tamano sobre hardware NPU de Tenstorrent, un ecosistema alternativo a GPU, con metricas de rendimiento publicadas para TT-QuietBox 2 (Blackhole). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (segun nombre del modelo base; detalles no disponibles) |
| Parametros totales | 26B (segun nombre del modelo base) |
| Parametros activos | 4B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`) en atencion, MLP y expertos enrutados; resto en `bf16`. Variante alternativa BFP4 (`bfloat4_b`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos Tensix empaquetados (carpetas `bfp8-packed/` y `bfp4-packed/`), no safetensors estandar; desembalables a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo subyacente, `google/gemma-4-26B-A4B`, es un Mixture-of-Experts multimodal con 26B parametros totales y 4B activos. La model card de esta variante no detalla la arquitectura interna, los datos de entrenamiento ni si hubo RLHF o DPO; esa informacion corresponde al modelo base de Google y no se reproduce aqui.

La innovacion de esta publicacion es la cuantizacion block floating point orientada a Tensix: los tensores de atencion, MLP y expertos enrutados se almacenan en `bfloat8_b` (o `bfloat4_b` en la variante BFP4), con el resto en `bf16`. El proceso de cuantizacion es GPTQ (segun el repositorio `tensix-bfp-gptq`). La fidelidad se mide con KL divergence media sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano: 0,00268 para BFP8 y 0,04541 para BFP4. Ademas, la coincidencia greedy-32 con transformers es 32/32 en todas las configuraciones probadas, con PCC por capa >= 0,999977.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Gemma 4).
- Procesamiento de imagen y texto (`image-text-to-text`), con soporte de inferencia multimodal via `--image` en `tensix-runner` a partir del commit `75a66da`.
- Capacidades multilingues: no verificadas en esta variante; la evaluacion KL incluye Wikipedia en coreano, lo que sugiere cobertura multilingue en el modelo base.
- Ejecucion en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels `tensix-kernels`.
- Desembalaje a BF16 para uso en transformers u otros entornos.
- No se documenta tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue de un MoE multimodal de 26B parametros sobre TT-QuietBox 2 (Blackhole) usando `tensix-runner`, aprovechando el empaquetado BFP8 para reducir huella a 30,168 GB.
- Evaluacion de cuantizacion block floating point: uso del paquete como referencia para medir el impacto de BFP8 frente a BFP4 (KL 0,00268 vs 0,04541) en tareas de generacion.
- Investigacion en aceleradores alternativos a GPU: comparativa de rendimiento y eficiencia energetica (J/tok) en Blackhole p300c frente a soluciones GPU.
- Prototipado multimodal en entornos de borde: tareas image-text-to-text sobre NPU con restricciones de consumo (62,4 W en 1 chip con BFP4, 120,4 W en TP2 con BFP8).
- Pipeline de generacion de texto en produccion sobre infraestructura Tenstorrent: throughput de 87,51 tok/s (tg128) con BFP8 en TP2.
- Validacion de fidelidad de cuantizacion: reproduccion de la comparativa greedy-32 (32/32) y PCC por capa (>= 0,999977) frente a transformers para auditar el proceso de empaquetado.
- Desembalaje y reutilizacion: conversion a BF16 con `tensix-bfp-gptq` para integrar el modelo en entornos transformers estandar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, limite de placa 180 W, batch 1, decodificacion trazada simple, MTP desactivado; `tensix-runner` `ce67aea`/`61c7a31`, `tensix-kernels` `02d7470`/`2dae43e`, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| `bfp4-packed/` | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| `bfp4-packed/` | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| `bfp8-packed/` | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Fidelidad de cuantizacion (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Formato | Tamano empaquetado (GB) | Mean KL |
|---|---:|---:|
| BFP4 | 17,926 | 0,04541 |
| BFP8 | 30,168 | 0,00268 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (TT-QuietBox 2).
- VRAM/VRAM equivalente: no aplica; el modelo corre en memoria de NPU Tensix. Tamano empaquetado: 30,168 GB (BFP8) y 17,926 GB (BFP4); el repo completo ocupa 44,0 GB.
- Configuraciones medidas: 1, 2 (TP2) y 4 (TP4) chips Blackhole para BFP4; 2 chips (TP2) para BFP8.
- Consumo: 62,4 W (BFP4, 1 chip) hasta 199,6 W (BFP4, TP4); 120,4 W para BFP8 en TP2.
- Eficiencia: 0,612 J/tok (BFP4, 1 chip) a 1,620 J/tok (BFP4, TP4); 1,181 J/tok para BFP8 en TP2.
- No cabe en GPU consumer: el paquete esta disenado para Tensix, no para CUDA. El desembalaje a BF16 permitiria ejecucion en GPU, pero los requisitos de VRAM no se detallan en la informacion disponible.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels`; desembalaje a BF16 con `tensix-bfp-gptq`; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: ver tabla de benchmarks (tg128 de 87,51 a 105,24 tok/s; pp512 de 2.519,67 a 3.338,33 tok/s segun configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8` | 26B totales / 4B activos (base) | no disponible | Pesos Tensix empaquetados BFP8 | Apache 2.0 | Hugging Face (129 descargas, 1 like) |
| `google/gemma-4-26B-A4B` (base) | 26B totales / 4B activos | no disponible | safetensors (formato original) | Apache 2.0 (segun esta variante) | Hugging Face |
| Variante BFP4 del mismo paquete | 26B totales / 4B activos (base) | no disponible | Pesos Tensix empaquetados BFP4 (17,926 GB) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria; la comparativa se limita a formatos y metricas de cuantizacion del propio paquete.

## Limitaciones y advertencias

- Es una redistribucion cuantizada, no un modelo entrenado por Xylolabs; cualquier sesgo o limitacion del modelo base `google/gemma-4-26B-A4B` se hereda.
- La cuantizacion BFP8 introduce una divergencia de KL de 0,00268 respecto al modelo original; BFP4 aumenta a 0,04541, con mayor riesgo de degradacion en tareas sensibles.
- El paquete esta orientado exclusivamente a NPU Tenstorrent (Wormhole/Blackhole) mediante `tensix-runner`; no es directamente ejecutable en GPU ni en entornos transformers sin desembalaje previo a BF16.
- El desembalaje a BF16 requiere el repositorio `tensix-bfp-gptq` y aumenta el tamano de pesos significativamente respecto al formato empaquetado.
- La longitud de contexto y los idiomas soportados no estan documentados en esta variante.
- El soporte multimodal (`--image`) requiere `tensix-runner` en el commit `75a66da` o posterior.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplican las advertencias habituales de modelos generativos.
- Licencia Apache 2.0 permite uso comercial, con las obligaciones de atribucion y aviso correspondientes; las modificaciones se documentan en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
