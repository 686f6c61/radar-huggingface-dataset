# Xylolabs/Qwen3.5-0.8B-MLX-3bit

## Resumen

Qwen3.5-0.8B-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen/Qwen3.5-0.8B, realizada por Xylolabs mediante técnicas de cuantización OBS/GPTQ. El modelo base es un modelo causal de lenguaje con codificador de visión desarrollado por Qwen (Alibaba), con 0,8 mil millones de parámetros, arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Gated Attention y capas FFN, y soporte para 201 idiomas y dialectos.

Esta variante cuantizada reduce el peso a aproximadamente 0,531 GB (por debajo de 4,5 bits por peso), lo que la hace adecuada para entornos con memoria limitada, como Mac con Apple Silicon mediante el framework MLX. La cuantización afecta únicamente a los tensores del modelo de lenguaje (embeddings, atención y MLP), mientras que el vision tower (153 tensores, 201 MB) y las normas se conservan en BF16/FP32 sin pérdida.

Su relevancia radica en que permite ejecutar un modelo multimodal con capacidades de razonamiento, código y visión en hardware de consumo con recursos muy reducidos, manteniendo una calidad razonable (72-73% de top-1 en WikiText-2 y chat) a cambio de una degradación notable frente a las versiones de 4, 6 y 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention + FFN |
| Parametros totales | 0.8B (modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine, group_size=64 (OBS/GPTQ); vision tower, normas y parámetros de Gated DeltaNet en BF16/FP32 |
| Idiomas soportados | 201 idiomas y dialectos (según model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-0.8B emplea una arquitectura híbrida con 24 capas y dimensión oculta de 1024. El layout se organiza en 6 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). Gated DeltaNet utiliza 16 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention emplea 8 cabezas para Q y 2 para KV con dimensión de cabeza 256. El embedding de tokens tiene 248320 entradas (con padding).

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento con fusión temprana multimodal (early fusion) y escalado de RL en entornos multi-agente. No se dispone de datos concretos sobre número de tokens de entrenamiento ni composición del dataset en la información proporcionada.

La cuantización de Xylolabs aplica 3 bits affine con group_size=64 mediante OBS/GPTQ a `embed_tokens` (tied a `lm_head`), a las proyecciones de atención (`self_attn.*` y `linear_attn.*`) y a las proyecciones MLP (`gate_proj`, `up_proj`, `down_proj`). Se preservan en precisión completa el vision tower (153 tensores), las normas y los parámetros `A_log`, `dt_bias` y `conv1d` de Gated DeltaNet.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento, código y matemáticas (capacidades heredadas del modelo base Qwen3.5).
- Comprensión visual: el vision tower se conserva en BF16, por lo que el modelo mantiene capacidades multimodales.
- Soporte multilingüe amplio (201 idiomas y dialectos según el modelo base).
- Capacidades de agentes y razonamiento multi-paso (según las características del modelo base).
- Tool calling / function calling: no se especifica explícitamente en la información disponible, pero el modelo base está orientado a agentes.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información proporcionada.

## Casos de uso

- Prototipado en Mac con Apple Silicon: el modelo cabe en 0,531 GB y se ejecuta con `mlx_lm.generate`, lo que permite probar un modelo multimodal en portátiles con memoria unificada limitada sin necesidad de GPU dedicada.
- Investigación y experimentación con modelos cuantizados: útil para estudiar el impacto de la cuantización de 3 bits frente a 4, 6 y 8 bits en métricas de divergencia KL y acuerdo top-1.
- Fine-tuning específico de tareas: al ser un modelo de 0,8B, es viable ajustarlo en hardware de consumo para tareas concretas de clasificación, extracción o generación.
- Aplicaciones de visión en local: el vision tower en BF16 permite tareas de descripción de imágenes o VQA en entornos sin conexión y con recursos reducidos.
- Generación de texto multilingüe en dispositivos: cobertura de 201 idiomas para aplicaciones de traducción o asistencia en local.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL y top-1 frente a la referencia BF16, lo que facilita decisiones de compromiso calidad/memoria.

## Benchmarks y rendimiento

Métricas de cuantización medidas contra la referencia PyTorch BF16 en WikiText-2 (80x512), chat en texto plano (37x512) y prosa reservada (40x512), con decodificación greedy en `mlx-lm`:

| Cuantización | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0.531 | 0.253661 | 72.81% | 0.315798 | 72.73% | 0.308041 | 71.06% | 5/7 |
| Xylolabs MLX 4-bit | 0.625 | 0.063224 | 84.99% | 0.072679 | 85.91% | 0.076980 | 84.23% | 5/7 |
| Xylolabs MLX 6-bit | 0.813 | 0.004380 | 95.99% | 0.005243 | 96.23% | 0.005338 | 95.71% | 5/7 |
| Xylolabs MLX 8-bit | 1.001 | 0.001146 | 97.89% | 0.001129 | 98.24% | 0.001219 | 97.89% | 5/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,53 GB para los pesos en 3 bits; el vision tower en BF16 añade unos 201 MB, por lo que el total de pesos ronda los 0,73 GB. A esto hay que sumar la memoria de activaciones y KV cache, no cuantificada en la información disponible.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con memoria unificada, dado que el formato es MLX y requiere el framework de Apple.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; en GPUs NVIDIA/AMD no es directamente ejecutable sin conversión previa desde MLX.
- Opciones de despliegue: `mlx_lm.generate` (comando indicado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Tamaño | Notas |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3.5-0.8B-MLX-3bit | 0.8B | no disponible | apache-2.0 | MLX safetensors | 0.531 GB | Top-1 72.81% en WikiText-2 |
| Xylolabs Qwen3.5-0.8B-MLX-4bit | 0.8B | no disponible | apache-2.0 | MLX safetensors | 0.625 GB | Top-1 84.99% en WikiText-2 |
| Xylolabs Qwen3.5-0.8B-MLX-6bit | 0.8B | no disponible | apache-2.0 | MLX safetensors | 0.813 GB | Top-1 95.99% en WikiText-2 |
| Xylolabs Qwen3.5-0.8B-MLX-8bit | 0.8B | no disponible | apache-2.0 | MLX safetensors | 1.001 GB | Top-1 97.89% en WikiText-2 |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 3 bits provoca una degradación significativa de la calidad: el acuerdo top-1 cae al 72,81% en WikiText-2 y al 72,73% en chat, frente al 84,99% y 85,91% de la versión de 4 bits. No es recomendable para tareas que requieran alta fidelidad.
- El modelo está pensado para uso con memoria limitada; para aplicaciones en producción se recomienda evaluar las versiones de 4, 6 u 8 bits.
- El formato MLX limita su ejecución a hardware Apple Silicon; no es directamente compatible con vLLM, llama.cpp ni GPUs NVIDIA sin conversión.
- El modelo base está orientado a prototipado, fine-tuning específico e investigación, no a despliegues de producción a gran escala.
- Riesgo de alucinación inherente a modelos de 0,8B, probablemente acentuado por la cuantización agresiva.
- No se dispone de información sobre sesgos conocidos ni sobre restricciones adicionales de licencia más allá de Apache 2.0.
- La longitud de contexto no está documentada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Versión 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit
- Versión 6-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit
- Versión 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
