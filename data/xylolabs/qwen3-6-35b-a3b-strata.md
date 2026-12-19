# Xylolabs/Qwen3.6-35B-A3B-Strata

## Resumen

Qwen3.6-35B-A3B-Strata es una cuantización en formato `.strata` v1.2 del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs. Se trata de un modelo de lenguaje causal con codificador de visión, de tipo Mixture of Experts (MoE), con 35.000 millones de parámetros totales y 3.000 millones activos por token. La cuantización se distribuye en tres niveles (Compact, Balanced y Ultra) que cubren desde 11,49 GB hasta 28,08 GB de pesos, permitiendo ejecutar el modelo en GPU de consumo con 12-16 GB de VRAM en el nivel más agresivo.

El modelo base Qwen3.6-35B-A3B es la primera variante open-weight de la serie Qwen3.6, orientada a flujos de trabajo agénticos de programación y razonamiento a nivel de repositorio. La cuantización Strata conserva el modelo de borrador MTP (0,33 GB) para decodificación especulativa y la torre de visión en BF16 (0,89 GB), de modo que las capacidades multimodales y la aceleración por especulación siguen disponibles tras la cuantización.

La relevancia de esta ficha radica en que permite ejecutar un MoE de 35B con contexto nativo de 262.144 tokens en hardware muy limitado, con métricas de fidelidad frente a BF16 medidas en H200 (KL medio de 0,011363 en Balanced y 0,005813 en Ultra).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE y atención híbrida (Gated DeltaNet + Gated Attention), más codificador de visión |
| Parámetros totales | 35B |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantización | Strata `.strata` v1.2 en tres niveles: Compact (11,49 GB), Balanced (22,63 GB) y Ultra (28,08 GB); tronco S8_K/S6_K, expertos en slabs de bits mixtos, MTP con expertos S4_K, visión en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (runtime Strata bajo MIT con parche `runtime/Strata-qwen35.patch`) |
| Formato de pesos | `.strata` (formato propietario de Strata; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de atención: 40 capas organizadas en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)`. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Gated Attention usa 16 cabezas para Q y 2 para KV con dimensión 256 y RoPE de dimensión 64. La dimensión oculta es 2048, el vocabulario está acolchado a 248.320 tokens y el MoE cuenta con 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto 512. El modelo se entrenó con múltiples pasos de MTP (Multi-Token Prediction), lo que habilita la decodificación especulativa.

La cuantización Strata aplica un esquema de asignación de bits por experto: el tronco mantiene pesos densos S8_K/S6_K con normas, routers y `conv1d` en BF16/FP32, los expertos enrutados usan slabs de bits mixtos y el MTP conserva el tronco en BF16 con expertos S4_K. La torre de visión permanece íntegramente en BF16. El runtime `strata-q4-lite` requiere compilación con `-DQ4LITE_CUDA_ARCH=90` en Hopper y un parche específico sobre el repositorio Strata en el commit `f73230dbdb1834a02c9aca7eb00b7eb1f5c150a0`. El modelo base incluye mejoras de "Thinking Preservation" para retener contexto de razonamiento entre mensajes y está optimizado para programación agéntica a nivel de repositorio.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Programación y razonamiento a nivel de repositorio, con énfasis en flujos frontend.
- Capacidades multimodales de imagen a texto mediante el codificador de visión en BF16.
- Decodificación especulativa mediante el modelo de borrador MTP incluido.
- Contexto largo nativo de 262.144 tokens, extensible hasta 1.010.000.
- Preservación de contexto de razonamiento entre turnos ("Thinking Preservation").
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Programación agéntica sobre repositorios: el modelo puede razonar sobre árboles de código completos y mantener contexto de razonamiento entre iteraciones gracias a las mejoras de "Thinking Preservation" y al contexto de 262.144 tokens, lo que reduce la necesidad de reenviar el historial completo en cada turno.
- Asistencia en frontend: el modelo base está optimizado para flujos de trabajo frontend, por lo que puede generar y refactorizar componentes con conocimiento del resto del proyecto.
- Análisis de documentos e imágenes: la torre de visión en BF16 permite extraer información de capturas, diagramas o documentos escaneados y combinarla con razonamiento textual en una sola pasada.
- Despliegue en estaciones de trabajo con GPU de consumo: el nivel Compact (11,49 GB) cabe en GPU de 12-16 GB y permite ejecutar un MoE de 35B con contexto largo en equipos de desarrollo individuales.
- Servicio de inferencia con contexto muy largo: el nivel Balanced (22,63 GB) cabe en una GPU de 24 GB y soporta ventanas de hasta 262.144 tokens, adecuado para resumen y análisis de corpus extensos.
- Evaluación de fidelidad de cuantizaciones: los tres niveles publicados con métricas KL frente a BF16 permiten elegir el compromiso entre VRAM y precisión según el presupuesto de hardware.
- Decodificación especulativa en producción: el borrador MTP de 0,33 GB permite acelerar la generación en el runtime `strata-q4-lite` sin cargar un modelo auxiliar adicional de gran tamaño.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con `strata-q4-lite` y `--kv fp16`:

| Nivel | Tamaño | VRAM | KL medio | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 | Respuestas |
|---|---:|---|---:|---|---|---|---:|
| Compact | 11,49 GB | 12-16 GB | 0,159488 | 0,197386 / 82,01% | 0,144731 / 83,84% | 0,136346 / 81,14% | 39/40 |
| Balanced | 22,63 GB | 24 GB | 0,011363 | 0,012759 / 95,06% | 0,013395 / 95,96% | 0,007934 / 95,06% | 39/40 |
| Ultra | 28,08 GB | 32 GB+ | 0,005813 | 0,006714 / 96,28% | 0,005688 / 96,60% | 0,005036 / 96,17% | 39/40 |

BF16 obtiene 39/40 en la comprobación de 40 respuestas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la model card del modelo base enlaza una imagen de resultados y un blog, pero los valores numéricos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: 12-16 GB (Compact), 24 GB (Balanced), 32 GB o más (Ultra), según la tabla del autor.
- GPU recomendadas: NVIDIA H200 para las mediciones publicadas; el runtime requiere compilación con `-DQ4LITE_CUDA_ARCH=90` para Hopper. No se detallan otras arquitecturas soportadas.
- GPU de consumo: el nivel Compact cabe en GPU de 12-16 GB; Balanced en una GPU de 24 GB (por ejemplo, RTX 4090); Ultra requiere 32 GB o más.
- Opciones de despliegue: exclusivamente el runtime `strata-q4-lite` del repositorio Niko1221/Strata con el parche `runtime/Strata-qwen35.patch`; el modo `--serve` está soportado en CUDA. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para el formato `.strata`.
- Latencia y throughput: no disponibles. La decodificación especulativa vía MTP está soportada en CUDA, pero no se publican cifras de rendimiento. La ejecución en Apple Metal no fue probada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Strata (Compact/Balanced/Ultra) | 35B totales / 3B activos | 262.144 nativos, hasta 1.010.000 | Apache-2.0 | `.strata` | Hugging Face, runtime Strata |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 nativos, hasta 1.010.000 | Apache-2.0 | Transformers (safetensors) | Hugging Face, vLLM, SGLang, KTransformers |
| Qwen3.5-27B | 27B | No disponible | No disponible | No disponible | Referenciado en la tabla de benchmarks del modelo base |

El modelo base Qwen3.6-35B-A3B es la alternativa directa sin cuantizar, con soporte nativo en Transformers, vLLM, SGLang y KTransformers, pero con mayores requisitos de VRAM. Qwen3.5-27B aparece como referencia en la tabla de benchmarks del modelo base, aunque los valores numéricos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El formato `.strata` no es estándar: requiere el runtime `strata-q4-lite` en un commit concreto y un parche aplicado, lo que limita la portabilidad frente a safetensors o GGUF.
- El nivel Compact está por debajo de 4,5 bpw y presenta una degradación notable de fidelidad (KL medio 0,159488, top-1 de 82,01% en WikiText-2) frente a Balanced y Ultra; está pensado para entornos con memoria limitada.
- Las métricas de fidelidad se midieron únicamente en NVIDIA H200; no hay datos de rendimiento en otras GPU ni en Apple Metal (no probado).
- No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo que dificulta comparar capacidades reales frente a otros modelos.
- Los idiomas soportados no están especificados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: los pesos son Apache-2.0, pero el runtime Strata es MIT y el parche `runtime/Strata-qwen35.patch` modifica Strata; conviene revisar `NOTICE` antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del runtime Strata: https://github.com/Niko1221/Strata
- Repositorio de Xylolabs (assets y parche): https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
