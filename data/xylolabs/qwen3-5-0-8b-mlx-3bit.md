# Xylolabs/Qwen3.5-0.8B-MLX-3bit

## Resumen
Xylolabs/Qwen3.5-0.8B-MLX-3bit es una cuantización a 3 bits en formato MLX de Qwen/Qwen3.5-0.8B, publicada por Xylolabs para ejecutar el modelo en hardware Apple (Apple Silicon) a través de mlx-lm y oMLX. El modelo base es un modelo causal multimodal (image-text-to-text) de 0,8B parámetros con arquitectura híbrida que combina Gated Delta Networks (atención lineal) con atención con compuertas y FFN, y una torre de visión separada que se conserva en BF16 en esta cuantización.

La relevancia de esta ficha es práctica: ofrece una variante de muy bajo peso (0,555 GB) pensada para entornos con memoria limitada, con datos públicos de degradación respecto a BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2, chat y prosa retenida. El contexto nativo del modelo base es de 262.144 tokens, lo que lo sitúa como una opción ligera para prototipado, fine-tuning específico e investigación, tal como indica la model card del modelo base.

La cuantización incluye soporte de decodificación especulativa MTP mediante un drafter de 8 bits (`model-mtp.safetensors`), añadido el 2026-12-20, y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo causal con codificador de visión; híbrido Gated DeltaNet (atención lineal) + Gated Attention + FFN; MTP entrenado con multi-steps |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no se indica configuración MoE para esta variante de 0,8B) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 3 bits (pesos MLX), torre de visión en BF16; drafter MTP en 8 bits |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base; lista concreta no disponible en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 0,6 GB de tamaño de repositorio |
| Hidden dimension | 1024 |
| Capas | 24 (layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))) |
| Token embedding | 248.320 (padded), atado a la salida LM |
| FFN intermedio | 3584 |
| Cabezas Gated DeltaNet | 16 para V y 16 para QK, dimensión 128 |
| Cabezas Gated Attention | 8 para Q y 2 para KV, dimensión 256, RoPE 64 |
| Librería | mlx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-0.8B es un modelo de lenguaje causal con codificador de visión entrenado en dos fases (pre-entrenamiento y post-entrenamiento). La arquitectura combina bloques de Gated DeltaNet (atención lineal con 16 cabezas para V y QK, dimensión 128) con bloques de Gated Attention convencional (8 cabezas Q, 2 KV, dimensión 256, RoPE de 64), intercalados con FFN de dimensión intermedia 3584 en un layout de 24 capas. El modelo base emplea fusión temprana multimodal sobre tokens de imagen y texto, y ha sido entrenado con MTP (multi-token prediction) en varios pasos.

La model card del modelo base menciona un entrenamiento de RL a escala en entornos con millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo de texto. No se especifican el número exacto de tokens de entrenamiento, la composición del dataset ni la presencia concreta de RLHF/DPO. Esta variante de Xylolabs es una cuantización post-entrenamiento a 3 bits en MLX: los pesos del modelo de lenguaje se cuantizan a 3 bits, la torre de visión se mantiene en BF16 y se añade un drafter MTP de 8 bits para decodificación especulativa.

## Capacidades
- Generación de texto multimodal: el pipeline image-text-to-text indica soporte de entrada conjunta de imagen y texto.
- Razonamiento, código, agentes y comprensión visual según las mejoras declaradas para Qwen3.5 en la model card del modelo base.
- Soporte multilingüe amplio (hasta 201 idiomas y dialectos declarados para el modelo base).
- Decodificación especulativa MTP mediante el archivo `model-mtp.safetensors`, activable con `mtp_enabled = true` en oMLX >= 0.8.6rc1.
- No se detalla en la información disponible si esta variante conserva soporte de tool calling/function calling ni etiquetas think; dichos detalles corresponden al modelo base y no se confirman aquí.

