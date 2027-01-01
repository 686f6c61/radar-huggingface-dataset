# SUSSYEATING/PixArt-Sigma-XL-2-1024-MS-ConvRot

## Resumen

PixArt-Sigma-XL-2-1024-MS-ConvRot es una colección de checkpoints de difusion cuantizados en un solo archivo del modelo PixArt-Sigma-XL-2-1024-MS (desarrollado originalmente por PixArt-alpha), publicados por el usuario SUSSYEATING. El modelo original resuelve la generacion de imagenes a partir de texto (text-to-image) con soporte nativo de 1024x1024 y resoluciones multi-aspecto como 1280x768, usando una arquitectura transformer de difusion con codificador de texto T5-XXL y VAE de SDXL.

Esta variante aplica cuantizacion ConvRot en tres niveles (INT8, INT6 e INT4) sobre las 196 capas lineales de los bloques transformer, manteniendo los embedders y la proyeccion de salida en BF16. Su relevancia actual radica en que son ficheros drop-in para ComfyUI que se ejecutan sobre los kernels CUDA de comfy-kitchen sin nodos personalizados, reduciendo el peso de 1.221,8 MB (BF16) a entre 628,94 MB (INT8) y 368,89 MB (INT4), lo que facilita la inferencia en GPU de consumo con 8-12 GB de VRAM.

