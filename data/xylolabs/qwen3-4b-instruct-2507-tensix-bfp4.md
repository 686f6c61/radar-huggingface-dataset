# Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4

## Resumen

`Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4` es una cuantización empaquetada en formato block floating point (`bfloat4_b` y `bfloat8_b`) del modelo Qwen3-4B-Instruct-2507, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole, TT-QuietBox 2). No es un modelo nuevo: el modelo base es el Qwen3-4B-Instruct-2507 de Alibaba Qwen, un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings) con 36 capas y 262.144 tokens de contexto nativo, en modo no-thinking.

El repositorio resuelve un problema de despliegue concreto: ofrecer pesos ya convertidos y empaquetados para el stack de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`) mediante el runner `tensix-runner`, de forma que se pueda hacer inferencia en hardware Tensix sin pasar por una conversión propia. Incluye dos variantes: `bfp4-packed/` (atención y MLP en `bfloat4_b`, resto en BF16, 3,612 GB empaquetados) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en BF16, 5,428 GB).

Es relevante para desarrolladores que evalúan alternativas de hardware no-NVIDIA para servir modelos de 4B en producción: el autor publica métricas de latencia, potencia y energía por token medidas en Blackhole p300c. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only), GQA (32 cabezas Q, 8 KV), 36 capas |
| Parámetros totales | 4,0B (3,6B sin embeddings) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos (modelo base) |
| Tipos de cuantización | Block floating point: `bfloat4_b` y `bfloat8_b` (atención y MLP cuantizados; resto en BF16) |
| Idiomas soportados | No disponible en la ficha del repositorio; el modelo base declara mejoras en cobertura multilingüe de cola larga |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; se desempaquetan a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de 36 capas con atención por grupos (GQA) de 32 cabezas de consulta y 8 de clave/valor, 4,0B de parámetros totales y 3,6B sin contar embeddings. Qwen3-4B-Instruct-2507 es la versión actualizada de Qwen3-4B en modo no-thinking: no genera bloques de etiquetas think y no requiere `enable_thinking=False`. Según la documentación del modelo base, las mejoras frente a la versión anterior se centran en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, código y uso de herramientas, además de conocimiento de cola larga en varios idiomas y comprensión de contexto largo de 256K.

Sobre el entrenamiento del modelo base no se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La cuantización del repositorio es de tipo block floating point (BFP) aplicada a las capas de atención y MLP, manteniendo el resto en BF16. El autor reporta la divergencia de la cuantización medida como KL medio sobre 16.272 posiciones en inglés y coreano (texto plano y plantilla de chat): 0,04267 para `bfp4-packed` y 0,00092 para `bfp8-packed`. En Blackhole, las capas 0, 18 y 35 alcanzan una PCC de al menos 0,999968 y la generación greedy de 32 tokens coincide con Transformers (32/32 o 31+1/32).

## Capacidades

- Generación de texto y comprensión de texto en modo no-thinking (sin bloques de etiquetas think).
- Razonamiento lógico y matemáticas, con mejoras notables frente a Qwen3-4B no-thinking en AIME25, HMMT25 y ZebraLogic según el modelo base.
- Generación de código y tareas de programación multilingüe (MultiPL-E, LiveCodeBench v6).
- Uso de herramientas y function calling, según los highlights del modelo base.
- Seguimiento de instrucciones y alineación con preferencias en tareas subjetivas y abiertas.
- Comprensión de contexto largo de hasta 256K tokens de forma nativa.
- Capacidades multilingües con mejoras en conocimiento de cola larga (idiomas concretos no disponibles).
- Ejecución en aceleradores Tenstorrent Tensix mediante `tensix-runner` y el stack `tt-metal`/`ttnn`.
- No dispone de visión, audio ni modo thinking.

## Casos de uso

- Atención al cliente automatizada: el modelo base soporta conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso y documentación de producto en la misma ventana sin truncar.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y buen rendimiento en MultiPL-E (76,8), puede integrarse en tareas de revisión, generación de parches o explicación de código dentro de flujos automatizados.
- Asistentes de razonamiento matemático y científico: los resultados en AIME25 (47,4), HMMT25 (31,0) y GPQA (62,0) lo hacen adecuado para tutores o validadores de ejercicios en entornos educativos.
- Despliegue en hardware alternativo a NVIDIA: el repositorio está pensado para servir el modelo en Tenstorrent Blackhole (TT-QuietBox 2) con `tensix-runner`, útil en entornos que buscan reducir dependencia de CUDA.
- Procesamiento de documentos largos: la ventana de 256K permite resumir, extraer entidades o responder preguntas sobre contratos, informes o expedientes completos en una sola pasada.
- Agentes multi-paso: el soporte de tool calling y el contexto largo permiten encadenar llamadas a herramientas y mantener estado entre pasos en tareas de automatización.
- Evaluación de cuantización en producción: las dos variantes (`bfp4-packed` y `bfp8-packed`) permiten comparar el compromiso entre tamaño (3,612 GB frente a 5,428 GB) y fidelidad (KL 0,04267 frente a 0,00092) en el mismo hardware.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Instruct-2507 frente a alternativas, según la model card:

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
| Arena-Hard v2* | 15,9 | 24,8 | 9 (valor truncado en la fuente) | no disponible |

Rendimiento de la versión Tensix en Tenstorrent Blackhole p300c (180 W TDP, relojes de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed/` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed/` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

## Requisitos de hardware

- VRAM/espacio de pesos: 3,612 GB empaquetados para `bfp4-packed` y 5,428 GB para `bfp8-packed` (tamaño total del repo: 7,5 GB). El modelo base en BF16 ocupa aproximadamente 8 GB.
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 y 4 chips medidas por el autor.
- GPU NVIDIA: no disponible en la información proporcionada; el repositorio está orientado al stack Tensix. La ejecución en GPU requeriría desempaquetar a BF16 y usar el modelo base.
- Despliegue: `tensix-runner` (versión >= ce67aea), con soporte de `tt-metal`, `ttnn` y `tt-forge`; el desempaquetado se realiza con `tensix_bfp.packed unpack` de `tensix-bfp-gptq`.
- Latencia y throughput: en 1 chip Blackhole, `bfp4-packed` alcanza 102,76 tokens/s en tg128 y 113,96 en estado estacionario con 73,5 W y 0,645 J/token; `bfp8-packed` alcanza 84,06 tokens/s en tg128 y 87,11 en estado estacionario con 78,6 W y 0,903 J/token. Con 2 chips, `bfp4-packed` llega a 166,82 tokens/s en estado estacionario.
- Prefill: pp512 de 3.109,28 tokens/s (1 chip, `bfp4-packed`) hasta 7.877,70 tokens/s (4 chips, `bfp8-packed`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache 2.0 | Hugging Face | BF16; referencia de calidad |
| Este repositorio (Tensix BFP4/BFP8) | 4,0B | 262.144 | Apache 2.0 | Hugging Face | Pesos empaquetados para Tensix; KL 0,04267 / 0,00092 |
| Qwen3-30B-A3B Non-Thinking | 30B (MoE) | No disponible | Apache 2.0 | Hugging Face | Mayor calidad en varios benchmarks, mucho más coste |
| GPT-4.1-nano-2025-04-14 | No disponible | No disponible | Propietaria | API | Referencia cerrada; inferior en la mayoría de benchmarks mostrados |

## Limitaciones y advertencias

- La cuantización `bfloat4_b` introduce una divergencia medible (KL medio 0,04267 sobre 16.272 posiciones), mayor que la de `bfloat8_b` (0,00092); para tareas sensibles a la fidelidad conviene evaluar `bfp8-packed`.
- El modelo es solo no-thinking: no genera bloques de etiquetas think, por lo que no es adecuado para flujos que dependan de razonamiento extendido explícito.
- Los pesos están empaquetados para Tensix; no son directamente cargables en `transformers` ni en `llama.cpp` sin desempaquetar a BF16.
- El repositorio tiene 52 descargas y 0 likes, y es un proyecto comunitario independiente no afiliado a Tenstorrent Inc.; el soporte y la madurez del ecosistema `tensix-runner` son limitados.
- Los idiomas soportados no están declarados en la ficha; la evaluación de la cuantización se hizo solo en inglés y coreano, por lo que el comportamiento en otros idiomas no está verificado.
- Riesgo de alucinación inherente a un modelo de 4B; no se han publicado evaluaciones de seguridad ni de sesgos en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero se deben conservar los avisos de licencia y las modificaciones indicadas en `NOTICE`.
- Los benchmarks del modelo base corresponden a la versión BF16; el rendimiento real con pesos cuantizados puede diferir.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantización BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
