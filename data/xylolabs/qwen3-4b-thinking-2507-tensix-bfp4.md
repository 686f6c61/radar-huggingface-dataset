# Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4

## Resumen

Qwen3-4B-Thinking-2507-Tensix-BFP4 es una versión cuantizada del modelo Qwen3-4B-Thinking-2507 de Alibaba Qwen, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole/Wormhole). La cuantización utiliza formatos de bloque de punto flotante propietarios de Tenstorrent (`bfloat4_b` y `bfloat8_b`), almacenados como tiles Tensix, lo que permite reducir el peso del modelo de 4.0B parámetros a 3.612 GB (BFP4) o 5.428 GB (BFP8) en disco.

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal de 4.0B parámetros (3.6B sin embeddings) con 36 capas, atención GQA (32 cabezas Q, 8 KV) y una ventana de contexto nativa de 262.144 tokens. Está especializado en razonamiento: solo opera en modo thinking (incluye etiquetas think por defecto en la plantilla de chat) y prioriza tareas complejas de matemáticas, lógica, ciencia y código. La versión de Xylolabs es relevante porque demuestra la viabilidad de ejecutar modelos de razonamiento de 4B en hardware Tenstorrent con cuantización de 4 y 8 bits, manteniendo una divergencia KL respecto a BF16 de 0.04599 (BFP4) y 0.00087 (BFP8) sobre 16.256 posiciones en inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3), GQA: 32 cabezas Q / 8 KV, 36 capas |
| Parametros totales | 4.0B (3.6B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | `bfloat4_b` (BFP4, atención y MLP) y `bfloat8_b` (BFP8, atención y MLP); resto de tensores en BF16 |
| Idiomas soportados | No disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors); repo de 7.5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de la familia Qwen3, con 36 capas y atención con query grouping (32 cabezas de query y 8 de key/value). Qwen3-4B-Thinking-2507 se entrenó en dos fases (pretraining y post-training) y está ajustado exclusivamente para modo thinking: la plantilla de chat inserta automáticamente las etiquetas think y el modelo no admite modo no-thinking. Respecto a Qwen3-4B Thinking original, la versión 2507 amplía la longitud de razonamiento y mejora el rendimiento en tareas que requieren experiencia humana.

La contribución de Xylolabs es la cuantización a formatos de bloque de punto flotante de Tenstorrent: `bfloat4_b` para las capas de atención y MLP (con el resto de tensores en BF16) y `bfloat8_b` para las mismas capas. Los pesos se almacenan como tiles Tensix empaquetados y se cargan mediante `tensix-runner` o se desempaquetan a BF16 con `tensix_bfp.packed unpack`. La evaluación de fidelidad usa divergencia KL sobre 16.256 posiciones (plantilla simple y de chat, inglés y coreano): 0.04599 para BFP4 y 0.00087 para BFP8 respecto a BF16. En Blackhole p300c, con BFP8, las capas 0, 18 y 35 alcanzan PCC ≥ 0.999946 y la decodificación greedy coincide con Transformers en 31/32 casos más un empate (0 discrepancias).

## Capacidades

- Generación de texto en modo razonamiento (thinking), con cadenas de pensamiento extensas.
- Razonamiento lógico, matemáticas, ciencia y tareas académicas de nivel experto.
- Generación y comprensión de código (LiveCodeBench, CFEval, OJBench en el modelo base).
- Seguimiento de instrucciones (IFEval) y alineación con preferencias humanas.
- Comprensión de contexto largo: ventana nativa de 262.144 tokens.
- Capacidades de agente y uso de herramientas (tool calling) heredadas del modelo base.
- Multilingüe según el modelo base (la evaluación KL de esta versión cubre inglés y coreano).
- No soporta modo no-thinking: toda inferencia pasa por etiquetas think.

## Casos de uso

