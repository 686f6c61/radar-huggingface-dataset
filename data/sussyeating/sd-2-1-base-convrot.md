# SUSSYEATING/SD-2.1-Base-ConvRot

## Resumen

SD-2.1-Base-ConvRot es un conjunto de checkpoints cuantizados en un solo archivo de Stable Diffusion 2.1 Base (`v2-1_512-ema-pruned`), publicado por el usuario SUSSYEATING en Hugging Face. El modelo original es un diffusion model texto-a-imagen desarrollado por Stability AI, y esta variante aplica cuantizacion ConvRot en tres niveles: INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), con el objetivo de reducir el peso en disco y facilitar la ejecucion nativa en ComfyUI mediante los kernels `comfy-kitchen`.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de un modelo ya establecido, con metricas de fidelidad frente al original FP16 (coseno, SSIM, PSNR y LPIPS) y tiempos de generacion medidos en una RTX 5070 de 12 GB. Los archivos pesan entre 2,18 GB y 2,31 GB, frente a los 2,61 GB del FP16 y los 5,21 GB del FP32, y se cargan directamente con el nodo `Load Checkpoint` de ComfyUI a partir de la version v0.45.0.

No se trata de un modelo de lenguaje, sino de un modelo de difusion para generacion de imagenes a partir de texto, con un text encoder OpenCLIP ViT-H/14 y un VAE que se mantienen en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (Stable Diffusion 2.1 Base, prediccion epsilon) con UNet, text encoder OpenCLIP ViT-H/14 y VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, text encoder y VAE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file, `diffusion-single-file`) |
| Tamano del repo | 6,8 GB |
| Tamano por checkpoint | INT8: 2,31 GB; INT6: 2,25 GB; INT4: 2,18 GB |
| Modelo base | sd2-community/stable-diffusion-2-1-base |
| Pipeline | text-to-image |
| Compatibilidad | ComfyUI >= v0.45.0 con kernels `comfy-kitchen` (GPU CUDA) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint oficial Stable Diffusion 2.1 Base (`v2-1_512-ema-pruned`), que emplea una UNet de difusion con prediccion epsilon, un text encoder OpenCLIP ViT-H/14 y un VAE. La cuantizacion ConvRot se aplica a las capas Conv2d de la UNet, manteniendo el text encoder y el VAE en FP16. Cada nivel de cuantizacion es estrictamente de un unico ancho de bits, sin capas de respaldo mixtas en INT8.

No se dispone de informacion sobre el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de ajuste fino), ya que la model card se centra exclusivamente en el proceso de cuantizacion y evaluacion. Tampoco se documenta la tecnica ConvRot en detalle mas alla de su nombre y de los formatos de cuantizacion resultantes.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con resolucion base de 512x512 y soporte para formatos no cuadrados (se mencionan comparativas 512x768).
- Generacion foto a foto (I2I), segun se desprende de la evaluacion con casos de "photo I2I".
- Ejecucion nativa en ComfyUI mediante el nodo `Load Checkpoint`, sin nodos adicionales.
- Tres niveles de cuantizacion seleccionables (INT8, INT6, INT4) para ajustar el equilibrio entre fidelidad y peso.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes en ComfyUI con recursos limitados: el checkpoint INT8 (2,31 GB) permite cargar Stable Diffusion 2.1 Base en GPUs consumer de 8-12 GB con una perdida de fidelidad reducida (coseno medio 0,99677, LPIPS 0,0327), adecuado para prototipado rapido.
- Despliegue en entornos con VRAM ajustada: el checkpoint INT4 (2,18 GB) reduce el peso un 58,2 % frente a FP32 y permite ejecutar el modelo en GPUs de gama media, aceptando una caida de calidad mas pronunciada (LPIPS 0,1838, SSIM medio 0,70469).
- Pipelines de generacion por lotes en produccion: los tiempos de generacion medidos (1,78 s/imagen en INT8, 3,10 s/imagen en INT6 e INT4 sobre RTX 5070) permiten estimar el throughput en tareas de generacion masiva de imagenes.
- Evaluacion comparativa de tecnicas de cuantizacion: los informes JSON incluidos (`metrics/sd_v2_1_base_int8.json`, `int6.json`, `int4.json`) sirven como referencia para investigar el impacto de ConvRot en modelos de difusion.
- Generacion de imagenes no cuadradas: las comparativas 512x768 documentadas permiten usar el modelo en formatos verticales para contenidos editoriales o redes sociales.
- Integracion en flujos de trabajo de investigacion sobre difusion: al ser un derivado del checkpoint oficial SD 2.1 Base, sirve como base cuantizada para experimentos de ajuste fino o evaluacion de robustez.

