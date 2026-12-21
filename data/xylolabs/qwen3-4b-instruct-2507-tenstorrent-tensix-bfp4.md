# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 es una cuantizacion en formato block-floating-point (`bfloat4_b` y `bfloat8_b`) del modelo Qwen3-4B-Instruct-2507, empaquetada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el runtime `tt-metal`/`ttnn` y la herramienta `tensix-runner`. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas y atencion GQA (32 cabezas de consulta, 8 de clave-valor), disenado exclusivamente para modo no-thinking.

El problema que resuelve esta variante es el despliegue eficiente en hardware no-GPU: los pesos se empaquetan en bloques de punto flotante de 4 y 8 bits que aprovechan las unidades Tensix, reduciendo el peso en disco a 3,612 GB (bfp4) o 5,428 GB (bfp8) frente a los aproximadamente 8 GB en BF16. La ficha es relevante ahora porque demuestra que un modelo de 4B con contexto nativo de 262.144 tokens puede servirse en un TT-QuietBox 2 con hasta 4 chips a velocidades de decodificacion de 100-167 tokens por segundo y un consumo de 73-219 W.

La cuantizacion mantiene una divergencia KL media de 0,04267 (bfp4) y 0,00092 (bfp8) sobre 16.272 posiciones en ingles y coreano, y la coincidencia greedy-32 con Transformers es de 32/32 o 31+1/32. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA; 36 capas; 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atencion y MLP) y `bfloat8_b` (atencion y MLP), resto en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base declara mejoras en conocimiento multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tensix (`bfp4-packed/` y `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal de 36 capas con atencion por grupos de consulta (GQA), 32 cabezas de consulta y 8 de clave-valor, entrenado en dos fases (pretraining y post-training) por el equipo Qwen. La variante 2507 es la version no-thinking: no genera bloques de razonamiento y no requiere `enable_thinking=False`. El contexto nativo es de 262.144 tokens.

Esta publicacion no reentrena el modelo: aplica una cuantizacion post-entrenamiento basada en GPTQ con formato block-floating-point propio de Tenstorrent (`bfloat4_b`/`bfloat8_b`), implementada en el repositorio `tensix-bfp-gptq`. Los pesos de atencion y MLP se empaquetan en bloques de 4 u 8 bits y el resto (embeddings, normas, cabezas) permanece en BF16. El empaquetado se descomprime a BF16 con `tensix_bfp.packed unpack` y se ejecuta con `tensix-runner` sobre `ttnn 0.83.0`. La fidelidad se mide con KL media (0,04267 en bfp4 y 0,00092 en bfp8) y con coincidencia greedy-32 frente a Transformers; las capas 0, 18 y 35 alcanzan PCC >= 0,999968.

## Capacidades

- Generacion de texto en modo no-thinking, sin bloques de razonamiento.
- Razonamiento logico y matematico (mejoras declaradas en AIME25, HMMT25 y ZebraLogic respecto a la version anterior).
- Generacion de codigo y tareas de programacion multilingue (LiveCodeBench v6, MultiPL-E, Aider-Polyglot).
- Comprension de contexto largo: 262.144 tokens nativos, con mejoras declaradas en tareas de long-context.
- Seguimiento de instrucciones y alineacion con preferencias del usuario (IFEval, Arena-Hard v2).
- Uso de herramientas (tool calling) y function calling, segun las mejoras declaradas por el autor del modelo base.
- Capacidades multilingues con cobertura de conocimiento de cola larga en varios idiomas (sin lista explicita en la informacion disponible).
- Inferencia en hardware Tenstorrent Tensix (Blackhole p300c y, por la nomenclatura de tags, Wormhole), con decodificacion trazada y batch 1.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, suficiente para historiales largos e integracion de documentos de referencia sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling y buen rendimiento en MultiPL-E (76,8) y LiveCodeBench v6 (35,1), puede integrarse en pipelines de CI/CD para revision, generacion de tests y parcheo asistido.
- Asistente de documentacion tecnica: la ventana de 256K permite resumir y consultar manuales extensos, contratos o bases de conocimiento completas en una sola pasada.
- Despliegue en entornos de borde o baja potencia: con 73,5 W y 0,645 J/token en bfp4 sobre un solo chip Blackhole, encaja en escenarios donde una GPU no es viable por consumo o disponibilidad.
- Razonamiento matematico y cientifico en herramientas internas: las mejoras en AIME25 (47,4) y GPQA (62,0) lo hacen util para tutoria, resolucion de problemas y validacion de calculos.
- Investigacion en cuantizacion: los dos formatos empaquetados con metricas KL publicadas permiten estudiar el compromiso precision-eficiencia en aceleradores Tensix.
- Evaluacion de hardware Tenstorrent: sirve como carga de referencia para medir throughput (pp512, tg128, d4096) y consumo en configuraciones de 1, 2 y 4 chips.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Instruct-2507 publicados en la model card (no especificos de la version cuantizada):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | no disponible | no disponible |

Rendimiento medido de la version cuantizada en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificacion trazada, MTP off, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |
| `bfp8-packed/` | 2 | 6.604,26 | 124,29 | 106,53 | 135,38 | 138,6 | 1,024 |
| `bfp8-packed/` | 4 | 7.877,70 | 132,95 | 114,50 | 144,26 | 218,8 | 1,517 |

Fidelidad de la cuantizacion: KL media de 0,04267 (bfp4) y 0,00092 (bfp8) sobre 16.272 posiciones en ingles y coreano; PCC >= 0,999968 en las capas 0, 18 y 35; coincidencia greedy-32 con Transformers de 32/32 o 31+1/32.

## Requisitos de hardware

- VRAM estimada: no aplica en sentido estricto; el modelo se ejecuta sobre aceleradores Tenstorrent, no sobre GPU. El peso empaquetado ocupa 3,612 GB (bfp4) y 5,428 GB (bfp8) en disco.
- GPU recomendadas: no disponible; el runtime `tensix-runner` esta orientado a chips Tenstorrent Tensix (Blackhole p300c, Wormhole por los tags). No se documenta soporte en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `tensix-runner` (>= ce67aea) sobre `ttnn 0.83.0` y `tt-metal`; descompresion a BF16 con `tensix_bfp.packed unpack` del repositorio `tensix-bfp-gptq`. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos empaquetados.
- Latencia y throughput: en un chip Blackhole p300c con bfp4, 102,76 tokens/s en tg128 (d0) y 81,80 en d4096, con 113,96 tokens/s en regimen estable y 73,5 W; con dos chips, 145,41 tokens/s en tg128 (d0) y 166,82 en estable con 128,0 W. En bfp8 con un chip, 84,06 tokens/s en tg128 (d0) y 87,11 en estable con 78,6 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | MMLU-Pro 69,6; AIME25 47,4; IFEval 83,4 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4 (esta ficha) | 4,0B | 262.144 | KL 0,04267 (bfp4) / 0,00092 (bfp8); 102,76-166,82 tok/s en Blackhole | Apache 2.0 | Hugging Face (52 descargas) |
| Qwen3-4B Non-Thinking (version previa) | 4,0B | no disponible | MMLU-Pro 58,0; AIME25 19,1; IFEval 81,2 | Apache 2.0 | Hugging Face |
| GPT-4.1-nano | no disponible | no disponible | MMLU-Pro 62,8; AIME25 22,7; IFEval 74,5 | propietaria | API |

La comparativa directa con modelos cuantizados para GPU (GGUF Q4, AWQ) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion bfp4 introduce una divergencia KL media de 0,04267, aproximadamente 46 veces mayor que bfp8 (0,00092); para tareas sensibles a la precision conviene usar `bfp8-packed/`.
- El modelo base es no-thinking: no genera bloques de razonamiento y no debe esperarse comportamiento de modo thinking.
- Los pesos estan empaquetados para Tensix; no son directamente cargables en transformers, vLLM ni llama.cpp sin descomprimir a BF16 con `tensix_bfp.packed unpack`.
- Requiere `tensix-runner` >= ce67aea y `ttnn 0.83.0`; versiones anteriores pueden no ser compatibles.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Los benchmarks de rendimiento se midieron con batch 1, decodificacion trazada y MTP desactivado; el throughput con lotes mayores o MTP activo no esta documentado.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada; la evaluacion de KL solo cubre ingles y coreano.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos para esta version cuantizada; aplican los del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse los avisos de `LICENSE` y `NOTICE` del repositorio.
- El recuento de descargas (52) y likes (0) indica un modelo reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-instruct-2507-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
