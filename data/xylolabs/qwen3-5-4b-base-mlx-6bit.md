# Xylolabs/Qwen3.5-4B-Base-MLX-6bit

## Resumen
Xylolabs/Qwen3.5-4B-Base-MLX-6bit es una versión cuantizada a 6 bits en formato MLX del modelo base Qwen3.5-4B-Base, desarrollado por el laboratorio Xylolabs a partir de los pesos de Alibaba Qwen. El objetivo es ofrecer un modelo multimodal de 4.000 millones de parámetros ejecutable en hardware Apple Silicon mediante el framework MLX, con una pérdida mínima de precisión respecto al original en BF16 (KL de 0,0027 en WikiText-2).

El modelo original Qwen3.5-4B-Base emplea una arquitectura híbrida causal con encoder de visión, combinando Gated DeltaNet (atención lineal) y atención con compuertas en un diseño de 32 capas y dimensión oculta de 2560, orientado a usos de ajuste fino e investigación más que a interacción directa. Esta versión cuantizada añade un drafter MTP en 8 bits de 140 MB para decodificación especulativa en oMLX 0.8.6rc1 o superior.

Su relevancia radica en la combinación de licencia Apache 2.0, tamaño reducido (3,559 GB), soporte multimodal imagen-texto y compatibilidad con MLX, lo que permite desplegar un modelo Qwen3.5 en equipos de consumo con chips Apple M-series sin necesidad de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention (layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))) |
| Parametros totales | 4B (según model card del modelo base) |
| Parametros activos | no disponible (la model card menciona sparse Mixture-of-Experts en la descripción general de Qwen3.5, pero no detalla parámetros activos para esta variante) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine con group_size=64 (normas y GatedDeltaNet A_log/dt_bias/conv1d en BF16/FP32) |
| Idiomas soportados | no disponibles en esta ficha; la línea Qwen3.5 declara soporte para 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); incluye model-mtp.safetensors de 140 MB en 8 bits |

## Arquitectura y entrenamiento
La arquitectura de Qwen3.5-4B-Base combina capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) intercaladas con capas de Gated Attention clásica, en un patrón repetido 8 veces sobre 32 capas totales. La dimensión oculta es 2560 y el vocabulario de tokens es de 248320 (con padding). El modelo incluye un encoder de visión con fusión temprana de tokens multimodales, lo que le permite procesar entradas imagen-texto. La model card del modelo base menciona entrenamiento en dos fases (pre-training y post-training) con RL escalado a entornos de agentes a gran escala.

La cuantización de Xylolabs emplea un esquema OBS/GPTQ en 6 bits affine (group_size=64) aplicado a embed_tokens, todas las proyecciones de atención y MLP, manteniendo normas y parámetros específicos de GatedDeltaNet en BF16/FP32. Los pesos se convirtieron desde el commit `1001bb4d826a` de Qwen/Qwen3.5-4B-Base. Se distribuye además un drafter MTP en 8 bits (29 tensores `language_model.mtp.*`) para decodificación especulativa en oMLX.

## Capacidades
- Generación de texto y razonamiento en un modelo multimodal con encoder de visión integrado (pipeline image-text-to-text).
- Comprensión de imágenes combinada con texto, gracias a la fusión temprana de tokens multimodales del modelo base.
- Capacidades de ajuste fino: los tokens de control entrenados permiten LoRA/PEFT eficiente con la plantilla de chat oficial sin reentrenar embeddings.
- Soporte de experimentos de in-context learning y fine-tuning sobre el modelo base.
- Decodificación especulativa mediante drafter MTP en oMLX (mtp_enabled = true).
- Multilingüismo: la línea Qwen3.5 declara 201 idiomas y dialectos; esta ficha no lista idiomas concretos.
- Capacidad de agente y razonamiento multi-paso implícita en la línea Qwen3.5 según la model card del modelo base.

## Casos de uso
- Inferencia local en Apple Silicon: el modelo (3,559 GB en 6 bits) se ejecuta con `mlx_lm.generate` o `omlx serve` en portátiles y desktops con chips M1/M2/M3/M4, permitiendo prototipos de IA generativa sin GPU dedicada.
- Experimentación académica con modelos multimodales: investigadores pueden cargar esta versión cuantizada en MLX para estudiar el comportamiento de GatedDeltaNet y atención con compuertas con bajo coste de memoria.
- Fine-tuning con LoRA: los tokens de control preentrenados permiten adaptar el modelo base a dominios concretos usando la plantilla de chat oficial sin recalibrar embeddings.
- Extracción de información de documentos con imagen: el encoder de visión permite procesar capturas y páginas escaneadas junto a prompts de texto en flujos de prototipado.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 publicados por Xylolabs permiten usar este modelo como referencia en estudios de degradación por cuantización (6 bits frente a 4 y 8 bits).
- Desarrollo de asistentes conversacionales en entornos de escritorio macOS: el pipeline conversational y MLX permiten integrar el modelo en aplicaciones nativas con latencia reducida y sin dependencias de CUDA.
- Punto de partida para decodificación especulativa: el drafter MTP incluido permite experimentar con técnicas de aceleración en oMLX para reducir la latencia en generación de texto.

