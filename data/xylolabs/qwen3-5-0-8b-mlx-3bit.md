# Xylolabs/Qwen3.5-0.8B-MLX-3bit

## Resumen
Xylolabs/Qwen3.5-0.8B-MLX-3bit es una cuantización de 3 bits (formato MLX, peso medio inferior a 4,5 bits) del modelo Qwen/Qwen3.5-0.8B, preparada por Xylolabs para su ejecución en Apple Silicon. El modelo base es un modelo de lenguaje causal de 0,8B de parámetros de Qwen, con arquitectura híbrida que combina Gated DeltaNet (atención lineal) con atención con gates, e incorpora un codificador de visión. El problema que resuelve esta variante es reducir el peso en disco y en memoria hasta unos 0,555 GB para escenarios con poca memoria, manteniendo la mayor fidelidad posible frente a la referencia BF16. Es relevante porque permite ejecutar un modelo multimodal en equipos con recursos moderados, con opciones de decodificación especulativa MTP en oMLX y una licencia Apache 2.0 permisiva. El repositorio tiene 0,6 GB y suma 605 descargas. Los idiomas no se especifican en los metadatos de esta ficha, aunque la familia Qwen3.5 declara cobertura de 201 idiomas y dialectos. No hay resultados de benchmarks estándar publicados en la información disponible.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; capas Gated DeltaNet (atención lineal) y Gated Attention; MTP (multi-token prediction); 24 capas, dimensión oculta 1024, layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), FFN con dimensión intermedia 3584, embeddings 248320 (tied) |
| Parametros totales | 0,8B (modelo base Qwen/Qwen3.5-0.8B); recuento sin verificar |
| Parametros activos | no disponible (no es MoE; el modelo base usa Gated DeltaNet + Gated Attention) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX, menos de 4,5 bits por peso); tensores de visión en BF16 sin pérdidas |
| Idiomas soportados | no disponible en esta ficha; la familia Qwen3.5 declara 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); archivo MTP adicional model-mtp.safetensors (24 MB, BF16 8-bit drafter) |

## Arquitectura y entrenamiento
El modelo base es un modelo de lenguaje causal de 0,8B parámetros con un codificador de visión acoplado. La parte lingüística emplea una arquitectura híbrida: bloques Gated DeltaNet (atención lineal con 16 cabezas para V y 16 para QK, dimensión de cabeza 128) intercalados con bloques de Gated Attention (8 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64). El FFN tiene dimensión intermedia 3584, y los embeddings de token (248320, con padding) están ligados a la salida del LM. El modelo base se entrenó en dos fases (preentrenamiento y postentrenamiento) y, según la información de Qwen, con fusión temprana multimodal y RL escalado a entornos de millones de agentes. Además, dispone de un predictor MTP (multi-token prediction) entrenado. La variante de Xylolabs se ha cuantizado a 3 bits con OBS/GPTQ para MLX; los 153 tensores de visión (vision_tower.*, 201 MB) se conservan en BF16 sin pérdidas, y el embedding ligado usa cuantización de 3 bits. El 20 de diciembre de 2026 se añadió el drafter MTP de 8 bits (model-mtp.safetensors, 24 MB, 29 tensores language_model.mtp.*).

## Capacidades
- Generación de texto y conversación multi-turno.
- Comprensión de imágenes mediante el codificador de visión incluido.
- Razonamiento sobre texto e imagen según las capacidades declaradas para Qwen3.5.
- Generación de código y matemáticas vía el modelo base.
- Decodificación especulativa MTP en oMLX >= 0.8.6rc1 (requiere mtp_enabled = true).
- Capacidades multilingües amplias según la familia Qwen3.5 (201 idiomas y dialectos).
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada.
- Modo de razonamiento extendido ("thinking"): no disponible de forma explícita en la información proporcionada.

