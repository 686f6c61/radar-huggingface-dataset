# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una compilación cuantizada del modelo de superresolución de imagen kandinskylab/Kandinsky-ImageSR-2.0, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent (arquitecturas Blackhole y Wormhole) mediante la pila TT-NN. El paquete incluye dos variantes de pesos cuantizados en bloque: `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4), junto con un VAE AutoencoderKL de FLUX.1.

El modelo base realiza superresolución de imagen nativa (x1) y escalado x2/x4 mediante un transformer de difusión (DiT) con ajuste de resolución. Esta versión cuantizada ocupa 4,260 GB en bfp8 y 2,293 GB en bfp4, frente a los 7,39 GiB del transformer original en BF16, lo que permite desplegarlo en una única chip Blackhole p300c con consumo medido entre 53,5 W y 121,9 W según resolución.

Su relevancia radica en ser una alternativa abierta (licencia MIT) que demuestra inferencia de difusión de alta fidelidad en hardware Tenstorrent sin GPUs, con métricas PSNR de 45,19 dB en bfp8 y 30,94 dB en bfp4 sobre imágenes 512x512 y 1024x1024.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) con VAE AutoencoderKL de FLUX.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | bfloat8_b (bfp8), bfloat4_b (bfp4) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

El modelo base es un pipeline de superresolución de imagen de KandinskyLab implementado con la clase `KandinskyImageSRPipeline` de diffusers. Consta de un transformer de difusión con condicionamiento textual cero precalculado y modulación visual para 26 pasos de difusión, y de un VAE AutoencoderKL de FLUX.1 que acompaña al paquete. La inferencia opera en modo image-to-image con factores de escala x1 (resolución nativa), x2 y x4.

Las variantes cuantizadas de Xylolabs transforman los pesos del DiT a formatos de bloque `bfloat8_b` y `bfloat4_b` compatibles con el runtime TT-NN de Tenstorrent en layout TILE. No hay información disponible sobre el dataset de entrenamiento del modelo base, el número de tokens de imagen, la composición de los datos ni si se empleó ajuste por preferencias o destilación; el modelo card menciona únicamente la existencia de 26 timesteps de difusión como referencia del proceso de generación.

## Capacidades

- Superresolución de imagen x1 (mejora a resolución nativa), x2 y x4.
- Generación y restauración de detalle en imágenes 512x512 y 1024x1024.
- Integración con pipeline diffusers (`KandinskyImageSRPipeline`).
- Ejecución sobre hardware Tenstorrent Blackhole y Wormhole mediante TT-NN y el runner `tensix-runner` v0.2.0 o superior.
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes.
- No se documenta soporte multilingüe ni modos de pensamiento o audio.

## Casos de uso

- Restauración de fotografías digitales de baja resolución: aplicar x2 o x4 sobre imágenes de 512x512 para obtener 1024x1024 o 2048x2048 con PSNR de 45,19 dB en bfp8, adecuado para archivo y reproducción.
- Escalado de assets en pipelines de producción gráfica: usar la variante bfp4 (2,293 GB) cuando el requisito es latencia y memoria reducida, aceptando una caída de PSNR a 30,94 dB.
- Inferencia en clústeres Tenstorrent: desplegar en Blackhole p300c con `tensix-runner` para servir superresolución sin GPU, con 0,103 s de mediana caliente a 512x512 y 0,573-0,590 s a 1024x1024.
- Integración en ComfyUI: el modelo base ofrece nodo de ComfyUI (`registry.comfy.org/nodes/kandinsky-imagesr`), y el pipeline diffusers permite incorporarlo a flujos de upscaling por lotes.
- Evaluación de cuantización en hardware: comparar bfp8 frente a bfp4 midiendo energía por imagen (5,5 J frente a 7,3 J a 512x512) para decidir el formato según balance precisión/consumo.
- Investigación en inferencia de difusión en aceleradores no convencionales: usar el paquete como referencia reproducible de TT-NN con `ttnn 0.83.0` y layout TILE.

## Benchmarks y rendimiento

Precisión de reconstrucción (x1/x2/x4, según model card):

| Variante | Tamaño (GB) | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs BFP8 `bfp8/` | 4,260 | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Xylolabs BFP4 `bfp4/` | 2,293 | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |

