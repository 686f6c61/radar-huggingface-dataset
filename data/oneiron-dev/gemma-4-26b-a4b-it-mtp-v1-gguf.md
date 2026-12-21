# oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF

## Resumen

`gemma-4-26B-A4B-it-MTP-v1-GGUF` es un drafter de decodificación especulativa por predicción multi-token (MTP) publicado por el usuario oneiron-dev en formato GGUF, diseñado específicamente para acelerar la inferencia de `google/gemma-4-26B-A4B-it` en `llama.cpp` upstream. No es un modelo generativo autónomo: es un modelo auxiliar que propone varios tokens por adelantado para que el modelo base los verifique en un único forward pass, reduciendo el coste por token generado.

La aportación técnica de esta versión v1 es una arquitectura de drafter compacta: un cuerpo de 4 capas en F16 sobre una cabeza de salida cuantizada a Q2_K con rejilla equilibrada, congelada byte a byte durante una destilación on-policy sobre 12.431 prompts. El resultado, medido en una única RTX 4090 con `llama-server`, es de 281,49 tok/s frente a los 163,94 tok/s del modelo base sin drafter (1,717x) y 264,18 tok/s del competidor público más rápido (1,066x).

Es relevante ahora porque el modelo base ship de Google incluye un assistant de 4 capas cuya cabeza de salida de 262.144 tokens domina el ancho de banda de memoria por paso en GPU única; este release demuestra que cuantizar agresivamente esa cabeza y redestilar el cuerpo con la cabeza congelada mejora el throughput sin introducir divergencias greedy específicas del drafter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Drafter MTP de 4 capas (cuerpo F16) sobre cabeza de salida Q2_K; diseñado para decodificación especulativa en `llama.cpp` |
| Parámetros totales | No disponible (el recuento del Hub está sin verificar y no debe usarse para inferir tamaño) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible para el drafter (el modelo base gestiona el contexto; la cabeza de salida del assistant de Google es de 262.144 tokens) |
| Tipos de cuantización | Cuerpo en F16, cabeza de salida en Q2_K (rejilla equilibrada); formato GGUF |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El drafter sigue el esquema MTP de decodificación especulativa: propone `n` tokens candidatos por ronda (en los benchmarks, `n=4`, `p=0`) y el modelo objetivo `google/gemma-4-26B-A4B-it` los valida en un solo paso. La innovación respecto al assistant oficial de Google es la separación entre cuerpo y cabeza: el cuerpo de 4 capas se mantiene en F16, mientras que la cabeza de salida de 262.144 tokens se cuantiza a Q2_K con una rejilla de cuantización equilibrada, y esa cabeza se congela byte a byte durante todo el proceso de destilación.

El entrenamiento consistió en cinco rondas iterativas sobre una RTX 4090, partiendo de cuantización compacta del assistant y llegando a la combinación cuerpo F16 + cabeza Q2_K congelada. La ronda final añadió destilación on-policy con 12.431 prompts disjuntos, manteniendo la cabeza Q2_K intacta. El benchmark se ejecutó sobre 80 prompts deterministas de `google/IFEval` excluidos de todos los datos de entrenamiento, con decodificación greedy, caché KV `q8_0` y dos baselines en frío con un spread A/A del 0,09% y 0 diferencias de traza.

## Capacidades

- Aceleración de decodificación especulativa MTP para `google/gemma-4-26B-A4B-it` en `llama.cpp` upstream.
- Aceptación media de 3,167 tokens vivos por ronda en IFEval (3,123 en la ronda previa).
- Cero divergencias greedy específicas del drafter y cero diferencias sin clasificar en el benchmark principal.
- Funciona con decodificación greedy y con muestreo no greedy (16 prompts de validación con 256,77 tok/s frente a 163,61 tok/s del base).
- Integración con `llama-server` mediante los flags `draft-mtp`, `n=4`, `p=0`.
- No es un modelo de chat ni de generación autónoma: hereda las capacidades del modelo objetivo, no las propias.
- Soporte multilingüe: no disponible (el drafter está etiquetado solo en inglés).

## Casos de uso

