# quantum-suite/SeedVR2-7B-Quantum-MLX

## Resumen

SeedVR2-7B-Quantum-MLX es una conversión cuantizada del modelo de restauración de vídeo SeedVR2-7B de ByteDance Seed, empaquetada en formato MLX para su ejecución en Apple Silicon. El modelo original es un restaurador de vídeo basado en difusión de un solo paso (one-step diffusion), entrenado mediante post-entrenamiento adversario, que aborda la tarea de superresolución y restauración de vídeo (eliminación de ruido, corrección de artefactos de compresión y recuperación de detalle). Esta versión no es un lanzamiento oficial de ByteDance: es una conversión de los pesos oficiales realizada por el usuario quantum-suite.

El repositorio ofrece tres variantes de cuantización (8, 6 y 4 bits) del bloque DiT de 7B parámetros, más un VAE compartido en fp16 de 0,50 GB. La cuantización se aplica únicamente a las capas lineales de los bloques transformer del DiT mediante cuantización afín de MLX con group size 64; el resto de tensores permanece en bfloat16. El objetivo es permitir la inferencia de un modelo de restauración de vídeo de 7B en equipos con memoria unificada de Apple, algo inviable con los pesos originales en fp32.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión para una aplicación concreta (Quantum Suite), no de un modelo de propósito general ni de una release con evaluación de calidad publicada. No hay datos de benchmarks ni de idiomas, y el modelo no es un drop-in para PyTorch o diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de difusión de un solo paso con VAE; restauración de vídeo |
| Parametros totales | 7B (DiT) + VAE de 0,50 GB en fp16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (MLX affine, group size 64); VAE en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX: uint32 empaquetado + scales/biases bfloat16) |

Tamaños por variante:

| Variante | Tamaño DiT | Descarga total (DiT + VAE) | Memoria unificada recomendada |
|---|---|---|---|
| q8 (8 bits) | 8,84 GB | 9,34 GB | 32 GB |
| q6 (6 bits) | 6,80 GB | 7,30 GB | 32 GB |
| q4 (4 bits) | 4,76 GB | 5,26 GB | 32 GB |

## Arquitectura y entrenamiento

El modelo base SeedVR2 es un restaurador de vídeo basado en difusión de un solo paso, con un backbone transformer (DiT) de 7B parámetros y un VAE que opera en el espacio latente. El entrenamiento original emplea post-entrenamiento adversario (diffusion adversarial post-training), según el paper arXiv 2506.05301, lo que permite restaurar vídeo en un único paso de difusión en lugar de los múltiples pasos habituales. No se dispone de más detalles sobre la composición del dataset ni sobre el número de tokens de entrenamiento en la información proporcionada.

