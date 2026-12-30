# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una build cuantizada del modelo de superresolución de imagen kandinskylab/Kandinsky-ImageSR-2.0, preparada por Xylolabs para su ejecución en aceleradores Tenstorrent mediante la pila TT-NN (tt-nn). El paquete incluye dos variantes de pesos —bfloat8_b (bfp8/) y bfloat4_b (bfp4/) en formato TILE_LAYOUT— junto con un VAE AutoencoderKL procedente de FLUX.1. Se distribuye como bundle de Diffusers con la clase KandinskyImageSRPipeline y pipeline image-to-image, con soporte para mejora a resolución nativa (×1) y escalado ×2/×4.

El problema que resuelve es la ejecución de un modelo de superresolución de alta calidad sobre hardware Blackhole y Wormhole sin depender de GPUs NVIDIA: un solo chip Blackhole p300c procesa una imagen 512x512 en 0,103 s en estado estacionario con 53,5 W en bfp8, y una 1024x1024 en 0,590 s con 121,9 W. Es relevante ahora porque demuestra un caso práctico de inferencia difusora cuantizada en silicio no tradicional (Tensix), con métricas publicadas de precisión, energía y tiempos de carga.

La ficha describe únicamente la build de Xylolabs; el modelo base es desarrollado por KandinskyLab, y este proyecto comunitario no está afiliado ni respaldado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion con backbone transformer (DiT) para superresolucion de imagen; bundle Diffusers con AutoencoderKL de FLUX.1 |
| Parametros totales | no disponible (el transformer BF16 original ocupa 7,39 GiB en disco) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo image-to-image, no textual) |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4), formato Tenstorrent TT-NN en TILE_LAYOUT |
| Idiomas soportados | no disponible (el modelo no procesa texto; usa condicionamiento visual y embeddings precalculados) |
| Licencia | MIT |
| Formato de pesos | safetensors (diffusion_pytorch_model.safetensors dentro de bfp8/ y bfp4/) |
| Tamano del repo | 16,0 GB |
| Tamano de cada build | bfp8: 4,260 GB; bfp4: 2,293 GB |
| Escalados soportados | x1 (resolucion nativa), x2 y x4 |
| Hardware objetivo | Tenstorrent Blackhole y Wormhole (TT-NN / tt-nn) |
| Pipeline | image-to-image (KandinskyImageSRPipeline) |

## Arquitectura y entrenamiento

El modelo base, Kandinsky ImageSR 2.0, es un sistema de superresolución de imagen basado en un transformer (DiT) con condicionamiento visual. Incluye un condicionamiento de texto cero precalculado y modulación visual para 26 pasos de timestep, por lo que la inferencia no requiere codificador de texto en tiempo de ejecución. El bundle de Diffusers incorpora además un VAE AutoencoderKL de FLUX.1.

Esta build concreta no introduce entrenamiento nuevo: es una cuantización post-entrenamiento realizada por Xylolabs con su herramienta tensix-bfp-gptq, que genera copias bfloat8_b y bfloat4_b de los pesos para ejecutarse en la pila TT-NN de Tenstorrent (Blackhole y Wormhole). La cuantización se carga directamente con ttnn.bfloat8_b o ttnn.bfloat4_b en disposición TILE_LAYOUT mediante tensix-runner v0.2.0 o posterior. No se han publicado en la información disponible detalles sobre el corpus de entrenamiento del modelo base, número de tokens imágen-texto, ni si se aplicó RLHF o DPO.

## Capacidades

- Superresolución de imagen: mejora a resolución nativa (×1) y escalado ×2 y ×4 de imágenes de entrada.
- Procesamiento image-to-image mediante la pipeline KandinskyImageSRPipeline de Diffusers.
- Condicionamiento visual integrado con modulación por timestep (26 pasos) y texto cero precalculado, sin necesidad de codificador de texto en inferencia.
- Ejecución en hardware Tenstorrent Blackhole y Wormhole mediante TT-NN, carga de pesos en ttnn.bfloat8_b y ttnn.bfloat4_b.
- Compatible con tensix-runner v0.2.0 o posterior y con el flujo de descarga de Hugging Face.
- Variantes alternativas del mismo modelo base disponibles en otros formatos (GGUF, NVFP4, MLX 8/6/4-bit) publicadas por Xylolabs.
- No dispone de capacidad de generación de texto, razonamiento, código, tool calling ni agentes; es un modelo puramente de imagen.

## Casos de uso

- Restauración de fotografías históricas o de baja resolución en lotes: el modelo aplica ×2 o ×4 conservando detalle fino, con PSNR de 45,19 dB en bfp8, adecuado para pipelines de digitalización de archivo.
- Escalado en servidores de borde con hardware Tenstorrent: un chip Blackhole p300c procesa una imagen 512x512 en 0,103 s con 53,5 W, lo que permite despliegues energéticamente eficientes sin GPUs.
- Mejora de miniaturas y activos web en producción: el pipeline ×2/×4 se integra en CDN o servicios de procesamiento de imagen para generar versiones de alta resolución de forma consistente.
- Reconstrucción de texturas para videojuegos o render: la variante x1 de resolución nativa y la modulación visual permiten refinar texturas existentes antes de empaquetarlas en assets.
- Preprocesado de imágenes satelitales o médicas en entornos con requisitos de eficiencia: la cuantización bfp8 mantiene PSNR de 45,19 dB y SSIM de 0,99772, suficiente para etapas previas a análisis posteriores.
- Investigación en compresión y cuantización de modelos difusores: el par bfp8/bfp4 con métricas MSE, coseno, PSNR, SSIM y LPIPS publicadas sirve como referencia para estudiar el impacto de la cuantización en modelos generativos.
- Prototipado rápido en ComfyUI: existe un nodo oficial de Kandinsky ImageSR, útil para probar el modelo antes de llevarlo a hardware Tenstorrent.