- Servido de baja latencia en producción: desplegar `gemma-4-26B-A4B-it` con este drafter en `llama-server` eleva el throughput de 163,94 a 281,49 tok/s en una RTX 4090, lo que reduce el tiempo de respuesta por petición en cargas interactivas con decodificación greedy.
- Generación de código asistida: en HumanEval el drafter alcanza 365,81 tok/s frente a 163,50 tok/s del base (1,038x sobre el competidor público más rápido), adecuado para autocompletado en IDE con respuestas largas.
- Razonamiento matemático paso a paso: en GSM8K se miden 375,76 tok/s frente a 163,69 tok/s del base, útil en pipelines de resolución de problemas donde la longitud de salida es alta.
- Evaluación de instruction-following a escala: el conjunto IFEval de 80 prompts con 281,49 tok/s permite barrer configuraciones de prompts y parámetros de muestreo en menos tiempo de GPU.
- Inferencia con muestreo no greedy: 256,77 tok/s en 16 prompts con `temperature > 0`, apto para aplicaciones de chat donde no se usa decodificación greedy.
- Benchmarking comparativo de drafters: sirve como referencia reproducible en `llama.cpp` con flags documentados (`draft-mtp`, `n=4`, `p=0`) para comparar otros drafters MTP, DFlash o DSpark en la misma GPU.

## Benchmarks y rendimiento

Benchmark en una RTX 4090 con `llama.cpp` upstream, 80 prompts deterministas de `google/IFEval`, usuario único, greedy, caché KV `q8_0`.

