# quantum-suite/SeedVR2-7B-Sharp-Quantum-MLX

## Resumen

SeedVR2-7B-Sharp-Quantum-MLX es una conversión cuantizada del checkpoint SeedVR2-7B Sharp de ByteDance Seed, un modelo de restauración y superresolución de vídeo basado en difusión de un solo paso. El modelo original se describe en el artículo arXiv 2506.05301 ("SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training") y este repositorio lo adapta para su ejecución en Apple Silicon mediante el framework MLX. La conversión la realiza el usuario quantum-suite, no ByteDance, y se distribuye con licencia Apache 2.0, la misma del checkpoint original.

El modelo base tiene 7.000 millones de parámetros y emplea una arquitectura DiT (Diffusion Transformer) junto con un VAE compartido de 0,50 GB en fp16. Esta versión ofrece tres variantes cuantizadas (8, 6 y 4 bits) de las capas lineales de los bloques transformer del DiT, manteniendo el resto de tensores en bfloat16. El objetivo es permitir la restauración de vídeo de alta calidad en equipos con memoria unificada de 32 GB, algo inviable con el checkpoint original en fp32.

La relevancia de esta ficha radica en que documenta una conversión no oficial orientada exclusivamente a las aplicaciones Quantum Suite (Quantum Video Upscaler y Quantum Image Upscaler), no siendo un reemplazo directo para PyTorch o diffusers. No se publican evaluaciones de calidad más allá de una prueba de humo (smoke test) de extremo a extremo sobre un clip corto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE compartido; difusión de un solo paso |
| Parametros totales | 7.000 millones (modelo base SeedVR2-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX-affine de 8, 6 y 4 bits (group size 64) en capas lineales del DiT; VAE en fp16; resto del DiT en bfloat16 |
| Idiomas soportados | no disponible (modelo de vídeo, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX; no compatible con PyTorch/diffusers) |

## Arquitectura y entrenamiento

El modelo base SeedVR2 es un modelo de restauración de vídeo basado en difusión adversarial de un solo paso, según el artículo arXiv 2506.05301. La arquitectura combina un Diffusion Transformer (DiT) de 7.000 millones de parámetros con un VAE que actúa como codificador/decodificador latente. El entrenamiento original incluye post-entrenamiento adversarial para lograr restauración en un solo paso, según la información del artículo citado en la model card.

Esta conversión concreta no implica entrenamiento, fine-tuning ni merging. El checkpoint oficial fp32 `seedvr2_ema_7b_sharp.pth` se convierte a bf16 safetensors y las capas lineales de los bloques transformer (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`) se cuantizan con MLX-affine a 8, 6 o 4 bits con group size 64, empaquetando los pesos en uint32 con escalas y sesgos en bfloat16. El VAE se re-guarda en float16. Los nombres de tensor se mantienen idénticos a los oficiales. El conversor es Quantum Video Upscaler (commit 6484e6713ed18f096959dccd56fd6be22f8a4a64) con un cambio de una línea para permitir 4 bits (`allowedBits = [8, 6, 4]`).

## Capacidades

- Restauración y superresolución de vídeo: el modelo está diseñado para mejorar la calidad de vídeos degradados en un solo paso de difusión.
- Procesamiento vídeo-a-vídeo (pipeline `video-to-video`): acepta un clip de entrada y genera una versión restaurada.
- Tres precisiones de cuantización (8, 6 y 4 bits) para adaptarse a distintos presupuestos de memoria unificada.
- Ejecución en Apple Silicon mediante MLX, aprovechando la memoria unificada del sistema.
- Integración con las aplicaciones Quantum Suite (Quantum Video Upscaler y Quantum Image Upscaler) a través de su almacén de modelos compartido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de restauración de vídeo, no un LLM.
- Capacidades multilingües: no aplicable (modelo no lingüístico).

## Casos de uso

- Restauración de metraje antiguo o degradado: el modelo puede procesar clips de vídeo con ruido, compresión o baja resolución y generar una versión restaurada en un solo paso de difusión, adecuado para archivos audiovisuales y digitalización de material histórico.
- Mejora de vídeo de vigilancia o cámaras de baja calidad: útil para aumentar la nitidez de grabaciones con artefactos de compresión, siempre que se ejecute en un Mac con memoria unificada suficiente (32 GB recomendados).
- Postproducción en flujos de trabajo con Apple Silicon: integrable en pipelines de edición en macOS mediante las apps Quantum Suite, sin necesidad de GPUs dedicadas.
- Restauración de vídeo para redes sociales o contenido web: permite mejorar clips de baja resolución antes de su publicación, con la ventaja de la cuantización a 4 bits para reducir requisitos de memoria.
- Investigación en restauración de vídeo: sirve como referencia práctica de un modelo de difusión de un solo paso cuantizado en MLX para experimentos de eficiencia en Apple Silicon.
- Pruebas de concepto en entornos con memoria limitada: la variante q4 (5,26 GB de descarga total) permite validar el modelo en equipos con 32 GB de memoria unificada sin recurrir al checkpoint fp32 original.
- Restauración de vídeo doméstico: digitalización y mejora de grabaciones familiares o clips personales en un Mac, usando la app Quantum Video Upscaler.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que cada variante se cargó y ejecutó de extremo a extremo sobre un clip corto de prueba (smoke test), sin evaluación de calidad publicada.

## Requisitos de hardware

- VRAM/memoria unificada recomendada: 32 GB para las tres variantes (q8, q6 y q4), según la model card.
- Tamaño de descarga total (DiT + VAE): q8 = 9,34 GB; q6 = 7,30 GB; q4 = 5,26 GB. El VAE (0,50 GB, fp16) se comparte y se descarga una sola vez.
- Tamaño del DiT por variante: q8 = 8,84 GB; q6 = 6,80 GB; q4 = 4,76 GB.
- GPU recomendadas: no disponible; el modelo está orientado a Apple Silicon (MLX), no a GPUs NVIDIA/AMD.
- ¿Cabe en GPU consumer? No aplica en el sentido habitual: requiere Apple Silicon con memoria unificada; no es compatible con CUDA.
- Opciones de despliegue: exclusivamente mediante las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) y su almacén de modelos compartido. No es un drop-in para PyTorch, diffusers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-7B-Sharp-Quantum-MLX (este) | 7.000 M | no disponible | safetensors MLX (8/6/4 bits) | Apache 2.0 | Hugging Face (quantum-suite) |
| ByteDance-Seed/SeedVR2-7B (original) | 7.000 M | no disponible | PyTorch (.pth fp32) | Apache 2.0 | Hugging Face (ByteDance-Seed) |
| ByteDance-Seed/SeedVR2-3B | 3.000 M (aprox.) | no disponible | PyTorch (.pth) | Apache 2.0 | Hugging Face (ByteDance-Seed) |

La comparativa se limita a las variantes del mismo modelo base y su hermano menor, ya que no se dispone de datos de benchmarks ni de otros modelos de restauración de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de ByteDance; los pesos han sido convertidos por quantum-suite y cualquier problema de calidad o compatibilidad debe atribuirse a la conversión, no al modelo original.
- No compatible con PyTorch ni diffusers: los archivos solo se cargan mediante las apps Quantum Suite; no son un reemplazo directo del checkpoint original.
- Sin evaluación de calidad publicada: solo se realizó un smoke test sobre un clip corto; no hay métricas de PSNR, SSIM ni comparaciones perceptuales.
- Requiere Apple Silicon con 32 GB de memoria unificada recomendados; no funciona en GPUs NVIDIA/AMD ni en entornos CUDA.
- La cuantización a 4 y 6 bits puede degradar la calidad de restauración frente al checkpoint fp32 original; no se documenta el impacto.
- Riesgo de alucinación visual: como modelo generativo de difusión, puede introducir detalles inexistentes en la restauración, especialmente en áreas con poca información.
- Sesgos: no documentados en la información disponible; al ser un modelo de vídeo, los sesgos dependerían de los datos de entrenamiento originales de SeedVR2.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con la atribución upstream y la declaración de cambios.
- Idiomas: no aplicable; el modelo no procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/quantum-suite/SeedVR2-7B-Sharp-Quantum-MLX
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Modelo hermano (VAE): https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Artículo arXiv: https://arxiv.org/abs/2506.05301
- Repositorio GitHub de SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
