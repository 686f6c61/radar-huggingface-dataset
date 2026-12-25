# Xylolabs/Qwen3.6-27B-MLX-6bit

## Resumen

Qwen3.6-27B-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo Qwen3.6-27B de Alibaba Qwen, publicada por Xylolabs para ejecución en Apple Silicon. El modelo base es un transformer híbrido de 27 000 millones de parámetros con 64 capas que alterna bloques de atención lineal (Gated DeltaNet) con bloques de atención con compuerta (Gated Attention), y que incorpora predicción multi-token (MTP) entrenada.

La cuantización se ha realizado con OBS/GPTQ sobre grupos de 64 pesos, con un tamaño efectivo de 6,51 bits por peso y un repositorio de 22,357 GB repartido en cinco ficheros safetensors. Según la model card, conserva el 97,56 % de coincidencia top-1 con la referencia BF16 en WikiText-2 y el 98,03 % en un conjunto de validación reservado, frente al 93,56 % de la versión de 4 bits.

Es relevante ahora porque permite desplegar un modelo de 27B con contexto nativo de 262 144 tokens (extensible hasta 1 010 000) en portátiles Mac con memoria unificada, manteniendo una degradación de precisión baja respecto al checkpoint original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); MTP entrenado multi-step |
| Parametros totales | 27B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262 144 tokens nativos; extensible hasta 1 010 000 |
| Tipos de cuantizacion | 6 bits afín con group_size=64 (6,51 bits/peso efectivos); embed_tokens y lm_head en 8 bits afín (g64); norms en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 ficheros (model-00001-of-00005 a model-00005-of-00005) |

Dimensiones del modelo base: hidden dimension 5120, 248 320 tokens de embedding (con padding), 64 capas, FFN con dimensión intermedia 17 408. Gated DeltaNet: 48 cabezas lineales para V y 16 para QK, dimensión de cabeza 128. Gated Attention: 24 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de dimensión 64.

## Arquitectura y entrenamiento

El modelo base combina atención lineal eficiente (Gated DeltaNet) con atención completa con compuerta en una proporción de 3 bloques lineales por cada bloque de atención completa, lo que reduce el coste de las secuencias largas al tiempo que conserva capacidad de recuperación. Incluye predicción multi-token (MTP), lo que habilita decodificación especulativa en el runtime de MLX (oMLX >= 0.8.6rc1, con `mtp_enabled = true`).

El checkpoint de Xylolabs es una cuantización posterior al entrenamiento, sin reentrenamiento: aplica OBS/GPTQ con group_size=64 a los módulos `linear_attn`, `self_attn` y `mlp` de las 64 capas, deja `embed_tokens` y `lm_head` en 8 bits y mantiene las capas de normalización en bfloat16. El modelo base se distribuye como modelo de lenguaje causal tras preentrenamiento y postentrenamiento; la model card original menciona un codificador de visión en la arquitectura upstream, pero esta versión cuantizada es explícitamente solo de texto. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y otros idiomas no especificados.
- Razonamiento, matemáticas y generación de código.
- Programación agéntica: la model card upstream destaca mejoras en flujos de frontend y razonamiento a nivel de repositorio.
- Preservación del razonamiento histórico: opción para retener contexto de razonamiento de mensajes anteriores y reducir sobrecarga en desarrollo iterativo.
- Decodificación especulativa mediante MTP, disponible en oMLX >= 0.8.6rc1.
- Contexto largo de 262 144 tokens nativos, extensible a ~1M.
- Nota: esta cuantización es solo de texto; no incluye el codificador de visión del modelo upstream.

## Casos de uso

- Asistente de código en local en un Mac: con 22,4 GB de pesos en memoria unificada, un MacBook o Mac Studio con 32 GB o más puede ejecutar generación de código y refactorización sin conexión, usando `mlx-lm` con la CLI `mlx_lm.generate` o el servidor `omlx`.
- Revisión de repositorios completos: el contexto de 262 144 tokens permite cargar múltiples ficheros de un proyecto y hacer preguntas de arquitectura o detectar inconsistencias entre módulos.
- Desarrollo iterativo con razonamiento preservado: la opción de retener el historial de razonamiento evita recalcular el contexto en sesiones largas de depuración o diseño de API.
- Procesamiento de documentos extensos: contratos, informes o transcripciones de más de 200 000 tokens caben en una sola ventana; es útil para resumen y extracción estructurada sin trocear.
- Inferencia privada en local: al ejecutarse en Apple Silicon con MLX, los datos no salen del dispositivo; adecuado para código propietario o datos sensibles.
- Servidor de prototipado en red local: `omlx serve --model-dir` expone el modelo como servicio para herramientas del equipo, con decodificación especulativa MTP para reducir latencia.
- Evaluación comparativa de cuantizaciones: la model card publica métricas KL y top-1 frente a BF16 para 3, 4, 6 y 8 bits, lo que permite escoger el equilibrio precisión/memoria en un pipeline de pruebas.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a `Qwen/Qwen3.6-27B` BF16 (step=1024), publicadas por Xylolabs:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| Xylolabs MLX 6-bit | 22,357 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| Xylolabs MLX 3-bit | 13,901 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