- Razonamiento matemático y científico en producción: el modelo puede resolver problemas de competición (AIME25, HMMT25) con cadenas de pensamiento largas, útil en plataformas educativas o de evaluación automática.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y buen rendimiento en LiveCodeBench v6, puede integrarse como agente que propone parches y ejecuta pruebas.
- Atención al cliente con contexto largo: la ventana de 262.144 tokens permite mantener conversaciones multi-turno con historiales extensos y documentación adjunta.
- Análisis de documentos extensos: resumen y extracción de información sobre contratos, informes o codebases completos sin truncar el contexto.
- Agentes multi-paso: el modelo base incluye capacidades de agente y uso de herramientas, adecuado para orquestar tareas con llamadas a APIs.
- Despliegue en hardware Tenstorrent: la cuantización BFP8/BFP4 permite ejecutar el modelo en un chip Blackhole p300c con 71 W de consumo y 83,33 tok/s de decodificación sostenida, útil en entornos de borde o con restricciones energéticas.
- Evaluación de cuantización: la carpeta BFP4 (3.612 GB) sirve para estudiar el compromiso entre tamaño y fidelidad (KL 0.04599 frente a 0.00087 en BFP8).

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 publicados en la model card (comparados con Qwen3-4B Thinking y Qwen3-30B-A3B Thinking):

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---:|---:|---:|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 51.8 | 42.7 | 47.8 |
| AIME25 | 70.9 | 65.6 | 81.3 |
| HMMT25 | 49.8 | 42.1 | 55.5 |
| LiveBench 20241125 | 74.3 | 63.6 | 71.8 |
| LiveCodeBench v6 | 57.4 | 48.4 | 55.2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20.7 | 16.1 | 17.9 |
| IFEval | 86.5 | 81.9 | 87.4 |
| Arena-Hard v2 | 36.3 | 13.7 | 34.9 |
| Creative Writing v3 | 79.1 | 61.1 | 75.6 |
| WritingBench | 77.0 | 73.5 | 83.3 |

Rendimiento de la versión cuantizada en un chip Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp8-packed | 1 | 4.269,58 | 78,79 | 69,69 | 83,33 | 71,0 | 0,853 |

## Requisitos de hardware

- Tamaño en disco: 3.612 GB (BFP4 empaquetado) y 5.428 GB (BFP8 empaquetado); repo completo 7.5 GB.
- VRAM estimada: no disponible para GPU convencional; los pesos están en formato de tiles Tensix, no directamente ejecutables en CUDA.
- Hardware objetivo: chips Tenstorrent Blackhole (p300c, 180 W TDP) y, por extensión de la plataforma, Wormhole; medida sobre TT-QuietBox 2 con un chip.
- Consumer GPU: no aplica en este formato; para GPU convencional habría que usar el modelo base Qwen3-4B-Thinking-2507 en BF16 o cuantizaciones GGUF/AWQ.
- Despliegue: `tensix-runner` (commit ce67aea o posterior) o desempaquetado a BF16 con `tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Throughput medido (BFP8, 1 chip): 4.269,58 tok/s en pp512, 83,33 tok/s en decode sostenido, 69,69 tok/s con contexto de 4.096 tokens.
- Eficiencia energética: 71 W y 0,853 J/tok en decode sostenido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / hardware | Rendimiento destacado |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-Tensix-BFP4 (este) | 4.0B | 262.144 | Apache 2.0 | Tiles Tensix BFP4/BFP8 | KL 0.04599 (BFP4) / 0.00087 (BFP8) vs BF16 |
| Qwen3-4B-Thinking-2507 (base) | 4.0B | 262.144 | Apache 2.0 | BF16, GPU/CPU | AIME25 81.3, GPQA 65.8, IFEval 87.4 |
| Qwen3-4B Thinking (versión anterior) | 4.0B | No disponible | Apache 2.0 | BF16 | AIME25 65.6, GPQA 55.9 |
| Qwen3-30B-A3B Thinking | 30B (MoE) | No disponible | Apache 2.0 | BF16 | MMLU-Pro 78.5, Arena-Hard v2 36.3 |

La versión Tensix no mejora los benchmarks del base (es una cuantización), sino que habilita su ejecución en hardware Tenstorrent con menor huella de memoria y consumo energético medido.

## Limitaciones y advertencias

- Solo modo thinking: no admite modo no-thinking; la plantilla inserta etiquetas think automáticamente y las respuestas pueden ser largas.
- La cuantización BFP4 introduce una divergencia KL de 0.04599 respecto a BF16, notablemente mayor que BFP8 (0.00087); para tareas sensibles a precisión se recomienda BFP8.
- Los pesos están en formato de tiles Tensix empaquetados: no son directamente utilizables en GPUs NVIDIA/AMD sin desempaquetar a BF16.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Riesgo de alucinación inherente a modelos de razonamiento de 4B, especialmente en dominios fuera de matemáticas y código.
- Idiomas soportados no documentados en esta versión; la evaluación KL solo cubre inglés y coreano.
- Los benchmarks de rendimiento en hardware se midieron con batch 1, MTP desactivado y decodificación trazada; el rendimiento con lotes mayores no está documentado.
- Licencia Apache 2.0 heredada del modelo base, con cambios registrados en NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
