# Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix

## Resumen

`gemma-4-12B-it-Tenstorrent-Tensix` es una exportacion cuantizada de `google/gemma-4-12B-it` realizada por Xylolabs para aceleradores Tensix de Tenstorrent. No es un modelo nuevo: mantiene la arquitectura, el tokenizador y el comportamiento del modelo base de Google, pero empaqueta los pesos en bloques de coma flotante (block-floating-point) compatibles con las tiles del NPU Tensix y con el runtime `ttnn`/`tt-metal` mediante `tensix-runner`.

El repo ofrece dos variantes: `bfp4-packed/` (10,3 GB, `bfloat4_b` en atencion y MLP, con cabeza, vision, audio y resto en `bf16`) y `bfp8-packed/` (15,7 GB, `bfloat8_b` en atencion y MLP). La variante bfp8 conserva practicamente el comportamiento del modelo original (KL 0,00183 y top-1 del 98,35 % frente a 0,12030 y 87,96 % de bfp4) a costa de mas memoria, mientras que bfp4 maximiza el rendimiento en chips Blackhole p300c (hasta 4.864 tok/s de prefill y 77,15 tok/s de decodificacion con 4 chips).

Su relevancia es practica: permite ejecutar un modelo any-to-any de 12B sobre hardware Tenstorrent en lugar de GPU, con metricas de consumo energetico publicadas (1,587 J/tok con 1 chip en bfp4) y un pipeline reproducible con `transformers` (unpack a `bf16`) o con el runner nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; heredada de google/gemma-4-12B-it (transformers, pipeline any-to-any; bloque de punta a punta con torre de vision y audio) |
| Parametros totales | 12B (segun nombre del modelo base, google/gemma-4-12B-it) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` en bloques BFP (block-floating-point) empaquetados en tiles Tensix; resto en `bf16` |
| Idiomas soportados | No disponible oficialmente; evaluacion de KL/top-1 realizada sobre ingles y coreano |
| Licencia | Apache 2.0 (segun modelo base; cambios en NOTICE) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`); convertibles a `bf16` para Transformers 5.10+ |

## Arquitectura y entrenamiento

No se ha entrenado un modelo nuevo: se trata de una cuantizacion post-entrenamiento del modelo `google/gemma-4-12B-it` (relacion `base_model: quantized`). La tecnica empleada es GPTQ con representacion en bloques de coma flotante (`bfloat4_b`/`bfloat8_b`), junto con un empaquetado en tiles especifico de Tensix que permite al hardware consumir los pesos sin reordenaciones en tiempo de ejecucion. Las capas de atencion y MLP son las cuantizadas; la cabeza atada (tied head), las torres de vision y audio y el resto de componentes se mantienen en `bf16`.

Todo el detalle de la cuantizacion y las tablas completas de evaluacion estan en el repositorio `XylolabsInc/tensix-bfp-gptq`. La conversion de vuelta a `bf16` se hace con `python -m tensix_bfp.packed unpack` (requiere Transformers 5.10+). La ejecucion nativa requiere `tensix-runner` v0.2.0 o superior.

## Capacidades

- Generacion de texto multimodal (pipeline any-to-any): incluye torres de vision y audio en `bf16` segun la descripcion del modelo.
- Razonamiento conversacional con plantilla de chat (`-it`), verificado sobre posiciones con chat-template en ingles y coreano.
- Atencion y MLP cuantizados de forma que el prefill y la decodificacion se ejecutan enteramente en NPU Tensix con kernels trazados.
- Soporte de despliegue tanto en hardware Tenstorrent (via `tensix-runner`) como en GPU/CPU con Transformers tras desempaquetar a `bf16`.
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada (heredarian del modelo base, no documentadas en esta ficha).
- Multilingue: el modelo base es multilingue, pero aqui solo se documenta evaluacion en ingles y coreano.

## Casos de uso

- Inferencia on-premise sobre Tenstorrent Blackhole: desplegar un modelo any-to-any de 12B en un TT-QuietBox 2 con 1-4 chips p300c; util para entornos donde no se quiere depender de GPU NVIDIA y se busca eficiencia energetica (1,587 J/tok en bfp4 con 1 chip).
- Chat conversacional multimodal en servidor dedicado: usar la variante bfp8-packed con 1-2 chips para preservar calidad (top-1 98,35 %) manteniendo entre 31,86 y 52,46 tok/s de generacion.
- Procesamiento por lotes con ventana corta: el prefill a 2.189-4.864 tok/s permite ingerir prompts de 512 tokens rapidamente en tareas de resumen o extraccion.
- Evaluacion y desarrollo con Transformers: desempaquetar a `bf16` y reutilizar todo el ecosistema `transformers` 5.10+ para prototipos, sin portar codigo especifico del NPU.
- Benchmarking de hardware Tenstorrent: usar las dos variantes como referencia reproducible para medir rendimiento, potencia y consumo energetico de nuevos firmwares o configuraciones `ttnn`.
- Integracion en pipelines any-to-any con entrada de imagen o audio: las torres de vision y audio permanecen en `bf16`, por lo que las tareas multimodales no sufren la cuantizacion aplicada a atencion y MLP.
- Investigacion sobre cuantizacion BFP: comparar `bfloat4_b` frente a `bfloat8_b` con las metricas KL y top-1 publicadas para calibrar el compromiso calidad/memoria.