## Benchmarks y rendimiento
Los únicos datos disponibles son las métricas de fidelidad de cuantización medidas contra la referencia PyTorch BF16 (evaluada en fp16 para 8 bits) en WikiText-2 (80x512) y prosa reservada (40x512), con comprobación de completado en decodificación greedy en mlx-lm (BF16 = 7/7):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3.559 | 0.002718 | 96.88% | 0.002808 | 96.92% | 7/7 |
| Xylolabs MLX 8-bit | 4.610 | 0.000744 | 97.96% | 0.000733 | 98.17% | - |
| Xylolabs MLX 4-bit | 2.508 | 0.033138 | 89.56% | 0.035189 | 89.90% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Tamaño de pesos: 3,559 GB en 6 bits (más 140 MB del drafter MTP 8-bit opcional).
- VRAM/unified memory estimada: aproximadamente 4-6 GB para inferencia con margen para caché KV y overhead del runtime MLX.
- Cabe en GPUs de consumo: sí, en equipos Apple Silicon con memoria unificada de 8 GB o superior; también en GPUs NVIDIA de consumo con runtime compatible, aunque el formato MLX está pensado para Apple.
- GPUs recomendadas: chips Apple M1/M2/M3/M4 (Pro/Max/Ultra para mayor throughput); no aplica A100/H100 porque MLX está orientado a Apple Silicon.
- Opciones de despliegue: mlx-lm (línea de comandos y librería), oMLX >= 0.8.6rc1 (con soporte MTP para decodificación especulativa).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (este) | 4B | no disponible | 6-bit affine | WikiText-2 KL 0.0027, top-1 96.88% | Apache 2.0 | MLX / Apple Silicon |
| Xylolabs MLX 8-bit | 4B | no disponible | 8-bit affine | WikiText-2 KL 0.00074, top-1 97.96% | Apache 2.0 | MLX / Apple Silicon |
| Xylolabs MLX 4-bit | 4B | no disponible | 4-bit affine | WikiText-2 KL 0.0331, top-1 89.56% | Apache 2.0 | MLX / Apple Silicon |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | BF16 original | Referencia | Apache 2.0 | HF Transformers, vLLM, SGLang |

Comparativas con modelos de otras familias (Llama, Gemma, Mistral) no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- Es un modelo base preentrenado, no un modelo conversacional: no está ajustado para interacción directa y no debe usarse como asistente sin post-proceso o fine-tuning.
- La cuantización a 6 bits introduce una degradación medible (KL 0.0027 frente a KL 0.00074 de 8 bits), que puede afectar a tareas sensibles a la precisión numérica.
- No hay información sobre sesgos del modelo cuantizado; se recomienda relevar sesgos heredados del modelo base.
- Riesgo de alucinación inherente a los LLM, agravado en tareas donde la cuantización reduce la fidelidad.
- Los idiomas soportados concretos en esta variante no están listados (aunque la línea Qwen3.5 declara 201).
- La longitud de contexto efectiva no está documentada en la información disponible.
- El runtime MLX restringe el despliegue a ecosistemas Apple; en CUDA será necesario convertir a otro formato.
- El recuento de parámetros no está verificado en esta ficha; el tamaño de 4B procede de la model card del modelo base.
- El drafter MTP solo funciona en oMLX >= 0.8.6rc1 con mtp_enabled activado.

## Enlaces
- [Ficha en Hugging Face](https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit)
- [Modelo base Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- [Variante 8-bit](https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-8bit)
- [Variante 4-bit](https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-4bit)
- [Guía Model Zoo](https://modelzoo.xylolabs.com/m/qwen3.5-4b-base-mlx-6bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Blog Qwen3.5](https://qwen.ai/blog?id=qwen3.5)
- [Repositorio tensix-bfp-gptq de Xylolabs](https://github.com/XylolabsInc/tensix-bfp-gptq)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-MLX-6bit/blob/main/BENCHMARKS.md)
