# pocis/Qwen-Image-2.1-PixelHead

## Resumen

Qwen-Image-2.1-PixelHead es un decodificador de píxeles ("pixel head") para el modelo de generación de imágenes Qwen-Image-2.1, desarrollado por el usuario pocis. Sustituye al VAE oficial de 644 MB del modelo base por una red ligera de ~79 MiB en bf16 que proyecta directamente el latente denoised a píxeles RGB(A), reduciendo la latencia de decodificación en un factor de hasta 17,9x con respecto al VAE oficial en una NVIDIA L4.

La versión destacada, v0.3, emplea una arquitectura de wavelets de Haar 2D: predice los subbandas (LL, LH, HL, HH) a 512x512 y reconstruye 1024x1024 mediante una iDWT analítica sin parámetros. Incluye además una rama de superresolución 2x (1024 a 2048) en la variante v0.1 x2 y soporte RGBA.

Es relevante porque ataca el cuello de botella de decodificación en pipelines de text-to-image de alta resolución, permitiendo iterar semillas y generar lotes con mucha menor latencia y VRAM de activación, manteniendo una fidelidad de píxel competitiva (33,81 dB PSNR frente a la referencia del VAE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador directo de píxeles con wavelets de Haar 2D (WaveletConvBlock2d + iDWT analítica) y LatentSpatialHighway multi-escala; variante v0.1 basada en ConvNeXt sin skip + PixelShuffle |
| Parametros totales | 41,43 M (checkpoint v0.3 FP32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre latentes de imagen) |
| Tipos de cuantizacion | BF16 y FP32 (no se documentan GGUF ni INT8) |
| Idiomas soportados | Inglés (en) y chino (zh) para los prompts del modelo base |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cabezal de decodificación de píxeles que se acopla al modelo base Qwen/Qwen-Image-2.1. En la versión v0.3, la red predice los cuatro subbandas de una transformada wavelet de Haar 2D a resolución 512x512 usando capas WaveletConvBlock2d sin normalización, y aplica una iDWT analítica de cero parámetros para reconstruir la imagen a 1024x1024. Un módulo LatentSpatialHighway extrae características espaciales 3x3 del latente denoised de 64 canales hacia las rejillas de 8px, 4px y 2px para mejorar el detalle fino (texto pequeño, grabados, tramas).

El entrenamiento combina destilación de un solo paso con teacher forcing sobre un ReplayBuffer frente a VAE(x̂0), y un refinamiento adversarial tipo PatchGAN en el dominio de alta frecuencia (LH, HL, HH) con la componente LL desconectada (detached) para no penalizar el PSNR. La arquitectura y el pipeline se inspiran en el trabajo de Seunghyun Ji (anima_lora, anima_pixel_decoder) y en la formulación de lectura directa de píxeles de FastFrames (arXiv:2611.23226).

## Capacidades

- Decodificación de latentes de Qwen-Image-2.1 a imágenes RGB a 1024x1024 (y 2048x2048 en la variante x2).
- Salida RGBA (canal alfa) en las variantes que lo soportan.
- Superresolución single-pass 2x mediante el parámetro output_scale (variante v0.1 x2).
- Reconstrucción de alta fidelidad en texto pequeño, retratos y grabados/tramas finas.
- Integración como nodo de ComfyUI (ComfyUI-QwenImage21-PixelHead v1.3.0+), con workflows EN y ZH sin VAE.
- No es un modelo generativo autónomo: requiere el modelo base Qwen-Image-2.1 y su latente denoised como entrada.

## Casos de uso

- Iteración rápida de semillas en ComfyUI: usar la variante v0.1 Fast (7,77 ms en L4) para explorar muchas semillas y luego decodificar la elegida con v0.3 Wavelet para máxima fidelidad.
- Producción de text-to-image a 1024x1024 con menor latencia: sustituir el VAE oficial de 644 MB por el pixel head de 79 MiB reduce el tiempo de decodificación de 671 ms a 37,5 ms en L4, útil en servicios con muchas peticiones concurrentes.
- Generación de imágenes con transparencia (RGBA): pipelines que necesitan canal alfa (stickers, assets de UI, composición) pueden usar las variantes RGBA sin post-procesado adicional.
- Superresolución 1024 a 2048 en un solo paso: la variante x2 permite ampliar imágenes generadas sin un modelo de upscaling independiente.
- Renderizado de texto pequeño y grabados: el LatentSpatialHighway y el refinamiento wavelet mejoran el detalle en tipografía pequeña (33,61 dB PSNR) y tramas de 1px (+0,56 dB sobre v0.2), adecuado para carteles, etiquetas y grabados.
- Investigación sobre decodificadores directos de píxeles: el repo incluye checkpoints v0.1, v0.2 y v0.3 en BF16 y FP32, útiles para comparar arquitecturas (lineal 8x8, pirámide 1px, wavelet de Haar) en el mismo pipeline.

## Benchmarks y rendimiento

Evaluación sobre 1024x1024 en un split held-out multi-step en NVIDIA L4 (8s Turbo, 20s CFG=3.5, 24s CFG=4.5):

| Decoder | Tamano BF16 | Latencia 1024² (L4) | Speedup | PSNR global | LPIPS-VGG global | Retrato PSNR/LPIPS | Texto pequeno PSNR/LPIPS | Grabado PSNR/LPIPS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| VAE oficial Qwen-Image 2.1 | 644,2 MiB | 671,57 ms | 1,0x | referencia | 0,0000 | referencia | referencia | referencia |
| PixelHead v0.3 (Haar Wavelet) | 79,3 MiB | 37,51 ms | 17,9x | 33,81 dB | 0,0736 | 39,17 / 0,0572 | 33,61 / 0,0727 | 27,41 / 0,0987 |
| PixelHead v0.2 (piramide 1px) | 78,5 MiB | 115,05 ms | 5,8x | 33,02 dB | 0,0808 | 38,25 / 0,0630 | 32,80 / 0,0792 | 26,85 / 0,1107 |
| PixelHead v0.1 (lineal 8x8) | 48,8 MiB | 7,77 ms | 86,4x | 32,62 dB | 0,1272 | 37,29 / 0,1211 | 32,50 / 0,1235 | 26,82 / 0,1490 |

La v0.3 reduce la VRAM de activación un 44,2% respecto a v0.2 (504 MiB frente a 904 MiB) y mejora el PSNR en +0,79 dB sobre v0.2 y +1,19 dB sobre v0.1, con LPIPS-VGG un 42,1% menor que v0.1. La variante v0.1 Fast alcanza 3,4 ms en A100.

## Requisitos de hardware

- VRAM de inferencia: el pixel head añade ~79 MiB de pesos en BF16 (158 MiB en FP32) más la VRAM de activación (504 MiB en v0.3 frente a 904 MiB en v0.2), además de la VRAM del modelo base Qwen-Image-2.1 y del pipeline de difusión.
- GPU recomendadas: NVIDIA L4 (referencia de los benchmarks), A100 para máxima velocidad (v0.1 Fast en 3,4 ms).
- Cabe en GPU de consumo: sí, siempre que el modelo base Qwen-Image-2.1 quepa; el pixel head por sí solo es muy ligero.
- Opciones de despliegue: ComfyUI mediante el nodo ComfyUI-QwenImage21-PixelHead (v1.3.0+), disponible también vía Comfy Registry; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un decodificador de imagen).
- Latencia y throughput: 37,51 ms por imagen 1024x1024 en L4 con v0.3; 7,77 ms con v0.1 Fast; 115,05 ms con v0.2.