| Modelo | Tipo | Tok/s ponderado | vs Plain [IC 95%] | vs más rápido público [IC 95%] | Long. acept. viva | ms/ronda | VRAM pico (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Plain target (`unsloth/gemma-4-26B-A4B-it-GGUF`) | baseline | 163,94 | baseline | — | — | — | 17.028 |
| Scientist42 GKD+D-PACE Q4_0 | `draft-mtp`, `n=4` | 259,80 | 1,585x | — | 2,963 | 11,407 | 17.344 |
| xbill9 QAT-Exact Q4_0 | `draft-mtp`, `n=5` | 252,29 | 1,539x | — | 3,103 | 12,298 | 17.344 |
| AtomicChat MTP Q4_K_S (más rápido público) | `draft-mtp`, `n=4` | 264,18 | 1,611x | baseline | 3,110 | 11,773 | 17.410 |
| Unsloth MTP Q8_0 | `draft-mtp`, `n=4` | 254,53 | 1,552x | — | 3,128 | 12,290 | 17.544 |
| RachidAR QAT MTP IQ4_NL-q4emb | `draft-mtp`, `n=4` | 253,73 | 1,548x | — | 2,893 | 11,400 | 17.344 |
| RachidAR QAT MTP IQ3_M-q4emb | `draft-mtp`, `n=4` | 251,07 | 1,531x | — | 2,855 | 11,372 | 17.328 |
| Anbeeld/z-lab DFlash Q4_K_M | `draft-dflash`, `n=5` | 222,01 | 1,354x | — | 2,561 | 11,534 | 18.454 |
| williamliao/makora-ai DSpark IQ4_XS | `draft-dspark`, `n=5` | 225,87 | 1,378x | — | 2,509 | 11,106 | 18.574 |
| Ronda previa: Q2_K plegado | `draft-mtp`, `n=4` | 277,25 | 1,691x | 1,050x | 3,123 | 11,264 | 17.296 |
| **v1: cuerpo F16 + cabeza Q2_K congelada** | `draft-mtp`, `n=4` | **281,49** | **1,717x [1,670; 1,766]** | **1,066x [1,055; 1,076]** | **3,167** | **11,252** | **17.296** |

Conjuntos adicionales (misma ejecución pareada):

| Conjunto | Plain tok/s | Más rápido público tok/s | Ronda previa tok/s | v1 tok/s | v1 vs más rápido público [IC 95%] | v1 vs ronda previa [IC 95%] |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (80 prompts) | 163,95 | 264,18 | 277,25 | 281,49 | 1,066x [1,055; 1,076] | 1,015x [1,008; 1,022] |
| HumanEval (20 prompts) | 163,50 | 352,36 | 364,41 | 365,81 | 1,038x [0,999; 1,078] | 1,004x [0,992; 1,014] |
| GSM8K (20 prompts) | 163,69 | 357,89 | 374,93 | 375,76 | 1,050x [1,036; 1,063] | 1,002x [0,994; 1,010] |
| Muestreo no greedy (16 prompts) | 163,61 | 243,51 | 251,55 | 256,77 | 1,054x [1,034; 1,077] | 1,021x [1,007; 1,035] |

## Requisitos de hardware

- VRAM pico medida en el benchmark: 17.296 MiB con el modelo objetivo `unsloth/gemma-4-26B-A4B-it-GGUF` y este drafter, en una única RTX 4090.
- GPU recomendadas: RTX 4090 (24 GB) es la plataforma de referencia; no hay datos publicados para A100, H100 ni otras consumer GPU.
- No cabe en GPUs consumer de 16 GB o menos con el modelo objetivo en la cuantización usada en el benchmark.
- Despliegue: `llama.cpp` upstream vía `llama-server` con flags `draft-mtp`, `n=4`, `p=0`.
- Latencia: 11,252 ms por ronda en IFEval con la configuración del benchmark.
- Throughput: 281,49 tok/s en IFEval, 365,81 tok/s en HumanEval, 375,76 tok/s en GSM8K y 256,77 tok/s con muestreo no greedy.
- El tamaño del repositorio es de 0,2 GB, correspondiente solo al drafter; el modelo objetivo se descarga aparte.

## Comparativa con modelos similares

| Drafter | Tipo de spec | Tok/s ponderado | Long. acept. viva | ms/ronda | VRAM pico (MiB) |
|---|---|---:|---:|---:|---:|
| **oneiron-dev MTP v1 (este)** | `draft-mtp`, `n=4` | **281,49** | **3,167** | **11,252** | **17.296** |
| AtomicChat MTP Q4_K_S | `draft-mtp`, `n=4` | 264,18 | 3,110 | 11,773 | 17.410 |
| Unsloth MTP Q8_0 | `draft-mtp`, `n=4` | 254,53 | 3,128 | 12,290 | 17.544 |
| Scientist42 GKD+D-PACE Q4_0 | `draft-mtp`, `n=4` | 259,80 | 2,963 | 11,407 | 17.344 |
| xbill9 QAT-Exact Q4_0 | `draft-mtp`, `n=5` | 252,29 | 3,103 | 12,298 | 17.344 |
| RachidAR QAT MTP IQ4_NL-q4emb | `draft-mtp`, `n=4` | 253,73 | 2,893 | 11,400 | 17.344 |
| Anbeeld/z-lab DFlash Q4_K_M | `draft-dflash`, `n=5` | 222,01 | 2,561 | 11,534 | 18.454 |
| williamliao/makora-ai DSpark IQ4_XS | `draft-dspark`, `n=5` | 225,87 | 2,509 | 11,106 | 18.574 |

Todos los competidores se midieron en la misma ejecución pareada en RTX 4090 con `llama.cpp` upstream, greedy, caché KV `q8_0` y 80 prompts de IFEval. Este drafter lidera en tok/s ponderado, longitud de aceptación viva y VRAM pico.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere `google/gemma-4-26B-A4B-it` como modelo objetivo; no genera texto por sí solo.
- Solo está etiquetado en inglés (`en`); el comportamiento con otros idiomas no está documentado.
- Los benchmarks se han medido exclusivamente en una RTX 4090 con `llama.cpp` upstream; no hay datos para A100, H100, multi-GPU ni otros backends (vLLM, TGI).
- Los resultados de HumanEval tienen un IC 95% [0,999; 1,078] frente al competidor público más rápido, por lo que la ventaja en código no es concluyente.
- El repositorio pesa 0,2 GB y corresponde solo al drafter; no incluye el modelo objetivo.
- El recuento de parámetros del Hub está sin verificar y no debe usarse para estimar tamaño de pesos ni VRAM.
- El autor es un usuario individual (`oneiron-dev`) sin trayectoria verificable; la licencia del drafter es Apache 2.0, pero el modelo base `google/gemma-4-26B-A4B-it` tiene su propia licencia que debe revisarse por separado.
- El rendimiento del drafter depende de la cuantización del modelo objetivo y de los flags de `llama-server`; desviaciones en `n`, `p` o la caché KV pueden alterar la tasa de aceptación.
- Riesgo de alucinación y sesgos: heredados del modelo objetivo, no caracterizados para el drafter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Assistant oficial de Google: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Competidor más rápido (AtomicChat): https://huggingface.co/AtomicChat/gemma-4-26B-A4B-it-assistant-GGUF
- Scientist42 GKD+D-PACE Q4_0: https://huggingface.co/Scientist42/gemma-4-26B-A4B-it-mtp-dpace-Q4_0-GGUF
- xbill9 QAT-Exact Q4_0: https://huggingface.co/xbill9/gemma-4-26B-A4B-it-qat-assistant-q4_0-exact-gguf
- RachidAR QAT MTP: https://huggingface.co/RachidAR/gemma-4-26B-A4B-it-qat-assistant-q4_0-gguf
- Anbeeld/z-lab DFlash: https://huggingface.co/Anbeeld/gemma-4-26B-A4B-it-DFlash-GGUF
- williamliao/makora-ai DSpark: https://huggingface.co/williamliao/dspark_gemma4_26b-a4b-it-GGUF
- Dataset de evaluación IFEval: https://huggingface.co/datasets/google/IFEval
