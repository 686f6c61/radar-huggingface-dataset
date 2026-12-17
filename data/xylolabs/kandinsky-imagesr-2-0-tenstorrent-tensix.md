# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una cuantización comunitaria del modelo de superresolución de imagen Kandinsky-ImageSR-2.0 de KandinskyLab, preparada por Xylolabs para ejecutarse en aceleradores Tenstorrent mediante la pila TT-NN. El modelo original es un transformer de difusión (DiT) que realiza mejora a resolución nativa (×1) y escalado ×2/×4, con condicionamiento de texto cero precalculado y modulación visual para 26 pasos de difusión.

Esta variante concreta ofrece dos builds cuantizados en formatos propietarios de Tenstorrent: `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4), con idempotencia completa de la rejilla de tiles (tile-grid idempotence). El objetivo es desplegar el modelo en hardware Blackhole y Wormhole sin GPU convencional, reduciendo el peso del transformer de 7,39 GiB en BF16 a 4,260 GB (bfp8) o 2,293 GB (bfp4).

Es relevante porque demuestra que modelos de difusión de superresolución pueden cuantizarse agresivamente a 8 y 4 bits manteniendo calidad cercana al original en el caso bfp8 (PSNR de 45,19 dB y SSIM de 0,99772), lo que abre la puerta a inferencia local en aceleradores especializados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con VAE AutoencoderKL de FLUX.1 incluido |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bfp8 (`bfloat8_b`) y bfp4 (`bfloat4_b`), cuantizacion OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout TILE_LAYOUT para TT-NN) |

## Arquitectura y entrenamiento

El modelo base Kandinsky-ImageSR-2.0 es un transformer de difusión para superresolución de imágenes que opera en tres escalas (×1, ×2, ×4) y admite un parámetro de "creatividad" de 0 a 8 (por defecto 4). El transformer BF16 original ocupa 7,39 GiB en disco e incluye condicionamiento de texto cero precalculado junto con modulación visual para 26 timesteps de difusión, lo que elimina la necesidad de un codificador de texto en inferencia.

La versión de Xylolabs aplica cuantización OBS/GPTQ sobre los pesos del transformer para obtener representaciones `bfloat8_b` y `bfloat4_b` compatibles con TT-NN en Blackhole y Wormhole. El proceso garantiza idempotencia de la rejilla de tiles, requisito de Tenstorrent para que las operaciones matriciales en layout TILE_LAYOUT sean reproducibles. El bundle incluye el VAE `AutoencoderKL` de FLUX.1. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Superresolución de imágenes a ×1 (mejora a resolución nativa), ×2 y ×4.
- Control de "creatividad" de 0 a 8 por escala para ajustar el grado de reconstrucción frente a invención de detalle.
- Condicionamiento de texto cero precalculado: no requiere prompt de texto en inferencia.
- Modulación visual para 26 timesteps de difusión.
- Ejecución en aceleradores Tenstorrent Blackhole y Wormhole mediante TT-NN.
- Compatible con el pipeline `KandinskyImageSRPipeline` de diffusers.
- No soporta tool calling, agentes ni capacidades multilingües (es un modelo de imagen).

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo permite escalar ×2 o ×4 con control de creatividad bajo (valores 0-3) para preservar fidelidad y evitar invención de detalle.
- Mejora de miniaturas y assets web: con ×2 y creatividad 4 se obtienen imágenes de mayor resolución para catálogos, e-commerce o galerías sin salir de un flujo automatizado.
- Pipeline de impresión a gran formato: el escalado ×4 con bfp8 (PSNR 45,19 dB) permite preparar imágenes para impresión manteniendo calidad perceptual (LPIPS 0,00077).
- Procesado en hardware Tenstorrent: despliegue en Blackhole o Wormhole mediante `tensix-runner` para entornos donde no hay GPU NVIDIA disponible.
- Integración en ComfyUI: el modelo base dispone de nodo oficial (`kandinsky-imagesr`) para flujos de trabajo de edición y upscaling por lotes.
- Preprocesado para modelos de visión: elevar la resolución de imágenes de entrada antes de pasarlas a modelos de detección o segmentación que rinden mejor con mayor resolución.
- Evaluación de cuantización en hardware especializado: el par bfp8/bfp4 sirve para medir el impacto de la cuantización en tareas de restauración de imagen sobre Tenstorrent.

## Benchmarks y rendimiento

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Tensix-bfp8 | `bfp8/` | 4,260 | si | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Xylolabs Tensix-bfp4 | `bfp4/` | 2,293 | si | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |

Los datos muestran que bfp8 mantiene una calidad prácticamente indistinguible del modelo BF16 en términos de PSNR y SSIM, mientras que bfp4 reduce el tamaño a la mitad pero con una caída notable de PSNR (de 45,19 a 30,94 dB) y un aumento del LPIPS de 0,00077 a 0,01575. No se han publicado resultados de benchmarks comparativos con modelos rivales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo está pensado para aceleradores Tenstorrent, no para GPU con VRAM convencional. El tamaño en disco es de 4,260 GB (bfp8) y 2,293 GB (bfp4).
- GPU recomendadas: no aplica para esta variante; requiere Tenstorrent Blackhole o Wormhole.
- Cabe en consumer GPU: no, esta build está orientada a TT-NN. Para GPU convencional existen variantes GGUF, NVFP4 y MLX del mismo modelo base.
- Opciones de despliegue: `tensix-runner` (repositorio de Xylolabs) sobre Blackhole; carga de `bfp8/diffusion_pytorch_model.safetensors` con `dtype=ttnn.bfloat8_b` o `bfp4/diffusion_pytorch_model.safetensors` con `dtype=ttnn.bfloat4_b` y `layout=TILE_LAYOUT`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0 (base) | no disponible | no aplica | safetensors BF16 (7,39 GiB) | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp8) | no disponible | no aplica | safetensors TT-NN (4,260 GB) | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix (bfp4) | no disponible | no aplica | safetensors TT-NN (2,293 GB) | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF | no disponible | no aplica | GGUF | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-NVFP4 | no disponible | no aplica | NVFP4 | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-MLX (8/6/4-bit) | no disponible | no aplica | MLX | MIT | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de información sobre modelos rivales de superresolución en la documentación proporcionada.

## Limitaciones y advertencias

- La build bfp4 pierde calidad de forma apreciable (PSNR 30,94 dB frente a 45,19 dB en bfp8); no es recomendable para producción donde la fidelidad sea crítica.
- El modelo está diseñado exclusivamente para hardware Tenstorrent Blackhole y Wormhole; no se ejecuta en GPU convencional sin usar otras variantes del mismo modelo base.
- Requiere `tensix-runner` y la pila TT-NN; el ecosistema de herramientas es más limitado que el de PyTorch/CUDA.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se dispone de información sobre sesgos del modelo base, riesgo de alucinación visual (invención de detalle en superresolución) ni limitaciones de idioma.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Kandinsky-ImageSR-2.0 y del VAE de FLUX.1 incluido, cuyas licencias pueden diferir.
- El repositorio tiene un tamaño de 16,0 GB, lo que incluye todos los artefactos del bundle, no solo el transformer cuantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Demo del modelo base: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GitHub del modelo base: https://github.com/kandinskylab/kandinsky-image-sr
- Web de KandinskyLab: https://kandinskylab.ai/
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- GGUF Q8_0 del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Kandinsky 6.0 Video Super-Resolution (demo): https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Kandinsky 6.0 Video Super-Resolution (modelo): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Kandinsky 6.0 Video Super-Resolution (GitHub): https://github.com/kandinskylab/kandinsky-video-sr
