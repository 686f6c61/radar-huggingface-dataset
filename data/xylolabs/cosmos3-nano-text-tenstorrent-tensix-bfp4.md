# Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4

## Resumen
Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4 es una cuantizacion del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en tiles Tensix por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (familias Wormhole y Blackhole). El modelo resuelve el despliegue de un modelo base de NVIDIA sobre hardware no-GPU mediante cuantizacion en bloque en punto flotante (block floating point) con formatos `bfloat4_b` y `bfloat8_b`, usando el stack tt-metal/ttnn/tt-forge. La ficha corresponde a la variante BFP4, que cuantiza atencion y MLP a `bfloat4_b` manteniendo el resto en `bf16`, con un tamano empaquetado de 6,409 GB y un KL medio de 0,03028 frente al modelo original.

La relevancia actual radica en que ofrece un camino de inferencia alternativo sobre NPUs de Tenstorrent (Blackhole p300c, TT-QuietBox 2) con metricas publicadas de rendimiento (pp512, tg128, d4096, vatios y J/tok) y una verificacion de fidelidad greedy-32 frente a transformers. El repositorio ocupa 13,8 GB e incluye tambien la variante BFP8 de 9,881 GB. No se dispone de datos publicados sobre el numero de parametros, la longitud de contexto ni los idiomas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base nvidia/Cosmos3-Nano; backbone de texto cuantizado en tiles Tensix) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point `bfloat4_b` (atencion y MLP) y `bfloat8_b` (atencion y MLP); resto en `bf16` |
| Idiomas soportados | no disponible (la evaluacion KL incluye WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | OpenMDW-1.1 (con terminos heredados Apache 2.0 de Qwen3-VL-8B) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`text-bfp4-packed/`, `text-bfp8-packed/`); desempaquetado a `bf16` mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del backbone de texto de nvidia/Cosmos3-Nano, cuyo origen de inicializacion NVIDIA identifica en Cosmos 3 (Tabla 2) como Qwen3-VL-8B, bajo licencia Apache 2.0. Xylolabs aplica cuantizacion en bloque en punto flotante sobre las capas de atencion y MLP, generando formatos `bfloat4_b` (BFP4) y `bfloat8_b` (BFP8), y empaqueta los pesos como tiles Tensix para su ejecucion en NPUs Wormhole y Blackhole mediante tt-metal, ttnn y tt-forge. El resto de tensores permanece en `bf16`.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La fidelidad de la cuantizacion se evalua mediante divergencia KL sobre 16.272 posiciones repartidas entre WikiText-2 test y Wikipedia en coreano, tanto en modo plano como con plantilla de chat: el KL medio es 0,03028 para BFP4 y 0,00078 para BFP8. La verificacion greedy-32 frente a transformers coincide en 32/32 tokens para BFP4 y BFP8 en TP4, y en 31+1/32 para BFP8 en 1 chip y TP2, con un PCC minimo de 0,999987.

## Capacidades
- Generacion de texto en el pipeline `text-generation`.
- Inferencia sobre NPUs de Tenstorrent Wormhole y Blackhole mediante el stack tt-metal/ttnn/tt-forge y el runner `tensix-runner`.
- Dos niveles de cuantizacion seleccionables (BFP4 y BFP8) con distinto compromiso entre tamano, rendimiento y fidelidad numerica.
- Desempaquetado a `bf16` para inspeccion o ejecucion fuera del formato empaquetado.
- Evaluacion multilingue parcial (ingles y coreano) segun la metodologia de KL reportada.
- Soporte de decodificacion trazada (traced decode) en Blackhole; MTP desactivado en las mediciones publicadas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso
- Inferencia de texto en NPUs Tenstorrent: desplegar el backbone de texto sobre Blackhole p300c o TT-QuietBox 2 usando `tensix-runner`, aprovechando las metricas publicadas de throughput (hasta 118,33 tok/s en tg128 con BFP4 en 2 chips).
- Servicio de chat de baja latencia en hardware no-GPU: emplear la variante BFP4 en configuracion de 1 chip, con 80,96 tok/s en tg128 y 84,71 tok/s en regimen estable, para cargas interactivas.
- Despliegue con restricciones de memoria: la variante BFP4 empaquetada ocupa 6,409 GB frente a 9,881 GB de BFP8, lo que permite ajustar el modelo en configuraciones de un solo chip.
- Evaluacion comparativa de cuantizacion: usar las dos variantes (BFP4 y BFP8) para medir el impacto de la precision en tareas de generacion, con KL medio de 0,03028 frente a 0,00078.
- Prototipado de pipelines de inferencia sobre tt-metal/ttnn: integrar el modelo empaquetado en flujos de investigacion que requieran ejecucion en Tensix con trazado de grafos.
- Validacion de fidelidad numerica: ejecutar pruebas greedy-32 contra transformers para verificar equivalencia de salidas en despliegues TP1, TP2 y TP4.
- Generacion de texto multilingue en ingles y coreano: escenarios alineados con los conjuntos usados en la evaluacion de KL (WikiText-2 y Wikipedia en coreano).

