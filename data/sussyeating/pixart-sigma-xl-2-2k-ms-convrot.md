# SUSSYEATING/PixArt-Sigma-XL-2-2K-MS-ConvRot

## Resumen

PixArt-Sigma-XL-2-2K-MS-ConvRot es un conjunto de checkpoints de difusion cuantizados en formatos INT8, INT6 e INT4 del modelo PixArt-Sigma-XL-2-2K-MS, publicado por el usuario SUSSYEATING. Se trata de una derivacion cuantizada del modelo base de PixArt-alpha (Huawei Noah's Ark Lab), pensada para ejecutarse en ComfyUI como archivos unicos de difusion (`diffusion_models`) sin necesidad de nodos personalizados.

El modelo conserva las capacidades nativas de generacion texto-a-imagen a 2048x2048, resoluciones multi-aspecto 2K (2560x1536 y 1536x2560) e imagen-a-imagen 2K del original, pero reduce el peso de los archivos entre un 48,5 % y un 69,8 % respecto al BF16 al cuantizar las 196 capas lineales del transformer mediante el esquema ConvRot. Los checkpoints se ejecutan sobre kernels CUDA de `comfy-kitchen` y mantienen los embedders de patch, caption, timestep y la proyeccion de salida en BF16.

Su relevancia radica en que permite ejecutar un modelo de difusion 2K en GPUs de consumo con 12 GB de VRAM (medido en una RTX 5070) con una degradacion controlada: la variante INT8 acelera ligeramente la inferencia (1,07x) y reduce el pico de VRAM a 3,16 GB, mientras que INT6 e INT4 reducen aun mas la memoria a costa de mayor latencia y perdida de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (PixArt-Sigma) con interpolacion posicional dinamica 2K y formato latente SDXL |
| Parametros totales | No disponible (modelo base PixArt-Sigma-XL-2-2K-MS; tamano BF16 de referencia 1.221,8 MB y FP32 2.443,5 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion texto-a-imagen, no maneja contexto de texto como LLM) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | No disponibles (etiquetado como no disponible; el encoder de texto T5-XXL es multilingue en el base, pero no se especifica) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors de archivo unico para difusion (ComfyUI `diffusion_models`) |

## Arquitectura y entrenamiento

Los checkpoints son derivaciones cuantizadas del modelo PixArt-Sigma-XL-2-2K-MS, un transformer de difusion para generacion de imagenes. La cuantizacion ConvRot sustituye las 196 capas lineales de los bloques del transformer (196/196) por pesos de 8, 6 o 4 bits con activaciones en INT8 (`int8_tensorwise`, `w6a8_int8`, `asym_w4a8_int8`), sin capas mixtas de respaldo. Los embedders de patch, caption y timestep, asi como la proyeccion final de salida, permanecen en BF16. El modelo se detecta automaticamente en ComfyUI como `PixArtSigma` con formato latente SDXL e interpolacion posicional dinamica 2K.

No se dispone en la informacion proporcionada de detalles sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO). El modelo base incorpora capacidades nativas de 2048x2048, resoluciones multi-aspecto 2K e imagen-a-imagen 2K, que los checkpoints cuantizados preservan. Para la ejecucion se requiere un encoder de texto T5-XXL y el VAE SDXL (`stabilityai/sdxl-vae`), recomendandose `VAE Decode (Tiled)` a 2K para mantener la VRAM por debajo de 4 GB.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion nativa 2048x2048.
- Generacion multi-aspecto 2K, incluyendo 2560x1536 y 1536x2560.
- Imagen-a-imagen a 2K (por ejemplo, con `denoise=0.65`).
- Integracion directa en ComfyUI mediante `Load Diffusion Model` (`UNETLoader`, ComfyUI >= v0.45.0) sin nodos personalizados.
- Ejecucion sobre kernels CUDA de `comfy-kitchen`.
- Tres niveles de cuantizacion seleccionables segun compromiso entre calidad, memoria y velocidad.
- Formato de archivo unico compatible con la libreria `diffusion-single-file`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision (es un modelo de difusion de imagenes).

## Casos de uso

