# Xylolabs/Qwen3.6-35B-A3B-MLX-3bit

## Resumen

Qwen3.6-35B-A3B-MLX-3bit es una cuantización en 3 bits del modelo Qwen/Qwen3.6-35B-A3B, publicada por Xylolabs en diciembre de 2026. Se distribuye en formato MLX (safetensors) para ejecución en hardware Apple Silicon mediante `mlx-lm` y `oMLX`, y está pensada para escenarios con memoria limitada: el repositorio ocupa 17,5 GB frente a los 21,6 GB de la variante de 4 bits.

El modelo base es un transformer híbrido con mezcla de expertos (MoE) de Qwen: 35.000 millones de parámetros totales con 3.000 millones activos, 40 capas y 256 expertos (8 enrutados más 1 compartido por token). Combina capas de atención lineal Gated DeltaNet con capas de atención con compuerta, y soporta una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La cuantización no es uniforme: emplea una mapa de precisión por grupos de capas (8 bits en embeddings y cabeza de salida, 6 bits en atención, GDN y expertos compartidos, 3 bits en los expertos enrutados, y bfloat16 en normas y puertas del router), con una media efectiva de 3,82 bits por peso y calibración mediante OBS, GPTQ y reconstrucción por bloques con `group_size=64`. Es relevante ahora porque permite ejecutar un MoE de 35B en equipos con memoria restringida manteniendo una fidelidad del 90-93 % en top-1 frente a BF16 según las métricas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con MoE (Gated DeltaNet + Gated Attention), codificador de visión en el modelo base |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token, sobre 256 expertos) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit MLX con mapa de precisión mixto: 8-bit affine (g64) en embeddings y lm_head, 6-bit affine (g64) en atención, GDN, expertos compartidos y proyecciones sensibles, 3-bit affine (g64, OBS MoE en 2 pasadas) en expertos enrutados; bfloat16 en normas y puertas del router. Media efectiva: 3,82 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4 shards (`model-00001-of-00004.safetensors` a `model-00004-of-00004.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer causal con mezcla de expertos y dimensión oculta 2048. Su disposición de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Gated Attention → MoE)): 40 capas en total que alternan atención lineal Gated DeltaNet (32 cabezas para V y 16 para QK, dimensión de cabeza 128) con atención con compuerta (16 cabezas para Q, 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64). El bloque MoE contiene 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incluye entrenamiento multi-step de MTP (multi-token prediction) y un codificador de visión en el modelo base, aunque esta cuantización se etiqueta como text-only.

El proceso de cuantización combina observación de segundos momentos (OBS), GPTQ y reconstrucción por bloques con `group_size=64`, aplicando 2 pasadas de OBS sobre los expertos enrutados del MoE. El modelo base pasó por pre-entrenamiento y post-entrenamiento; el autor no detalla en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF o DPO. Qwen destaca para este modelo mejoras en coding agéntico y una opción de "thinking preservation" que retiene el contexto de razonamiento de mensajes históricos.

## Capacidades

- Generación de texto conversacional en chat multi-turno.
- Razonamiento y coding agéntico, con soporte para flujos de frontend y razonamiento a nivel de repositorio según Qwen.
- Preservación de contexto de razonamiento ("thinking preservation") entre mensajes históricos, pensada para desarrollo iterativo.
- Decodificación especulativa MTP en `oMLX >= 0.8.6rc1` (activando `mtp_enabled = true`).
- Contexto largo: 262.144 tokens nativos, extensible hasta 1.010.000 tokens.
- Codificador de visión presente en el modelo base; esta cuantización se publica como text-only.
- Capacidades multilingües: no detalladas en la información disponible.
- Soporte de tool calling y function calling: no detallado en la información disponible para esta cuantización.

## Casos de uso

- Desarrollo asistido por IA en Mac con memoria restringida: la cuantización a 3 bits (17,5 GB) permite cargar un MoE de 35B en equipos Apple Silicon con 24-32 GB de memoria unificada usando `mlx-lm`, manteniendo la estructura MoE de bajo coste por token (3B activos).
- Análisis de repositorios de código con contexto largo: con 262.144 tokens nativos (y extensión hasta 1M), el modelo puede recibir árboles de proyecto completos, múltiples archivos y diffs en una sola ventana para tareas de revisión o refactorización.
- Chat conversacional de múltiples turnos: la preservación de contexto de razonamiento y el soporte de conversación permiten mantener el hilo de decisiones en sesiones iterativas sin repetir instrucciones.
- Prototipado local en portátiles: al ser pesos MLX de 17,5 GB con `mlx-lm`, un desarrollador puede ejecutar el modelo sin servidor dedicado y luego migrar a 4 bits (21,6 GB) o redirigir a vLLM/SGLang con los pesos oficiales del modelo base si necesita más calidad.
- Evaluación comparativa de cuantizaciones: el autor publica métricas KL y top-1 frente a BF16 para 8, 6, 4 y 3 bits, lo que permite medir el coste de calidad al reducir memoria (90,91 % top-1 en WikiText-2 para 3 bits frente a 94,53 % en 4 bits).
- Uso offline en entornos locales: la licencia Apache 2.0 y el formato safetensors permiten integración en pipelines internos sin dependencia de API externa, siempre que el hardware de destino sea Apple Silicon.
- Generación de código y documentos con decodificación especulativa: mediante MTP en oMLX se puede reducir la latencia de generación en tareas de autocompletado o generación de documentación técnica.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización (medidas en NVIDIA H200 con `mlx-lm` frente a BF16), no benchmarks de tareas estándar:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 37,734 | 0,004650 | 97,48 | 0,005061 | 98,30 | 0,006632 | 97,31 | 6/7 |
| Xylolabs MLX 6-bit | 29,700 | 0,005390 | 97,17 | 0,005816 | 98,02 | 0,008581 | 96,85 | 6/7 |
| Xylolabs MLX 4-bit | 21,627 | 0,018223 | 94,53 | 0,019602 | 96,07 | 0,033360 | 94,16 | 6/7 |
| Xylolabs MLX 3-bit | 17,435 | 0,049861 | 90,91 | 0,049752 | 93,47 | 0,094646 | 90,19 | 7/7 |

La model card del modelo base menciona resultados de benchmarks en la figura `qwen3.6_35b_a3b_score.png` y una tabla comparativa con Qwen3.5-27B y Gemma4-31B, pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- Tamaño en disco de esta cuantización: 17,5 GB (17,435 GB según la tabla del autor). El propio autor advierte que el recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de pesos.
- Opción de mayor calidad con más memoria: `Xylolabs/Qwen3.6-35B-A3B-MLX-4bit`, con 21,627 GB.
- Formato MLX, orientado a Apple Silicon; el autor reporta las mediciones de precisión en un NVIDIA H200 con `mlx-lm`, pero el despliegue recomendado en la model card es `mlx-lm` y `oMLX`.
- VRAM/memoria recomendada: no disponible de forma explícita; como referencia, el repositorio ocupa 17,5 GB, por lo que se requiere memoria unificada por encima de esa cifra más margen para KV cache y contexto.
- Cabe en GPUs de consumo: no disponible en la información proporcionada para esta cuantización; el modelo base (35B/A3B) puede desplegarse en vLLM, SGLang y KTransformers en formato Hugging Face Transformers.
- Opciones de despliegue: `mlx-lm` (generación directa), `oMLX >= 0.8.6rc1` con decodificación especulativa MTP (`mtp_enabled = true`); para el modelo base sin cuantizar, Hugging Face Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-MLX-3bit (este) | 35B totales / 3B activos | 262.144 (extensible a 1.010.000) | 3-bit MLX, 17,435 GB | Apache 2.0 | Hugging Face, `mlx-lm`, `oMLX` |
| Xylolabs/Qwen3.6-35B-A3B-MLX-4bit | 35B totales / 3B activos | 262.144 (extensible a 1.010.000) | 4-bit MLX, 21,627 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | 262.144 (extensible a 1.010.000) | BF16, Transformers | Apache 2.0 | Hugging Face, vLLM, SGLang, KTransformers |
| Qwen3.5-27B | no disponible | no disponible | no disponible | no disponible | mencionado en la comparativa del modelo base |
| Gemma4-31B | no disponible | no disponible | no disponible | no disponible | mencionado en la comparativa del modelo base |

Los valores de rendimiento comparativo de Qwen3.5-27B y Gemma4-31B no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3 bits degrada la fidelidad: top-1 de 90,91 % en WikiText-2 y 90,19 % en held-out, frente a 97,48 % y 97,31 % en 8 bits; KL de 0,049861 en WikiText-2 frente a 0,004650 en 8 bits. El autor recomienda comparar con la variante de 4 bits cuando haya memoria suficiente.
- Formato MLX: no es directamente compatible con vLLM, SGLang ni llama.cpp; para esos motores debe usarse el modelo base en Transformers.
- El recuento de parámetros no está verificado por el autor y no debe usarse para inferir el tamaño de pesos ni la VRAM necesaria.
- Idiomas soportados: no disponibles en la información proporcionada.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible de forma específica; aplica el riesgo general de los modelos de lenguaje y se agrava por la pérdida de precisión de la cuantización.
- Soporte de tool calling y function calling no documentado para esta cuantización.
- El modelo base incluye codificador de visión, pero esta cuantización se etiqueta como text-only; no se documenta uso multimodal.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución correspondientes.
- La model card del modelo base menciona la etiqueta think y una opción de preservación de razonamiento; el comportamiento exacto con esta cuantización no está documentado.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Blog de Qwen3.6-35B-A3B: https://qwen.ai/blog?id=qwen3.6-35b-a3b
- Qwen Chat: https://chat.qwen.ai
- Repositorio de assets de Xylolabs (referenciado en la model card): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3.6/Figures/qwen3.6_35b_a3b_score.png
- Logo de Qwen3.6: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/logo.png