Rendimiento en Blackhole p300c (TT-QuietBox 2, single-step DiT forward, tensix-runner 2026-12-19, ttnn 0.83.0):

| Variante | Carga (s) | Resolución | Mediana caliente (s) | Potencia (W) | Energía (J/img) |
| --- | ---: | --- | ---: | ---: | ---: |
| BFP8 | 13,5 | 512x512 | 0,103 | 53,5 | 5,5 |
| BFP8 | 13,5 | 1024x1024 | 0,590 | 121,9 | 71,9 |
| BFP4 | 15,3 | 512x512 | 0,103 | 70,5 | 7,3 |
| BFP4 | 15,3 | 1024x1024 | 0,573 | 105,0 | 60,2 |

No se han publicado resultados de benchmarks de modelos de imagen comparables (FID, CLIP score) en la información disponible.

## Requisitos de hardware

- VRAM no aplicable: el paquete está pensado para acceleradores Tenstorrent, no para GPU NVIDIA/AMD.
- Hardware objetivo: chips Tenstorrent Blackhole y Wormhole (un único p300c cabe ambas variantes; 4,260 GB en bfp8 y 2,293 GB en bfp4).
- No cabe en GPU de consumo en su formato nativo, ya que el pilar de ejecución es `ttnn` con layout TILE; se requiere el runtime `tensix-runner` v0.2.0 o posterior.
- Opciones de despliegue: `tensix-runner` con descarga vía `hf download` de las carpetas `bfp8/` o `bfp4/`; el modelo base admite también despliegue diffusers en GPU convencional.
- Latencia y throughput medidos: 0,103 s por imagen a 512x512 en ambas variantes; 0,590 s (bfp8) y 0,573 s (bfp4) a 1024x1024. Carga inicial de 13,5 s y 15,3 s respectivamente.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Licencia | Hardware | PSNR |
| --- | --- | ---: | --- | --- | ---: |
| Kandinsky-ImageSR-2.0 (base BF16) | safetensors diffusers | 7,39 GiB | MIT (según paquete) | GPU estándar | no disponible |
| Xylolabs Kandinsky-ImageSR-2.0-Tenstorrent-Tensix BFP8 | safetensors tt-nn | 4,260 GB | MIT | Blackhole/Wormhole | 45,19 |
| Xylolabs Kandinsky-ImageSR-2.0-Tenstorrent-Tensix BFP4 | safetensors tt-nn | 2,293 GB | MIT | Blackhole/Wormhole | 30,94 |
| Xylolabs Kandinsky-ImageSR-2.0-GGUF / NVFP4 / MLX | múltiples | no disponible | MIT | CPU/NVIDIA/Apple | no disponible |

## Limitaciones y advertencias

- La variante bfp4 degrada la fidelidad de forma significativa: PSNR 30,94 dB frente a 45,19 dB en bfp8, con LPIPS 20 veces mayor; no se recomienda para aplicaciones que exijan preservación fiel de detalle.
- El paquete solo contiene pesos en formatos `bfloat8_b` y `bfloat4_b` diseñados para TT-NN; no es utilizable directamente en CUDA, ROCm ni MPS.
- No hay información disponible sobre sesgos del dataset subyacente, riesgo de alucinación visual ni comportamiento en rostros o texto dentro de la imagen.
- Licencia MIT permite uso comercial, pero Xylolabs declara ser un proyecto comunitario no afiliado ni respaldado por Tenstorrent Inc.; los nombres Blackhole, Wormhole y Tensix son marcas de Tenstorrent.
- Las métricas mostradas corresponden a un único paso de forward del DiT; el pipeline completo de difusión (26 timesteps) añade tiempo adicional no cuantificado en la model card.
- Requiere `tensix-runner` v0.2.0 o superior y `ttnn 0.83.0`; versiones anteriores del runtime no están soportadas según la información publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-tenstorrent-tensix/
- Repositorio del runner: https://github.com/XylolabsInc/tensix-runner
- Variantes GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Variantes MLX: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit · https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit · https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Demo del modelo base: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GitHub del modelo base: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web del laboratorio: https://kandinskylab.ai/