## Benchmarks y rendimiento

Evaluacion realizada en una RTX 5070 de 12 GB con 10 casos (6 T2I cuadrados, 2 T2I no cuadrados y 2 I2I fotograficos), comparando frente al FP16 sin cuantizar (`sd2-community/stable-diffusion-2-1-base`):

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio | Tiempo/imagen |
|---|---|---|---|---|---|
| FP16 Baseline | referencia | referencia | referencia | referencia | 1,64 s |
| BF16 Reference | 0,99587 / 0,97486 | 0,92357 / 0,69071 | 30,94 / 18,69 dB | 0,0502 | 1,59 s |
| INT8 ConvRot | 0,99677 / 0,99154 | 0,93576 / 0,85527 | 29,21 / 22,67 dB | 0,0327 | 1,78 s |
| INT6 ConvRot | 0,99360 / 0,97303 | 0,87281 / 0,55707 | 25,87 / 16,00 dB | 0,0634 | 3,10 s |
| INT4 ConvRot | 0,97856 / 0,96461 | 0,70469 / 0,56239 | 19,25 / 16,52 dB | 0,1838 | 3,10 s |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de fidelidad frente al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: no se indica de forma explicita; los archivos pesan entre 2,18 GB y 2,31 GB, por lo que en FP16 el modelo original ocupa aproximadamente 2,61 GB de pesos, a lo que hay que sumar el text encoder, el VAE y las activaciones durante la generacion.
- GPU recomendadas: la evaluacion se realizo en una RTX 5070 de 12 GB; se requiere una GPU CUDA compatible con los kernels `comfy-kitchen`.
- Compatibilidad con GPU consumer: si, segun la evaluacion en RTX 5070 de 12 GB; no se documentan pruebas en GPUs de 8 GB o inferiores.
- Opciones de despliegue: ComfyUI >= v0.45.0 mediante el nodo `Load Checkpoint` con kernels `comfy-kitchen`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 1,78 s/imagen (INT8), 3,10 s/imagen (INT6 e INT4), frente a 1,64 s/imagen del FP16 y 1,59 s/imagen del BF16, medidos con 30 pasos y scheduler `euler`/`normal` en RTX 5070.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-2.1-Base-ConvRot INT8 | no disponible (2,31 GB) | no aplica | Coseno 0,99677; LPIPS 0,0327 | Open RAIL++-M | Hugging Face, ComfyUI |
| SD-2.1-Base-ConvRot INT6 | no disponible (2,25 GB) | no aplica | Coseno 0,99360; LPIPS 0,0634 | Open RAIL++-M | Hugging Face, ComfyUI |
| SD-2.1-Base-ConvRot INT4 | no disponible (2,18 GB) | no aplica | Coseno 0,97856; LPIPS 0,1838 | Open RAIL++-M | Hugging Face, ComfyUI |
| sd2-community/stable-diffusion-2-1-base (FP16) | no disponible (2,61 GB) | no aplica | referencia | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SD-2.0-Base-ConvRot | no disponible | no aplica | no disponible | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SD-2.1-768-ConvRot | no disponible | no aplica | no disponible | Open RAIL++-M | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion INT4 degrada notablemente la fidelidad: SSIM medio de 0,70469 y LPIPS de 0,1838 frente a 0,93576 y 0,0327 en INT8, por lo que no es recomendable para produccion con requisitos de calidad altos.
- Los kernels `comfy-kitchen` requieren GPU CUDA y ComfyUI >= v0.45.0; no se documenta soporte para CPU, ROCm u otros backends.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso basadas en el anexo A y obliga a redistribuir `LICENSE.md` y `NOTICE` junto con cualquier copia derivada.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta variante; al heredar el comportamiento de SD 2.1 Base, aplican las limitaciones conocidas del modelo original.
- El modelo no es un modelo de lenguaje y no ofrece tool calling, agentes ni razonamiento multi-paso.
- El repositorio tiene 0 likes y 259 descargas en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No se documenta el proceso de cuantizacion ConvRot en detalle, lo que dificulta auditar su reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- SD-2.0-Base-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- SD-2.0-768-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
- SD-2.1-768-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Licencia (CreativeML Open RAIL++-M): https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/NOTICE
