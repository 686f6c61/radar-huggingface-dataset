# SUSSYEATING/SD-1.2-ConvRot

## Resumen

SD-1.2-ConvRot es un conjunto de checkpoints cuantizados en un solo archivo de Stable Diffusion 1.2, el modelo de difusion text-to-image de CompVis. Lo publica el usuario SUSSYEATING bajo el identificador `SUSSYEATING/SD-1.2-ConvRot` y se distribuye en tres niveles de cuantizacion: INT8, INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`). El objetivo es reducir el peso de los checkpoints para ejecutarlos de forma nativa en ComfyUI con kernels `comfy-kitchen`, manteniendo las capas Conv2d, el codificador de texto CLIP y el VAE en FP16.

El modelo hereda la arquitectura y capacidades de [CompVis/stable-diffusion-v1-2](https://huggingface.co/CompVis/stable-diffusion-v1-2), por lo que sigue siendo un modelo text-to-image de tipo latent diffusion con prompt en texto y resolucion nativa de 512x512. La relevancia practica esta en la reduccion de tamano (de 2.13 GB en FP16 a 1.75 GB en INT4) y en la compatibilidad directa con el nodo `Load Checkpoint` de ComfyUI, sin nodos adicionales. El repo ocupa 5.4 GB y acumula 576 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion model (latent diffusion) heredada de Stable Diffusion 1.2; Conv2d, CLIP text encoder y VAE en FP16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo text-to-image, no de lenguaje) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (diffusion-single-file) |

Tabla de checkpoints disponibles:

| Nivel | Archivo | Tamano | Reduccion vs FP16 / FP32 | Formato |
|---|---|---|---|---|
| INT8 ConvRot | `sd-v1-2-int8-convrot.safetensors` | 1.87 GB | -12.5% / -56.3% | `int8_tensorwise` |
| INT6 ConvRot | `sd-v1-2-int6-convrot.safetensors` | 1.82 GB | -14.9% / -57.4% | `w6a8_int8` |
| INT4 ConvRot | `sd-v1-2-int4-convrot.safetensors` | 1.75 GB | -18.0% / -59.0% | `asym_w4a8_int8` |

## Arquitectura y entrenamiento

Se trata de una derivacion cuantizada de Stable Diffusion 1.2, un modelo de difusion latente con un UNet como denoiser y un codificador de texto CLIP para condicionamiento. Los tres checkpoints aplican la tecnica denominada ConvRot, que segun la model card mantiene un unico ancho de bits por tier, sin capas mixtas con respaldo a INT8. Las capas Conv2d, el CLIP text encoder y el VAE permanecen en FP16, de modo que solo se cuantiza parte del peso total.

No se describe en la informacion disponible un proceso de entrenamiento nuevo: los pesos proceden del modelo base `CompVis/stable-diffusion-v1-2` y el trabajo del autor consiste en la cuantizacion y el empaquetado para ComfyUI (requiere CUDA y `comfy-kitchen`). No se detallan datos de entrenamiento originales (numero de tokens, composicion del dataset ni uso de RLHF/DPO) en la model card.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion nativa de 512x512, incluido formato no cuadrado (768x512 y 512x768 segun las comparativas).
- Inicializacion imagen a imagen (I2I), segun la evaluacion publicada (2 casos de I2I fotografico).
- Ejecucion nativa en ComfyUI con el nodo `Load Checkpoint` (ComfyUI >= v0.45.0) mediante kernels `comfy-kitchen`.
- Tres niveles de precision/compresion seleccionables: INT8, INT6 e INT4.
- Comparativas visuales y flujos de trabajo incluidos en el repositorio (T2I 512px, paisaje, macro, urbano, widescreen y vertical).
- No se describen capacidades de vision, audio ni tool calling: la etiqueta de pipeline es `text-to-image`.

## Casos de uso

- Generacion de imagenes en produccion con GPU limitada: los checkpoints INT8/INT6 ocupan entre 1.82 y 1.87 GB y permiten ejecutar SD 1.2 en tarjetas consumer, reduciendo el consumo de VRAM frente al FP16 de 2.13 GB.
- Flujos de ComfyUI sin cambios: al cargarse con el nodo estandar `Load Checkpoint`, cualquier workflow existente de SD 1.x puede apuntar al checkpoint cuantizado sin instalar nodos adicionales.
- Prototipado rapido de interfaces de generacion de imagenes: el peso reducido acelera el despliegue de entornos de pruebas en maquinas de 12 GB o menos.
- Generacion de miniaturas y assets para web con requisitos de almacenamiento restringidos: el tier INT4 (1.75 GB) minimiza el repositorio de modelos en disco.
- Trabajos de comparativa de calidad de cuantizacion: el repositorio publica metricas (cosine, SSIM, PSNR, LPIPS) frente a FP16 y BF16, lo que permite reproducir la evaluacion.
- Experimentos de imagen a imagen con checkpoints comprimidos: la evaluacion incluye casos I2I, y las cuantizaciones INT8/INT6 conservan altas metricas de similitud estructural (SSIM 0.96 y 0.92 de media).
- Escenarios de licencia compatible con CreativeML Open RAIL-M: uso comercial permitido siempre que se acepten y transmitan las restricciones de uso del licenciamiento.

## Benchmarks y rendimiento

Evaluacion publicada en la model card sobre una RTX 5070 de 12 GB con 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos), comparada frente a FP16 de `CompVis/stable-diffusion-v1-2`:

| Nivel | Cosine media / min | SSIM media / min | PSNR media / min | LPIPS media | Tiempo caliente/imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1.91 s |
| BF16 (referencia) | 0.99767 / 0.99495 | 0.94878 / 0.84262 | 30.24 / 22.28 dB | 0.0270 | 1.95 s |
| INT8 ConvRot | 0.99765 / 0.98910 | 0.96393 / 0.93201 | 30.58 / 23.04 dB | 0.0175 | 2.12 s |
| INT6 ConvRot | 0.99713 / 0.99457 | 0.92286 / 0.79549 | 27.09 / 17.11 dB | 0.0356 | 3.42 s |
| INT4 ConvRot | 0.98390 / 0.96555 | 0.75713 / 0.57614 | 20.20 / 15.22 dB | 0.1418 | 3.28 s |

## Requisitos de hardware

- VRAM estimada: los checkpoints pesan 1.75-1.87 GB en disco; en inferencia se anade el overhead del CLIP y del VAE en FP16 y los tensores intermedios, por lo que en tarjetas de 8-12 GB cabe con holgura.
- GPU recomendadas: RTX 5070 12 GB (donde se midieron los timings), tarjetas consumer de 8 GB o mas con CUDA; no se indican requisitos para A100/H100.
- Cabe en GPU consumer: si, al menos en tarjetas CUDA de 12 GB segun la evaluacion; no hay dato explicito para 6-8 GB.
- Requisito de despliegue: ComfyUI >= v0.45.0 con GPU CUDA y soporte de `comfy-kitchen`; no se documentan vLLM, llama.cpp, Ollama ni TGI (son modelos de difusion).
- Latencia: 1.91 s (FP16) frente a 2.12 s (INT8), 3.42 s (INT6) y 3.28 s (INT4) por imagen en caliente, con 30 pasos `euler`/`normal` en la RTX 5070. No hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.2-ConvRot (este) | SD 1.2 cuantizado (INT8/INT6/INT4) | 1.75-1.87 GB | 512x512 (nativa) | CreativeML Open RAIL-M | Hugging Face, ComfyUI >= v0.45.0 con `comfy-kitchen` |
| CompVis/stable-diffusion-v1-2 | SD 1.2 FP16/FP32 | 2.13 GB / 4.27 GB | 512x512 | CreativeML Open RAIL-M | Hugging Face y pipelines estandar |
| SUSSYEATING/SD-1.5-ConvRot | SD 1.5 cuantizado ConvRot | no disponible | 512x512 | CreativeML Open RAIL-M | Repositorio hermano del mismo autor |
| SUSSYEATING/SD-1.4-ConvRot | SD 1.4 cuantizado ConvRot | no disponible | 512x512 | CreativeML Open RAIL-M | Repositorio hermano del mismo autor |

Se omiten modelos cuantizados de terceros porque la informacion proporcionada no incluye sus datos.

## Limitaciones y advertencias

- El modelo es una cuantizacion de SD 1.2: hereda las limitaciones de calidad del modelo base, menor a los modelos posteriores y sin capacidades equivalentes a SDXL o modelos actuales.
- El tier INT4 degrada notablemente la calidad: SSIM media de 0.757, LPIPS de 0.1418 y PSNR minima de 15.22 dB. Es adecuado solo cuando la fidelidad es secundaria.
- El tier INT6 es mas lento que INT8 (3.42 s frente a 2.12 s) y tiene peores metricas que INT8, por lo que conviene elegir INT8 si se dispone de VRAM suficiente.
- La ejecucion depende de ComfyUI >= v0.45.0 con GPU CUDA y kernels `comfy-kitchen`; no hay documentacion de uso fuera de ComfyUI.
- La licencia CreativeML Open RAIL-M incluye restricciones de uso (Attachment A) y exige transmitir `LICENSE.md` y `NOTICE` en cualquier redistribucion.
- No hay informacion sobre sesgos ni tasas de alucinacion visual especificas de estos checkpoints.
- El modelo solo genera imagenes en tamaños compatibles con SD 1.x; no se documenta soporte multilingue de prompts ni resoluciones superiores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-2
- Repositorio hermano SD-1.5-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Repositorio hermano SD-1.4-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
- Repositorio hermano SD-1.3-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
- Repositorio hermano SD-1.1-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Licencia en el repositorio: `./LICENSE.md`
- Aviso de atribucion: `./NOTICE`
- Informes de metricas: `./metrics/sd_v1_2_int8.json`, `./metrics/sd_v1_2_int6.json`, `./metrics/sd_v1_2_int4.json`
- Flujo de trabajo T2I 512px: `./workflows/sd_1_2_t2i.json` y `./workflows/sd_1_2_t2i.png`
