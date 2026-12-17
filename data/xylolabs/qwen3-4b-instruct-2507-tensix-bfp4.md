# Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4 es una cuantización del modelo Qwen/Qwen3-4B-Instruct-2507 (4.000 millones de parámetros, 3.600 millones sin embeddings) realizada por Xylolabs para aceleradores Tenstorrent Tensix (familias Blackhole y Wormhole). El modelo original es un transformer causal de 36 capas con GQA (32 cabezas de consulta, 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens, desarrollado por Alibaba Qwen como versión no-thinking de la familia Qwen3.

El repositorio redistribuye los pesos en dos carpetas: `bfp4-packed/` (atención y MLP en formato de bloque flotante `bfloat4_b`, resto en BF16, 3,612 GB empaquetados) y `bfp8-packed/` (atención y MLP en `bfloat8_b`, resto en BF16, 5,428 GB). La cuantización está pensada exclusivamente para el stack de software de Tenstorrent (tt-metal, ttnn, tt-forge), no para GPU convencionales.

Es relevante porque demuestra que modelos de 4B pueden ejecutarse con decodificación de 100-170 tok/s en hardware de bajo consumo (chips Blackhole p300c de 180 W TDP) manteniendo una divergencia KL reducida frente a BF16 (0,04267 en bfp4, 0,00092 en bfp8 sobre 16.272 posiciones en inglés y coreano).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con GQA (32 cabezas Q, 8 KV), 36 capas |
| Parámetros totales | 4.000 millones (3.600 millones sin embeddings) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantización | `bfloat4_b` (atención y MLP), `bfloat8_b` (atención y MLP), BF16 para el resto; block floating point en tiles Tensix |
| Idiomas soportados | No disponible en la ficha; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: transformer causal denso de 36 capas con atención de consultas agrupadas (GQA) de 32 cabezas de consulta y 8 de clave-valor, 4.000 millones de parámetros totales y 3.600 millones no-embedding. El modelo base fue entrenado por Qwen en dos fases (preentrenamiento y postentrenamiento) y es la variante "non-thinking" de Qwen3-4B, es decir, no emite bloques de razonamiento con etiquetas think y no requiere el parámetro `enable_thinking=False`. La model card del base menciona mejoras en seguimiento de instrucciones, razonamiento lógico, comprensión de texto, matemáticas, ciencia, código y uso de herramientas, así como cobertura de conocimiento long-tail multilingüe y comprensión de contexto largo de 256K.

La contribución específica de Xylolabs es la cuantización a block floating point en tiles Tensix. Cada tensor de atención y MLP se convierte a `bfloat4_b` o `bfloat8_b` con bloques compartidos de exponente, mientras el resto de tensores permanece en BF16. El repo incluye métricas de divergencia KL frente a BF16 sobre 16.272 posiciones en inglés y coreano (plantilla plana y de chat): 0,04267 para bfp4 y 0,00092 para bfp8. En Blackhole p300c, las capas 0, 18 y 35 alcanzan PCC ≥ 0,999973 y la decodificación greedy coincide con Transformers (32/32 en 1 chip; 31+1/32 en 2 chips con TP2).

## Capacidades

- Generación de texto en modo no-thinking (sin bloques de razonamiento con etiquetas think).
- Razonamiento lógico y matemáticas (AIME25 47,4; HMMT25 31,0; ZebraLogic 80,2 en el modelo base).
- Generación de código y tareas de programación (LiveCodeBench v6 35,1; MultiPL-E 76,8).
- Uso de herramientas y function calling, según las mejoras declaradas en la model card del base.
- Comprensión de contexto largo de hasta 262.144 tokens.
- Capacidades multilingües (la evaluación KL cubre inglés y coreano; el resto de idiomas no está detallado).
- Alineación con preferencias del usuario en tareas subjetivas y abiertas (IFEval 83,4).
- Inferencia optimizada para aceleradores Tenstorrent Tensix con `tensix-runner`, incluyendo ejecución multi-chip con tensor parallelism (TP2 y 4 chips).

## Casos de uso

