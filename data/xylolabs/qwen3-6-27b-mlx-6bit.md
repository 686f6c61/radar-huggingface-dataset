# Xylolabs/Qwen3.6-27B-MLX-6bit

## Resumen
Qwen3.6-27B-MLX-6bit es una cuantización de 6 bits en formato MLX de Qwen/Qwen3.6-27B, publicada por Xylolabs (commit del modelo base `1cda14dd71a3`). El modelo original es un modelo de lenguaje causal de 27.000 millones de parámetros desarrollado por Qwen (Alibaba), con 64 capas y una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta (Gated Attention). Esta versión cuantizada está pensada para ejecutarse en mlx-lm sobre hardware de Apple Silicon, lo que permite desplegar un modelo de 27B con 262.144 tokens de contexto nativo en equipos con memoria unificada, sin necesidad de GPU dedicada NVIDIA.

La cuantización reduce el repositorio a 22,4 GB (frente a los 29,08 GB de la variante de 8 bits) manteniendo una fidelidad muy alta respecto al modelo en BF16: KL de 0,005205 en WikiText-2 y un 97,56 % de acuerdo top-1. Además, el modelo base incluye decodificación especulativa MTP (multi-token prediction) y una capacidad de contexto extensible hasta 1.010.000 tokens.

Es relevante porque hace accesible en local un modelo de 27B con contexto ultra-largo y orientado a programación agéntica, bajo licencia Apache 2.0, en el ecosistema MLX, que hasta ahora tenía menos opciones cuantizadas de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: layout 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); atención lineal + atención con compuerta; MTP (multi-token prediction) entrenado con múltiples pasos |
| Parametros totales | 27B (modelo base Qwen3.6-27B) |
| Parametros activos | no disponible (el modelo no es MoE) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | 6-bit affine (g64) en `linear_attn`, `self_attn` y `mlp`; 8-bit affine (g64) en `embed_tokens` y `lm_head`; `norms` en bfloat16 |
| Idiomas soportados | no disponibles en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx`, repositorio de 22,4 GB |

## Arquitectura y entrenamiento
El modelo base Qwen3.6-27B es un modelo de lenguaje causal con codificador de visión en su versión original (esta cuantización es text-only). Tiene dimensión oculta 5120, 64 capas, embedding de tokens de 248.320 (padded) y FFN con dimensión intermedia 17.408. La arquitectura es híbrida: 16 bloques que repiten el patrón de tres capas Gated DeltaNet (atención lineal, con 48 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de una capa Gated Attention (24 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de dimensión 64). Este diseño reduce el coste cuadrático de la atención en secuencias largas y permite sostener el contexto de 262.144 tokens.

El modelo ha pasado por preentrenamiento y postentrenamiento; la información disponible no detalla el número exacto de tokens de entrenamiento ni la composición del dataset. Incluye MTP (multi-token prediction) entrenado con múltiples pasos, lo que habilita decodificación especulativa (activando `mtp_enabled = true` en oMLX >= 0.8.6rc1). La cuantización de Xylolabs compara los pesos contra el modelo BF16 con `step=1024` y mide fidelidad sobre WikiText-2, conversación y un conjunto held-out.

## Capacidades
- Generación de texto conversacional y de propósito general.
- Programación agéntica: el modelo base destaca en flujos de frontend y razonamiento a nivel de repositorio.
- Modo de razonamiento con «thinking preservation»: opción para conservar el contexto de razonamiento de mensajes previos en desarrollo iterativo (mediante etiquetas think).
- Contexto largo real de hasta 262.144 tokens, extensible a ~1M.
- Decodificación especulativa mediante MTP, compatible con oMLX.
- Capacidad de visión en el modelo base original; esta cuantización es text-only.
- Capacidades multilingües y tool calling / function calling: no detalladas en la información proporcionada.

## Casos de uso
- Asistente de programación en local sobre macOS: la cuantización 6-bit ocupa 22,4 GB y se ejecuta en mlx-lm, adecuada para Apple Silicon con 32–64 GB de memoria unificada, con buen soporte de tareas de código y repositorio.
- Análisis de repositorios completos: el contexto de 262.144 tokens permite cargar ficheros y documentación extensa en un solo prompt para revisor de código o generación de documentación técnica.
- Desarrollo agéntico iterativo: la opción de «thinking preservation» y el soporte de MTP reducen el coste de bucles multi-turno en los que el modelo mantiene razonamiento entre llamadas.
- Generación de frontend: el modelo base se orienta explícitamente a flujos de trabajo de frontend, útil para prototipado de interfaces a partir de descripciones.
- Investigación y evaluación en local: cuantización 6-bit con fidelidad del 97,56 % top-1 sobre WikiText-2, apta para experimentos reproducibles en máquina personal sin GPU NVIDIA.
- Servidor privado con oMLX: despligue con `omlx serve` y MTP habilitado para entornos con requisitos de privacidad, sin salida a la nube.
- Procesamiento de documentos largos: resumen o extracción sobre textos de cientos de miles de tokens aprovechando el contexto nativo.

## Benchmarks y rendimiento
Resultados de fidelidad de la cuantización respecto a Qwen3.6-27B BF16 (`step=1024`):

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| **Xylolabs MLX 6-bit** | 22,357 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| Xylolabs MLX 3-bit | 13,901 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

Benchmarks estándar (MMLU, HumanEval, GSM8K y similares) del modelo base Qwen3.6-27B: no disponibles en la información proporcionada. La model card del modelo base referencia una comparativa de puntuaciones en qwen.ai/blog?id=qwen3.6-27b frente a Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B, Claude 4.5 Opus y Qwen3.6-35B-A3B, pero los valores numéricos no aparecen en la información disponible.

## Requisitos de hardware
- Memoria: el repositorio cuantizado ocupa 22,357 GB; en ejecución se requiere margen adicional para contexto y KV cache, por lo que se recomienda al menos 32 GB de memoria unificada.
- Plataforma: MLX está optimizado para Apple Silicon (series M); no es un formato pensado para GPU NVIDIA ni para llama.cpp.
- Equipos recomendados: Mac con 32–64 GB de memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max).
- Cabe en GPU consumer de Apple; el formato safetensors-MLX no es directamente compatible con GPU NVIDIA ni con GGUF/Ollama.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.server`) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Formato / Disponibilidad |
|---|---|---|---|---|
| Qwen3.6-27B-MLX-6bit (Xylolabs) | 27B | 262.144 (extensible ~1M) | Apache 2.0 | MLX safetensors, librería mlx |
| Qwen3.6-27B-MLX-8bit (Xylolabs) | 27B | 262.144 (extensible ~1M) | Apache 2.0 | MLX safetensors, 29,08 GB |
| Qwen3.6-27B-MLX-4bit (Xylolabs) | 27B | 262.144 (extensible ~1M) | Apache 2.0 | MLX safetensors, 16,00 GB |
| Qwen/Qwen3.6-27B (base) | 27B | 262.144 (extensible ~1M) | Apache 2.0 | Transformers BF16 |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible |

