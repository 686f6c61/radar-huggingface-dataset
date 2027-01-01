# SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot

## Resumen

PixArt-XL-2-1024-MS-ConvRot es una coleccion de checkpoints de difusion de archivo unico cuantizados en INT8, INT6 e INT4 a partir del modelo base PixArt-alpha/PixArt-XL-2-1024-MS, publicada por el usuario SUSSYEATING en Hugging Face. El objetivo es ofrecer variantes ligeras listas para usar en ComfyUI sin nodos personalizados, ejecutando directamente sobre los kernels CUDA de comfy-kitchen.

El modelo resuelve el problema del peso y la huella de memoria del transformer de difusion de PixArt en inferencia local: los pesos pasan de 1.223,7 MB en BF16 (2.447,5 MB en FP32) a 630,91 MB en INT8, 519,46 MB en INT6 y 370,86 MB en INT4. Conserva las capacidades nativas de generacion texto-a-imagen en 1024x1024, resoluciones multi-aspecto (1280x768 y 768x1280) e imagen-a-imagen.

Es relevante porque demuestra una cuantizacion estricta de un solo ancho de bit en las 196 capas lineales de los bloques transformer, con embeddings y proyecciones finales mantenidas en BF16, y publica metricas de fidelidad frente al baseline BF16 en 14 casos no vistos sobre una RTX 5070 de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (PixArt-alpha) con cuantizacion ConvRot |
| Parametros totales | No disponible (el repo ocupa 1,5 GB; el checkpoint BF16 de referencia pesa 1.223,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | No disponibles (los prompts se procesan con T5-XXL) |
| Licencia | openrail++ (CreativeML Open RAIL++-M) |
| Formato de pesos | safetensors (archivo unico para ComfyUI) |

Detalle de los checkpoints disponibles:

| Tier | Archivo | Tamano | Formato |
|---|---|---|---|
| INT8 ConvRot | `pixart-xl-2-1024-ms-int8-convrot.safetensors` | 630,91 MB (-48,4 % frente a BF16) | `int8_tensorwise` (196/196) |
| INT6 ConvRot | `pixart-xl-2-1024-ms-int6-convrot.safetensors` | 519,46 MB (-57,6 % frente a BF16) | `w6a8_int8` (196/196) |
| INT4 ConvRot | `pixart-xl-2-1024-ms-int4-convrot.safetensors` | 370,86 MB (-69,7 % frente a BF16) | `asym_w4a8_int8` (196/196) |

## Arquitectura y entrenamiento

Se trata de derivados cuantizados del modelo de difusion PixArt-alpha/PixArt-XL-2-1024-MS, un transformer de difusion para generacion de imagenes condicionada por texto. La cuantizacion ConvRot se aplica a las 196 capas lineales de los bloques transformer con un unico ancho de bit por checkpoint, sin capas de respaldo en precision mixta; los embeddings, los embedders de timestep, aspecto y tamano y la proyeccion de salida final se mantienen en BF16. Los pesos se cuantizaron desde los pesos FP32 originales del modelo upstream.

La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO, ya que el trabajo publicado consiste exclusivamente en la cuantizacion post-entrenamiento del modelo base. Tampoco se detalla el algoritmo interno de ConvRot mas alla de los identificadores de formato de cuantizacion indicados.

## Capacidades

- Generacion texto-a-imagen nativa a 1024x1024.
- Generacion texto-a-imagen en resoluciones multi-aspecto, por ejemplo 1280x768 y 768x1280.
- Edicion imagen-a-imagen, con el ejemplo documentado a `denoise=0.65` en 1024x1024.
- Ejecucion directa en ComfyUI mediante el nodo integrado `Load Diffusion Model` (`UNETLoader`, ComfyUI >= v0.45.0) sobre GPU CUDA con comfy-kitchen, sin nodos personalizados.
- Compatibilidad con el ecosistema PixArt en ComfyUI: `Load CLIP` con `type = pixart` y encoder T5-XXL, y `Load VAE` con el VAE estandar de SD 1.5 o el VAE del repositorio PixArt.
- Flujos de trabajo de ejemplo incluidos en el repositorio (workflow texto-a-imagen en JSON y PNG).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un modelo de lenguaje.

## Casos de uso

- Prototipado rapido en equipos con GPU de gama media: el tier INT8 ocupa 630,91 MB y cabe con holgura en GPUs de 8-12 GB, permitiendo iterar sobre prompts en 1024x1024 sin cargar el checkpoint BF16.
- Despliegue en ComfyUI sin instalacion de nodos: al cargarse con `UNETLoader` y los kernels de comfy-kitchen, encaja en instalaciones estandar donde no se quieren anadir dependencias externas.
- Generacion de imagenes a 1024x1024 en produccion con requisitos de memoria ajustados: el tier INT8 reduce el pico de VRAM medido de 3,74 GB (BF16) a 3,14 GB y mejora el tiempo por imagen de 6,62 s a 5,30 s en una RTX 5070 de 12 GB.
- Generacion en formato panoramico o vertical (1280x768, 768x1280): el modelo conserva el soporte multi-aspecto nativo del base, util para banners y contenidos de redes sociales.
- Edicion imagen-a-imagen con denoise moderado: los casos I2I a `denoise=0.65` muestran la mayor fidelidad relativa (INT8 con SSIM 0,9954 y PSNR 43,96 dB), adecuado para retoques controlados sobre imagenes existentes.
- Evaluacion de cuantizacion en pipelines de investigacion: los tres tiers con metricas publicas (coseno, SSIM, PSNR, LPIPS) permiten comparar el compromiso calidad-memoria con un protocolo reproducible sobre 14 casos.
- Entornos con VRAM muy limitada: el tier INT4 reduce el pico a 2,88 GB, viable para GPUs de 8 GB o menos cuando la fidelidad visual es secundaria respecto al ahorro de memoria.
- Integracion en aplicaciones de generacion por lotes: el repo incluye workflows JSON que pueden automatizarse desde scripts de ComfyUI sin reescribir el grafo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible, al tratarse de un modelo de difusion. La model card si publica metricas de fidelidad frente al baseline BF16 en 14 casos no vistos, medidos en una RTX 5070 de 12 GB con 20 pasos, `dpmpp_2m` / `normal`, `CFG=4.5`, `UNETLoader` estandar, T5-XXL y VAE de SD 1.5.

Resumen global (14 casos):

| Tier | Coseno medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo por imagen 1024x1024 | Tiempo medio (14 casos) | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 baseline | referencia | referencia | referencia | referencia | 6,62 s | 6,53 s | 3,74 GB |
| INT8 ConvRot | 0,99213 | 0,9323 | 29,09 dB | 0,0474 | 5,30 s (1,25x) | 5,19 s (1,26x) | 3,14 GB |
| INT6 ConvRot | 0,98036 | 0,8794 | 25,66 dB | 0,0903 | 10,46 s | 10,29 s | 3,03 GB |
| INT4 ConvRot | 0,91473 | 0,7348 | 19,80 dB | 0,2159 | 10,17 s | 9,97 s | 2,88 GB |

Desglose por capacidad:

| Tier | T2I 1024x1024 (8 casos) | Multi-aspecto 1280x768 / 768x1280 (4 casos) | I2I 1024x1024, denoise=0,65 (2 casos) |
|---|---|---|---|
| INT8 ConvRot | Cos 0,99193 / SSIM 0,9298 / 27,36 dB / LPIPS 0,0490 | Cos 0,98878 / SSIM 0,9056 / 25,12 dB / LPIPS 0,0657 | Cos 0,99962 / SSIM 0,9954 / 43,96 dB / LPIPS 0,0042 |
| INT6 ConvRot | Cos 0,98467 / SSIM 0,8907 / 24,97 dB / LPIPS 0,0818 | Cos 0,96254 / SSIM 0,8019 / 20,82 dB / LPIPS 0,1447 | Cos 0,99879 / SSIM 0,9895 / 38,06 dB / LPIPS 0,0154 |
| INT4 ConvRot | Cos 0,94861 / SSIM 0,7535 / 19,91 dB / LPIPS 0,2007 | Cos 0,80860 / SSIM 0,5859 / 14,80 dB / LPIPS 0,3206 | Cos 0,99146 / SSIM 0,9578 / 29,36 dB / LPIPS 0,0672 |

## Requisitos de hardware

- VRAM pico medida en la model card (RTX 5070 de 12 GB, 20 pasos, 1024x1024): 3,74 GB con BF16, 3,14 GB con INT8, 3,03 GB con INT6 y 2,88 GB con INT4. Estas cifras corresponden al pipeline completo con T5-XXL y VAE, no solo al checkpoint.
- El tier INT8 cabe en GPUs consumer de 8 GB o mas con holgura; el tier INT4 reduce el pico a 2,88 GB.
- GPU recomendadas: el rendimiento publicado se midio en una RTX 5070 de 12 GB. No se han publicado mediciones en A100, H100 ni RTX 4090.
- Opciones de despliegue: ComfyUI (requisito de `comfy-kitchen` y ComfyUI >= v0.45.0 con GPU CUDA) mediante `Load Diffusion Model`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: en la RTX 5070 de 12 GB, 5,30 s por imagen 1024x1024 con INT8 (1,25x mas rapido que el baseline BF16 de 6,62 s); 10,46 s con INT6 y 10,17 s con INT4. La media sobre los 14 casos es de 5,19 s, 10,29 s y 9,97 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixArt-XL-2-1024-MS (BF16) | No disponible (checkpoint de 1.223,7 MB) | Hasta 1024x1024 y multi-aspecto | Referencia de fidelidad | openrail++ | Hugging Face (PixArt-alpha) |
| PixArt-XL-2-1024-MS-ConvRot INT8 | No disponible (630,91 MB) | Igual que el base | SSIM 0,9323; PSNR 29,09 dB; 1,25x mas rapido | openrail++ | Este repositorio |
| PixArt-XL-2-1024-MS-ConvRot INT6 | No disponible (519,46 MB) | Igual que el base | SSIM 0,8794; PSNR 25,66 dB | openrail++ | Este repositorio |
| PixArt-XL-2-1024-MS-ConvRot INT4 | No disponible (370,86 MB) | Igual que el base | SSIM 0,7348; PSNR 19,80 dB | openrail++ | Este repositorio |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de degradacion visual en cuantizaciones bajas: el tier INT4 baja a SSIM 0,7348 y LPIPS 0,2159 en el global, y en multi-aspecto cae a SSIM 0,5859 con coseno 0,80860, lo que supone perdida perceptible de detalle. Para calidad de produccion, el tier INT8 es el unico con fidelidad alta (SSIM 0,9323).
- El tier INT6 resulta mas lento que el INT8 (10,46 s frente a 5,30 s por imagen 1024x1024) con solo un 7,7 % menos de tamano, por lo que su ventaja practica es limitada.
- Las metricas publicadas (coseno, SSIM, PSNR, LPIPS) miden fidelidad frente al baseline BF16, no calidad absoluta de imagen ni alineacion con el prompt; no sustituyen a una evaluacion humana o con metricas de preferencia.
- El modelo no es un modelo de lenguaje: no genera texto, codigo ni razonamiento, y depende de un encoder T5-XXL externo para procesar los prompts.
- Sesgos y alucinacion: no se documentan analisis de sesgos ni tasas de fallo en la informacion disponible; hereda las limitaciones del modelo base PixArt-alpha, no evaluadas en esta ficha.
- Restricciones de licencia: los checkpoints son derivados bajo CreativeML Open RAIL++-M (openrail++), que incluye restricciones de uso especificas; debe revisarse `LICENSE.md` antes de un uso comercial o de redistribucion.
- Requisito de version: la carga directa en ComfyUI exige ComfyUI >= v0.45.0 y los kernels CUDA de comfy-kitchen; no hay datos de compatibilidad con otros frameworks o GPUs no CUDA.
- Las cifras de latencia y VRAM son especificas de una RTX 5070 de 12 GB y de la configuracion indicada (20 pasos, `dpmpp_2m` / `normal`, CFG=4,5); otros entornos requeriran medicion propia.
- El repositorio tiene 130 descargas y 0 likes, y no se documentan pruebas independientes de terceros ni auditorias del proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-XL-2-1024-MS
- Licencia (fichero en el repo): https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot/blob/main/LICENSE.md
- Informe de metricas: https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot/blob/main/metrics/pixart_xl_2_1024_ms_eval_summary.json
- Workflow T2I (JSON): https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot/blob/main/workflows/pixart_xl_2_1024_ms_t2i.json
- Workflow T2I (PNG): https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot/blob/main/workflows/pixart_xl_2_1024_ms_t2i.png
- Comparativas visuales T2I 1024x1024 parte 1: https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot/blob/main/comparisons/pixart_xl_2_1024_ms_t2i_1024_part1_4way.png
- Comparativas visuales T2I 1024x1024 parte 2: https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot/blob/main/comparisons/pixart_xl_2_1024_ms_t2i_1024_part2_4way.png
- Comparativa multi-aspecto: https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot/blob/main/comparisons/pixart_xl_2_1024_ms_multiaspect_4way.png
- Comparativa imagen-a-imagen: https://huggingface.co/SUSSYEATING/PixArt-XL-2-1024-MS-ConvRot/blob/main/comparisons/pixart_xl_2_1024_ms_i2i_1024_4way.png
