# SUSSYEATING/PixArt-Sigma-XL-2-1024-MS-ConvRot

## Resumen

PixArt-Sigma-XL-2-1024-MS-ConvRot es un paquete de checkpoints cuantizados del modelo de difusion PixArt-Sigma-XL-2-1024-MS, publicado por el usuario SUSSYEATING en Hugging Face. El modelo original lo desarrolla PixArt-alpha (Huawei Noah's Ark Lab y colaboradores) y es una arquitectura transformer de difusion orientada a generacion texto-a-imagen de alta resolucion (1024x1024) con soporte de prompts largos.

Lo relevante de esta publicacion es la cuantizacion ConvRot aplicada a las 196 capas lineales de los bloques transformer, con tres niveles disponibles: INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`). Cada fichero es un single-file safetensors que funciona como drop-in directo en ComfyUI sin nodos personalizados, ejecutando sobre kernels CUDA de comfy-kitchen y reduciendo el peso del checkpoint desde 1.221,8 MB en BF16 hasta 368,89 MB en INT4.

Su relevancia actual radica en que permite ejecutar generacion texto-a-imagen de 1024x1024 en GPUs de consumo con menos VRAM (hasta 2,89 GB en pico para INT4 y 3,15 GB para INT8) e incluso mejora el tiempo por imagen en INT8 (5,13 s frente a 6,44 s del baseline BF16 en una RTX 5070 de 12 GB), manteniendo una fidelidad visual alta (coseno 0,9845, SSIM 0,8847, PSNR 25,19 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (PixArt-Sigma XL-2) con bloques lineales cuantizados ConvRot |
| Parametros totales | no disponible |
| Parametros activos | no es MoE |
| Longitud de contexto | no disponible (soporte de prompts largos; ventana de texto delegada a T5-XXL) |
| Tipos de cuantizacion | INT8 tensorwise, INT6 (w6a8_int8), INT4 (asym_w4a8_int8) |
| Idiomas soportados | no disponibles |
| Licencia | openrail++ (CreativeML Open RAIL++-M) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

Notas adicionales de especificaciones: el repo ocupa 1,5 GB en total; cada tier corresponde a un fichero de 628,94 MB (INT8), 517,49 MB (INT6) y 368,89 MB (INT4), frente a 1.221,8 MB del BF16 upstream y 2.443,5 MB del FP32. Los embedders de patch, caption, timestep y la proyeccion final se mantienen en BF16.

## Arquitectura y entrenamiento

La arquitectura subyacente es PixArt-Sigma XL-2 en su variante 1024-MS: un transformer de difusion con formacion de latentes en formato SDXL, pensado para generacion texto-a-imagen de alta resolucion y prompts largos. Este repositorio no entrena el modelo, sino que parte de los pesos FP32 del modelo upstream y los cuantiza capa por capa con ConvRot, aplicando un unico ancho de bit a las 196/196 capas lineales de los bloques transformer y sin capas de fallback en precision mixta.

El proceso de cuantizacion conserva embedders y proyeccion final en BF16. No se documenta en la informacion disponible el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF/DPO, ya que esto corresponde al modelo base y no se describe en esta model card.

## Capacidades

- Generacion texto-a-imagen a 1024x1024, con soporte de prompts largos.
- Generacion multi-aspecto (por ejemplo 1280x768 y 768x1280).
- Image-to-image (evaluado con denoise=0.65).
- Integracion nativa en ComfyUI como `PixArtSigma` (formato latente SDXL) mediante `Load Diffusion Model` (`UNETLoader`), sin nodos personalizados.
- Ejecucion sobre kernels CUDA de comfy-kitchen.
- Requiere codificador de texto T5-XXL (`Load CLIP`, type = pixart) y VAE SDXL.
- No se documentan capacidad de edicion basada en instrucciones, control de inpainting, audio ni tool calling.

## Casos de uso

- Generacion de ilustraciones a 1024x1024 en estaciones de trabajo locales: en ComfyUI, cargando el fichero INT8 o INT6, se obtienen imagenes nativas de alta resolucion con prompts largos, adecuado porque el modelo esta pensado para ese rango y reduce VRAM frente al BF16.
- Despliegue en GPUs de consumo de 8-12 GB: con INT6 o INT4 (pico de 3,04 GB y 2,89 GB respectivamente en una RTX 5070) se puede generar T2I 1024x1024 en un PC domestico, util para creadores que no tienen GPUs de centro de datos.
- Generacion multi-aspecto para redes sociales y banners: usar 1280x768 y 768x1280 nativamente, manteniendo la calidad de composicion sin recortes posteriores.
- Ilustracion con image-to-image: reorientar o refinar imagenes existentes con denoise=0.65, util para concept art, mockups y variaciones de un diseño base.
- Prototipado de pipelines de generacion en produccion con presupuesto de memoria restringido: la fidelidad INT8 (PSNR 25,19 dB, SSIM 0,8847) permite sustituir el BF16 en entornos donde el ahorro de memoria (-48,5%) importa mas que el pixel-perfect.
- Evaluacion rapida de prompts en investigacion: las comparativas publicadas con 20 pasos, `dpmpp_2m`/`karras` y CFG=4.5 permiten reproducir experimentos en un hardware asequible.
- Integracion en flujos ComfyUI existentes sin migracion: al ser drop-in con deteccion automatica de tipo `PixArtSigma`, se reutilizan workflows previos de PixArt-Sigma sin cambios de nodos.

## Benchmarks y rendimiento

Resultados medidos en RTX 5070 12 GB sobre 14 casos no vistos en ComfyUI nativo (8 T2I 1024x1024, 4 multi-aspecto, 2 I2I con denoise=0.65), 20 pasos, `dpmpp_2m`/`karras`, CFG=4.5, comparados contra el BF16 de referencia:

| Tier | Coseno medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo 1024x1024 | Tiempo medio 14 casos | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 baseline | ref | ref | ref | ref | 6,44 s | 6,33 s | 3,75 GB |
| INT8 ConvRot | 0,98450 | 0,8847 | 25,19 dB | 0,0684 | 5,13 s (1,26x) | 5,01 s (1,26x) | 3,15 GB |
| INT6 ConvRot | 0,98059 | 0,8604 | 23,58 dB | 0,0862 | 10,15 s | 9,98 s | 3,04 GB |
| INT4 ConvRot | 0,92442 | 0,7119 | 18,07 dB | 0,2272 | 9,85 s | 9,67 s | 2,89 GB |

Desglose por capacidad (coseno / SSIM / PSNR / LPIPS):

| Tier | T2I 1024x1024 (8) | Multi-aspecto (4) | I2I denoise=0.65 (2) |
|---|---|---|---|
| INT8 | 0,98409 / 0,8950 / 25,99 dB / 0,0651 | 0,98428 / 0,8546 / 23,30 dB / 0,0742 | 0,98660 / 0,9042 / 25,75 dB / 0,0704 |
| INT6 | 0,98215 / 0,8788 / 24,27 dB / 0,0774 | 0,97677 / 0,8114 / 21,80 dB / 0,1042 | 0,98201 / 0,8850 / 24,42 dB / 0,0853 |
| INT4 | 0,92293 / 0,7288 / 18,05 dB / 0,2241 | 0,92111 / 0,6504 / 17,55 dB / 0,2299 | 0,93701 / 0,7673 / 19,22 dB / 0,2339 |

## Requisitos de hardware

- VRAM pico medida en RTX 5070 12 GB: 3,15 GB (INT8), 3,04 GB (INT6) y 2,89 GB (INT4), frente a 3,75 GB del BF16.
- Cabe con holgura en GPUs de consumo de 6-8 GB o superiores; el repo esta pensado para ComfyUI en CUDA.
- GPUs recomendadas: RTX 5070/4070/4090 para uso domestico; A100/H100 solo si se busca throughput masivo, ya que el checkpoint es pequeno.
- Requiere GPU CUDA con comfy-kitchen; no se documenta soporte en CPU ni en Metal/ROCm.
- Despliegue: ComfyUI >= v0.45.0 con `UNETLoader` (tipo `PixArtSigma`), T5-XXL (fp8 escalado o v1.1-xxl completo) y VAE SDXL. No se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida (RTX 5070, 20 pasos): 5,13 s/imagen en INT8 1024x1024 (1,26x mas rapido que el BF16); 10,15 s en INT6 y 9,85 s en INT4.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Tamaño de checkpoint | Licencia | Notas |
|---|---|---|---|---|---|
| PixArt-Sigma-XL-2-1024-MS (BF16) | Diffusion transformer T2I | safetensors | 1.221,8 MB | openrail++ | Baseline de referencia, VRAM pico 3,75 GB |
| PixArt-Sigma-XL-2-1024-MS ConvRot INT8 | Cuantizado INT8 | safetensors single-file | 628,94 MB | openrail++ | Fidelidad muy alta (PSNR 25,19 dB), 1,26x mas rapido |
| PixArt-Sigma-XL-2-1024-MS ConvRot INT6 | Cuantizado INT6 | safetensors single-file | 517,49 MB | openrail++ | -57,6% de tamaño, calidad intermedia |
| PixArt-Sigma-XL-2-1024-MS ConvRot INT4 | Cuantizado INT4 | safetensors single-file | 368,89 MB | openrail++ | -69,8% de tamaño, caida notable de calidad (SSIM 0,7119) |

No se dispone en la informacion proporcionada de comparativas con modelos de difusion de otras familias (por ejemplo SDXL o Flux) ni de benchmarks estandar de generacion de imagenes como FID o CLIP score.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada la calidad de forma apreciable: SSIM 0,7119 y LPIPS 0,2272 frente a 0,8847 y 0,0684 del INT8. Para produccion, INT8 es la opcion recomendada.
- INT6 e INT4 resultan mas lentos que INT8 en las mediciones (10,15 s y 9,85 s frente a 5,13 s), por lo que el ahorro de VRAM no se traduce en velocidad.
- No se documentan sesgos del modelo subyacente; aplican los del PixArt-Sigma original (sesgos del dataset de entrenamiento, riesgo de alucinacion visual en prompts ambiguos).
- Los idiomas soportados no estan documentados; el codificador T5-XXL es multilingue en origen, pero el modelo se evalua sin detalle linguistico.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso (restricciones de uso aceptable de RAIL); debe revisarse el fichero LICENSE.md antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de escribir la ficha; es una publicacion muy reciente y con poca validacion externa. La autoria corresponde a un usuario individual (`SUSSYEATING`), no a la organizacion PixArt-alpha.
- Requiere ComfyUI >= v0.45.0 y kernels CUDA `comfy-kitchen`; no funciona con versiones anteriores ni sin soporte CUDA.
- Requiere emparejar correctamente T5-XXL y VAE SDXL; usar otra VAE o un CLIP distinto puede degradar la salida.
- Ajuste recomendado `dpmpp_2m` + `karras` + 20 pasos + CFG 4.5: otros samplers pueden provocar sobrecarga de textura en el ultimo paso bajo VAE SDXL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/PixArt-Sigma-XL-2-1024-MS-ConvRot
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-1024-MS
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/SUSSYEATING/PixArt-Sigma-XL-2-1024-MS-ConvRot/blob/main/LICENSE.md
- Informe de metricas: `metrics/pixart_sigma_xl_2_1024_ms_eval_summary.json` (en el repositorio)
- Atribuciones y detalles de modificacion: `NOTICE` (en el repositorio)
- Comparativas visuales: carpeta `comparisons/` (en el repositorio)
- Paper de PixArt-Sigma: no disponible en la informacion proporcionada
- Demo o repositorio adicional: no disponible
