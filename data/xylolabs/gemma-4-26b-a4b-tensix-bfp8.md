# Xylolabs/gemma-4-26B-A4B-Tensix-BFP8

## Resumen

`Xylolabs/gemma-4-26B-A4B-Tensix-BFP8` es una cuantizacion en formato block-floating-point (BFP) del modelo multimodal `google/gemma-4-26B-A4B`, empaquetada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., mediante su cadena de herramientas `tensix-bfp-gptq`, `tensix-runner` y `tensix-kernels`.

El modelo base es un Gemma 4 de 26B de parametros totales con arquitectura Mixture-of-Experts y 4B de parametros activos (de ahi "A4B"), con capacidad image-text-to-text. Esta variante concreta aplica `bfloat8_b` a las capas de atencion, MLP y expertos enrutados, manteniendo el resto en `bf16`, lo que reduce el peso empaquetado a 30,168 GB frente a los 44,0 GB del repositorio completo (que incluye tambien la variante BFP4 de 17,926 GB).

Su relevancia es practica: permite ejecutar un modelo multimodal de 26B sobre aceleradores Tenstorrent de bajo consumo (limite de placa de 180 W en Blackhole p300c) con una perdida de calidad muy contenida (KL media de 0,00268 sobre 8.184 posiciones), y con coincidencia exacta en decodificacion greedy frente a `transformers`. Es, por tanto, una ficha orientada a despliegue en hardware NPU, no a inferencia en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (modelo base `google/gemma-4-26B-A4B`) |
| Parametros totales | 26B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | 4B (segun el identificador "A4B"; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block-floating-point: `bfloat8_b` (carpeta `bfp8-packed/`) y `bfloat4_b` (carpeta `bfp4-packed/`); resto de capas en `bf16` |
| Idiomas soportados | no disponible (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en formato Tensix BFP (carpetas `bfp8-packed/` y `bfp4-packed/`); desempaquetables a `bf16` con `tensix-bfp-gptq` |
| Tamano empaquetado | 30,168 GB (BFP8); 17,926 GB (BFP4); 44,0 GB de repositorio |
| Pipeline | image-text-to-text (multimodal imagen + texto) |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (TT-QuietBox 2) |
| Libreria declarada | transformers (pesos empaquetados requieren `tensix-runner` para ejecucion nativa) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B` es un transformer con mezcla de expertos (MoE) de 26B de parametros totales y 4B activos por token, con capacidad multimodal de entrada imagen y texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base.

La innovacion tecnica de esta publicacion no reside en el entrenamiento sino en la cuantizacion y el empaquetado para NPU. Xylolabs aplica block-floating-point con formatos `bfloat8_b` y `bfloat4_b` a las capas de atencion, MLP y expertos enrutados, dejando el resto en `bf16`. El resultado se empaqueta en tensores con layout nativo de Tensix para Wormhole y Blackhole, ejecutables con `tensix-runner` sobre TT-NN 0.83.0. La fidelidad se documenta con dos metricas: KL media de 0,00268 (BFP8) y 0,04541 (BFP4) sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano, y coincidencia greedy de 32/32 tokens frente a `transformers` con PCC por capa >= 0,999977. El soporte de entrada de imagen (`--image`) en Blackhole requiere `tensix-runner` a partir del commit `75a66da`.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy y trazada (traced decode).
- Capacidad multimodal imagen-texto: entrada de imagen y texto con la bandera `--image` en Blackhole (requiere version concreta de `tensix-runner`).
- Razonamiento y generacion de codigo heredados del modelo base Gemma 4 (no se detallan capacidades especificas en la informacion disponible).
- Soporte multilingue: la evaluacion de cuantizacion cubre ingles y coreano, lo que evidencia al menos manejo de ambos; el listado completo de idiomas no esta disponible.
- Ejecucion en paralelismo de tensor (TP2 y TP4) sobre Blackhole mediante `tensix-runner`.
- Desempaquetado a `bf16` para inspeccion o ejecucion alternativa con `tensix-bfp-gptq`.
- No se documenta en la informacion disponible soporte de tool calling, function calling ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Inferencia multimodal en servidor NPU Tenstorrent: desplegar un modelo de 26B con entrada de imagen y texto sobre TT-QuietBox 2 con 1, 2 o 4 chips Blackhole, aprovechando el empaquetado nativo Tensix y el limite de 180 W por placa.
- Evaluacion de bajo consumo energetico: la tabla de rendimiento publica J/tok (0,612 J/tok con BFP4 en 1 chip, 1,181 J/tok con BFP8 en TP2), lo que permite comparar eficiencia energetica de despliegues reales en centros de datos con restricciones de potencia.
- Prototipado de cuantizacion block-floating-point: usar `tensix-bfp-gptq` para reproducir el pipeline de cuantizacion BFP8/BFP4 sobre otros modelos MoE y medir el impacto en KL frente a `bf16`.
- Despliegue en entornos con memoria limitada: la variante BFP4 (17,926 GB empaquetados) permite alojar el modelo en configuraciones de un solo chip, con una perdida de calidad documentada (KL 0,04541) que puede aceptarse en tareas no criticas.
- Investigacion en arquitecturas MoE cuantizadas: analizar el comportamiento de los expertos enrutados bajo `bfloat8_b` y `bfloat4_b` comparando las salidas greedy (32/32 de coincidencia) con el modelo original en `transformers`.
- Integracion en pipelines de vision-lenguaje en hardware no GPU: escenarios de descripcion de imagenes o preguntas visuales en infraestructura Tenstorrent, donde no hay CUDA disponible y se necesita un stack alternativo (`tensix-runner` + `tensix-kernels`).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), placa p300c con limite de 180 W, batch 1, decodificacion trazada sin MTP, `tensix-runner` `ce67aea`/`61c7a31` y `tensix-kernels` `02d7470`/`2dae43e` sobre TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| `bfp4-packed/` | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| `bfp4-packed/` | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| `bfp8-packed/` | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Metricas de calidad de cuantizacion (KL media sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Carpeta | Formato | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atencion, MLP y expertos; resto `bf16` | 17,926 | 0,04541 |
| `bfp8-packed/` | `bfloat8_b` en atencion, MLP y expertos; resto `bf16` | 30,168 | 0,00268 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: no disponible en la informacion proporcionada; el peso empaquetado es de 30,168 GB (BFP8) y 17,926 GB (BFP4), y el repositorio completo ocupa 44,0 GB.
- Hardware objetivo declarado: NPU Tenstorrent Wormhole y Blackhole (TT-QuietBox 2). No se indica soporte para GPU NVIDIA/AMD en esta publicacion.
- Cabe en consumer GPU: no disponible; el formato empaquetado es especifico de Tensix y requiere `tensix-runner`. El desempaquetado a `bf16` generaria un peso de aproximadamente 52 GB (26B parametros en bf16), lo que excede una GPU de 24 GB sin cuantizacion adicional.
- Configuraciones medidas: 1 chip Blackhole (solo BFP4), 2 chips TP2 (BFP4 y BFP8) y 4 chips TP4 (solo BFP4).
- Opciones de despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`) con `tensix-kernels` sobre TT-NN 0.83.0; descarga con `hf download`; desempaquetado con `tensix-bfp-gptq`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; en BFP8 con TP2 se obtienen 2.639,21 tok/s en pp512 y 87,51 tok/s en tg128 con 120,4 W y 1,181 J/tok. En BFP4 con 1 chip se alcanzan 89,28 tok/s en tg128 con 62,4 W y 0,612 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Calidad documentada | Licencia |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-26B-A4B-Tensix-BFP8` | 26B totales / 4B activos (no verificado) | no disponible | BFP8 Tensix (Blackhole/Wormhole) | KL 0,00268; 32/32 greedy vs transformers | Apache 2.0 |
| `Xylolabs/gemma-4-26B-A4B-Tensix-BFP4` (misma publicacion, carpeta `bfp4-packed/`) | 26B totales / 4B activos (no verificado) | no disponible | BFP4 Tensix (Blackhole/Wormhole) | KL 0,04541; 32/32 greedy vs transformers | Apache 2.0 |
| `google/gemma-4-26B-A4B` (modelo base) | 26B totales / 4B activos (no verificado) | no disponible | `bf16` original, `transformers` | Referencia de fidelidad | Apache 2.0 (segun esta publicacion) |

No se dispone de comparativas con modelos de otros fabricantes (por ejemplo, alternativas MoE de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- El formato de pesos es especifico de Tenstorrent Tensix: no es directamente cargable en `transformers` sin desempaquetar a `bf16` con `tensix-bfp-gptq`, y la ejecucion nativa depende de `tensix-runner` y `tensix-kernels` en versiones concretas.
- La coincidencia greedy 32/32 y el PCC por capa >= 0,999977 se han medido en condiciones concretas (batch 1, decodificacion trazada, MTP desactivado); no garantizan comportamiento identico en generacion larga, sampling o entradas de imagen.
- La variante BFP4 introduce una perdida de calidad notablemente mayor (KL 0,04541 frente a 0,00268 en BFP8), lo que puede ser inaceptable en tareas sensibles.
- El soporte de imagen en Blackhole exige `tensix-runner` a partir del commit `75a66da`; versiones anteriores no cubren esa ruta.
- El recuento de parametros no esta verificado por la plataforma (aviso explicito de Hugging Face); no deben inferirse tamanos de pesos ni VRAM a partir del identificador.
- La lista de idiomas soportados no esta publicada; la evaluacion solo cubre ingles y coreano.
- La licencia Apache 2.0 se declara "matching the base model", pero no se aporta verificacion independiente en la informacion disponible; las modificaciones se documentan en el archivo `NOTICE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones especificas en la informacion disponible; deben asumirse los del modelo base Gemma 4.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` en el repositorio del modelo
- Licencia: `LICENSE` en el repositorio del modelo
- Avisos de modificaciones: `NOTICE` en el repositorio del modelo
