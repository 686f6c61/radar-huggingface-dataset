# SUSSYEATING/PixArt-Sigma-XL-2-2K-MS-ConvRot

## Resumen
PixArt-Sigma-XL-2-2K-MS-ConvRot es una familia de checkpoints cuantizados en un unico archivo de difusion derivados de PixArt-alpha/PixArt-Sigma-XL-2-2K-MS, un modelo texto-a-imagen de alta resolucion (hasta 2K) creado por SUSSYEATING y compatible de forma nativa con ComfyUI. El modelo resuelve el problema del alto consumo de memoria y del peso de los archivos del PixArt-Sigma original mediante cuantizacion ConvRot en tres niveles: INT8, INT6 e INT4.

La propuesta es practica: archivos de 628,94 MB (INT8), 517,49 MB (INT6) y 368,89 MB (INT4) frente a los 1.221,8 MB en BF16 y 2.443,5 MB en FP32 del modelo original, manteniendo las capacidades nativas de generacion texto-a-imagen a 2048x2048, multi-aspecto 2K (2560x1536 y 1536x2560) e imagen-a-imagen a 2K. No requiere nodos personalizados en ComfyUI y se ejecuta directamente sobre kernels CUDA de comfy-kitchen.

Es relevante ahora porque permite ejecutar un modelo de difusion de alta resolucion en GPUs de consumo con 12 GB de VRAM (medido en una RTX 5070) manteniendo un consumo maximo de entre 2,90 y 3,76 GB, con una degradacion de calidad controlada y cuantificada frente al baseline BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (PixArt-Sigma), latentes en formato SDXL con interpolacion posicional dinamica 2K |
| Parametros totales | No disponible (repo de 1,5 GB; checkpoints de 368,89-628,94 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; encoder T5-XXL) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); ConvRot en 196/196 capas lineales de bloques transformer; embedders y proyeccion final en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | openrail++ |
| Formato de pesos | safetensors de archivo unico (diffusion-single-file), compatible con ComfyUI |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del PixArt-Sigma-XL-2-2K-MS original, un transformer de difusion para generacion de imagenes con resolucion nativa de 2048x2048 y soporte multi-aspecto 2K mediante interpolacion posicional dinamica. La cuantizacion aplica ConvRot a todas las capas lineales de los bloques transformer (196/196), sin capas mixtas de respaldo: cada checkpoint usa un unico ancho de bits estricto (INT8, INT6 o INT4). Los embedders de patch, caption y timestep, asi como la proyeccion de salida final, se mantienen en BF16.

No se dispone de informacion sobre los datos de entrenamiento del modelo base ni sobre el proceso de cuantizacion (calibracion, dataset, etc.) en la model card proporcionada. La evaluacion publicada comparo los tres niveles cuantizados frente al baseline BF16 en 10 casos nativos 2K no vistos, usando 20 pasos, sampler dpmpp_2m, scheduler karras y CFG 4,5.

## Capacidades
- Generacion de texto-a-imagen a resolucion nativa 2048x2048.
- Generacion texto-a-imagen multi-aspecto 2K (2560x1536 y 1536x2560).
- Imagen-a-imagen a 2K (probado con denoise 0,65).
- Ejecucion directa en ComfyUI mediante `Load Diffusion Model` (UNETLoader, ComfyUI >= v0.45.0) sin nodos personalizados.
- Ejecucion sobre kernels CUDA de comfy-kitchen.
- Compatibilidad con encoder de texto T5-XXL (tipo `pixart`) y VAE SDXL con decodificacion tiled para mantener la VRAM por debajo de 4 GB.
- Soporte de prompts en ingles (no se documentan otros idiomas).

## Casos de uso
- Generacion de ilustraciones a 2048x2048 en equipos de consumo: con un consumo maximo de 3,16 GB en INT8 sobre una RTX 5070 de 12 GB, es adecuado para creadores que necesitan alta resolucion sin GPU de datacenter.
- Prototipado rapido en ComfyUI: al ser un archivo unico auto-detectado como PixArtSigma, se integra en flujos existentes con T5-XXL y VAE SDXL sin instalar nodos adicionales.
- Generacion de fondos y banners multi-aspecto: el soporte nativo de 2560x1536 y 1536x2560 permite crear imagenes panoramicas y verticales sin recortes.
- Edicion y refinamiento de imagenes existentes (imagen-a-imagen a 2K): el flujo I2I con denoise 0,65 obtuvo la mayor fidelidad frente a BF16 (SSIM 0,9597 en INT8), lo que lo hace util para retoques controlados.
- Despliegue en entornos con VRAM limitada: la variante INT4 (368,89 MB, 2,90 GB de pico) permite ejecutar el modelo en GPUs con poca memoria a costa de mayor degradacion visual.
- Evaluacion comparativa de cuantizacion en pipelines de investigacion: los tres niveles con metricas publicadas (coseno, SSIM, PSNR, LPIPS) facilitan estudiar el compromiso calidad-memoria-tiempo.

## Benchmarks y rendimiento
Evaluacion en RTX 5070 de 12 GB sobre 10 casos nativos 2K no vistos (20 pasos, dpmpp_2m / karras, CFG 4,5), frente al baseline BF16:

| Nivel | Coseno medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo 2048x2048 | Tiempo medio (10 casos) | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 (referencia) | ref | ref | ref | ref | 70,17 s | 68,17 s | 3,76 GB |
| INT8 ConvRot | 0,97681 | 0,8888 | 24,35 dB | 0,1051 | 65,88 s (1,07x) | 63,36 s (1,08x) | 3,16 GB |
| INT6 ConvRot | 0,97017 | 0,8667 | 23,02 dB | 0,1325 | 98,96 s | 88,44 s | 3,04 GB |
| INT4 ConvRot | 0,93540 | 0,7737 | 19,03 dB | 0,2472 | 145,54 s | 116,14 s | 2,90 GB |

Desglose por capacidad (coseno / SSIM / PSNR / LPIPS):

| Nivel | T2I 2048x2048 (4 casos) | Multi-aspecto 2K (4 casos) | I2I 2048x2048, denoise 0,65 (2 casos) |
|---|---|---|---|
| INT8 ConvRot | 0,97977 / 0,9041 / 24,31 dB / 0,1002 | 0,96838 / 0,8381 / 22,67 dB / 0,1314 | 0,98777 / 0,9597 / 27,80 dB / 0,0622 |
| INT6 ConvRot | 0,97268 / 0,8776 / 23,07 dB / 0,1308 | 0,95985 / 0,8120 / 20,97 dB / 0,1646 | 0,98579 / 0,9540 / 27,04 dB / 0,0716 |
| INT4 ConvRot | 0,92479 / 0,7639 / 18,72 dB / 0,2792 | 0,92963 / 0,7163 / 17,45 dB / 0,2613 | 0,96814 / 0,9081 / 22,79 dB / 0,1549 |

No hay otros benchmarks (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM pico medida en inferencia 2K: 3,16 GB (INT8), 3,04 GB (INT6) y 2,90 GB (INT4) en una RTX 5070 de 12 GB, con decodificacion VAE tiled.
- Cabe holgadamente en GPUs de consumo con 8-12 GB (RTX 3060 Ti, 4070, 5070, etc.), segun los datos medidos; requisitos minimos no documentados.
- GPU recomendadas: RTX 5070 de 12 GB (configuracion de la evaluacion); GPUs de datacenter (A100, H100) no han sido evaluadas en la informacion disponible.
- Opciones de despliegue: ComfyUI >= v0.45.0 con `UNETLoader` + comfy-kitchen (CUDA), T5-XXL como encoder de texto y SDXL VAE; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de difusion).
- Rendimiento: en la RTX 5070, INT8 es mas rapido que BF16 (63,36 s frente a 68,17 s de media; 1,08x), mientras que INT6 (88,44 s) e INT4 (116,14 s) son mas lentos que BF16.
- Configuracion recomendada: 20 pasos, CFG 4,5, sampler dpmpp_2m, scheduler karras.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Resolucion nativa | Contexto / cobertura | Nivel de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| PixArt-Sigma-XL-2-2K-MS (BF16) | safetensors (diffusion) | 1.221,8 MB | 2K | 10 casos evaluados | BF16 | openrail++ | Hugging Face |
| PixArt-Sigma-XL-2-2K-MS (FP32) | safetensors | 2.443,5 MB | 2K | no disponible | FP32 | openrail++ | Hugging Face |
| PixArt-Sigma-XL-2-2K-MS-ConvRot INT8 | safetensors unico | 628,94 MB | 2K | 10 casos | INT8 | openrail++ | Hugging Face |
| PixArt-Sigma-XL-2-2K-MS-ConvRot INT6 | safetensors unico | 517,49 MB | 2K | 10 casos | INT6 | openrail++ | Hugging Face |
| PixArt-Sigma-XL-2-2K-MS-ConvRot INT4 | safetensors unico | 368,89 MB | 2K | 10 casos | INT4 | openrail++ | Hugging Face |

No se dispone de comparaciones con otros modelos de difusion (por ejemplo, SDXL o FLUX) en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce degradacion de calidad medible: INT8 es casi indistinguible del BF16 (coseno 0,977; SSIM 0,889), INT6 empeora moderadamente, e INT4 muestra caida notable (SSIM 0,774; LPIPS 0,247), especialmente en multi-aspecto 2K (SSIM 0,716).
- El rendimiento medido es especifico de una RTX 5070 de 12 GB y de ComfyUI con comfy-kitchen; el throughput en otras GPUs no esta documentado.
- Requiere ComfyUI >= v0.45.0 con kernels CUDA de comfy-kitchen; no se mencionan versiones para CPU o entornos sin soporte de estos kernels.
- Dependencia del encoder de texto T5-XXL y del VAE SDXL, con decodificacion tiled recomendada para 2K; la VRAM del pipeline completo (encoder incluido) no se detalla.
- La licencia openrail++ impone restricciones especificas de uso comercial que deben revisarse antes de usos de produccion; no se resumen en la informacion proporcionada.
- Sesgos conocidos del modelo base no documentados en la model card; el riesgo de sesgo artistico y de generacion estereotipada de imagenes existe en los modelos texto-a-imagen, pero no hay datos especificos aqui.
- Los resultados de la evaluacion proceden de 10 casos 2K no vistos; no hay metricas de validez general como FID o evaluacion humana.
- El modelo solo genera imagenes (no texto ni otras modalidades); los idiomas de los prompts no estan especificados en la card, aunque los ejemplos y el pipeline usan prompts en ingles.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/SUSSYEATING/PixArt-Sigma-XL-2-2K-MS-ConvRot
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-2K-MS
- VAE SDXL: https://huggingface.co/stabilityai/sdxl-vae