La model card upstream de Qwen3.6-27B incluye una tabla de benchmarks de lenguaje comparando con Qwen3.5-27B, Qwen3.5-397B-A17B, Gemma4-31B y Claude 4.5 Opus, pero los valores concretos no están presentes en la información proporcionada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta cuantización.

## Requisitos de hardware

- VRAM/memoria unificada: 22,357 GB solo para pesos en 6 bits; sumar KV cache y buffers de activación, por lo que se recomienda al menos 24 GB libres y, en la práctica, un Mac con 32 GB de memoria unificada o superior.
- Alternativas de cuantización del mismo modelo: 8 bits (29,080 GB) requiere 36 GB o más; 4 bits (15,995 GB) cabe en Mac de 24 GB; 3 bits (13,901 GB) para equipos con menos memoria, con pérdida notable de precisión (88,78 % top-1 en WikiText-2).
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra) es el objetivo del formato MLX. En GPU NVIDIA no aplica directamente este checkpoint; habría que usar el modelo base en formato Transformers con vLLM, SGLang o KTransformers, o una cuantización GGUF.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate`), `omlx` con servidor `omlx serve` y decodificación especulativa MTP (>= 0.8.6rc1). El modelo upstream es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers, no con este checkpoint MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Fidelidad frente a BF16 |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-6bit | 27B | 262K (extensible a 1M) | MLX safetensors, 6 bits (22,357 GB) | Apache 2.0 | 97,56 % top-1 WikiText-2 |
| Xylolabs/Qwen3.6-27B-MLX-8bit | 27B | 262K (extensible a 1M) | MLX safetensors, 8 bits (29,080 GB) | Apache 2.0 | 98,00 % top-1 WikiText-2 |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B | 262K (extensible a 1M) | MLX safetensors, 4 bits (15,995 GB) | Apache 2.0 | 93,56 % top-1 WikiText-2 |
| Qwen/Qwen3.6-27B (BF16) | 27B | 262K (extensible a 1M) | Transformers safetensors, bfloat16 | Apache 2.0 | referencia |
| Qwen3.5-27B | 27B | no disponible | Transformers | Apache 2.0 (según serie Qwen) | no disponible |

La model card upstream menciona también Qwen3.5-397B-A17B, Gemma4-31B y Claude 4.5 Opus como referencias de comparación, pero sin valores numéricos en la información disponible.

## Limitaciones y advertencias

- Solo texto: el codificador de visión del modelo upstream no está incluido en esta cuantización; no admite entrada de imágenes.
- La cuantización a 6 bits introduce degradación medible: 97,56 % de coincidencia top-1 en WikiText-2 y 98,03 % en held-out, con un KL de 0,005205 frente al BF16. Para tareas sensibles a precisión numérica conviene valorar la versión de 8 bits.
- El modelo es un modelo de lenguaje causal sin filtros específicos documentados en la información disponible; existe riesgo de alucinación y de sesgos heredados de los datos de preentrenamiento.
- Idiomas soportados no documentados en la información disponible; no se garantiza calidad multilingüe.
- Restricción de plataforma: requiere Apple Silicon y MLX; no es directamente utilizable en GPU NVIDIA ni en despliegues vLLM/SGLang sin usar el checkpoint original.
- El repositorio tiene 647 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; conviene evaluar en tareas propias antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y los créditos del modelo base Qwen/Qwen3.6-27B.
- La etiqueta `qwen3_5` aparece en los tags del modelo pese a que el modelo base es Qwen3.6; puede deberse a compatibilidad de arquitectura en MLX, pero no está explicado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Repositorio de Xylolabs (herramientas de cuantización): https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwen.ai
- Fichero BENCHMARKS.md citado en la model card: no disponible como enlace directo en la información proporcionada
