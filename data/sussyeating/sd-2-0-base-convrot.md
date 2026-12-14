# SUSSYEATING/SD-2.0-Base-ConvRot

## Resumen

SD-2.0-Base-ConvRot es un conjunto de checkpoints cuantizados en un solo archivo de Stable Diffusion 2.0 Base (`512-base-ema`) publicado por el usuario SUSSYEATING. El modelo base es el U-Net de difusion de Stability AI para generacion texto-a-imagen a 512x512 píxeles, y esta ficha redistribuye tres variantes cuantizadas con la tecnica ConvRot: INT8, INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), derivadas de los pesos FP32 originales y pensadas para ejecucion nativa en ComfyUI mediante los kernels `comfy-kitchen`.

El objetivo es reducir el peso del checkpoint (de 2,61 GB en FP16 o 5,21 GB en FP32 a entre 2,18 y 2,31 GB) manteniendo las capas Conv2d, el codificador de texto OpenCLIP ViT-H/14 y el VAE en FP16. El repositorio ocupa 6,8 GB e incluye los tres archivos safetensors, comparativas visuales y metricas de evaluacion. Es relevante porque permite ejecutar SD 2.0 Base en GPUs de consumo con VRAM limitada usando el nodo estandar `Load Checkpoint` de ComfyUI (>= v0.45.0), sin nodos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (Stable Diffusion 2.0 Base, `512-base-ema`) con codificador de texto OpenCLIP ViT-H/14 y VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; resolucion de imagen 512x512) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, text encoder y VAE en FP16 |
| Idiomas soportados | no disponible (prompts en ingles segun el modelo base) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file, `diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion 2.0 Base (`sd2-community/stable-diffusion-2-base`), un modelo de difusion latente con U-Net, codificador de texto OpenCLIP ViT-H/14 y VAE, entrenado por Stability AI para generacion texto-a-imagen a 512x512. Esta publicacion no reentrena el modelo: parte de los pesos FP32 upstream y aplica cuantizacion ConvRot para producir tres tiers de precision (INT8, INT6 e INT4). Las capas Conv2d, el text encoder y el VAE se mantienen en FP16; cada tier empaquetado es de un unico ancho de bits, sin capas de fallback mixtas a INT8.

La innovacion tecnica destacable es la cuantizacion ConvRot aplicada a las capas convolucionales del U-Net, junto con la integracion nativa en ComfyUI a traves de `comfy-kitchen`. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo etapas de RLHF/DPO, ya que el modelo base es de difusion y no de lenguaje.

## Capacidades

- Generacion texto-a-imagen a 512x512 (T2I cuadrado y no cuadrado, por ejemplo 512x768).
- Edicion imagen-a-imagen (I2I) fotorrealista, segun los casos evaluados en la model card.
- Ejecucion nativa en ComfyUI mediante el nodo `Load Checkpoint` (ComfyUI >= v0.45.0) con kernels `comfy-kitchen`.
- Tres niveles de precision intercambiables: INT8, INT6 e INT4, con distintos compromisos de calidad y velocidad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Generacion de imagenes en equipos con GPU de consumo: los checkpoints INT8/INT6/INT4 reducen el peso a 2,18-2,31 GB frente a 2,61 GB en FP16, lo que facilita cargar SD 2.0 Base en GPUs con 8-12 GB de VRAM (la evaluacion se hizo en una RTX 5070 de 12 GB).
- Prototipado rapido en ComfyUI: al cargarse con el nodo estandar `Load Checkpoint` sin nodos extra, permite sustituir el checkpoint FP16 por una version cuantizada en flujos de trabajo existentes con un solo cambio de archivo.
- Despliegue en entornos con VRAM ajustada: la variante INT4 (2,18 GB) es adecuada cuando la prioridad es minimizar memoria aunque se acepte una perdida notable de calidad (SSIM medio 0,72551, LPIPS 0,1668).
- Generacion de imagenes no cuadradas (por ejemplo 512x768): la model card incluye comparativas especificas para formato vertical, por lo que es util para ilustraciones, posters o contenido para redes.
- Edicion imagen-a-imagen fotorrealista: los casos de evaluacion incluyen dos tareas I2I fotograficas, de modo que el checkpoint puede emplearse en flujos de retoque o variacion de imagenes existentes.
- Evaluacion comparativa de cuantizacion: el repositorio incluye metricas (coseno, SSIM, PSNR, LPIPS) y comparativas visuales de cuatro vias, utiles para investigar el impacto de ConvRot en INT8/INT6/INT4 frente a FP16 y BF16.

## Benchmarks y rendimiento

Metricas publicadas en la model card, medidas en una RTX 5070 de 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos), comparadas contra el FP16 sin cuantizar (`sd2-community/stable-diffusion-2-base`):

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio | Tiempo por imagen (warm) |
|---|---|---|---|---|---|
| FP16 Baseline | referencia | referencia | referencia | referencia | 1,60 s |
| BF16 Reference | 0,99755 / 0,99196 | 0,93849 / 0,71857 | 31,57 / 19,67 dB | 0,0271 | 1,58 s |
| INT8 ConvRot | 0,99756 / 0,99330 | 0,95433 / 0,86891 | 31,30 / 21,63 dB | 0,0215 | 1,87 s |
| INT6 ConvRot | 0,99362 / 0,98282 | 0,89965 / 0,67593 | 26,95 / 18,56 dB | 0,0507 | 3,40 s |
| INT4 ConvRot | 0,98001 / 0,94080 | 0,72551 / 0,46872 | 20,05 / 14,72 dB | 0,1668 | 3,17 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explicita; la evaluacion se realizo en una RTX 5070 de 12 GB. Los checkpoints pesan entre 2,18 GB (INT4) y 2,31 GB (INT8), a lo que hay que sumar el text encoder OpenCLIP ViT-H/14 y el VAE en FP16, y las activaciones de inferencia.
- GPU recomendadas: cualquier GPU CUDA compatible con `comfy-kitchen`; la model card exige una GPU CUDA y ComfyUI >= v0.45.0. La referencia medida es RTX 5070 12 GB.
- Cabe en GPU de consumo: si, segun la evaluacion en RTX 5070 de 12 GB; no se confirma el minimo exacto en GPUs de 8 GB o menos.
- Opciones de despliegue: ComfyUI (nodo `Load Checkpoint`, kernels `comfy-kitchen`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: tiempos por imagen en RTX 5070 con 30 pasos, sampler `euler` / `normal`: 1,60 s (FP16), 1,58 s (BF16), 1,87 s (INT8), 3,40 s (INT6), 3,17 s (INT4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Calidad frente a FP16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-2.0-Base-ConvRot INT8 | no disponible | 512x512 | SSIM 0,95433, LPIPS 0,0215 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| SD-2.0-Base-ConvRot INT6 | no disponible | 512x512 | SSIM 0,89965, LPIPS 0,0507 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| SD-2.0-Base-ConvRot INT4 | no disponible | 512x512 | SSIM 0,72551, LPIPS 0,1668 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| Stable Diffusion 2.0 Base FP16 (`sd2-community/stable-diffusion-2-base`) | no disponible | 512x512 | referencia | Open RAIL++-M | Hugging Face (sd2-community) |

No se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante INT4 degrada la calidad de forma notable: SSIM medio 0,72551 (minimo 0,46872) y LPIPS 0,1668 frente a 0,0271 del BF16, por lo que no es recomendable para produccion con requisitos visuales estrictos.
- La variante INT6 tambien pierde calidad frente a INT8 y BF16 (SSIM 0,89965, LPIPS 0,0507) y es mas lenta (3,40 s frente a 1,87 s en INT8).
- La cuantizacion esta pensada para ComfyUI con `comfy-kitchen` y GPU CUDA; no se garantiza su funcionamiento en otros entornos o backends.
- Requiere ComfyUI >= v0.45.0; versiones anteriores no cargaran los checkpoints con los kernels nativos.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso basadas en el uso (Use-Based Restrictions) y obliga a redistribuir `LICENSE.md` y `NOTICE` con cualquier copia derivada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de las metricas declaradas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion visual ni comportamiento con prompts en idiomas distintos del ingles.
- El modelo base SD 2.0 Base esta orientado a 512x512; resoluciones mayores pueden degradar la calidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-base
- Licencia (CreativeML Open RAIL++-M): https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot/blob/main/NOTICE
- Metricas INT8: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot/blob/main/metrics/sd_v2_0_base_int8.json
- Metricas INT6: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot/blob/main/metrics/sd_v2_0_base_int6.json
- Metricas INT4: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot/blob/main/metrics/sd_v2_0_base_int4.json
