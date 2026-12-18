# Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.8-27B-Tenstorrent-Tensix-BFP4 es una cuantización empaquetada del modelo multimodal Qwen/Qwen3.8-27B, preparada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un transformer causal denso de 27.000 millones de parámetros con codificador de visión nativo, 64 capas, dimensión oculta de 5120 y una arquitectura híbrida que alterna capas de atención lineal (Gated DeltaNet) con capas de atención con compuerta (Gated Attention).

El paquete publicado no es un checkpoint estándar de Transformers, sino un formato específico empaquetado para el stack de Tenstorrent (tt-metal, TT-NN, tt-forge), con pesos en punto flotante por bloques (`bfloat4_b` y `bfloat8_b`) según el directorio. Incluye dos variantes: `bfp4-packed/` (19,414 GB empaquetados, KL media de 0,02894) y `bfp8-packed/` (32,770 GB, KL media de 0,00074).

Su relevancia radica en que permite ejecutar un modelo de 27B con capacidades de visión y lenguaje sobre hardware no-GPU de Tenstorrent, con métricas de rendimiento publicadas para Blackhole (hasta 2.231 tok/s en prefill y 51,56 tok/s en decodificación con 4 chips en BFP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido Gated DeltaNet (atención lineal) + Gated Attention, 64 capas |
| Parametros totales | 27B (modelo base Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (atención, DeltaNet y MLP), `bfloat8_b` (LM head y atención/DeltaNet/MLP en BFP8), `bf16` para el resto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados para Tenstorrent (`bfp4-packed/`, `bfp8-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas con un layout oculto de 16 bloques de la forma `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. Las capas Gated DeltaNet usan atención lineal con 48 cabezas para V y 16 para QK, dimensión de cabeza 128; las capas Gated Attention usan 24 cabezas para Q y 4 para KV, dimensión de cabeza 256, con Rotary Position Embeddings. El vocabulario tiene 248.320 tokens (con padding) y la dimensión oculta es 5120. Incluye un codificador de visión nativo para comprensión de imágenes y vídeo.

El modelo base fue preentrenado y postentrenado por Qwen, con mejoras declaradas en código, trabajo profesional, investigación y tareas agénticas de largo horizonte. Dispone de control flexible de razonamiento: modo thinking activado por defecto, desactivable por petición, con ajuste de profundidad mediante `reasoning_effort` y retención de contexto de razonamiento histórico vía `preserve_thinking`. La cuantización de Xylolabs aplica GPTQ por bloques (block floating point) sobre atención, DeltaNet y MLP, manteniendo el LM head en `bfloat8_b` y el resto en `bf16`.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable por petición.
- Comprensión nativa de imágenes y vídeos (pipeline `image-text-to-text`), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Generación de código y tareas de trabajo profesional y de investigación.
- Ejecución agéntica autónoma con planificación y manejo de retroalimentación del entorno.
- Compatibilidad declarada con harnesses y herramientas de desarrollo populares.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada (el modelo base lo menciona de forma indirecta vía herramientas oficiales en la API).
- Capacidades multilingües: no disponible (idiomas no especificados).
- Inferencia multimodal en Blackhole con `tensix-runner` (`--image`) a partir del commit `75a66da`.

## Casos de uso

- **Análisis de documentos técnicos y diagramas STEM**: el modelo procesa imágenes y texto conjuntamente en un pipeline `image-text-to-text`, adecuado para extraer información de planos, gráficas y documentación técnica.
- **Comprensión de vídeo de larga duración**: soporta vídeos de hasta una hora, útil para resumen y extracción de eventos en grabaciones de reuniones o vigilancia.
- **Agentes autónomos de largo horizonte**: la planificación mejorada y el manejo de retroalimentación del entorno permiten cadenas de tareas multi-paso con verificación intermedia.
- **Asistencia de código en pipelines de desarrollo**: con modo thinking desactivable por petición, se puede integrar en herramientas de edición y revisión donde se prioriza la latencia.
- **Despliegue en hardware Tenstorrent**: ejecución en Wormhole y Blackhole mediante `tensix-runner` y `tensix-kernels`, con throughput publicado de hasta 51,56 tok/s en decodificación con 4 chips en BFP4.
- **Investigación con control de razonamiento**: el parámetro `reasoning_effort` y `preserve_thinking` permiten ajustar la profundidad de razonamiento y conservar cadenas previas en conversaciones multi-turno.
- **Evaluación de cuantización en NPU**: las dos variantes (BFP4 y BFP8) permiten comparar compromiso precisión/rendimiento (KL media 0,02894 frente a 0,00074) en el mismo hardware.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada simple con MTP desactivado):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Precisión de cuantización: KL media de 0,02894 para BFP4 y 0,00074 para BFP8. Con 1 y 2 chips, la decodificación greedy de 32 tokens coincide con transformers (32/32, PCC por capa >= 0,999978).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM/NPU**: el paquete BFP4 ocupa 19,414 GB empaquetados; el BFP8, 32,770 GB. El repo completo ocupa 47,9 GB.
- **Hardware objetivo**: NPUs Tenstorrent Wormhole y Blackhole (TT-QuietBox 2 con 1, 2 o 4 chips Blackhole p300c).
- **GPU consumer**: no aplica; el formato empaquetado está pensado para el stack Tensix. Los pesos pueden desempaquetarse a BF16 con `tensix-bfp-gptq`, pero el requisito de VRAM para el modelo de 27B en BF16 no está especificado.
- **Despliegue**: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización concreta no.
- **Latencia y throughput**: ver tabla de benchmarks (hasta 51,56 tok/s en tg128 con 4 chips BFP4; 21,26 tok/s con 1 chip).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (base) | 27B | No disponible | Apache 2.0 | GPU (Transformers, vLLM, SGLang) | Hugging Face |
| Xylolabs Qwen3.8-27B-Tensix BFP4 (este) | 27B | No disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Hugging Face |
| Xylolabs Qwen3.8-27B-Tensix BFP8 | 27B | No disponible | Apache 2.0 | Tenstorrent Wormhole/Blackhole | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras cuantizaciones del mismo modelo (por ejemplo, GPTQ o AWQ para GPU).

## Limitaciones y advertencias

- **Hardware restringido**: los pesos empaquetados solo son ejecutables en NPUs Tenstorrent con el stack Tensix; no funcionan directamente en GPU.
- **Pérdida de precisión en BFP4**: KL media de 0,02894 frente a 0,00074 en BFP8; para tareas sensibles a precisión conviene la variante BFP8.
- **Riesgo de alucinación**: inherente al modelo base; no se han publicado evaluaciones específicas de la cuantización.
- **Idiomas y contexto**: no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe ni longitud de contexto.
- **Licencia**: Apache 2.0, permisiva para uso comercial, con modificaciones documentadas en `NOTICE`.
- **Proyecto comunitario**: no está afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- **Estado de la cuantización**: los benchmarks publicados son de batch 1 y decodificación trazada simple con MTP desactivado; el rendimiento con batching o MTP activado no está documentado.
- **Soporte multimodal**: las ejecuciones con imagen requieren `tensix-runner` en el commit `75a66da` o posterior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- README original del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b
