# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4

## Resumen
Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, empaquetada por Xylolabs en formatos de bloque flotante (block floating point, `bfloat4_b` y `bfloat8_b`) para su ejecucion en aceleradores Tenstorrent Tensix, concretamente en la arquitectura Blackhole. El modelo conserva las capas de atencion y MLP en cuantizacion de bloque y el resto de tensores en BF16, comprimiendo los pesos a 3,6 GB (bfp4) o 5,4 GB (bfp8) frente al formato original.

El modelo base es un transformers causal de 4.000 millones de parametros (3.600 millones sin embeddings), 36 capas, GQA con 32 cabezas de query y 8 de clave/valor, y una ventana de contexto nativa de 262.144 tokens. Esta orientado al modo "non-thinking", es decir, no genera bloques de razonamiento con etiquetas think, y esta afinado para instrucciones, razonamiento logico, matematicas, ciencia, codigo y uso de herramientas.

Su relevancia reside en que permite ejecutar un modelo de 4B con contexto muy largo sobre hardware alternativo a GPU (TT-QuietBox 2 basado en Blackhole p300c, 180 W TDP), con mediciones publicadas de throughput y eficiencia energetica (hasta 166,82 tok/s en decoding estacionario con 2 chips en bfp4 y 0,645 J/token con 1 chip).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only, GQA (32 Q / 8 KV), 36 capas |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Block floating point `bfloat4_b` (atención y MLP) + BF16 resto; `bfloat8_b` (atención y MLP) + BF16 resto |
| Idiomas soportados | no disponible (la medicion KL cubre posiciones en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | tensores empaquetados Tenstorrent (`bfp4-packed/`, `bfp8-packed/`), safetensors; unpack a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento
El modelo original Qwen3-4B-Instruct-2507 es un transformer causal de 36 capas con atencion de queries agrupadas (GQA), 32 cabezas de query y 8 de clave/valor, 4.000 millones de parametros totales y 3.600 millones sin embeddings. Ha sido entrenado en dos etapas, preentrenamiento y post-entrenamiento, por Alibaba Qwen. Esta version 2507 es una actualizacion del Qwen3-4B en modo non-thinking, con mejoras declaradas en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo, uso de herramientas, cobertura de conocimiento de cola larga multiidioma, alineacion con preferencias del usuario y comprension de contexto largo de hasta 256K tokens.

La cuantizacion la realiza Xylolabs mediante su pipeline `tensix-bfp-gptq`, que aplica block floating point a los tensores de atencion y MLP y mantiene el resto en BF16. El empaquetado `bfp4-packed/` ocupa 3,612 GB y presenta un KL medio de 0,04267 frente al modelo original; el `bfp8-packed/` ocupa 5,428 GB con un KL medio de 0,00092. La medicion de KL se realizo sobre 16.272 posiciones en ingles y coreano, con plantilla simple y de chat. En la placa Blackhole p300c las capas 0, 18 y 35 alcanzan un PCC >= 0,999968 y la generacion greedy de 32 tokens coincide con Transformers (32/32 o 31+1/32).

## Capacidades
- Generacion de texto y comprension de lenguaje natural en modo instructivo no-thinking.
- Razonamiento logico, matematicas y ciencia (MMLU-Pro, GPQA, AIME25, HMMT25, ZebraLogic).
- Generacion de codigo y tareas de programacion (LiveCodeBench v6, MultiPL-E, Aider-Polyglot).
- Uso de herramientas y function calling, segun las mejoras declaradas en el ajuste 2507.
- Razonamiento multi-paso y tareas agénticas de forma implicita, sin modo thinking explicito.
- Comprension de contexto largo de hasta 256K tokens.
- Capacidades multilingues mejoradas en conocimiento de cola larga (idiomas concretos no disponibles en la informacion).
- Ejecucion sobre Tenstorrent Blackhole mediante `tensix-runner` (v0.2.0 o posterior).
- Sin soporte de vision, audio ni modo thinking con etiquetas think.

## Casos de uso
- Atencion al cliente automatizada: con 262.144 tokens de ventana puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, y su alineacion mejorada favorece respuestas utiles en tareas abiertas.
- Asistente de codigo en pipelines de CI/CD: el modelo soporta generacion de codigo y function calling, y puede integrarse para revisiones, generacion de pruebas o explicaciones de cambios; MultiPL-E 76,8 y LiveCodeBench v6 35,1 son referencias de su nivel.
- Analisis de documentos largos en entornos de borde: con 256K de contexto y pesos de 3,6 GB puede procesar contratos, informes o logs completos en hardware Tenstorrent de bajo consumo (180 W TDP).
- Despliegue en hardware no-GPU: su razon de ser es ejecutar un 4B instructivo sobre TT-QuietBox 2 (Blackhole p300c) mediante `tensix-runner`, con 102,76 tok/s en bfp4 y un chip.
- Tareas de razonamiento y matematicas en modo batch o online: los resultados en AIME25 (47,4), HMMT25 (31,0) y ZebraLogic (80,2) lo hacen util para resolucion de problemas paso a paso y acertijos logicos.
- Investigacion sobre cuantizacion de bloque: los dos paquetes (bfp4 y bfp8) con KL medido permiten estudiar el compromiso entre tamano, precision y throughput en aceleradores Tensix.
- Evaluacion y prototipado de aplicaciones multilingues: el ajuste 2507 mejora la cobertura de conocimiento de cola larga en varios idiomas, aunque los idiomas concretos no se detallan.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, relojes de fabrica, batch 1, decode trazado, MTP desactivado, ttnn 0.83.0, `tensix-runner` 2026-12-15 a 2026-12-18):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | d4096 (tok/s) | Steady (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed/` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed/` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

Benchmarks del modelo base Qwen3-4B-Instruct-2507 (valores publicados por Alibaba Qwen):

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |

Fidelidad de la cuantizacion: `bfp4-packed/` con KL medio 0,04267 y `bfp8-packed/` con 0,00092 frente al modelo original, medidos sobre 16.272 posiciones en ingles y coreano. En Blackhole p300c, las capas 0, 18 y 35 alcanzan PCC >= 0,999968 y la generacion greedy de 32 tokens coincide con Transformers (32/32 o 31+1/32).

## Requisitos de hardware
- VRAM/espacio de pesos: `bfp4-packed/` ocupa 3,612 GB empaquetado y `bfp8-packed/` 5,428 GB; el repositorio completo ocupa 7,5 GB. Las cifras de VRAM de inferencia en GPU no estan disponibles porque el formato esta pensado para aceleradores Tensix.
- Hardware objetivo: Tenstorrent Blackhole p300c en configuracion TT-QuietBox 2, con 1, 2 o 4 chips. Los datos medidos son para 1, 2 y 4 chips.
- GPU consumer: no disponible. El formato empaquetado `bfloat4_b`/`bfloat8_b` requiere `tensix-runner`; para GPU convendria usar el modelo base Qwen3-4B-Instruct-2507 en BF16 o GGUF.
- Opciones de despliegue: `tensix-runner` (v0.2.0 o posterior) sobre Tenstorrent; desempaquetado a BF16 con `tensix_bfp.packed unpack` (repositorio `tensix-bfp-gptq`). Compatibilidad directa con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: medidos en Blackhole p300c, batch 1. Mejor throughput estacionario en `bfp4-packed/` con 2 chips (166,82 tok/s) y mejor eficiencia energetica en `bfp4-packed/` con 1 chip (0,645 J/token, 113,96 tok/s estacionarios). La prefill pp512 oscila entre 3.109,28 y 7.877,70 tok/s segun paquete y numero de chips.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware | Notas |
|---|---|---:|---|---|---|
| Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 (este) | 4,0B | 262.144 | Apache 2.0 | Tenstorrent Blackhole | Cuantizado bfp4/bfp8, 3,6-5,4 GB, KL 0,04267 / 0,00092 |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | GPU (BF16) | Sin cuantizar; MMLU-Pro 69,6, GPQA 62,0, AIME25 47,4, LiveCodeBench v6 35,1 |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietaria | API | MMLU-Pro 62,8, GPQA 50,3, AIME25 22,7, MultiPL-E 76,3 |
| Qwen3-30B-A3B Non-Thinking | 30B totales (MoE) | no disponible en la ficha | Apache 2.0 | GPU | MMLU-Pro 69,1, GPQA 54,8, IFEval 83,7, Aider-Polyglot 24,4 |

## Limitaciones y advertencias
- Modo non-thinking unicamente: el modelo no genera bloques con etiquetas think, por lo que no admite razonamiento explicito con trazas.
- La cuantizacion introduce perdida: KL medio 0,04267 en bfp4 frente a 0,00092 en bfp8; el paquete bfp4 prioriza tamano y velocidad a costa de fidelidad.
- Riesgo de alucinacion: no hay datos especificos en la informacion disponible; se recomienda validacion en tareas factuales y de codigo en produccion.
- Idiomas: la model card no publica la lista de idiomas soportados; la medicion KL cubre solo ingles y coreano.
- Dependencia fuerte de Tenstorrent: requiere `tensix-runner` v0.2.0 o posterior y hardware Blackhole; no es desplegable directamente en GPU sin desempaquetar a BF16.
- Restricciones de licencia: Apache 2.0 heredada del modelo base, con avisos de cambios en `NOTICE`; uso comercial permitido segun la licencia, pero deben conservarse los avisos y atribuciones.
- Marcas registradas: proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Alcance del recuento de parametros sin verificar: no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Datos de rendimiento medidos con configuracion concreta (batch 1, decode trazado, MTP desactivado, versiones especificas de ttnn y `tensix-runner`); la reproducibilidad depende de esas versiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/cdbee75f17c01a7cc42f958dc650907174af0554/README.md
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/BENCHMARKS.md (referenciado como BENCHMARKS.md en la model card)
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