## Casos de uso
- Prototipado rápido en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` para probar prompts y flujos multimodales sin necesidad de GPU dedicada, gracias a un peso de 0,555 GB.
- Investigación de cuantización: emplear esta variante como referencia para medir degradación a 3 bits frente a las variantes 4, 6 y 8 bits de Xylolabs con las métricas KL y top-1 publicadas.
- Asistentes conversacionales locales de bajo consumo: integrar el modelo en aplicaciones de escritorio en macOS mediante mlx-lm, con presupuesto de memoria muy reducido.
- Tareas de visión-ligera en local: al conservar la torre de visión en BF16, permite describir imágenes o responder preguntas sobre ellas en entornos con recursos limitados, siempre que la degradación a 3 bits sea aceptable.
- Fine-tuning específico de tarea: el modelo base está orientado a fine-tuning de tareas concretas; esta cuantización sirve para evaluar el comportamiento antes de invertir en entrenamiento completo.
- Evaluación de decodificación especulativa: usar el drafter MTP de 8 bits en oMLX para medir latencia y throughput en comparación con decodificación estándar.
- Despliegue en pipelines de CI para pruebas de regresión de calidad de cuantizaciones: comparar KL/top-1 frente a las cifras de referencia publicadas.

## Benchmarks y rendimiento

Datos de precisión de la cuantización (referencia PyTorch BF16 sobre WikiText-2, chat y prosa retenida; 80/37/40 secuencias de 512 tokens):

| Cuantización | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0.555 | 0.253661 | 72.81% | 0.315798 | 72.73% | 0.308041 | 71.06% |
| Xylolabs MLX 4-bit | 0.649 | 0.063234 | 84.86% | 0.082466 | 84.34% | 0.076741 | 84.17% |
| Xylolabs MLX 6-bit | 0.837 | 0.004391 | 96.00% | 0.005776 | 95.62% | 0.005256 | 95.62% |
| Xylolabs MLX 8-bit | 1.025 | 0.001132 | 97.99% | 0.001239 | 98.09% | 0.001217 | 97.89% |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada. La model card del modelo base menciona una tabla de benchmarks de lenguaje, pero los valores no están incluidos en la información proporcionada.

## Requisitos de hardware
- VRAM/RAM unificada estimada: aproximadamente 0,555 GB para los pesos de esta cuantización de 3 bits, más el drafter MTP de 8 bits y las cachés de atención/estado; la model card no proporciona una cifra total de memoria.
- GPU recomendadas: hardware Apple Silicon (serie M) por el uso de MLX; no se indica soporte para CUDA en esta variante.
- Cabe en equipos de consumo con Apple Silicon (Mac con memoria unificada) sin problemas de espacio; el modelo base de 0,8B es de escala muy reducida.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para decodificación especulativa. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para esta cuantización MLX; el modelo base sí es compatible con Transformers, vLLM, SGLang y KTransformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-0.8B-MLX-3bit | 0,8B (base) | 262.144 | 0.555 GB | Apache 2.0 | MLX (Apple Silicon) |
| Xylolabs/Qwen3.5-0.8B-MLX-4bit | 0,8B (base) | 262.144 | 0.649 GB | Apache 2.0 | MLX |
| Xylolabs/Qwen3.5-0.8B-MLX-8bit | 0,8B (base) | 262.144 | 1.025 GB | Apache 2.0 | MLX |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | 262.144 | no disponible | Apache 2.0 | Transformers, vLLM, SGLang, KTransformers |

La variante 3-bit ofrece el menor tamaño (0,555 GB) a costa de una degradación notable de precisión (top-1 de 71-73% frente a 97-98% en 8 bits). No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias
- La cuantización a 3 bits degrada significativamente la fidelidad respecto a BF16: la divergencia KL sube a ~0,25-0,32 y el acuerdo top-1 baja a ~71-73%, por lo que no es adecuada para tareas sensibles a precisión sin validación previa.
- La model card la describe explícitamente como orientada a memoria limitada ("below 4.5 bits per weight: for memory-limited use").
- El modelo base está pensado para prototipado, fine-tuning de tareas y desarrollo/investigación, no para uso en producción de alta exigencia.
- No se detallan sesgos conocidos ni tasas de alucinación en la información disponible; al ser un modelo de 0,8B cabe esperar capacidad limitada de razonamiento complejo y mayor riesgo de alucinación respecto a modelos de mayor escala.
- La lista completa de idiomas soportados en esta variante no está disponible; la cifra de 201 idiomas corresponde al modelo base.
- Compatibilidad de ejecución restringida a MLX (Apple Silicon); no se garantiza funcionamiento en CUDA en este repositorio.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones de la licencia (incluido el aviso de licencia y la atribución correspondiente).

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variantes Xylolabs: https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-4bit · https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-6bit · https://huggingface.co/Xylolabs/Qwen3.5-0.8B-MLX-8bit
- Guía Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.5-0.8b-mlx-3bit/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks (en el repositorio): ./BENCHMARKS.md
