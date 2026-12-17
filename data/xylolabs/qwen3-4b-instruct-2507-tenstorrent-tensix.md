# Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Instruct-2507-Tenstorrent-Tensix es una cuantización del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole y Wormhole). El modelo original es un transformer causal de 4.000 millones de parámetros (3.600 millones sin embeddings) con 36 capas, atención GQA (32 cabezas de consulta, 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens.

La particularidad de esta versión es que los pesos se almacenan como tiles nativos de Tensix en formato block-floating-point (`bfloat4_b` y `bfloat8_b`), lo que permite cargarlos directamente en hardware Tenstorrent mediante el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`, sin necesidad de conversión previa a BF16. Se ofrecen dos carpetas: `bfp4-packed` (3,612 GB empaquetados, KL medio de 0,04267 frente a BF16) y `bfp8-packed` (5,428 GB, KL medio de 0,00092).

Es relevante ahora porque demuestra que un modelo instructivo de 4B con contexto de 256K puede ejecutarse de forma eficiente en aceleradores no-GPU con cuantización de 4 y 8 bits por bloques, con métricas de rendimiento y consumo publicadas (hasta 166,82 tok/s en decodificación sostenida con 2 chips Blackhole p300c).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA |
| Parámetros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | `bfloat4_b` (bloques BFP4, atención y MLP), `bfloat8_b` (bloques BFP8, atención y MLP); resto de tensores en BF16 |
| Idiomas soportados | no disponible (la model card menciona cobertura multilingüe amplia y evaluación KL sobre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |
| Capas | 36 |
| Cabezas de atención | 32 Q / 8 KV (GQA) |
| Modo de razonamiento | solo non-thinking (no genera etiquetas think) |
| Tamaño del repositorio | 7,5 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer causal denso de 36 capas con atención grouped-query (32 cabezas de consulta y 8 de clave-valor), entrenado en dos fases (pretraining y post-training) por Alibaba Qwen. La versión 2507 corresponde a una actualización del modo non-thinking de la familia Qwen3-4B, con mejoras declaradas en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, código y uso de herramientas, además de una mejora sustancial en comprensión de contexto largo de hasta 256K tokens. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, ni si se emplearon técnicas concretas de RLHF o DPO.

La contribución específica de Xylolabs es la cuantización a formatos block-floating-point propietarios de Tensix (`bfloat4_b` y `bfloat8_b`), aplicada a las proyecciones de atención y MLP mientras el resto de tensores permanece en BF16. Los pesos se empaquetan como tiles Tensix para carga directa en `ttnn`/`tt-metal`. La pérdida de fidelidad se mide con divergencia KL frente a BF16 sobre 16.272 posiciones en inglés y coreano (plantilla plana y de chat): 0,04267 para `bfp4-packed` y 0,00092 para `bfp8-packed`. En Blackhole p300c, las capas 0, 18 y 35 alcanzan PCC ≥ 0,999973 y la decodificación greedy coincide con Transformers (32/32 con 1 chip; 31+1/32 con 2 chips en TP2).

## Capacidades

- Generación de texto en modo instructivo (non-thinking), sin bloques de razonamiento explícito.
- Razonamiento lógico y matemáticas: mejoras notables en AIME25 (47,4), HMMT25 (31,0) y ZebraLogic (80,2) frente a la versión anterior.
- Generación de código: LiveCodeBench v6 de 35,1 y MultiPL-E de 76,8.
- Uso de herramientas y function calling, según las mejoras declaradas en la model card del modelo base.
- Comprensión de contexto largo de hasta 262.144 tokens nativos.
- Capacidades multilingües con mejoras en conocimiento de cola larga en varios idiomas.
- Alineación con preferencias del usuario en tareas subjetivas y abiertas (IFEval 83,4).
- Ejecución nativa en aceleradores Tenstorrent Tensix mediante `tensix-runner`, con soporte de tensor paralelo en 2 y 4 chips.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con historiales extensos gracias a su ventana de 262.144 tokens, y ejecutarse en un TT-QuietBox 2 con consumo de 73,5 W por chip en el formato `bfp4-packed`.
- Generación de código en pipelines de CI/CD: con LiveCodeBench v6 de 35,1 y soporte de tool calling, puede integrarse en flujos de revisión y generación de parches ejecutándose en hardware Tenstorrent de bajo consumo.
- Procesamiento de documentos largos: análisis de contratos, informes o expedientes que superen los 100K tokens aprovechando el contexto nativo de 256K sin técnicas de troceado.
- Asistentes de razonamiento matemático y científico: con GPQA de 62,0 y SuperGPQA de 42,8, es adecuado para tutores o validadores de problemas técnicos en entornos educativos.
- Despliegue en entornos con restricciones energéticas: la medición de 0,645 J/token en `bfp4-packed` con 1 chip Blackhole lo hace apto para servidores edge o instalaciones con presupuesto térmico limitado.
- Evaluación e investigación en hardware no-GPU: sirve como referencia para estudiar el impacto de la cuantización BFP4/BFP8 en modelos instructivos de 4B, con métricas KL publicadas y scripts de desempaquetado a BF16.
- Inferencia en clúster multi-chip: con 2 chips en TP2 alcanza 166,82 tok/s sostenidos, útil para servir cargas concurrentes moderadas en un TT-QuietBox 2.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Instruct-2507 publicados en la model card (comparados con GPT-4.1-nano-2025-04-14, Qwen3-30B-A3B Non-Thinking y Qwen3-4B Non-Thinking):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B NT | Qwen3-4B NT | Qwen3-4B-Instruct-2507 |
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

Rendimiento medido de la cuantización en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix Blackhole (p300c) y, según los tags, también Wormhole; el modelo está empaquetado como tiles Tensix y no está pensado para GPU convencional.
- Memoria: el paquete `bfp4-packed` ocupa 3,612 GB y `bfp8-packed` 5,428 GB en disco; el repositorio completo suma 7,5 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole p300c; con 2 chips en TP2 se obtiene el mejor rendimiento sostenido (166,82 tok/s).
- Consumo: 73,5 W (1 chip, bfp4), 128,0 W (2 chips, bfp4), 204,3 W (4 chips, bfp4) y 78,6 W (1 chip, bfp8).
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para desempaquetar a BF16; pila `tt-metal`/`ttnn` 0.83.0.
- No hay datos publicados de despliegue en vLLM, llama.cpp, Ollama o TGI para estos pesos empaquetados.
- Latencia y throughput: ver tabla de benchmarks; la decodificación sostenida varía entre 87,11 y 166,82 tok/s según formato y número de chips.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (original) | 4,0B | 262.144 | Apache 2.0 | Hugging Face | Pesos BF16 estándar; referencia de calidad frente a la cuantización |
| Qwen3-4B-Instruct-2507-Tenstorrent-Tensix (este) | 4,0B | 262.144 | Apache 2.0 | Hugging Face | Cuantizado BFP4/BFP8 para Tensix; KL 0,04267 / 0,00092 frente a BF16 |
| Qwen3-4B Non-Thinking (versión previa) | 4,0B | no disponible | Apache 2.0 | Hugging Face | Peor rendimiento en MMLU-Pro (58,0), AIME25 (19,1) y ZebraLogic (35,2) |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietaria | API | Inferior en GPQA (50,3) y AIME25 (22,7); no desplegable en local |

## Limitaciones y advertencias

- Solo modo non-thinking: no genera bloques de razonamiento explícito, lo que limita tareas que requieran cadena de pensamiento visible.
- La cuantización BFP4 introduce una divergencia KL media de 0,04267 frente a BF16, notablemente mayor que la de BFP8 (0,00092); para tareas sensibles a precisión conviene usar `bfp8-packed`.
- El formato de pesos es específico de Tensix: no es directamente cargable en GPUs sin desempaquetar a BF16 con `tensix_bfp.packed unpack`.
- La model card no detalla sesgos conocidos, composición del dataset de entrenamiento ni riesgos de alucinación específicos.
- Los idiomas soportados no están listados formalmente; la evaluación KL solo cubre inglés y coreano.
- El rendimiento medido corresponde a configuraciones concretas (batch 1, MTP desactivado, `ttnn 0.83.0`); no hay datos de cargas concurrentes ni de latencia en producción.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper referenciado (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
