# Xylolabs/Qwen3.6-27B-MLX-3bit

## Resumen
Xylolabs/Qwen3.6-27B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen3.6-27B, creada por Xylolabs mediante GPTQ con observación de activaciones (OBS/GPTQ) y `group_size=64`, lo que da 3,99 bits efectivos por peso y un tamaño total de 13,901 GB. El objetivo es ofrecer una variante de bajo consumo de memoria del modelo base para entornos con VRAM o memoria unificada limitada, especialmente en Apple Silicon, donde MLX es el runtime nativo.

El modelo base Qwen3.6-27B, desarrollado por Qwen (Alibaba), es un transformer causal de 27.000 millones de parámetros con 64 capas y un diseño híbrido que combina Gated DeltaNet (atención lineal) con Gated Attention, además de un codificador de visión en el modelo original. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000, y se orienta a tareas de programación agéntica y razonamiento a nivel de repositorio.

La relevancia de esta ficha concreta reside en que permite ejecutar un modelo de 27B con menos de 14 GB de pesos, a cambio de una degradación medible de precisión (KL de 0,081 en WikiText-2 frente a 0,029 de la variante de 4 bits). El propio autor recomienda la versión de 4 bits (15,995 GB) cuando la memoria lo permita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); 64 capas |
| Parametros totales | 27B (modelo base Qwen3.6-27B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | 3-bit MLX cuantizado con OBS/GPTQ, `group_size=64`, 3,99 bits efectivos; layout mixto: embeddings y lm_head en 8-bit affine, `v_proj` y `in_proj_{a,b}` de atención lineal en 6-bit affine, resto de proyecciones de atención y MLP en 3-bit affine, normas en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards: `model-00001-of-00003.safetensors`, `model-00002-of-00003.safetensors`, `model-00003-of-00003.safetensors`), librería MLX |
| Tamaño del repo | 13,9 GB |
| Librería | mlx / mlx-lm |
| Modelo base | Qwen/Qwen3.6-27B (revisión `1cda14dd71a3`) |
| Modalidad | Solo texto (los pesos cuantizados son text-only; el modelo base incluye codificador de visión) |

## Arquitectura y entrenamiento
El modelo base Qwen3.6-27B emplea un diseño híbrido de 64 capas con dimensión oculta de 5120 y vocabulario de 248.320 tokens (padded). Cada bloque de 4 capas combina tres capas de Gated DeltaNet (atención lineal con 48 cabezas para V y 16 para QK, dimensión de cabeza 128) seguidas de una capa de Gated Attention (24 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE con dimensión 64). El FFN tiene dimensión intermedia de 17.408. Incluye Multi-Token Prediction (MTP) entrenado con múltiples pasos, lo que habilita decodificación especulativa.

El modelo base pasa por pre-entrenamiento y post-entrenamiento, aunque la información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización de Xylolabs se aplica sobre el checkpoint BF16 con OBS/GPTQ a `group_size=64`, manteniendo en mayor precisión (6-bit y 8-bit) las proyecciones más sensibles (embeddings, lm_head y proyecciones de atención lineal y `v_proj`), mientras que el resto de proyecciones de atención y MLP se cuantizan a 3 bits.