Esta conversión concreta no implica entrenamiento, fine-tuning ni merging. El checkpoint oficial en fp32 (.pth) se convirtió a bf16 safetensors, y las capas lineales de los bloques transformer del DiT (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`) se cuantizaron con cuantización afín de MLX a 8, 6 o 4 bits con group size 64, empaquetando el peso en uint32 con scales y biases en bfloat16. El resto de tensores del DiT permanece en bfloat16. El VAE se re-guardó en float16. Los nombres de tensores son los oficiales. El conversor utilizado es Quantum Video Upscaler (exalandru/Quantum-Video-Upscaler) en el commit 6484e6713ed18f096959dccd56fd6be22f8a4a64, con un cambio de una línea para permitir 4 bits.

## Capacidades

- Restauración de vídeo: superresolución, eliminación de ruido y corrección de artefactos de compresión en un solo paso de difusión.
- Procesamiento video-to-video (pipeline_tag del repositorio).
- Inferencia en Apple Silicon mediante MLX, con pesos cuantizados para reducir el uso de memoria unificada.
- Tres niveles de precisión (8, 6 y 4 bits) que permiten ajustar el equilibrio entre calidad y consumo de memoria.
- No soporta generación de texto, razonamiento, código, tool calling ni agentes: no es un modelo de lenguaje.
- No se documentan capacidades multilingües, visión general ni audio.

## Casos de uso

- Restauración de metraje antiguo o de baja resolución en flujos de trabajo sobre Mac: el modelo permite procesar vídeo en un solo paso de difusión, reduciendo el coste computacional frente a pipelines de múltiples pasos, y la variante q4 (5,26 GB de descarga) cabe en equipos con 32 GB de memoria unificada.
- Limpieza de artefactos de compresión en vídeo entregado por terceros: útil para recuperar detalle en material recomprimido antes de su publicación o archivo.
- Superresolución de clips para previsualización o edición: la variante q8 (9,34 GB) ofrece la mayor fidelidad de las tres y puede integrarse en un pipeline de postproducción local en Apple Silicon.
- Restauración por lotes en estaciones de trabajo Mac: el VAE compartido se descarga una sola vez y se reutiliza entre variantes, lo que simplifica la gestión de almacenamiento en entornos con varios modelos instalados.
- Uso dentro de las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler): el modelo está pensado para instalarse y cargarse a través del almacén de modelos compartido de estas apps, no como dependencia de PyTorch o diffusers.
- Pruebas de concepto de restauración de vídeo en hardware de consumo Apple: al no requerir GPU dedicada, permite validar pipelines de restauración antes de escalar a infraestructura con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que cada variante se cargó y ejecutó de extremo a extremo sobre un clip corto de prueba (smoke test), sin evaluación de calidad publicada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 32 GB recomendados para las tres variantes según la model card (q8: 9,34 GB de descarga; q6: 7,30 GB; q4: 5,26 GB, incluyendo el VAE compartido de 0,50 GB).
- Hardware objetivo: Apple Silicon con MLX; no se documentan GPU NVIDIA (A100, H100, RTX 4090) para esta conversión.
- Cabe en equipos Apple con 32 GB de memoria unificada o superior; no se especifican modelos concretos de chip.
- Despliegue: las apps Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) a través de su almacén de modelos compartido. No es compatible como drop-in con PyTorch, diffusers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-7B-Quantum-MLX (este) | 7B (DiT) + VAE | no aplica (vídeo) | safetensors MLX (8/6/4 bits) | Apache 2.0 | Hugging Face, solo para apps Quantum Suite |
| SeedVR2-7B (ByteDance-Seed) | 7B (DiT) + VAE | no aplica (vídeo) | checkpoint fp32 (.pth) | Apache 2.0 | Hugging Face, oficial |
| SeedVR2-3B (ByteDance-Seed) | 3B (DiT) + VAE | no aplica (vídeo) | checkpoint oficial | Apache 2.0 | Hugging Face, oficial |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un lanzamiento oficial de ByteDance: es una conversión de terceros de los pesos oficiales, sin aval del autor original.
- No hay evaluación de calidad publicada: solo se realizó un smoke test de extremo a extremo; no se garantiza que las variantes cuantizadas mantengan la fidelidad del modelo original.
- No es un drop-in para PyTorch ni diffusers: los pesos están en formato MLX y solo se cargan a través de las apps Quantum Suite.
- La cuantización a 4 y 6 bits puede degradar la calidad de restauración frente a 8 bits o al modelo original en fp32; no se documenta el impacto.
- Uso limitado a Apple Silicon con MLX; no hay soporte documentado para GPU NVIDIA ni para otros runtimes.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos; al ser un modelo de restauración de vídeo, el riesgo relevante es la introducción de artefactos o detalles inventados en la reconstrucción.
- Licencia Apache 2.0 heredada de los pesos originales; el repositorio incluye NOTICE con la atribución upstream y la declaración de cambios. Verificar el NOTICE antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una adopción nula y ausencia de validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/SeedVR2-7B-Quantum-MLX
- Modelo base oficial: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Modelo base 3B (origen del VAE): https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Paper SeedVR2: https://arxiv.org/abs/2506.05301
- Repositorio oficial SeedVR: https://github.com/ByteDance-Seed/SeedVR
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
