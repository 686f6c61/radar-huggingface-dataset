# quantum-suite/SeedVR2-3B-Quantum-MLX

## Resumen

SeedVR2-3B-Quantum-MLX es una conversión cuantizada del modelo de restauración de vídeo SeedVR2-3B de ByteDance Seed, empaquetada en formato MLX para su ejecución en Apple Silicon. No se trata de un modelo de lenguaje, sino de un modelo de difusión de un solo paso (one-step) orientado a la restauración y superresolución de vídeo, distribuido en tres precisiones (8, 6 y 4 bits) junto con un VAE compartido en fp16. El repositorio lo publica el usuario quantum-suite, no ByteDance, y está pensado para ser consumido por las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) a través de su almacén de modelos compartido.

El modelo base, SeedVR2, se describe en el paper arXiv 2506.05301 ("SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training") y emplea un transformer de difusión (DiT) de aproximadamente 3B parámetros junto con un VAE. La conversión a MLX cuantiza únicamente las capas lineales de los bloques transformer del DiT (atención y MLP) con cuantización afín de grupo 64, manteniendo el resto de tensores en bfloat16; el VAE se guarda en float16.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión sin evaluación de calidad publicada (solo un smoke test end-to-end sobre un clip corto), con cero descargas y cero likes en el momento de la consulta, y que no es un reemplazo directo para PyTorch o diffusers. Resulta útil para quienes quieran ejecutar restauración de vídeo con SeedVR2 en hardware Apple mediante el ecosistema Quantum Suite, pero no aporta mejoras de modelo ni datos de rendimiento propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) de un solo paso con VAE; modelo de restauración de vídeo |
| Parametros totales | Aproximadamente 3B (modelo base SeedVR2-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | MLX affine, group size 64, en 8, 6 y 4 bits (solo capas lineales del DiT); VAE en fp16; resto del DiT en bfloat16 |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (DiT cuantizado + VAE fp16), manifiesto quantum-model.json por variante |
| Tamano del repo | 9.0 GB |
| Tamano DiT (q8 / q6 / q4) | 3.66 GB / 2.83 GB / 2.00 GB |
| Descarga total por variante (DiT + VAE) | 4.16 GB / 3.33 GB / 2.50 GB |
| Memoria unificada recomendada | 16 GB en las tres variantes |
| Libreria | mlx |
| Pipeline | video-to-video |

## Arquitectura y entrenamiento

El modelo base SeedVR2-3B es un modelo de difusión de restauración de vídeo de un solo paso, entrenado mediante "diffusion adversarial post-training" según el paper arXiv 2506.05301. La arquitectura combina un transformer de difusión (DiT) de aproximadamente 3B parámetros con un VAE que codifica y decodifica el vídeo. El checkpoint oficial distribuido por ByteDance es un `.pth` en fp32 (`seedvr2_ema_3b.pth`) junto con un VAE (`ema_vae.pth`).

Esta conversión concreta no entrena ni ajusta el modelo: parte del checkpoint fp32 oficial fijado en la revisión `37255ff8cccfb01071b87f635a5948ca8d53117c`, lo convierte a bf16 safetensors y aplica cuantización afín MLX de 8, 6 o 4 bits con group size 64 exclusivamente a las capas lineales de los bloques transformer (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`), empaquetando pesos en uint32 con escalas y sesgos en bfloat16. El resto de tensores del DiT permanece en bfloat16 y el VAE se recastea una vez a float16. El conversor empleado es Quantum Video Upscaler (`exalandru/Quantum-Video-Upscaler`) en el commit `6484e6713ed18f096959dccd56fd6be22f8a4a64`, con un cambio de una línea para permitir 4 bits (`allowedBits = [8, 6, 4]`). No se realizó entrenamiento, fine-tuning ni merging, y los nombres de tensores son los oficiales.

## Capacidades

- Restauración y superresolución de vídeo mediante difusión de un solo paso (one-step), orientada a recuperar detalle y calidad en clips degradados.
- Procesamiento video-to-video: entrada de vídeo, salida de vídeo restaurado.
- Tres niveles de precisión (8, 6 y 4 bits) que permiten intercambiar huella de memoria por fidelidad de pesos.
- Ejecución en Apple Silicon mediante MLX, con memoria unificada recomendada de 16 GB en todas las variantes.
- Integración con las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) a través de su almacén de modelos compartido.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- Capacidades multilingües: no aplica.
- No dispone de modo thinking, visión ni audio en el sentido de un LLM; su dominio es exclusivamente vídeo/imagen.

## Casos de uso

- Restauración de metraje antiguo o degradado: el modelo puede aplicarse a clips con ruido, compresión o baja resolución para recuperar detalle, aprovechando su naturaleza de difusión de un solo paso que evita iteraciones múltiples.
- Superresolución de vídeo doméstico en Mac: gracias a la conversión MLX y a los 16 GB de memoria unificada recomendados, se puede ejecutar en equipos Apple Silicon sin GPU dedicada, usando las variantes q6 o q4 para reducir la huella.
- Limpieza de vídeo para archivo y preservación: útil en flujos de digitalización donde se necesita mejorar la calidad percibida antes de almacenar o publicar.
- Preprocesado para pipelines de visión por computador: restaurar clips antes de pasarlos a detectores o segmentadores puede mejorar la estabilidad de dichos sistemas.
- Restauración de fotogramas extraídos de vídeo: al compartir VAE con las apps Quantum Image Upscaler, el mismo artefacto puede servir para mejorar imágenes individuales dentro de un flujo de trabajo.
- Prototipado e investigación en restauración de vídeo sobre Apple Silicon: permite experimentar con SeedVR2 en hardware de consumo sin depender de CUDA, aunque sin evaluación de calidad publicada.
- Despliegue en aplicaciones de escritorio para macOS: la estructura de manifiesto `quantum-model.json` facilita la instalación y verificación por SHA-256 dentro de las apps Quantum Suite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que cada variante se cargó y ejecutó end-to-end sobre un clip corto de prueba (smoke test), sin evaluación de calidad publicada.

## Requisitos de hardware

- VRAM/memoria unificada recomendada: 16 GB en las tres variantes (q8, q6 y q4), según la model card.
- Huella de descarga: 4.16 GB (q8), 3.33 GB (q6) y 2.50 GB (q4), incluyendo el VAE compartido de 0.50 GB.
- Hardware objetivo: Apple Silicon con MLX; no está pensado para GPU NVIDIA ni para PyTorch/diffusers.
- GPU recomendadas: no disponibles; el artefacto está orientado a memoria unificada de Apple, no a A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual; está diseñado para Macs con al menos 16 GB de memoria unificada.
- Opciones de despliegue: aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) mediante su almacén de modelos; no es compatible como drop-in con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-3B-Quantum-MLX (este) | ~3B (DiT) + VAE | No aplica | safetensors MLX cuantizado (8/6/4 bits) | Apache 2.0 | Hugging Face, 0 descargas |
| ByteDance-Seed/SeedVR2-3B (base) | ~3B (DiT) + VAE | No aplica | `.pth` fp32 oficial | Apache 2.0 | Hugging Face, oficial |
| Otras variantes de restauración de vídeo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada; la comparación se limita al modelo base oficial del que deriva esta conversión.

## Limitaciones y advertencias

- No es una release oficial de ByteDance: los pesos proceden de una conversión de terceros y deben tratarse como tales.
- No se ha publicado evaluación de calidad: solo existe un smoke test end-to-end sobre un clip corto; no hay métricas de PSNR, SSIM ni valoraciones subjetivas.
- No es un drop-in para PyTorch ni diffusers: requiere las aplicaciones Quantum Suite y su almacén de modelos.
- Dependencia de MLX y Apple Silicon: no se puede ejecutar en CUDA ni en GPUs NVIDIA con este formato.
- La cuantización a 4 y 6 bits puede degradar la fidelidad de los pesos respecto al checkpoint fp32 original; no se documenta el impacto.
- Riesgo de artefactos propios de modelos de difusión de vídeo (inconsistencia temporal, alucinación de detalle), aunque no se cuantifica en la model card.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0, la misma que los pesos originales; se debe consultar el archivo NOTICE para la atribución upstream y la declaración de cambios.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- El tamaño del repo (9.0 GB) incluye las tres variantes; conviene descargar solo la carpeta de la precisión deseada más el VAE compartido.

## Enlaces

- Hugging Face: https://huggingface.co/quantum-suite/SeedVR2-3B-Quantum-MLX
- Modelo base oficial: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Revisión upstream fijada: https://huggingface.co/ByteDance-Seed/SeedVR2-3B/tree/37255ff8cccfb01071b87f635a5948ca8d53117c
- Paper SeedVR2: https://arxiv.org/abs/2506.05301
- Repositorio SeedVR: https://github.com/ByteDance-Seed/SeedVR
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