## Capacidades
- Generación de texto y razonamiento conversacional en modo chat.
- Programación agéntica: el modelo base destaca en flujos de frontend y razonamiento a nivel de repositorio.
- Preservación de pensamiento (thinking preservation): opción del modelo base para retener contexto de razonamiento de mensajes históricos, con etiquetas think.
- Multi-Token Prediction (MTP): soporte de decodificación especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`.
- Contexto largo: 262.144 tokens nativos, extensible hasta 1.010.000.
- Capacidades multimodales (visión): presentes en el modelo base, pero los pesos cuantizados de esta ficha son solo texto.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta ficha.
- Idiomas: no disponible.

## Casos de uso
- Ejecución local en Apple Silicon con memoria unificada limitada: con 13,9 GB de pesos, el modelo cabe en equipos con 24-32 GB de memoria unificada, permitiendo inferencia local de un modelo de 27B sin depender de la nube.
- Asistente de programación en IDE con contexto de repositorio: el contexto de 262.144 tokens permite cargar múltiples ficheros y el historial de la conversación, y el modelo base está optimizado para razonamiento a nivel de repositorio.
- Desarrollo iterativo con preservación de razonamiento: la opción de retener contexto de pensamiento entre mensajes reduce el coste de repetir el razonamiento en ciclos de depuración.
- Prototipado y evaluación de cuantizaciones: útil para comparar el impacto de 3 bits frente a 4 bits (KL de 0,081 frente a 0,029 en WikiText-2) en tareas reales antes de decidir el despliegue.
- Procesamiento de documentos largos en local: la ventana extensible hasta 1.010.000 tokens permite resumir o consultar corpus extensos sin trocear en exceso.
- Decodificación especulativa con MTP en oMLX: en entornos con `oMLX >= 0.8.6rc1` se puede activar MTP para reducir la latencia de generación en tareas interactivas.
- Despliegue en portátiles para investigación: permite experimentar con un modelo de 27B en equipos sin GPU dedicada, siempre que la memoria unificada sea suficiente.

## Benchmarks y rendimiento
Datos de precisión de la cuantización frente a la referencia BF16 de Qwen/Qwen3.6-27B (`step=1024`):

| Cuantización | Tamaño (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 29,080 | 0,002949 | 98,00 | no disponible | no disponible | 0,001016 | 98,56 | 7/7 |
| Xylolabs MLX 6-bit | 22,357 | 0,005205 | 97,56 | 0,002666 | 98,25 | 0,003258 | 98,03 | 7/7 |
| Xylolabs MLX 4-bit | 15,995 | 0,028544 | 93,56 | no disponible | no disponible | 0,036375 | 94,11 | 7/7 |
| Xylolabs MLX 3-bit (esta ficha) | 13,901 | 0,081288 | 88,78 | 0,115968 | 88,80 | 0,114786 | 88,72 | 6/7 |

La model card del modelo base menciona resultados de benchmarks de lenguaje y programación en una imagen y una tabla, pero los valores numéricos completos no están disponibles en la información proporcionada. No se han publicado en esta ficha resultados de MMLU, HumanEval o GSM8K con cifras verificables.

## Requisitos de hardware
- VRAM/memoria para inferencia: los pesos ocupan 13,901 GB; con overhead de runtime MLX y caché KV para contexto largo, se recomienda al menos 20-24 GB de memoria unificada o VRAM.
- GPU recomendadas: Apple Silicon con memoria unificada (M-series Pro/Max/Ultra); en el ecosistema MLX es el entorno objetivo. No está pensado para CUDA, ya que el formato es MLX.
- Cabe en consumer GPU: en el sentido estricto de GPU NVIDIA consumer, no es directamente ejecutable por el formato MLX; en Apple Silicon de gama alta (M2/M3/M4 Pro con 24 GB o más) sí cabe.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con `omlx serve --model-dir ./models`. No compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modelo base incluye MTP para decodificación especulativa, que puede mejorar la latencia en oMLX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión (WikiText-2 KL / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-MLX-3bit | 27B (3-bit, 13,9 GB) | 262.144 (ext. 1.010.000) | 0,081288 / 88,78 % | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs/Qwen3.6-27B-MLX-4bit | 27B (4-bit, 15,995 GB) | 262.144 (ext. 1.010.000) | 0,028544 / 93,56 % | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.6-27B (BF16) | 27B (BF16) | 262.144 (ext. 1.010.000) | referencia | Apache 2.0 | Hugging Face, Transformers/vLLM/SGLang |
| Qwen3.5-27B | 27B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa principal es con la variante de 4 bits del mismo autor: gana 2,1 GB de tamaño a cambio de una pérdida notable de fidelidad (top-1 de 88,78 % frente a 93,56 % en WikiText-2, y 6/7 frente a 7/7 en el answer check). El modelo base BF16 es la referencia de calidad, pero requiere aproximadamente el doble de memoria.

## Limitaciones y advertencias
- Degradación de precisión medible: la cuantización a 3 bits (3,99 bits efectivos) reduce el top-1 de WikiText-2 al 88,78 % y falla 1 de 7 comprobaciones de respuesta; el autor recomienda la variante de 4 bits cuando la memoria lo permita.
- Solo texto: los pesos cuantizados no incluyen el codificador de visión del modelo base, por lo que no hay capacidades multimodales.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación para esta cuantización; la pérdida de fidelidad respecto al BF16 puede agravarlo en tareas de razonamiento largo.
- Idiomas soportados: no disponibles en la información proporcionada; no se puede garantizar cobertura multilingüe concreta.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-27B y sus términos de uso.
- Compatibilidad restringida: el formato MLX solo es ejecutable en el ecosistema MLX (Apple Silicon); no es directamente usable en vLLM, llama.cpp, Ollama o TGI sin conversión.
- Contexto largo con cuantización agresiva: aunque el contexto nativo es de 262.144 tokens, la precisión en ventanas muy largas con 3 bits no está medida en la información disponible.
- Recuento de parámetros sin verificar: la información de Hugging Face advierte de que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat de Qwen: https://chat.qwen.ai
- BENCHMARKS.md (referenciado en la model card, ruta relativa del repo): no disponible como enlace absoluto en la información proporcionada.
