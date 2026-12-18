# Xylolabs/Qwen3.8-27B-Tensix-BFP4

## Resumen

Xylolabs/Qwen3.8-27B-Tensix-BFP4 es un empaquetado de pesos cuantizados del modelo Qwen/Qwen3.8-27B, optimizado para su ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante el stack tt-metal/ttnn/tt-forge. No se trata de un modelo entrenado desde cero, sino de una conversión con cuantización de punto flotante por bloques (block floating point) que reduce el peso del repositorio a 19,4 GB en su variante BFP4, frente a los 32,8 GB de la variante BFP8.

El modelo base es un transformer causal denso de 27.000 millones de parámetros con codificador de visión, diseñado para tareas de razonamiento, código, trabajo profesional y agentes de largo horizonte. Su arquitectura híbrida combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention) en un patrón de 16 bloques de 4 capas cada uno (3 DeltaNet + 1 Gated Attention), con 64 capas totales, dimensión oculta de 5120 y un vocabulario de 248.320 tokens.

La relevancia de esta ficha radica en que ofrece una vía de despliegue de un modelo de 27B en hardware de Tenstorrent con cuantización agresiva (bfloat4_b en atención, DeltaNet y MLP; bfloat8_b en la cabeza LM), manteniendo una pérdida KL media de 0,02894 frente al modelo original. Está publicada bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines de inferencia propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de visión; layout híbrido 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parámetros totales | 27B (según model card del modelo base) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (la versión alojada en Qwen Cloud anuncia 1M por defecto) |
| Tipos de cuantización | Block floating point: bfloat4_b (atención, DeltaNet, MLP), bfloat8_b (LM head), resto en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetables a BF16 |
| Tamaño del repositorio | 47,9 GB |
| Dimensión oculta | 5120 |
| Número de capas | 64 |
| Vocabulario | 248.320 tokens (padded) |
| Cabezas DeltaNet | 48 para V, 16 para QK; dimensión de cabeza 128 |
| Cabezas Gated Attention | 24 para Q, 4 para KV; dimensión de cabeza 256 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con codificador de visión integrado, entrenado en dos fases (pre-entrenamiento y post-entrenamiento) por el equipo Qwen. La arquitectura destaca por un layout híbrido que alterna capas de atención lineal Gated DeltaNet con capas de atención con compuerta: por cada 4 capas, 3 son DeltaNet y 1 es Gated Attention, repitiéndose este patrón 16 veces hasta completar las 64 capas. Las capas DeltaNet emplean 48 cabezas lineales para V y 16 para QK con dimensión de cabeza 128, mientras que las capas de Gated Attention usan 24 cabezas para Q y 4 para KV con dimensión de cabeza 256.

El post-entrenamiento incluye control flexible de razonamiento: el modo de pensamiento está activado por defecto, puede desactivarse por petición, la profundidad de razonamiento se ajusta mediante `reasoning_effort` y el contexto de razonamiento histórico se conserva con `preserve_thinking`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas concretas de RLHF o DPO. La cuantización aplicada por Xylolabs es de punto flotante por bloques (block floating point) con formatos bfloat4_b y bfloat8_b, orientada específicamente a los formatos nativos de los NPU Tensix de Tenstorrent.

## Capacidades