## Casos de uso
- Prototipado multimodal en Mac: ejecutar un modelo visión-lenguaje de 0,8B en Apple Silicon con mlx_lm.generate para validar ideas de análisis de imágenes y conversación sin necesidad de GPU dedicada, gracias al peso reducido de 0,555 GB.
- Despliegue local en equipos con poca memoria: usar la variante de 3 bits (menos de 4,5 bits por peso) cuando la memoria unificada es limitada y se necesita cargar el modelo completo junto con otras tareas.
- Fine-tuning específico de tarea: al ser una base de 0,8B con licencia Apache 2.0, sirve como punto de partida para ajuste supervisado o destilación en tareas concretas.
- Investigación sobre cuantización: comparar el impacto de 3, 4, 6 y 8 bits (KL en WikiText-2 y chat) dentro de una misma familia de cuantizaciones de Xylolabs.
- Generación de texto en chat: uso conversacional con mlx-lm y el prompt de inicio rápido documentado.
- Aceleración con MTP en oMLX: activar la decodificación especulativa con el drafter MTP de 8 bits para reducir la latencia de generación en transmisión de servidor oMLX.
- Evaluación de arquitecturas híbridas: estudiar el comportamiento de Gated DeltaNet + Gated Attention en un modelo de 0,8B como referencia para diseño de modelos eficientes.

## Benchmarks y rendimiento
No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados en la información disponible. Sí se aportan métricas de fidelidad de la cuantización frente a la referencia BF16 (WikiText-2 80x512, chat de texto plano 37x512 y prosa retenida 40x512), con decodificación voraz y verificación de respuestas de 5/7:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0.555 | 0.253661 | 72.81% | 0.315798 | 72.73% | 0.308041 | 71.06% | 5/7 |
| Xylolabs MLX 4-bit | 0.649 | 0.063224 | 84.99% | 0.072679 | 85.91% | 0.076980 | 84.23% | 5/7 |
| Xylolabs MLX 6-bit | 0.837 | 0.004380 | 95.99% | 0.005243 | 96.23% | 0.005338 | 95.71% | 5/7 |
| Xylolabs MLX 8-bit | 1.025 | 0.001146 | 97.89% | 0.001129 | 98.24% | 0.001219 | 97.89% | 5/7 |

## Requisitos de hardware
- VRAM/memoria: ~0,555 GB para los pesos de 3 bits (más 201 MB de tensores de visión en BF16 ya incluidos en el total), más overhead de activaciones y KV cache. No hay cifras oficiales de VRAM total ni de contexto máximo.
- GPU recomendadas: Apple Silicon (MLX); no se han publicado recomendaciones de GPUs NVIDIA para esta variante MLX.
- Cabe en GPU consumer: no disponible para GPUs NVIDIA; está pensada para Apple Silicon con MLX.
- Despliegue: mlx-lm (mlx_lm.generate) y oMLX >= 0.8.6rc1 con servidor (`omlx serve`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponible. El drafter MTP de 8 bits (24 MB) permite decodificación especulativa en oMLX.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento/calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit | 0,8B (base Qwen3.5-0.8B) | no disponible | KL WikiText-2 0.2537; top-1 72.81% | Apache 2.0 | MLX, 0.555 GB |
| Xylolabs MLX 4-bit | 0,8B | no disponible | KL WikiText-2 0.0632; top-1 84.99% | Apache 2.0 | MLX, 0.649 GB |
| Xylolabs MLX 8-bit | 0,8B | no disponible | KL WikiText-2 0.0011; top-1 97.89% | Apache 2.0 | MLX, 1.025 GB |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | referencia BF16 | Apache 2.0 | Hugging Face (Transformers, vLLM, SGLang, KTransformers) |

## Limitaciones y advertencias
- La cuantización de 3 bits degrada de forma apreciable la fidelidad: KL de 0.2537 en WikiText-2 frente a 0.0011 en 8 bits, y top-1 de 72,81% frente a 97,89%.
- Riesgo de alucinación incrementado por el tamaño reducido del modelo base y por la cuantización agresiva.
- No se especifica la longitud de contexto; no asumir ventanas largas sin verificar la configuración del modelo base.
- Las etiquetas de idioma no están definidas en este repositorio; los 201 idiomas proceden de la familia Qwen3.5 y no de una verificación específica de esta variante.
- No se documenta en esta ficha el soporte de tool calling ni el modo de razonamiento extendido; verificar en el modelo base antes de depender de ellos en producción.
- Es una cuantización MLX; no es directamente utilizable en entornos con vLLM, TGI o llama.cpp sin conversión.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los pesos de visión conservados en BF16.
- La información indica que el recuento de parámetros no está verificado; no inferir tamaño de pesos ni VRAM a partir del identificador.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Cuantización 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Cuantización 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Cuantización 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
