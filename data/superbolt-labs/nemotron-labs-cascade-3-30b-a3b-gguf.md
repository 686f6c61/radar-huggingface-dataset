# superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen
Este repositorio contiene cuantizaciones GGUF de tipo "SuperBolt Dynamic" del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, desarrollado por NVIDIA Labs y redistribuido por SuperBolt Labs. Se trata de un modelo híbrido que combina capas de atención completa con capas Mamba-2 y una arquitectura de mezcla de expertos (MoE), con 31.577.940.288 parámetros totales y aproximadamente 3.5B activos por token. El modelo base está pensado para generación de texto y conversación, con una ventana de contexto nativa de 1M de tokens.

La relevancia de este repositorio radica en que las cuantizaciones estándar de llama.cpp (Q6_K, Q4_K, IQ4_XS, etc.) degradan de forma silenciosa en este modelo porque `hidden_size = 2688` y `moe_intermediate_size = 1856` no son divisibles por `QK_K = 256`. SuperBolt Labs publica una escalera de cuantizaciones nativas con bloques de 32/64 (Q8_0, Q5_1, Q5_0, Q4_1, IQ4_NL, MXFP4 y Q2_0) que evita ese fallback, protege las capas críticas en Q8_0 y routers/estados Mamba en F32, e integra decodificación especulativa sin VRAM adicional mediante `ngram-cache`.