- Generación de texto y razonamiento multi-paso con control flexible de profundidad de pensamiento (`reasoning_effort`).
- Comprensión nativa de imagen y vídeo (pipeline image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Programación y tareas de código en el marco de las mejoras de la generación Qwen3.8.
- Ejecución agéntica autónoma con planificación y manejo de retroalimentación del entorno.
- Soporte de modo de pensamiento activable/desactivable por petición y retención de contexto de razonamiento histórico.
- Compatibilidad con harnesses y herramientas de desarrollo populares según la model card del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no se detalla explícitamente en la información proporcionada.

## Casos de uso

- Inferencia de un modelo de 27B en hardware Tenstorrent: el paquete `bfp4-packed/` permite ejecutar Qwen3.8-27B en Wormhole y Blackhole con 19,4 GB de pesos, lo que reduce los requisitos de memoria frente al BF16 original y habilita despliegues en placas de 180 W como la Blackhole p300c.
- Procesamiento de documentos y diagramas técnicos: al ser un modelo nativo de visión-lenguaje, puede extraer información de diagramas STEM, documentos escaneados y capturas, integrándose en pipelines de extracción de datos estructurados.
- Análisis de vídeo de larga duración: la comprensión de vídeos de hasta una hora permite casos de resumen automático de reuniones, auditoría de material audiovisual o generación de índices temporales.
- Agentes autónomos de largo horizonte: la mejora en planificación y manejo de retroalimentación del entorno lo hace adecuado para tareas multi-paso con herramientas externas, como automatización de flujos de trabajo o resolución de incidencias.
- Asistencia a la programación: las mejoras en código de la generación Qwen3.8 permiten su uso como copiloto en entornos de desarrollo, con control de profundidad de razonamiento para equilibrar latencia y calidad.
- Despliegue en entornos con restricciones de memoria: la variante BFP4 (19,4 GB) es adecuada para nodos con VRAM o memoria de NPU limitada, mientras que BFP8 (32,8 GB) ofrece mayor fidelidad (KL 0,00074) cuando el presupuesto de memoria lo permite.
- Evaluación comparativa de cuantización: la disponibilidad de dos variantes (BFP4 y BFP8) con métricas KL publicadas permite a investigadores medir el impacto de la cuantización en tareas downstream sin reentrenar.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificación trazada simple (MTP off), límite de placa p300c a 180 W:

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Métricas de fidelidad de cuantización:

| Carpeta | Formato | Tamaño empaquetado (GB) | Mean KL |
|---|---|---:|---:|
| Xylolabs BFP4 | bfloat4_b en atención, DeltaNet y MLP; bfloat8_b en LM head; resto bf16 | 19,414 | 0,02894 |
| Xylolabs BFP8 | bfloat8_b en atención, DeltaNet y MLP; resto bf16 | 32,770 | 0,00074 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card indica que las ejecuciones greedy-32 en 1 y 2 chips coinciden con transformers (32/32, PCC por capa ≥ 0,999978).

## Requisitos de hardware

- VRAM/memoria de pesos: 19,414 GB para `bfp4-packed/` y 32,770 GB para `bfp8-packed/` (tamaños empaquetados; el repositorio completo ocupa 47,9 GB).
- GPU/NPU recomendadas: Tenstorrent Wormhole y Blackhole (TT-QuietBox 2 con 1, 2 o 4 chips); la model card reporta mediciones en Blackhole p300c con límite de placa de 180 W.
- Consumo: entre 77,8 W (1 chip, BFP4) y 252,9 W (4 chips, BFP8); eficiencia de 3,550 a 6,564 J/token.
- Throughput: hasta 2.231,02 tokens/s en pp512 y 51,56 tokens/s en tg128 con 4 chips en BFP4.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada; el empaquetado está orientado a Tensix y requiere el stack tt-metal/ttnn.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0; desempaquetado a BF16 mediante `tensix-bfp-gptq` para su uso con transformers, vLLM, SGLang o TokenSpeed.
- Latencia: no disponible de forma explícita; el throughput tg128 de 21,26 a 51,56 tokens/s según número de chips permite estimar latencias por token en el rango de decenas de milisegundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/quantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Tensix-BFP4 | 27B | No disponible | BFP4/BFP8 empaquetado para Tensix | Apache 2.0 | Hugging Face (120 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible (1M en Qwen Cloud) | BF16 en transformers | Apache 2.0 | Hugging Face |
| Variante BFP8 del mismo paquete | 27B | No disponible | BFP8 (32,77 GB, KL 0,00074) | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El paquete está orientado a hardware Tenstorrent Tensix; no es directamente ejecutable en GPU convencional sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- La cuantización BFP4 introduce una pérdida KL media de 0,02894 frente al modelo original, mayor que la de BFP8 (0,00074); para tareas sensibles a la fidelidad conviene evaluar BFP8.
- El recuento de parámetros de 27B procede de la model card del modelo base y no ha sido verificado en este repositorio.
- No se detallan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` por las modificaciones introducidas respecto al modelo base.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Las mediciones de rendimiento corresponden a configuraciones concretas (batch 1, decodificación trazada simple, MTP off, commits específicos de `tensix-runner` y `tensix-kernels`); los resultados pueden variar con otras configuraciones.
- La ejecución con imagen (`--image`) requiere `tensix-runner` en el commit `75a66da` o posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- README upstream del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio
