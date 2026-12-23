# Xylolabs/Ornith-1.5-9B-NVFP4

## Resumen

Ornith-1.5-9B-NVFP4 es una versión cuantizada en formato NVFP4 del modelo multimodal Ornith-1.5-9B, desarrollado por ornith-ai y cuantizado por Xylolabs. El modelo base es un modelo de tipo image-text-to-text de 9B parámetros construido sobre la arquitectura qwen3_5, lo que indica una familia derivada de Qwen 3.5 con capacidad de procesamiento conjunto de imagen y texto. La cuantización NVFP4 (FP4 E2M1 con grupos de 16) reduce el tamaño del repositorio a 7,9 GB, lo que facilita su despliegue en hardware con soporte para FP4, como las GPU Blackwell y el NVIDIA DGX Spark.

La relevancia de esta ficha radica en que ofrece una alternativa de bajo peso para inferencia multimodal con licencia MIT, con un pipeline de cuantización documentado mediante ModelOpt y compatibilidad con vLLM (comando `vllm serve` con `--quantization modelopt_fp4`). El autor publica métricas de fidelidad frente al modelo BF16 (KL divergence y top-1 agreement) que permiten evaluar el impacto de la cuantización antes de desplegar el modelo. Xylolabs mantiene además otras variantes del mismo modelo base en GGUF, MLX (8/6/4/3 bits) y Tenstorrent-Tensix.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal, image-text-to-text) |
| Parámetros totales | 9B (según el nombre del modelo; no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantización | NVFP4 (FP4 E2M1, group-16) en 200 proyecciones del decoder y `lm_head`; BF16 bit-exacto en 333 tensores del vision encoder, `embed_tokens`, `linear_attn.in_proj_{a,b}` y 15 tensores MTP |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 7,9 GB) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B emplea la arquitectura qwen3_5, que combina componentes de atención lineal (`linear_attn.in_proj_{a,b}`) con atención estándar, además de un vision encoder con 333 tensores y 15 tensores MTP (multi-token prediction). La cuantización aplicada por Xylolabs convierte las 200 proyecciones del decoder y el `lm_head` a FP4 E2M1 con escalas por grupo de 16, mientras que el vision encoder, los embeddings y las proyecciones de atención lineal se mantienen en BF16 sin pérdida. Esta decisión preserva la precisión de las partes más sensibles del modelo multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card del modelo cuantizado no detalla el proceso de entrenamiento del modelo original. La cuantización se realizó con ModelOpt NVFP4 y se validó mediante divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens.

## Capacidades

- Generación de texto y procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Razonamiento y conversación multi-turno (pipeline `conversational`).
- Soporte de atención lineal híbrida, orientada a eficiencia en contextos largos.
- Multi-token prediction (MTP) en el modelo base, que puede habilitar decodificación especulativa.
- Capacidad de visión mediante vision encoder en BF16.
- Compatibilidad con vLLM mediante `--quantization modelopt_fp4`.
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, productos, documentos) gracias a su pipeline image-text-to-text y a la ventana de contexto configurable en vLLM (hasta 32 768 tokens en el ejemplo de despliegue).
- Análisis de documentos con imagen: extracción de información de capturas, gráficos o formularios combinando el vision encoder en BF16 con el decoder cuantizado, manteniendo alta fidelidad visual.
- Despliegue en hardware Blackwell o DGX Spark: la cuantización NVFP4 reduce el peso a 7,9 GB, permitiendo servir el modelo en una única GPU con soporte FP4 y `--quantization modelopt_fp4`.
- Asistentes de código con contexto visual: integración en entornos que reciben capturas de errores o diagramas y generan explicaciones o parches, aprovechando la ventana de 32K configurable.
- Investigación en cuantización: el modelo sirve como caso de estudio reproducible para evaluar el impacto de NVFP4 frente a BF16 mediante las métricas KL y top-1 publicadas.
- Prototipado de aplicaciones multimodales con licencia permisiva: al ser MIT, puede integrarse en productos comerciales sin restricciones de licencia, usando vLLM o los formatos alternativos GGUF/MLX según el hardware.
- Evaluación comparativa de formatos: el ecosistema de variantes (GGUF, MLX 8/6/4/3 bits, Tenstorrent-Tensix) permite seleccionar el formato óptimo según el backend de despliegue.

## Benchmarks y rendimiento

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7,91 GB | 0,05269 | 0,03735 | 0,04671 | 0,04558 | 91,01% | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 13,1 | 16,6 |
| BF16, NVIDIA DGX Spark | - | 12,9 | 16,5 |

Con activaciones también en 4 bits, la perplejidad en DGX Spark fue de 13,7 y 17,3 en lugar de 13,1 y 16,6. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7,9 GB en NVFP4; se requiere hardware con soporte FP4 (Blackwell o DGX Spark) para aprovechar la cuantización.
- GPU recomendadas: NVIDIA DGX Spark (validado en la model card con vLLM 0.35.0rc1.dev499); GPU Blackwell con soporte NVFP4.
- Cabe en GPU consumer: no disponible (la cuantización NVFP4 depende de hardware con soporte FP4; para GPUs sin soporte FP4 existen las variantes GGUF y MLX del mismo modelo).
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Ornith-1.5-9B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`); formatos alternativos GGUF, MLX-8bit, MLX-6bit, MLX-4bit, MLX-3bit y Tenstorrent-Tensix.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-NVFP4 | 9B (no verificado) | no disponible (32K en ejemplo) | Mean KL 0,04558 vs BF16; top-1 91,01% | MIT | Hugging Face, safetensors, vLLM |
| Ornith-1.5-9B (BF16, base) | 9B | no disponible | Referencia BF16 (perplejidad 12,9 / 16,5) | MIT (según repo base) | Hugging Face |
| Ornith-1.5-9B-GGUF | 9B | no disponible | no disponible | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-4bit | 9B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce una pérdida de fidelidad medible: Mean KL de 0,04558 y top-1 del 91,01% frente a BF16; en tareas sensibles a la precisión numérica debe validarse antes de producción.
- El uso de activaciones en 4 bits empeora la perplejidad (13,7 / 17,3 frente a 13,1 / 16,6); la model card recomienda redondear solo los pesos.
- Requiere hardware con soporte FP4 (Blackwell, DGX Spark) para el formato NVFP4; en otras GPU debe recurrirse a las variantes GGUF o MLX.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- La licencia MIT es permisiva para uso comercial, pero debe revisarse el archivo NOTICE y la licencia del modelo base.
- El proyecto es una iniciativa comunitaria independiente, no afiliada a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La model card indica que los pesos se reemplazaron el 2026-12-23 para compartir escalas en capas fusionadas por vLLM y eliminar escalas de activación; versiones anteriores pueden comportarse de forma distinta.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-NVFP4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Revisión upstream: https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/489cb97981b8654bcfcf30ce1f94ed1b62e07b53
- Variante GGUF: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante MLX-6bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Variante MLX-3bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-3bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Ornith-1.5-9B-Tenstorrent-Tensix
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Ornith-1.5-9B-NVFP4/blob/main/accuracy-by-size.csv