El repositorio tiene 1,5 GB, 114 descargas y 0 likes, con licencia openrail++ y actualizacion del 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (PixArt-Sigma) con codificador de texto T5-XXL y VAE SDXL |
| Parametros totales | No disponible (checkpoint single-file de 368,89-628,94 MB segun cuantizacion; el base BF16 pesa 1.221,8 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (soporta prompts largos; sin cifra concreta en la informacion) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`), ademas de BF16 y FP32 del modelo base |
| Idiomas soportados | No disponible |
| Licencia | openrail++ |
| Formato de pesos | safetensors (single-file para `ComfyUI/models/diffusion_models/`) |

## Arquitectura y entrenamiento

El modelo subyacente, PixArt-Sigma-XL-2-1024-MS, es un transformer de difusion texto-a-imagen con formato de latente SDXL y 196 capas lineales distribuidas en bloques transformer. La cuantizacion ConvRot convierte estas 196 capas lineales a un unico ancho de bit por checkpoint (sin capas mixtas): INT8 con esquema tensorwise, INT6 con activaciones/entrada INT8 y pesos de 6 bits (`w6a8_int8`), e INT4 asimetrico con activaciones INT8 (`asym_w4a8_int8`). Los embedders de patch, caption y timestep, junto con la proyeccion de salida, permanecen en BF16.

Los pesos originales en FP32 se cuantizaron a partir del modelo upstream. No hay datos de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada. La innovacion tecnica de esta variante es la integracion nativa con `comfy-kitchen` (kernels CUDA) para ejecutar los checkpoints directamente desde el `UNETLoader` de ComfyUI sin nodos personalizados.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) a 1024x1024 y resoluciones multi-aspecto (1280x768, 768x1280, etc.).
- Image-to-image con control de denoising (por ejemplo, `denoise=0.65`).
- Soporte de prompts largos gracias al codificador T5-XXL.
- Integracion directa en ComfyUI mediante `Load Diffusion Model` (`UNETLoader`, ComfyUI >= v0.45.0) con autodeteccion como `PixArtSigma`.
- Compatibilidad con SDXL VAE y con `Load CLIP` tipo `pixart` (T5-XXL).
- Ejecucion sobre kernels CUDA de `comfy-kitchen` con cero nodos personalizados.
- No se describen capacidades de tool calling, agentes, razonamiento multietapa ni multilingues (el modelo es de difusion de imagenes).

## Casos de uso

- Generacion de ilustraciones a 1024x1024 en entornos de consumo: el checkpoint INT8 (628,94 MB) mantiene una similitud coseno de 0,98450 frente al BF16 y reduce el tiempo por imagen de 6,44 s a 5,13 s, adecuado para nodos locales con GPU RTX de 8-12 GB.
- Flujos de trabajo en ComfyUI sin nodos adicionales: se carga el `.safetensors` en `ComfyUI/models/diffusion_models/` y se usa el `UNETLoader` estandar con T5-XXL y VAE SDXL, lo que simplifica la reproducibilidad de pipelines existentes.
- Generacion multi-aspecto para redes sociales o diseno editorial: el modelo conserva resoluciones 1280x768 y 768x1280 con similitud coseno de 0,98428 (INT8) frente al BF16.
- Edicion o variacion de imagenes existentes (image-to-image): con `denoise=0.65` y 20 pasos, el INT8 alcanza coseno 0,98660 y SSIM 0,9042 frente al BF16.
- Despliegue en servidores con VRAM limitada: la cuantizacion INT4 reduce el peso a 368,89 MB y el pico de VRAM a 2,89 GB, aunque con perdida de calidad notable (coseno 0,92442, LPIPS 0,2272).
- Prototipado de modelos de difusion cuantizados: el repositorio incluye comparativas visuales (T2I, multi-aspecto, I2I) y un JSON de metricas por caso que sirven para evaluar el compromiso calidad-eficiencia antes de adoptar la cuantizacion.
- Investigacion en compresion de transformers de difusion: los checkpoints permiten analizar el efecto de INT8/INT6/INT4 con un mismo esquema ConvRot y una metodologia de evaluacion reproducible (14 casos, 20 pasos, `dpmpp_2m`/`karras`, `CFG=4.5`).

## Benchmarks y rendimiento

Evaluacion realizada en RTX 5070 de 12 GB sobre 14 casos nativos de ComfyUI (8 T2I 1024x1024, 4 multi-aspecto y 2 I2I), comparando frente al BF16 (`PixArt-alpha/PixArt-Sigma-XL-2-1024-MS`, 20 pasos, `dpmpp_2m`/`karras`, `CFG=4.5`).

| Tier | Coseno medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo/imagen 1024x1024 | Media 14 casos | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 baseline | ref | ref | ref | ref | 6,44 s | 6,33 s | 3,75 GB |
| INT8 ConvRot | 0,98450 | 0,8847 | 25,19 dB | 0,0684 | 5,13 s (1,26x) | 5,01 s (1,26x) | 3,15 GB |
| INT6 ConvRot | 0,98059 | 0,8604 | 23,58 dB | 0,0862 | 10,15 s | 9,98 s | 3,04 GB |
| INT4 ConvRot | 0,92442 | 0,7119 | 18,07 dB | 0,2272 | 9,85 s | 9,67 s | 2,89 GB |

Desglose por capacidad (resumen del autor):

| Tier | T2I 1024x1024 (8 casos) | Multi-aspecto (4 casos) | I2I denoise=0,65 (2 casos) |
|---|---|---|---|
| INT8 ConvRot | Cos 0,98409 / SSIM 0,8950 / 25,99 dB / LPIPS 0,0651 | Cos 0,98428 / SSIM 0,8546 / 23,30 dB / LPIPS 0,0742 | Cos 0,98660 / SSIM 0,9042 / 25,75 dB / LPIPS 0,0704 |
| INT6 ConvRot | Cos 0,98215 / SSIM 0,8788 / 24,27 dB / LPIPS 0,0774 | Cos 0,97677 / SSIM 0,8114 / 21,80 dB / LPIPS 0,1042 | Cos 0,98201 / SSIM 0,8850 / 24,42 dB / LPIPS 0,0853 |
| INT4 ConvRot | Cos 0,92293 / SSIM 0,7288 / 18,05 dB / LPIPS 0,2241 | Cos 0,92111 / SSIM 0,6504 / 17,55 dB / LPIPS 0,2299 | Cos 0,93701 / SSIM 0,7673 / 19,22 dB / LPIPS 0,2339 |

No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible (no aplican a un modelo de difusion).

## Requisitos de hardware

- VRAM pico medida por el autor en RTX 5070 (12 GB): 3,75 GB (BF16), 3,15 GB (INT8), 3,04 GB (INT6) y 2,89 GB (INT4).
- GPU recomendadas: cualquier GPU CUDA compatible con `comfy-kitchen`. El autor valido en RTX 5070 de 12 GB; por el pico de VRAM inferior a 4 GB cabe en practicamente cualquier GPU de consumo reciente (serie RTX 30/40/50 con 8 GB o mas), aunque no hay datos publicados para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, segun el pico de VRAM medido (2,89-3,75 GB) seria viable incluso en tarjetas de 6-8 GB, siempre que se ejecute con los kernels `comfy-kitchen` y ComfyUI >= v0.45.0.
- Opciones de despliegue: ComfyUI nativo con `UNETLoader` (Load Diffusion Model), `Load CLIP` tipo `pixart` con T5-XXL y `Load VAE` con SDXL VAE. El formato `diffusion-single-file` y la dependencia de `comfy-kitchen` implican que no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI (son frameworks de LLM, no aplicables).
- Latencia y throughput medidos: por imagen 1024x1024, 5,13 s el INT8, 10,15 s el INT6 y 9,85 s el INT4, frente a 6,44 s del BF16; media de los 14 casos de 5,01 s (INT8), 9,98 s (INT6) y 9,67 s (INT4). Solo el INT8 mejora el tiempo del BF16 (1,26x); INT6 e INT4 resultan mas lentos pese a ocupar menos memoria.

## Comparativa con modelos similares

| Modelo | Formato/tamano | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixArt-Sigma-XL-2-1024-MS-ConvRot INT8 | Single-file safetensors, 628,94 MB | 1024x1024 y multi-aspecto, T5-XXL | Cos 0,98450 frente a BF16 | openrail++ | Hugging Face (SUSSYEATING), 114 descargas |
| PixArt-Sigma-XL-2-1024-MS-ConvRot INT6 | Single-file safetensors, 517,49 MB | Identico al anterior | Cos 0,98059 frente a BF16 | openrail++ | Hugging Face (SUSSYEATING) |
| PixArt-Sigma-XL-2-1024-MS-ConvRot INT4 | Single-file safetensors, 368,89 MB | Identico al anterior | Cos 0,92442 frente a BF16 | openrail++ | Hugging Face (SUSSYEATING) |
| PixArt-alpha/PixArt-Sigma-XL-2-1024-MS (base BF16) | 1.221,8 MB (FP32: 2.443,5 MB) | 1024x1024 y multi-aspecto | Referencia de calidad | openrail++ | Hugging Face (PixArt-alpha) |

No se dispone en la informacion proporcionada de comparativas con otros modelos de difusion cuantizados (por ejemplo, otras cuantizaciones de SDXL o Flux); no disponible.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada notablemente la calidad: coseno 0,92442, SSIM 0,7119, PSNR 18,07 dB y LPIPS 0,2272 frente al BF16; la perdida es especialmente visible en multi-aspecto (SSIM 0,6504).
- INT6 e INT4 son mas lentos que el BF16 en la medicion del autor (9,98 s y 9,67 s frente a 6,33 s de media), por lo que el ahorro de VRAM no se traduce en velocidad.
- Requiere ComfyUI >= v0.45.0 y kernels CUDA de `comfy-kitchen`; no se documenta soporte para CPU, ROCm ni otros backends de inferencia.
- El esquema de cuantizacion es estricto por checkpoint (196/196 capas al mismo ancho de bits, sin capas mixtas), lo que limita el ajuste fino de precision.
- El modelo base es de difusion de imagenes: no tiene capacidades de lenguaje, razonamiento, tool calling ni multilingues; los idiomas soportados no estan documentados.
- Riesgo de artefactos visuales y posible sobre-enfoque de textura en el paso final con VAE SDXL, segun recomienda el autor usar `dpmpp_2m` y `karras`.
- Licencia openrail++: conviene revisar sus condiciones de uso comercial y las del modelo base antes de desplegar en produccion.
- Repositorio con 0 likes y 114 descargas, actualizado recientemente (31 de diciembre de 2026): la validacion externa es limitada.
- No se incluyen datos del dataset de entrenamiento ni de sesgos; no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/PixArt-Sigma-XL-2-1024-MS-ConvRot
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-1024-MS
- Checkpoints:
  - `pixart-sigma-xl-2-1024-ms-int8-convrot.safetensors` (628,94 MB)
  - `pixart-sigma-xl-2-1024-ms-int6-convrot.safetensors` (517,49 MB)
  - `pixart-sigma-xl-2-1024-ms-int4-convrot.safetensors` (368,89 MB)
- Metricas: `metrics/pixart_sigma_xl_2_1024_ms_eval_summary.json`
- Workflows ComfyUI: `workflows/pixart_sigma_xl_2_1024_ms_t2i.json` y `workflows/pixart_sigma_xl_2_1024_ms_t2i.png`
- Comparativas visuales: `comparisons/pixart_sigma_xl_2_1024_ms_t2i_1024_part1_4way.png`, `comparisons/pixart_sigma_xl_2_1024_ms_t2i_1024_part2_4way.png`, `comparisons/pixart_sigma_xl_2_1024_ms_multiaspect_4way.png`, `comparisons/pixart_sigma_xl_2_1024_ms_i2i_1024_4way.png`
- VAE recomendado: https://huggingface.co/stabilityai/sdxl-vae