- Asistente conversacional en dispositivos Tenstorrent: el modelo puede atender conversaciones multi-turno con contexto de hasta 262.144 tokens en un chip Blackhole p300c a 102,76 tok/s en decodificación d=0 y 81,80 tok/s con d=4096, con un consumo de 73,5 W, adecuado para despliegues edge o de bajo consumo.
- Generación de código en pipelines internos: su rendimiento en LiveCodeBench v6 (35,1) y MultiPL-E (76,8) permite usarlo como asistente de autocompletado o revisión en entornos con hardware Tenstorrent, integrándolo mediante `tensix-runner` en scripts de CI.
- Procesamiento de documentos largos: la ventana de 262.144 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o bases de código extensas sin trocear el contexto.
- Atención al cliente automatizada: el modelo base obtiene 83,4 en IFEval, lo que indica buen seguimiento de instrucciones para flujos conversacionales con plantillas y restricciones de formato.
- Razonamiento matemático asistido: AIME25 47,4 y ZebraLogic 80,2 lo hacen útil para resolver problemas de lógica y matemáticas en herramientas educativas o de análisis, aunque sin modo thinking explícito.
- Despliegue multi-chip con tensor parallelism: en 2 chips Blackhole alcanza 6.072 tok/s en pp512 y 166,82 tok/s en decodificación sostenida, útil para servir a varios usuarios concurrentes en un TT-QuietBox 2.
- Evaluación de cuantización en investigación: las métricas KL y PCC publicadas permiten usar el repo como referencia para estudiar el impacto de block floating point en modelos de 4B sobre hardware Tensix.

## Benchmarks y rendimiento

Rendimiento del modelo base Qwen3-4B-Instruct-2507 (datos de la model card del base):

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

Rendimiento de la cuantización en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.109,28 | 102,76 | 81,80 | 113,96 | 73,5 | 0,645 |
| `bfp4-packed/` | 2 | 6.072,06 | 145,41 | 111,80 | 166,82 | 128,0 | 0,767 |
| `bfp4-packed/` | 4 | 4.371,92 | 127,84 | 112,09 | 159,79 | 204,3 | 1,279 |
| `bfp8-packed/` | 1 | 4.302,26 | 84,06 | 72,02 | 87,11 | 78,6 | 0,903 |

Divergencia KL frente a BF16 sobre 16.272 posiciones (inglés y coreano, plantilla plana y de chat):

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atención y MLP `bfloat4_b`; resto BF16 | 3,612 | 0,04267 |
| `bfp8-packed/` | Atención y MLP `bfloat8_b`; resto BF16 | 5,428 | 0,00092 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix (Blackhole p300c, Wormhole y TT-QuietBox 2). No está pensado para GPU NVIDIA o AMD convencionales.
- VRAM/DRAM: el repo ocupa 7,5 GB en total; `bfp4-packed/` pesa 3,612 GB y `bfp8-packed/` 5,428 GB en disco empaquetado.
- Consumo medido en Blackhole p300c: 73,5 W (1 chip, bfp4), 128,0 W (2 chips, bfp4), 204,3 W (4 chips, bfp4) y 78,6 W (1 chip, bfp8).
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para desempaquetar tiles a BF16. Stack: tt-metal, ttnn 0.83.0, tt-forge.
- Latencia y throughput: ver tabla de benchmarks (pp512 hasta 6.072 tok/s en 2 chips; decodificación sostenida hasta 166,82 tok/s en 2 chips con bfp4).
- No se proporcionan requisitos para GPU consumer ni para despliegue con vLLM, llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Rendimiento destacado |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4 | 4,0B | 262.144 | Apache 2.0 | Tenstorrent Tensix | MMLU-Pro 69,6; AIME25 47,4; 166,82 tok/s en 2 chips |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4,0B | 262.144 | Apache 2.0 | GPU/CPU estándar | Mismos benchmarks; sin cuantización Tensix |
| GPT-4.1-nano-2025-04-14 | No disponible | No disponible | Propietaria | API | MMLU-Pro 62,8; AIME25 22,7; IFEval 74,5 |
| Qwen3-30B-A3B Non-Thinking | 30B (MoE) | No disponible en la información | Apache 2.0 | GPU | MMLU-Pro 69,1; Aider-Polyglot 24,4; IFEval 83,7 |

## Limitaciones y advertencias

- Solo funciona en hardware Tenstorrent Tensix con el stack tt-metal/ttnn; no es directamente ejecutable en GPU convencional sin desempaquetar a BF16.
- La cuantización bfp4 introduce una divergencia KL media de 0,04267 frente a BF16, mayor que bfp8 (0,00092); puede afectar a tareas sensibles a precisión numérica.
- El modelo base es non-thinking: no genera bloques de razonamiento con etiquetas think, lo que limita tareas que se benefician de cadena de pensamiento explícita.
- Riesgo de alucinación inherente a modelos de 4B; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- La evaluación KL solo cubre inglés y coreano; el comportamiento en otros idiomas no está verificado.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las condiciones del modelo base y el archivo NOTICE con los cambios.
- Los datos de rendimiento corresponden a configuraciones concretas (batch 1, MTP off, ttnn 0.83.0); el rendimiento puede variar con otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Benchmarks del repo: BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