## Benchmarks y rendimiento
Rendimiento en Tenstorrent Blackhole p300c (180 W TDP), batch 1, decodificacion trazada sin MTP, TT-NN 0.83.0:

| Carpeta | Chips | pp512 | tg128 | d4096 | Estable | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `text-bfp4-packed/` | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| `text-bfp4-packed/` | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| `text-bfp4-packed/` | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| `text-bfp8-packed/` | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| `text-bfp8-packed/` | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| `text-bfp8-packed/` | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Metricas de fidelidad de la cuantizacion:

| Variante | Tamano empaquetado (GB) | KL medio | Coincidencia greedy-32 |
|---|---:|---:|---|
| BFP4 | 6,409 | 0,03028 | 32/32 en TP4 |
| BFP8 | 9,881 | 0,00078 | 32/32 en TP4; 31+1/32 en 1 chip y TP2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole; las mediciones publicadas corresponden a Blackhole p300c (180 W TDP) en configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- Memoria: la variante BFP4 empaquetada ocupa 6,409 GB y la BFP8 9,881 GB; el repositorio completo ocupa 13,8 GB. No se indica VRAM porque el modelo no esta orientado a GPU.
- GPU: no aplica; el modelo esta empaquetado para Tensix. No se documenta ejecucion en GPU ni en consumer GPU.
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con kernels Tensix; el stack requiere TT-NN 0.83.0 y, en TP2/TP4, `FABRIC_1D_RING`.
- Latencia y throughput: segun la tabla anterior, el mejor tg128 es 118,33 tok/s con BFP4 en 2 chips; el menor consumo por token es 0,981 J/tok con BFP4 en 1 chip.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Formato / cuantizacion | Tamano | Hardware | Rendimiento (tg128) | Licencia |
|---|---|---|---:|---|---:|---|
| Cosmos3-Nano-Text-Tenstorrent-Tensix BFP4 | `bfloat4_b` + `bf16` empaquetado Tensix | 6,409 GB | Blackhole 1-4 chips | 80,96-118,33 tok/s | OpenMDW-1.1 + Apache 2.0 |
| Cosmos3-Nano-Text-Tenstorrent-Tensix BFP8 | `bfloat8_b` + `bf16` empaquetado Tensix | 9,881 GB | Blackhole 1-4 chips | 51,16-97,80 tok/s | OpenMDW-1.1 + Apache 2.0 |
| nvidia/Cosmos3-Nano (base) | no disponible | no disponible | no disponible | no disponible | OpenMDW-1.1 |
| Qwen3-VL-8B (origen de inicializacion) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 |

No se dispone de datos de rendimiento de los modelos base y de origen en la informacion proporcionada, por lo que la comparativa se limita a las dos variantes cuantizadas y a la relacion de licencias.

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,03028, unas 39 veces mayor que BFP8 (0,00078); puede afectar a tareas sensibles a la precision numerica.
- El modelo esta empaquetado exclusivamente para NPUs Tensix de Tenstorrent; no se documenta soporte para GPU ni para runtimes convencionales como vLLM, llama.cpp u Ollama.
- Las mediciones se realizaron con decodificacion trazada y MTP desactivado; no se reportan cifras con MTP activo.
- La coincidencia greedy-32 frente a transformers es 31+1/32 en BFP8 con 1 chip y TP2, lo que indica pequenas discrepancias en esos modos.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto ni cobertura de idiomas del modelo base.
- Licencia OpenMDW-1.1 con terminos heredados Apache 2.0 de Qwen3-VL-8B; es necesario revisar `LICENSE`, `NOTICE` y `UPSTREAM_QWEN_LICENSE` antes de uso comercial.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Cosmos 3: https://arxiv.org/html/2606.02800v2
- Licencia upstream Qwen: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Qwen3-VL-8B Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