## Comparativa con modelos similares

| Modelo | Tamano | Latencia 1024² (L4) | PSNR global | LPIPS-VGG | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PixelHead v0.3 (este) | 79,3 MiB | 37,51 ms | 33,81 dB | 0,0736 | MIT | Hugging Face + ComfyUI |
| VAE oficial Qwen-Image 2.1 | 644,2 MiB | 671,57 ms | referencia | 0,0000 | según modelo base | integrado en Qwen-Image 2.1 |
| PixelHead v0.2 | 78,5 MiB | 115,05 ms | 33,02 dB | 0,0808 | MIT | mismo repo |
| PixelHead v0.1 Fast | 48,8 MiB | 7,77 ms | 32,62 dB | 0,1272 | MIT | mismo repo |
| anima_pixel_decoder (sorryhyun) | no disponible | no disponible | no disponible | no disponible | MIT | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo independiente: depende del modelo base Qwen/Qwen-Image-2.1 y de su latente denoised; no puede usarse sin él.
- El PSNR y el LPIPS son métricas de reconstrucción frente al VAE oficial, no de calidad perceptual absoluta; pueden no reflejar la preferencia humana en todos los dominios.
- El rendimiento se ha medido en un split held-out concreto (multi-step, 8s Turbo, 20s CFG=3.5, 24s CFG=4.5) en NVIDIA L4; el comportamiento en otros schedulers, resoluciones o GPUs puede variar.
- Requiere actualizar el nodo ComfyUI a v1.3.0+ para cargar los pesos v0.3; versiones anteriores no son compatibles.
- Los idiomas de los prompts están limitados a inglés y chino por el modelo base.
- El repo tiene 0 descargas y 33 likes en el momento de la consulta; es un proyecto reciente (creado el 22 de noviembre de 2026) con validación comunitaria limitada.
- Riesgo de artefactos en dominios no cubiertos por el entrenamiento (texturas muy finas, escenas con movimiento o vídeo); el refinamiento adversarial se limita a alta frecuencia y podría introducir artefactos locales.
- La licencia MIT cubre el pixel head, pero el uso del modelo base Qwen-Image-2.1 está sujeto a su propia licencia, que debe revisarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/pocis/Qwen-Image-2.1-PixelHead
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Nodo ComfyUI (GitHub): https://github.com/Wither033/ComfyUI-QwenImage21-PixelHead
- Comfy Registry: https://registry.comfy.org/publishers/wither033/nodes/comfyui-qwenimage21-pixelhead
- Paper FastFrames (arXiv:2611.23226): https://arxiv.org/abs/2611.23226
- Trabajo original de Seunghyun Ji: https://huggingface.co/sorryhyun
- anima_pixel_decoder: https://huggingface.co/sorryhyun/anima-pixel-decoder
- ComfyUI-Anima-PixelDecoder: https://github.com/sorryhyun/ComfyUI-Anima-PixelDecoder