- Generacion de arte conceptual a 2K en estaciones de trabajo modestas: con la variante INT8 se ejecuta a 2048x2048 en una RTX 5070 de 12 GB con un pico de 3,16 GB de VRAM y 65,88 s por imagen, adecuado para iteracion de ideas en un flujo de diseno.
- Produccion de fondos y assets multi-aspecto: el modelo mantiene las resoluciones 2560x1536 y 1536x2560, util para banner, redes sociales o formatos editoriales sin reescalado posterior.
- Edicion y retoque imagen-a-imagen: con `denoise=0.65` a 2K, la variante INT8 obtiene SSIM 0,9597 y LPIPS 0,0622 frente al BF16 de referencia, lo que la hace viable para refinado de imagenes existentes en pipelines de post-produccion.
- Despliegue en entornos con VRAM limitada: las variantes INT6 e INT4 reducen el peso del archivo a 517,49 MB y 368,89 MB respectivamente, permitiendo cargar el modelo en GPUs de consumo mas pequenas a costa de mayor tiempo de inferencia.
- Integracion en flujos ComfyUI existentes: al ser un archivo unico autodetectado como `PixArtSigma`, sustituye al checkpoint BF16 sin reconfigurar el grafo, emparejado con T5-XXL y el VAE SDXL.
- Experimentacion y evaluacion de cuantizacion en difusion: el repositorio incluye metricas (cosine, SSIM, PSNR, LPIPS) por caso y comparativas visuales de 4 vias (BF16, INT8, INT6, INT4) que sirven de referencia para estudiar el impacto de la cuantizacion en modelos de difusion.
- Generacion por lotes en servidores con GPUs de 12-16 GB: la variante INT8 ofrece un tiempo medio de 63,36 s por imagen en las 10 pruebas realizadas, con un 8 % de mejora sobre BF16 y menor huella de memoria.

## Benchmarks y rendimiento

Los datos corresponden a 10 casos nativos 2K no vistos en ComfyUI sobre una RTX 5070 de 12 GB, con 20 pasos, sampler `dpmpp_2m`, scheduler `karras`, CFG 4.5, T5-XXL y VAE SDXL con decodificacion por teselas, comparados contra el BF16 sin cuantizar (PixArt-alpha/PixArt-Sigma-XL-2-2K-MS).

| Nivel | Cosine medio | SSIM medio | PSNR medio | LPIPS medio | Tiempo 2048x2048 | Tiempo medio (10 casos) | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 (referencia) | ref | ref | ref | ref | 70,17 s | 68,17 s | 3,76 GB |
| INT8 ConvRot | 0,97681 | 0,8888 | 24,35 dB | 0,1051 | 65,88 s (1,07x) | 63,36 s (1,08x) | 3,16 GB |
| INT6 ConvRot | 0,97017 | 0,8667 | 23,02 dB | 0,1325 | 98,96 s | 88,44 s | 3,04 GB |
| INT4 ConvRot | 0,93540 | 0,7737 | 19,03 dB | 0,2472 | 145,54 s | 116,14 s | 2,90 GB |

Desglose por capacidad:

| Nivel | T2I 2048x2048 (4 casos) | Multi-aspecto 2K (4 casos) | I2I 2048x2048 denoise=0,65 (2 casos) |
|---|---|---|---|
| INT8 ConvRot | Cos 0,97977 / SSIM 0,9041 / 24,31 dB / LPIPS 0,1002 | Cos 0,96838 / SSIM 0,8381 / 22,67 dB / LPIPS 0,1314 | Cos 0,98777 / SSIM 0,9597 / 27,80 dB / LPIPS 0,0622 |
| INT6 ConvRot | Cos 0,97268 / SSIM 0,8776 / 23,07 dB / LPIPS 0,1308 | Cos 0,95985 / SSIM 0,8120 / 20,97 dB / LPIPS 0,1646 | Cos 0,98579 / SSIM 0,9540 / 27,04 dB / LPIPS 0,0716 |
| INT4 ConvRot | Cos 0,92479 / SSIM 0,7639 / 18,72 dB / LPIPS 0,2792 | Cos 0,92963 / SSIM 0,7163 / 17,45 dB / LPIPS 0,2613 | Cos 0,96814 / SSIM 0,9081 / 22,79 dB / LPIPS 0,1549 |

## Requisitos de hardware

