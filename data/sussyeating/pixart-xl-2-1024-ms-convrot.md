# SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot

## Resumen

PixArt-XL-2-1024-MS-ConvRot es un conjunto de checkpoints cuantizados de un solo archivo del modelo de difusion PixArt-alpha/PixArt-XL-2-1024-MS, publicados por el usuario SUSSYEATING. El modelo base es un transformer de difusion para generacion de imagenes texto-a-imagen desarrollado por Huawei Noah's Ark Lab y colaboradores, que opera de forma nativa a 1024x1024 y en resoluciones multi-aspecto como 1280x768 y 768x1280.

La aportacion de esta ficha es la cuantizacion ConvRot en tres niveles (INT8, INT6 e INT4) aplicada a las 196 capas lineales de los bloques transformer, manteniendo embeddings, embedders de timestep/aspecto/tamano y la proyeccion de salida en BF16. Los checkpoints son drop-in para ComfyUI, ejecutandose sobre los kernels CUDA de comfy-kitchen sin nodos personalizados, y reducen el peso del modelo entre un 48,4 % y un 69,7 % respecto a BF16.

Es relevante ahora porque permite ejecutar un modelo de difusion de 1024x1024 en GPUs de consumo con 12 GB de VRAM (el autor reporta mediciones en una RTX 5070) con un pico de VRAM de entre 2,88 y 3,14 GB, a costa de una degradacion controlada de la calidad perceptual segun el nivel de cuantizacion elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (PixArt-alpha), cuantizacion ConvRot sobre 196 capas lineales |
| Parametros totales | No disponible (peso BF16 de referencia: 1.223,7 MB; FP32: 2.447,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); embeddings y proyeccion final en BF16 |
| Idiomas soportados | No disponible (el prompt se procesa con el codificador de texto T5-XXL) |
| Licencia | CreativeML Open RAIL++-M |
| Formato de pesos | Safetensors de un solo archivo (`diffusion-single-file`), compatible con ComfyUI |

## Arquitectura y entrenamiento

El modelo base PixArt-XL-2-1024-MS es un transformer de difusion que sustituye la U-Net clasica por un backbone transformer con atencion cruzada sobre embeddings de texto (T5-XXL) y condicionamiento por timestep, aspecto y tamano. Esta ficha no reentrena el modelo: parte de los pesos FP32 del upstream y aplica cuantizacion ConvRot a las 196 capas lineales de los bloques transformer, sin capas de precision mixta y sin fallback a bits mixtos.

Los detalles del entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable de esta ficha es la cuantizacion ConvRot con un unico ancho de bits por checkpoint, que permite ejecutar inferencia nativa en ComfyUI mediante los kernels CUDA de comfy-kitchen y el nodo estandar `Load Diffusion Model` (`UNETLoader`, ComfyUI >= v0.45.0).

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024.
- Generacion multi-aspecto a 1280x768 y 768x1280.
- Edicion imagen-a-imagen (por ejemplo, con `denoise=0.65`).
- Integracion nativa en ComfyUI sin nodos personalizados, mediante `UNETLoader`.
- Compatible con el ecosistema de samplers de ComfyUI (configuracion recomendada: 20 pasos, `dpmpp_2m`, scheduler `normal`, CFG 4,5).
- Condicionamiento de texto mediante T5-XXL y decodificacion mediante VAE SD 1.5 (`stabilityai/sd-vae-ft-ema` o el VAE del upstream).
- No dispone de tool calling, modo de razonamiento, vision ni audio: es un modelo exclusivamente de sintesis de imagen.

## Casos de uso