El resultado son ocho niveles distintos, desde 11.6 GiB (ajustable en GPU de 12 GB) hasta 32.8 GiB, con métricas de calidad KLD y tasas de coincidencia Top-1% verificadas frente a una referencia BF16 de 58.84 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE con 6 capas de atención completa GQA (2 KV heads), 52 capas totales |
| Parametros totales | 31.577.940.288 (~31.6B) |
| Parametros activos | ~3.5B (128 expertos enrutados, 6 activos + 1 experto compartido) |
| Longitud de contexto | 1M tokens nativo; 128K-256K+ alcanzable con 1-2 GiB de VRAM libre |
| Tipos de cuantizacion | Q8_0, Q5_1, Q5_0, Q4_1, IQ4_NL, MXFP4, Q2_0 (bloques nativos 32/64); routers y estados Mamba en F32 |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` emplea una arquitectura híbrida que combina 23 capas Mamba-2 con 6 capas de atención completa GQA (con solo 2 KV heads) y una capa MoE con 128 expertos enrutados, de los cuales 6 están activos más 1 experto compartido por token. El `hidden_size` es de 2688 (42 × 64) y el `moe_intermediate_size` de 1856 (29 × 64). Los expertos enrutados concentran el 93% de los parámetros (29.4B), mientras que el 7% restante corresponde a capas de atención, proyecciones `ssm_in`/`ssm_out`, expertos compartidos y la cabeza de salida.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de esta redistribución es la cuantización selectiva: las 6 capas de atención completa (índices 5, 12, 19, 26, 33, 42), las 23 proyecciones Mamba-2 `ssm_in`/`ssm_out`, los 23 expertos compartidos y la capa `output` se mantienen en Q8_0, y los routers y estados Mamba en F32, lo que cuesta solo ~2.3 GiB y preserva el razonamiento y la estabilidad en contexto largo. Además, se integra decodificación especulativa sin VRAM extra mediante `--spec-type ngram-cache`.

## Capacidades
- Generación de texto y conversación multi-turno con contexto nativo de hasta 1M tokens.
- Razonamiento de largo alcance y estabilidad en contexto extendido gracias a la combinación Mamba-2 + atención completa.
- Capacidades de agente, uso de herramientas y razonamiento multi-paso (el modelo base está orientado a tareas agénticas, según los dominios de evaluación: `agentic_coding`, `tool_use`).
- Generación de código y matemáticas (dominios evaluados en la frontera KLD: `agentic_coding`, `math_reasoning`).
- Modo de decodificación especulativa sin VRAM adicional (`ngram-cache`, `ngram-mod`, `ngram-map-k`).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Agentes de código en producción: el modelo soporta tool calling y razonamiento multi-paso, y sus 1M tokens de contexto permiten mantener repositorios completos o trazas largas de CI/CD en la ventana sin truncar.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso gracias a la ventana de 1M tokens y a la estabilidad de contexto largo que aportan las capas Mamba-2.
- Análisis de documentos extensos: resumen y extracción sobre contratos, informes o bases de conocimiento de cientos de miles de tokens, con 128K-256K+ alcanzables en GPU de 24 GB usando las cuantizaciones Q4_1 o IQ4_NL.
- Asistentes de razonamiento matemático: el dominio `math_reasoning` está incluido en la evaluación KLD, y las cuantizaciones Q5_1/Q5_0 mantienen un KLD de ~0.026-0.028 frente a BF16.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantización Q4_1 (19.31 GiB) o IQ4_NL (17.60 GiB) deja 3.5-5.2 GiB de VRAM libre para KV cache, suficiente para contexto de 128K+.
- Inferencia en DGX Spark GB10: la matriz de rendimiento medida muestra 107.3 tokens/s en MXFP4 con decodificación especulativa y 81.6 tokens/s en Q4_1, adecuado para prototipado y servicios internos.
- Pipelines de generación de código con decodificación especulativa: `--spec-type ngram-cache` acelera la generación sin coste de VRAM, útil en entornos con memoria limitada.

## Benchmarks y rendimiento
Los datos disponibles son métricas de calidad de cuantización (KLD medio y coincidencia Top-1% frente a BF16) y throughput medido en RTX 5090 y DGX Spark GB10. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| GGUF | Tamano | KLD medio | Top-1% | RTX 5090 (pp2048) | DGX Spark GB10 (pp2048) |
|---|---:|---:|---:|---:|---:|
| SB-Q8_0 | 31.28 GiB | 0.02357 | 94.62% | >32 GiB | 75.8 tok/s (spec) |
| SB-Q5_1 | 22.73 GiB | 0.02652 | 94.22% | 315.5 tok/s | 66.7 tok/s |
| SB-Q5_0 | 21.09 GiB | 0.02769 | 94.19% | 324.4 tok/s | 71.3 tok/s |
| SB-Q4_1 | 19.31 GiB | 0.03569 | 93.51% | 331.5 tok/s | 81.6 tok/s |
| SB-IQ4_NL | 17.60 GiB | 0.03601 | 93.62% | 325.2 tok/s | 73.3 tok/s |
| SB-MXFP4 | 16.75 GiB | 0.11153 | 88.67% | 349.9 tok/s | 107.3 tok/s |

La evaluación KLD se realizó sobre cinco dominios disjuntos: `agentic_coding`, `math_reasoning`, `tool_use`, `deep_long_context` y `broad_chat`. La referencia BF16 (`Nemotron-Labs-Cascade-3-30B-A3B-BF16.gguf`, 58.84 GiB) sirve de base para el cálculo.

## Requisitos de hardware
- VRAM estimada: desde 11.6 GiB (nivel más bajo, Q2_0) hasta 32.8 GiB (Q8_0). Los niveles intermedios Q4_1 (19.31 GiB) e IQ4_NL (17.60 GiB) caben en GPU de 24 GB con 3.5-5.2 GiB de margen para KV cache.
- GPU recomendadas: RTX 5090 (SM120) y DGX Spark GB10 (SM121a) son las plataformas verificadas por el autor; también cabe en GB10 o configuraciones duales de 24 GB para Q8_0.
- GPU de consumo: sí, en RTX 4090/5090 (24 GB) con Q4_1 o IQ4_NL; en GPU de 12 GB solo con el nivel más bajo (11.6 GiB).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), con decodificación especulativa integrada (`--spec-type ngram-cache`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: medidos en pp2048; RTX 5090 alcanza 315-350 tok/s en Q5_1 a MXFP4; DGX Spark GB10 alcanza 66-107 tok/s. El KV cache en Q8_0 ocupa ~6 KiB/token, por lo que 1-2 GiB de VRAM libre permiten 128K-256K+ de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (este) | 31.6B totales / 3.5B activos | 1M nativo | nvidia-open-model-license | GGUF en este repo; base en HF |
| Nemotron-Labs-Cascade-3-6B (familia) | no disponible | no disponible | nvidia-open-model-license | Colección SuperBolt Labs |
| Modelos MoE de ~30B con contexto largo | no disponible | no disponible | variable | no disponible |

La información proporcionada solo menciona la colección de la familia `Nemotron-Labs-Cascade-3` (incluye un modelo de 6B) y no ofrece datos de benchmarks comparativos con modelos de otras familias. No se dispone de comparativas detalladas con alternativas de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el KLD frente a BF16 es bajo en Q5_1/Q5_0/Q4_1 (~0.026-0.036), pero MXFP4 sube a 0.11153 y Top-1% baja a 88.67%, lo que implica mayor deriva.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto nativo es de 1M pero el contexto efectivo depende de la VRAM libre para KV cache.
- Restricciones de licencia: `nvidia-open-model-license`; es necesario revisar los términos de uso comercial en el enlace oficial antes de desplegar en producción.
- Caveats para producción: las cuantizaciones estándar de llama.cpp (Q6_K, Q4_K, IQ4_XS, IQ3_XXS, IQ2_XXS) degradan silenciosamente en este modelo por la falta de divisibilidad por `QK_K = 256`; hay que usar los niveles SuperBolt nativos. La decodificación especulativa `ngram-cache` está verificada solo en RTX 5090 y DGX Spark GB10.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección de la familia: https://huggingface.co/collections/superbolt-labs/nemotron-labs-cascade-3-30b-a3b-6b2b42cb90caf9958fe5e44d
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