La comparativa interna de Xylolabs muestra que 6-bit es el punto de equilibrio entre tamaño y fidelidad: 7/7 en answer check como 8-bit, frente a 6/7 de la variante 3-bit, con un KL uniformemente bajo a lo largo de WikiText-2, chat y held-out.

## Limitaciones y advertencias
- Cuantización adversa a la precisión: la variante 6-bit pierde respecto a BF16 (KL de 0,005205 en WikiText-2, top-1 97,56 %). Para tareas sensibles a errores puede ser preferible 8-bit.
- Es text-only en esta versión: aunque el modelo base tiene codificador de visión, esta cuantización no incluye visión.
- Riesgo de alucinación: no se han publicado métricas de calibración ni de tasas de alucinación.
- Idiomas soportados y capacidades multilingües: no disponibles.
- Restricción de plataforma: el formato MLX no es portable a GPU NVIDIA ni a otros runtimes sin reconversión.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la licencia y las atribuciones correspondientes.
- Sin resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la comparativa frente a modelos similares es limitada.
- Advertencia del autor sobre el recuento de parámetros y relación con tamaño de pesos: no inferir VRAM del número de parámetros sin tener en cuenta la cuantización real.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-27b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog del modelo base Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks de la cuantización: BENCHMARKS.md (referenciado en la model card del repositorio)