- VRAM pico medida: 3,16 GB (INT8), 3,04 GB (INT6) y 2,90 GB (INT4) en imagenes 2K, incluyendo el encoder y el VAE con decodificacion por teselas; el BF16 de referencia alcanza 3,76 GB.
- GPU de referencia de las mediciones: NVIDIA RTX 5070 de 12 GB. No se especifican requisitos minimos oficiales ni GPUs recomendadas de gama superior.
- Cabe en GPUs de consumo: las mediciones confirman ejecucion en RTX 5070 de 12 GB; el repositorio no documenta pruebas en GPUs de menor VRAM.
- Despliegue: ComfyUI >= v0.45.0 con CUDA y `comfy-kitchen`, usando `UNETLoader` (Load Diffusion Model), encoder T5-XXL y VAE SDXL. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a difusion).
- Latencia y throughput: 65,88 s por imagen 2048x2048 con INT8 (frente a 70,17 s BF16), 98,96 s con INT6 y 145,54 s con INT4; tiempo medio en 10 casos de 63,36 s (INT8), 88,44 s (INT6) y 116,14 s (INT4).
- Tamanos de archivo: 628,94 MB (INT8), 517,49 MB (INT6) y 368,89 MB (INT4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PixArt-Sigma-XL-2-2K-MS-ConvRot INT8/INT6/INT4 | No disponible (derivado de PixArt-Sigma-XL-2-2K-MS) | No disponible | Cosine 0,935-0,977 / SSIM 0,774-0,889 / PSNR 19,0-24,4 dB frente a BF16 | OpenRAIL++ | Hugging Face y ComfyUI |
| PixArt-alpha/PixArt-Sigma-XL-2-2K-MS (BF16) | No disponible | No disponible | Referencia de comparacion del repositorio | OpenRAIL++ | Hugging Face y ComfyUI |
| Alternativas de difusion cuantizada de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de otros modelos comparables (por ejemplo, otros modelos de difusion cuantizados o de generacion de imagen 2K), por lo que la comparativa se limita al modelo base BF16 del que derivan estos checkpoints.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion de calidad frente al BF16: INT8 mantiene SSIM 0,8888, INT6 baja a 0,8667 e INT4 cae a 0,7737 con LPIPS 0,2472 en promedio, por lo que INT4 no es recomendable cuando prima la fidelidad.
- INT6 e INT4 son mas lentos que BF16 en las pruebas realizadas (88,44 s y 116,14 s frente a 68,17 s), a pesar de reducir la memoria; la ventaja de estas variantes es unicamente el menor consumo de VRAM y de tamano de archivo.
- La polucion de calidad es mas acusada en resoluciones multi-aspecto 2K (SSIM INT4 de 0,7163) y en imagen-a-imagen con INT4 (LPIPS 0,1549).
- El modelo es unicamente de generacion de imagenes; no soporta generacion de texto, razonamiento ni tool calling.
- No se documentan sesgos conocidos especificos del checkpoint cuantizado; hereda los del modelo base PixArt-Sigma-XL-2-2K-MS, no detallados en la informacion disponible.
- Riesgo de artefactos y alucinacion visual tipico de los modelos de difusion, acentuado en las cuantizaciones de menor bit-width.
- Restricciones de licencia: CreativeML Open RAIL++-M, que impone restricciones de uso recogidas en sus secciones de prohibiciones; los derivados deben mantener la atribucion (ver NOTICE y LICENSE del repositorio).
- Requiere ComfyUI >= v0.45.0 con CUDA y `comfy-kitchen`; no se garantiza su funcionamiento en otras herramientas o backends.
- No se han documentado pruebas fuera de la RTX 5070 de 12 GB, ni en entornos CPU o de VRAM inferior a la reportada.
- Los datos de benchmarks proceden de 10 casos y de un unico usuario; no constan evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/PixArt-Sigma-XL-2-2K-MS-ConvRot
- Modelo base: https://huggingface.co/PixArt-alpha/PixArt-Sigma-XL-2-2K-MS
- Informe de metricas del repositorio: `metrics/pixart_sigma_xl_2_2k_ms_eval_summary.json`
- Licencia y atribuciones: `LICENSE.md` y `NOTICE` en el repositorio
- VAE SDXL: https://huggingface.co/stabilityai/sdxl-vae