## Benchmarks y rendimiento

Calidad frente al modelo base (8.048 posiciones con chat-template en ingles y coreano: WikiText-2 y Wikipedia en coreano):

| Variante | Precision | Tamano (GB) | Mean KL | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atencion y MLP; resto `bf16` | 10,297 | 0,12030 | 87,96 |
| `bfp8-packed/` | `bfloat8_b` en atencion y MLP; resto `bf16` | 15,747 | 0,00183 | 98,35 |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, batch 1, decode plano, kernels trazados, `ttnn 0.83.0`, solo ruta de texto):

| Variante | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.189 | 45,53 | 44,23 | 74,1 | 1,587 |
| `bfp4-packed/` | 2 | 2.969 | 58,04 | 53,08 | 116,7 | 1,934 |
| `bfp4-packed/` | 4 | 4.864 | 77,15 | 73,56 | 233,0 | 2,777 |
| `bfp8-packed/` | 1 | 2.159 | 31,86 | 29,73 | 76,4 | 2,299 |
| `bfp8-packed/` | 2 | 3.261 | 52,46 | 50,00 | 144,7 | 2,614 |
| `bfp8-packed/` | 4 | 3.202 | 61,26 | 58,33 | 245,0 | 3,547 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: la variante `bfp4-packed/` ocupa 10,297 GB de pesos y la `bfp8-packed/` 15,747 GB; el tamaño del repo completo es de 21,9 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Blackhole p300c, TT-QuietBox 2) con `tensix-runner` >= v0.2.0, `ttnn` 0.83.0 y kernels trazados para el rendimiento publicado.
- Escalado: funciona con 1, 2 o 4 chips p300c; con 1 chip bfp4 alcanza 45,53 tok/s de generacion, y con 4 chips llega a 77,15 tok/s a d0 (73,56 tok/s a d4096).
- Consumo: entre 74,1 W (1 chip, bfp4) y 245,0 W (4 chips, bfp8).
- Opciones de despliegue: `tensix-runner` para ejecucion nativa sobre Tensix; `transformers` 5.10+ tras desempaquetar a `bf16` con `tensix_bfp.packed unpack`.
- GPU de consumo: no se documenta soporte ni requisitos equivalentes; para ejecutar en GPUs convencionales habria que usar el modelo base `google/gemma-4-12B-it` o el export desempaquetado en `bf16`.
- Latencia y throughput en otros backends (vLLM, llama.cpp, Ollama, TGI): no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento destacado |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix (bfp4) | 12B (cuantizado a `bfloat4_b`) | No disponible | Apache 2.0 | Tenstorrent Blackhole Tensix | 45,53-77,15 tok/s; top-1 87,96 % |
| Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix (bfp8) | 12B (cuantizado a `bfloat8_b`) | No disponible | Apache 2.0 | Tenstorrent Blackhole Tensix | 29,73-61,26 tok/s; top-1 98,35 % |
| google/gemma-4-12B-it (base) | 12B | No disponible | Apache 2.0 | GPU / CPU / NPU genericas | Referencia de calidad sin cuantizar |
| Alternativas cuantizadas de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La variante bfp4 pierde calidad de forma notable: top-1 de 87,96 % frente a 98,35 % en bfp8, con KL 66 veces mayor (0,12030 frente a 0,00183).
- La evaluacion de calidad solo cubre ingles y coreano y 8.048 posiciones; no hay mediciones en espanol ni en tareas como matematicas o codigo.
- Requiere software especifico (`tensix-runner` >= v0.2.0, `ttnn` 0.83.0) y kernels trazados para alcanzar las cifras publicadas; sin ellos el rendimiento puede ser inferior.
- Las metricas de rendimiento publicadas cubren solo la ruta de texto; no hay datos de vision ni audio.
- El rendimiento no escala de forma uniforme: en `bfp8-packed/` pasa de 3.261 tok/s de prefill con 2 chips a 3.202 tok/s con 4 chips, y la energia por token aumenta con mas chips.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 segun el modelo base; los cambios de la derivacion se documentan en `NOTICE`, por lo que conviene revisarla antes de uso comercial.
- No hay datos sobre alucinaciones, sesgos ni longitud de contexto en la informacion disponible; hereda las limitaciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-12b-it-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tablas completas de benchmarks: ./BENCHMARKS.md (en el propio repo de Hugging Face)
- Cambios de la derivacion: ./NOTICE y ./LICENSE (en el propio repo de Hugging Face)