- Generacion de ilustraciones a 1024x1024 en estaciones de trabajo con GPU de consumo: el checkpoint INT8 ocupa 630,91 MB y reporta un pico de 3,14 GB de VRAM, lo que permite trabajar en tarjetas de 12 GB junto al codificador T5-XXL.
- Prototipado rapido de pipelines de difusion en ComfyUI: al ser un archivo unico que se carga con el nodo estandar `UNETLoader`, se puede sustituir el checkpoint BF16 por INT8 o INT6 sin cambiar el grafo.
- Edicion de imagenes existentes (imagen-a-imagen): el checkpoint INT8 mantiene una similitud muy alta con el baseline en I2I (coseno 0,99962, SSIM 0,9954, PSNR 43,96 dB con `denoise=0.65`), adecuado para retoques y variaciones controladas.
- Despliegue en entornos con VRAM limitada: el checkpoint INT4 ocupa 370,86 MB y reduce el pico a 2,88 GB, util para GPUs de 8 GB o para compartir GPU con otros servicios.
- Generacion multi-aspecto para formatos editoriales (1280x768 horizontal y 768x1280 vertical): el modelo conserva la resolucion nativa multi-aspecto del upstream; conviene usar INT8 o INT6, ya que en INT4 el SSIM en multi-aspecto cae a 0,5859.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye metricas por caso (coseno, SSIM, PSNR, LPIPS, tiempo y VRAM) que permiten estudiar el compromiso calidad/velocidad entre INT8, INT6 e INT4.
- Generacion de imagenes en pipelines por lotes donde el throughput importa: el checkpoint INT8 reporta 5,30 s por imagen a 1024x1024 frente a 6,62 s del baseline BF16 (1,25x mas rapido) en la RTX 5070 del autor.

## Benchmarks y rendimiento

Metricas publicadas por el autor sobre 14 casos no vistos en ComfyUI nativo (RTX 5070 de 12 GB, 20 pasos, `dpmpp_2m` / `normal`, CFG 4,5), comparadas contra el baseline BF16:

| Nivel | Coseno medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo 1024x1024 | Tiempo medio (14 casos) | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 (referencia) | ref | ref | ref | ref | 6,62 s | 6,53 s | 3,74 GB |
| INT8 ConvRot | 0,99213 | 0,9323 | 29,09 dB | 0,0474 | 5,30 s (1,25x) | 5,19 s (1,26x) | 3,14 GB |
| INT6 ConvRot | 0,98036 | 0,8794 | 25,66 dB | 0,0903 | 10,46 s | 10,29 s | 3,03 GB |
| INT4 ConvRot | 0,91473 | 0,7348 | 19,80 dB | 0,2159 | 10,17 s | 9,97 s | 2,88 GB |

Desglose por capacidad:

| Nivel | T2I 1024x1024 (8 casos) | Multi-aspecto 1280x768 / 768x1280 (4 casos) | I2I 1024x1024 `denoise=0.65` (2 casos) |
|---|---|---|---|
| INT8 ConvRot | Cos 0,99193 / SSIM 0,9298 / 27,36 dB / LPIPS 0,0490 | Cos 0,98878 / SSIM 0,9056 / 25,12 dB / LPIPS 0,0657 | Cos 0,99962 / SSIM 0,9954 / 43,96 dB / LPIPS 0,0042 |
| INT6 ConvRot | Cos 0,98467 / SSIM 0,8907 / 24,97 dB / LPIPS 0,0818 | Cos 0,96254 / SSIM 0,8019 / 20,82 dB / LPIPS 0,1447 | Cos 0,99879 / SSIM 0,9895 / 38,06 dB / LPIPS 0,0154 |
| INT4 ConvRot | Cos 0,94861 / SSIM 0,7535 / 19,91 dB / LPIPS 0,2007 | Cos 0,80860 / SSIM 0,5859 / 14,80 dB / LPIPS 0,3206 | Cos 0,99146 / SSIM 0,9578 / 29,36 dB / LPIPS 0,0672 |

## Requisitos de hardware

