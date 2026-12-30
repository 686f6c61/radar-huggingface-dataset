# Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-8bit es una compilación cuantizada a 8 bits del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, publicado por Xylolabs en formato MLX y pensado para ejecutarse en Apple Silicon. Se deriva del modelo base de kandinskylab mediante cuantización de 8 bits con `group_size=64` y conserva los 26 timesteps precalculados en los factores x1, x2 y x4, junto con el VAE NHWC de FLUX.1. El repositorio ocupa 4,4 GB en disco. Su relevancia radica en que permite ejecutar superresolución nativa y aumento de escala con reconstrucción de detalle en hardware de Apple, sin depender de CUDA.

La tarea del modelo es la de image-to-image para restauración y aumento de escala: amplía una imagen de entrada por 1, 2 o 4 veces con control de cuánto detalle genera el modelo, parametrizado entre 0 y 8. Al tratarse de una cuantización independiente de un modelo de terceros, la licencia MIT del repositorio no debe confundirse con la cadena de licencias completa del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (transformer DiT del bundle ImageSR 2.0) con VAE NHWC FLUX.1 |
| Parametros totales | no disponible (el transformer BF16 original ocupa 7,39 GiB en disco) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | 8 bits MLX con `group_size=64` |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusión basada en transformer (DiT) con condicionamiento de texto cero precalculado y modulación visual, sobre 26 timesteps precalculados que cubren los factores x1, x2 y x4. El VAE asociado es el de FLUX.1 en disposición NHWC para optimizar el rendimiento en MLX. Incluye un parámetro `--creativity` de 0 a 8 que regula el nivel de detalle añadido durante la reconstrucción. No se han publicado datos de entrenamiento (número de tokens, composición del dataset, técnicas de alineación) en la información disponible.

La versión concreta es una cuantización posterior al entrenamiento de Xylolabs: 8 bits con grupos de 64 elementos, lo que reduce el peso en disco a 4,244 GB frente a los 7,39 GiB del transformer BF16 original. Xylolabs publica también versiones MLX de 6 y 4 bits, así como formatos GGUF, NVFP4 y Tenstorrent-Tensix.

## Capacidades

- Superresolución de imágenes con factores x1 (restauración a tamaño nativo), x2 y x4.
- Reconstrucción de detalle con nivel de creatividad ajustable de 0 a 8.
- Procesamiento image-to-image sin condicionamiento textual.
- Ejecución local en Apple Silicon mediante la librería MLX y `mlx-kandinsky-imagesr-2`.
- Integración con agentes de codificación mediante instrucciones de lanzamiento directo.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Restauración de fotografías antiguas o degradadas: usar `--scale 1` para reconstruir una imagen a su tamaño original, añadiendo detalle controlado con `--creativity`.
- Ampliación de capturas y diseños para impresión: aplicar x2 o x4 sobre originales de baja resolución, manteniendo consistencia en los bordes.
- Preparación de assets para diseño gráfico: aumentar resoluciones pequeñas antes de la edición final, con el VAE NHWC optimizado para Apple Silicon.
- Superresolución de miniaturas de catálogos o e-commerce: procesar lotes de imágenes pequeñas localmente en un Mac sin GPU CUDA.
- Prototipado local en flujos MLX: probar modelos de superresolución en pipelines de investigación con el entorno Python de MLX.
- Preprocesado para modelos de visión: ampliar imágenes de entrada antes de pasarlas a otros modelos de imagen o vídeo en un pipeline local.

## Benchmarks y rendimiento

La model card proporciona métricas comparativas entre cuantizaciones MLX del mismo modelo base. No se ofrecen resultados de benchmarks generales (MMLU, HumanEval, etc.), ya que es un modelo de imagen.

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | MLX | 4.244 | sí | 0.001108 | 0.999783 | 45.35 | 0.99780 | 0.00075 |
| Xylolabs MLX-6bit | MLX | 3.261 | sí | 0.003217 | 0.999417 | 40.38 | 0.99340 | 0.00223 |
| Xylolabs MLX-4bit | MLX | 2.278 | sí | 0.029251 | 0.994928 | 32.01 | 0.96225 | 0.01246 |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon (MLX), sin soporte CUDA documentado para esta compilación.
- Repositorio de pesos de 4,4 GB en disco; el model card no especifica VRAM o memoria unificada mínima.
- Se recomienda un Mac con al menos 16 GB de memoria unificada para evitar paginación con el build de 8 bits.
- Alternativas de menor tamaño: MLX-6bit (3,261 GB) y MLX-4bit (2,278 GB) para equipos con menos memoria.
- Despliegue: librería MLX `mlx-kandinsky-imagesr-2`, script `upscale.py` incluido en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano (GB) | Factores | PSNR (dB) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Xylolabs MLX-8bit (este) | MLX | 4.244 | x1/x2/x4 | 45.35 | MIT | Hugging Face |
| Xylolabs MLX-6bit | MLX | 3.261 | x1/x2/x4 | 40.38 | MIT | Hugging Face |
| Xylolabs MLX-4bit | MLX | 2.278 | x1/x2/x4 | 32.01 | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0 (base, BF16) | Diffusers | ~7.39 (transformer) | x1/x2/x4 | no disponible | no disponible en esta ficha | Hugging Face |
| Xylolabs GGUF / NVFP4 / Tenstorrent-Tensix | varios | no disponible | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

La comparativa es principalmente entre cuantizaciones del mismo modelo base; no se dispone de comparativas frente a otros modelos de superresolución.

## Limitaciones y advertencias

- Es una cuantización posterior de un modelo de terceros: el rendimiento puede degradarse sensiblemente frente al BF16 original, aunque el 8 bits presenta las mejores métricas de la familia MLX.
- El parámetro de creatividad puede introducir detalles inexistentes; conviene mantenerlo bajo en contextos forenses o documentales.
- No hay datos publicados sobre sesgos, alucinaciones visuales específicas ni límites de tamaño de entrada.
- La licencia MIT del repositorio de cuantización no garantiza automáticamente los mismos permisos que el modelo base; verificar la licencia de kandinskylab/Kandinsky-ImageSR-2.0.
- Es un proyecto comunitario independiente de Xylolabs, no afiliado a Tenstorrent; las marcas mencionadas pertenecen a Tenstorrent Inc.
- Descargas y likes actuales son cero en el momento de la consulta, lo que indica una versión recién publicada sin validación comunitaria extensa.
- El despliegue requiere MLX y Apple Silicon; no se documenta soporte para GPU CUDA u otras plataformas en esta build.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-mlx-8bit/
- Versión MLX-6bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Versión MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Versión GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Versión NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Versión Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Benchmarks completos: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio del runtime MLX: https://github.com/vanch007/mlx-kandinsky-imagesr-2
- Web de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub de Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GGUF Q8_0 oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guía ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Vídeo superresolución relacionada: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de vídeo superresolución: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio de vídeo superresolución: https://github.com/kandinskylab/kandinsky-video-sr