## Benchmarks y rendimiento

Precisión de la cuantización (comparada con el modelo base de referencia):

| Variante | Tamano | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8 (bfp8/) | 4,260 GB | si | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Xylolabs BFP4 (bfp4/) | 2,293 GB | si | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, forward DiT de un único paso, tensix-runner del 2026-12-19, ttnn 0.83.0):

| Variante | Carga (s) | Resolucion | Mediana en caliente (s) | Potencia (W) | Energia (J/img) | Verificacion de salida |
|---|---:|---|---:|---:|---:|---|
| Xylolabs BFP8 (bfp8/) | 13,5 | 512 x 512 | 0,103 | 53,5 | 5,5 | finita |
| Xylolabs BFP8 (bfp8/) | 13,5 | 1024 x 1024 | 0,590 | 121,9 | 71,9 | finita |
| Xylolabs BFP4 (bfp4/) | 15,3 | 512 x 512 | 0,103 | 70,5 | 7,3 | finita |
| Xylolabs BFP4 (bfp4/) | 15,3 | 1024 x 1024 | 0,573 | 105,0 | 60,2 | finita |

No se han publicado resultados comparativos frente a otros modelos de superresolución en la información disponible.

## Requisitos de hardware

- VRAM o memoria del acelerador: la build bfp8 ocupa 4,260 GB y la bfp4 2,293 GB en disco; no hay datos publicados de pico de memoria en inferencia.
- Hardware objetivo: Tenstorrent Blackhole y Wormhole (TT-NN). No se indica compatibilidad con GPUs NVIDIA, AMD o Apple en esta build concreta.
- Cabe en hardware Tenstorrent de una sola chip: los benchmarks se han medido en un único Blackhole p300c integrado en un TT-QuietBox 2.
- Opciones de despliegue: tensix-runner v0.2.0 o posterior, TT-NN (ttnn 0.83.0 empleado en las pruebas), modelo descargable con el cliente de Hugging Face y bundle Diffusers (KandinskyImageSRPipeline). Para entornos sin Tenstorrent existen builds GGUF, NVFP4 y MLX 8/6/4-bit del mismo modelo base.
- Latencia y throughput: mediana en caliente de 0,103 s por paso de DiT a 512x512 y 0,573-0,590 s a 1024x1024 en un solo chip; tiempo de carga de 13,5 s (bfp8) y 15,3 s (bfp4).
- Consumo: entre 53,5 W y 70,5 W a 512x512 y entre 105,0 W y 121,9 W a 1024x1024, con 5,5-7,3 J/img y 60,2-71,9 J/img respectivamente.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Precisión destacada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0 (base, BF16) | Transformer de difusión (DiT) + VAE FLUX.1 | 7,39 GiB en disco | x1/x2/x4 nativos, modulación visual para 26 pasos | MIT | Hugging Face (kandinskylab) y demo en Spaces |
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix BFP8 | Cuantización bfloat8_b para TT-NN | 4,260 GB | PSNR 45,19 dB, SSIM 0,99772, LPIPS 0,00077 | MIT | Hugging Face (Xylolabs) |
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix BFP4 | Cuantización bfloat4_b para TT-NN | 2,293 GB | PSNR 30,94 dB, SSIM 0,95289, LPIPS 0,01575 | MIT | Hugging Face (Xylolabs) |
| Xylolabs Kandinsky-ImageSR-2.0 GGUF / NVFP4 / MLX | Formatos alternativos del mismo modelo base | no disponible | no disponible en esta ficha | MIT (igual que el base) | Hugging Face (Xylolabs) |

No se dispone en la información proporcionada de comparativas con otros modelos de superresolución de terceros (por ejemplo, Real-ESRGAN o SwinIR).

## Limitaciones y advertencias

- La variante BFP4 degrada notablemente la calidad frente a BFP8: el PSNR baja de 45,19 dB a 30,94 dB, el SSIM de 0,99772 a 0,95289 y el LPIPS de 0,00077 a 0,01575; solo debe usarse cuando el ahorro de memoria (2,293 GB frente a 4,260 GB) sea el factor crítico.
- Los benchmarks de rendimiento son de un único paso del DiT; no se publica el número total de pasos de la pipeline completa ni su latencia extremo a extremo.
- La build está orientada y probada exclusivamente en Tenstorrent Blackhole y Wormhole; su uso en GPUs u otros aceleradores no está soportado en esta variante.
- No se han publicado datos sobre sesgos ni sobre el conjunto de entrenamiento del modelo base, por lo que no es posible evaluar sesgos sistemáticos ni límites de dominio de las imágenes de entrada.
- La licencia MIT permite uso comercial, pero esta build es un proyecto comunitario independiente; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- La cuantización puede alterar detalles finos en imágenes con texturas de alta frecuencia; conviene validar con métricas propias antes de producción.
- No se alcanza a leer la referencia al modelo de vídeo Kandinsky 6.0 Video Super-Resolution incluida en la model card del modelo base, que se trunca en el texto disponible.

## Enlaces

- Hugging Face de esta build: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-tenstorrent-tensix/
- Motor tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Build GGUF de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Build NVFP4 de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Build MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Web de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub de Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Build GGUF de KandinskyLab: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Build INT8 ConvRot de KandinskyLab: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Build W4A8 ConvRot de KandinskyLab: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Demo de video super-resolution: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Modelo de video super-resolution: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