- VRAM pico medida por el autor en una RTX 5070 de 12 GB: 3,14 GB (INT8), 3,03 GB (INT6) y 2,88 GB (INT4), incluyendo el pipeline completo con T5-XXL y VAE SD 1.5 en ComfyUI.
- Tamano de los pesos: 630,91 MB (INT8), 519,46 MB (INT6) y 370,86 MB (INT4), frente a 1.223,7 MB en BF16 y 2.447,5 MB en FP32.
- Cabe en GPUs de consumo con 8 GB o mas de VRAM; el autor lo ha validado en una RTX 5070 de 12 GB. No hay datos publicados para GPUs de datacenter (A100, H100) ni para tarjetas de menos de 8 GB.
- Despliegue: ComfyUI >= v0.45.0 con kernels CUDA de comfy-kitchen y el nodo estandar `Load Diffusion Model`. Requiere tambien un codificador T5-XXL (por ejemplo `t5xxl_fp8_e4m3fn_scaled.safetensors` o `t5-v1_1-xxl`) y un VAE SD 1.5.
- No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un checkpoint de difusion de un solo archivo.
- Latencia reportada: 5,30 s por imagen a 1024x1024 en INT8 (1,25x frente al baseline BF16 de 6,62 s); INT6 e INT4 son mas lentos en esa medicion (10,46 s y 10,17 s respectivamente) pese a ocupar menos memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Resolucion nativa | Licencia | Formato |
|---|---|---|---|---|---|
| PixArt-XL-2-1024-MS-ConvRot INT8 | PixArt-alpha cuantizado | 630,91 MB | 1024x1024 y multi-aspecto | Open RAIL++-M | Safetensors single-file |
| PixArt-XL-2-1024-MS-ConvRot INT6 | PixArt-alpha cuantizado | 519,46 MB | 1024x1024 y multi-aspecto | Open RAIL++-M | Safetensors single-file |
| PixArt-XL-2-1024-MS-ConvRot INT4 | PixArt-alpha cuantizado | 370,86 MB | 1024x1024 y multi-aspecto | Open RAIL++-M | Safetensors single-file |
| PixArt-alpha/PixArt-XL-2-1024-MS (BF16) | PixArt-alpha original | 1.223,7 MB | 1024x1024 y multi-aspecto | Open RAIL++-M | Safetensors |
| PixArt-alpha/PixArt-XL-2-1024-MS (FP32) | PixArt-alpha original | 2.447,5 MB | 1024x1024 y multi-aspecto | Open RAIL++-M | Safetensors |

No se dispone de datos comparativos frente a otros modelos de difusion de la misma categoria (por ejemplo, SDXL o variantes cuantizadas de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion perceptual medible: en INT6 el LPIPS medio sube a 0,0903 y en INT4 a 0,2159, frente a 0,0474 en INT8. En multi-aspecto, INT4 cae a SSIM 0,5859 y LPIPS 0,3206, lo que desaconseja su uso para formatos no cuadrados.
- INT6 e INT4 son mas lentos que INT8 en las mediciones del autor (10,46 s y 10,17 s frente a 5,30 s por imagen a 1024x1024), por lo que la ganancia de VRAM no se traduce en velocidad.
- Los datos de rendimiento proceden de un unico entorno (RTX 5070 de 12 GB, ComfyUI nativo, 20 pasos, `dpmpp_2m` / `normal`, CFG 4,5) y de 14 casos no vistos; no hay validacion independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el autor es un usuario individual, no el equipo de PixArt-alpha; conviene verificar la integridad de los archivos antes de usarlos en produccion.
- Licencia CreativeML Open RAIL++-M: es una licencia con restricciones de uso (Use-Based Restrictions, seccion III, parrafo 5 y anexo A) y obliga a propagar `LICENSE.md` y `NOTICE` en cualquier redistribucion.
- No hay informacion sobre sesgos del modelo base ni sobre su comportamiento con prompts en idiomas distintos del ingles; el codificador T5-XXL condiciona el resultado y no se documenta el soporte multilingue.
- Riesgo de alucinacion visual y de artefactos propios de los modelos de difusion: no se han publicado evaluaciones de fidelidad semantica al prompt (por ejemplo, CLIP score o FID) en la informacion disponible.
- El modelo requiere ComfyUI >= v0.45.0 con kernels CUDA de comfy-kitchen; no se garantiza su funcionamiento en otras interfaces o backends.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-XL-2-1024-MS
- VAE de referencia: https://huggingface.co/stabilityai/sd-vae-ft-ema
- Licencia (LICENSE.md) y NOTICE: incluidos en el repositorio del modelo
- Informe de metricas: `metrics/pixart_xl_2_1024_ms_eval_summary.json` (en el repositorio)
- Comparativas visuales: carpeta `comparisons/` del repositorio
