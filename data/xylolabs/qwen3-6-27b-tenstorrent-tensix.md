# Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix

## Resumen

Qwen3.6-27B-Tenstorrent-Tensix es una distribucion de pesos cuantizados del modelo Qwen/Qwen3.6-27B, empaquetada por Xylolabs especificamente para aceleradores Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo nuevo: es el mismo modelo base de 27.000 millones de parametros, pero con los pesos reorganizados y cuantizados en formatos block floating point (`bfloat4_b` y `bfloat8_b`) que las unidades Tensix de Tenstorrent pueden ejecutar de forma nativa mediante la pila tt-metal/ttnn/tt-forge.

La relevancia de esta publicacion es de infraestructura: permite ejecutar un modelo multimodal de 27B (pipeline `image-text-to-text`) sobre NPUs de Tenstorrent en lugar de GPUs NVIDIA, con dos variantes de compresion (BFP4, 20,6 GB empaquetados; BFP8, 32,8 GB) y metricas de degradacion medidas en KL divergence sobre WikiText-2 y Wikipedia en coreano. El repositorio ocupa 46,5 GB en total y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

Se trata de un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del modelo base Qwen3.6-27B (incluye bloques Attention, DeltaNet y MLP); no se detalla la arquitectura interna completa en la informacion disponible |
| Parametros totales | 27.000 millones (segun el nombre del modelo base Qwen/Qwen3.6-27B) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8); el resto de capas en `bf16` |
| Idiomas soportados | no disponible (la evaluacion de KL incluye WikiText-2 y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos empaquetados para Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`), con utilidad de desempaquetado a BF16 (`tensix-bfp-gptq`); el tag de Hugging Face indica `safetensors` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ, segun el nombre del repositorio `tensix-bfp-gptq`) del modelo base Qwen/Qwen3.6-27B. La cuantizacion aplica formatos block floating point de 4 y 8 bits (`bfloat4_b` y `bfloat8_b`) a las capas de Attention, DeltaNet y MLP, manteniendo el resto en `bf16`. Los pesos se empaquetan en un layout especifico para las unidades Tensix de Tenstorrent, de modo que el runtime tt-metal/ttnn pueda cargarlos directamente sin conversion en tiempo de ejecucion.

La calidad de la cuantizacion se evalua con KL divergence sobre 16.240 posiciones repartidas entre el conjunto de test de WikiText-2 y Wikipedia en coreano, tanto en modo plano como con plantilla de chat. La variante BFP4 obtiene una KL media de 0,03097 y la BFP8 de 0,00081, lo que situa a BFP8 practicamente sin degradacion medible y a BFP4 con una perdida pequena pero no despreciable. No se detallan en la informacion disponible los datos de entrenamiento del modelo base ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de plantilla de chat (la evaluacion de KL incluye modo chat-templated).
- Procesamiento de imagen y texto conjuntamente: el pipeline declarado es `image-text-to-text` y el runtime `tensix-runner` soporta ejecucion con `--image` en Blackhole.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.6-27B, aunque no se documentan benchmarks especificos en la informacion disponible.
- Ejecucion en aceleradores Tenstorrent Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge.
- Paralelismo de tensor (TP2 y TP4) para repartir el modelo entre 2 o 4 chips Blackhole.
- Decodificacion trazada (traced decode) en el runtime; MTP (multi-token prediction) desactivado en las mediciones publicadas.
- Capacidades multilingues: no documentadas de forma explicita; la evaluacion incluye texto en ingles y coreano.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: desplegar un modelo de 27B con entrada de imagen y texto sobre TT-QuietBox 2 (Blackhole) usando la variante BFP4, que ocupa 20,6 GB empaquetados y cabe en 1, 2 o 4 chips con TP.
- Sustitucion de GPU en entornos con restricciones de suministro: equipos que ya disponen de NPUs Tenstorrent pueden ejecutar un modelo de 27B sin depender de NVIDIA, con throughput medido de 21,1 tokens/s en 1 chip y 49,3 tokens/s en 4 chips (BFP4).
- Servicio de chat con requisitos de eficiencia energetica: la variante BFP4 en 1 chip consume 78 W y 3,561 J/token, lo que la hace adecuada para despliegues con presupuesto termico o electrico ajustado.
- Evaluacion de calidad de cuantizacion: investigadores que comparan BFP4 frente a BFP8 pueden usar las metricas KL publicadas (0,03097 frente a 0,00081) para decidir el equilibrio entre huella de memoria y fidelidad.
- Prototipado de pipelines image-text-to-text: el soporte de `--image` en `tensix-runner` permite construir demos de descripcion de imagenes o VQA sobre Blackhole.
- Investigacion en formatos block floating point: el repositorio `tensix-bfp-gptq` permite desempaquetar a BF16 y estudiar el impacto de la cuantizacion BFP en capas concretas (Attention, DeltaNet, MLP).
- Despliegue en produccion con paralelismo de tensor: la configuracion TP4 en BFP8 alcanza 2.017 tokens/s en prefill (pp512) y 38,4 tokens/s en generacion (tg128), adecuada para cargas de batch 1 con baja latencia.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Potencia (W) | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.005,91 | 21,10 | 20,71 | 21,91 | 78,0 | 3,561 |
| `bfp4-packed/` | 2 (TP2) | 1.166,74 | 31,32 | 30,68 | 33,15 | 143,0 | 4,314 |
| `bfp4-packed/` | 4 (TP4) | 2.155,57 | 49,29 | 48,28 | 52,60 | 264,0 | 5,019 |
| `bfp8-packed/` | 2 (TP2) | 1.351,39 | 23,15 | 22,85 | 24,02 | 146,9 | 6,116 |
| `bfp8-packed/` | 4 (TP4) | 2.017,48 | 38,44 | 38,00 | 40,36 | 275,6 | 6,829 |

Metricas de calidad de cuantizacion (KL media sobre 16.240 posiciones en WikiText-2 test y Wikipedia en coreano):

| Variante | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| Xylolabs BFP4 | `bfloat4_b` en Attention, DeltaNet y MLP; resto `bf16` | 20,606 | 0,03097 |
| Xylolabs BFP8 | `bfloat8_b` en Attention, DeltaNet y MLP; resto `bf16` | 32,770 | 0,00081 |

Fidelidad de decodificacion: greedy-32 coincide con transformers en 31+1/32 tokens (1 chip y BFP4 TP2) y en 32/32 exactos (BFP4 TP4 y BFP8 TP2/TP4), con PCC por capa >= 0,999976. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo se ejecuta en memoria de NPU Tenstorrent. Huella de pesos empaquetados: 20,606 GB (BFP4) y 32,770 GB (BFP8).
- Aceleradores soportados: Tenstorrent Wormhole y Blackhole (mediciones en Blackhole p300c, TT-QuietBox 2).
- Configuraciones medidas: 1 chip (solo BFP4), 2 chips con TP2 y 4 chips con TP4.
- No cabe en GPU de consumo: los formatos son especificos de Tensix y requieren el runtime tt-metal/ttnn; no hay pesos GGUF ni safetensors listos para llama.cpp u Ollama.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels`, sobre TT-NN 0.83.0. Las mediciones usaron los commits `ce67aea`/`fd4b99b`/`61c7a31`/`2b70968` de tensix-runner y `02d7470`/`2dae43e` de tensix-kernels; el soporte de imagen requiere tensix-runner `75a66da` o posterior.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde el repositorio `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks; en BFP4 con 1 chip se obtienen 21,10 tok/s en tg128 y 1.005,91 tok/s en pp512; con TP4 se alcanzan 49,29 tok/s en tg128 y 2.155,57 tok/s en pp512.
- Eficiencia energetica: 3,561 J/token en BFP4 con 1 chip, frente a 6,829 J/token en BFP8 con TP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3.6-27B-Tenstorrent-Tensix (BFP4) | 27B | no disponible | BFP4 empaquetado, Tenstorrent | KL 0,03097 | Apache 2.0 | Hugging Face, 76 descargas |
| Xylolabs Qwen3.6-27B-Tenstorrent-Tensix (BFP8) | 27B | no disponible | BFP8 empaquetado, Tenstorrent | KL 0,00081 | Apache 2.0 | Hugging Face, 76 descargas |
| Qwen/Qwen3.6-27B (modelo base) | 27B | no disponible | BF16, GPU/NPU genericos | referencia (KL 0) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, GPTQ) | 27B | no disponible | GGUF/AWQ/GPTQ, GPU | no disponible | Apache 2.0 | no disponible en la informacion proporcionada |

La comparativa relevante es interna: BFP4 reduce el tamano de 32,77 GB a 20,61 GB (un 37% menos) a costa de una KL de 0,03097 frente a 0,00081 en BFP8, y ofrece mayor throughput por chip (21,10 frente a 23,15 tok/s en TP2, con menos chips necesarios para BFP4). No se dispone de datos de modelos comparables en el mismo hardware Tenstorrent.

## Limitaciones y advertencias

- Los pesos estan empaquetados en un layout propietario de Tensix: no son utilizables directamente con vLLM, TGI, llama.cpp, Ollama ni transformers sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- La variante BFP4 introduce una degradacion medible (KL 0,03097); para tareas sensibles a la fidelidad conviene usar BFP8 (KL 0,00081) o el modelo base en BF16.
- Las mediciones se han realizado con batch 1 y decodificacion trazada con MTP desactivado; el throughput con batch mayor o MTP activado no esta documentado.
- El soporte de imagen requiere una version concreta o posterior de `tensix-runner` (`75a66da`+); versiones anteriores solo ejecutan texto.
- La evaluacion de calidad cubre solo WikiText-2 y Wikipedia en coreano; no hay datos de benchmarks estandar ni de otros idiomas.
- Proyecto comunitario independiente: no hay soporte oficial de Tenstorrent Inc. y las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 con modificaciones anotadas en `NOTICE`; el uso comercial esta permitido, pero deben conservarse los avisos de licencia y atribucion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; son los inherentes al modelo base Qwen3.6-27B.
- El repositorio tiene solo 76 descargas y 0 likes, lo que indica una adopcion muy temprana y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/LICENSE
- Avisos de modificaciones: https://huggingface.co/Xylolabs/Qwen3.6-27B-Tenstorrent-Tensix/blob/main/NOTICE
