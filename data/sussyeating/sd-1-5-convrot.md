# SUSSYEATING/SD-1.5-ConvRot

## Resumen

SD-1.5-ConvRot es una coleccion de checkpoints de Stable Diffusion 1.5 cuantizados en un unico archivo `.safetensors` mediante la tecnica ConvRot (cuantizacion con rotacion de canales orientada a preservar la calidad). Lo publica el usuario SUSSYEATING en Hugging Face y se distribuye en tres niveles: INT8 (1,87 GB), INT6 w6a8_int8 (1,82 GB) e INT4 asym_w4a8_int8 (1,75 GB), frente a los 2,13 GB del modelo base en FP16.

El modelo resuelve un problema concreto de despliegue: reducir la huella de memoria de SD 1.5 manteniendo calidad visual cercana al original y cargando directamente en ComfyUI con el nodo `Load Checkpoint` estandar (ComfyUI >= v0.45.0), sin nodos personalizados. Las capas Conv2d, el text encoder CLIP y el VAE se mantienen en FP16, y solo se cuantizan los pesos del UNet.

Es relevante ahora porque permite ejecutar SD 1.5 en GPU consumer con menos VRAM y mejor tiempo de carga, con metricas de fidelidad publicadas (cosine, SSIM, PSNR y LPIPS) frente al baseline FP16. El repo ocupa 5,4 GB e incluye los tres tiers, comparativas visuales, workflows de ComfyUI y los JSON de evaluacion. Codigo base: `stable-diffusion-v1-5/stable-diffusion-v1-5`. Licencia: CreativeML Open RAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet (difusion latente, SD 1.5) con cuantizacion ConvRot; CLIP y VAE en FP16 |
| Parametros totales | no disponible (modelo base SD 1.5) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion text-to-image) |
| Tipos de cuantizacion | INT8 tensorwise, INT6 (w6a8_int8), INT4 (asym_w4a8_int8) |
| Idiomas soportados | no disponible (prompts en ingles por herencia de SD 1.5) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors, single-file para ComfyUI (`diffusion-single-file`) |

Tamano de cada checkpoint: INT8 1,87 GB (-12,5 % frente a FP16), INT6 1,82 GB (-14,9 %), INT4 1,75 GB (-18,0 %). Referencia FP16 2,13 GB / FP32 4,27 GB. Repositorio total: 5,4 GB.

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento del checkpoint `stable-diffusion-v1-5/stable-diffusion-v1-5` (UNet latente de difusion + CLIP ViT-L/14 como text encoder + VAE). ConvRot aplica rotaciones de canales por capa para reducir el error introducido al cuantizar el UNet, manteniendo Conv2d, CLIP y VAE en FP16. Los tres tiers son de ancho de bit estricto (sin capas de fallback INT8 mezcladas en los packed tiers INT6/INT4).

No hay preentrenamiento adicional referido en la informacion disponible: no se documenta fine-tuning, RLHF, DPO ni datasets nuevos. La contribucion tecnica es la cuantizacion y el empaquetado single-file con kernels nativos `comfy-kitchen` para ejecucion en ComfyUI (CUDA, ComfyUI >= v0.45.0). Se incluyen checkpoints relacionados SD 1.1-1.4 ConvRot del mismo autor.

## Capacidades

- Generacion text-to-image (pipeline `text-to-image`) heredada de SD 1.5.
- Image-to-image (la evaluacion incluye 2 casos photo I2I).
- Resoluciones cuadradas (512x512) y no cuadradas (768x512, 512x768) segun las comparativas incluidas.
- Carga directa en ComfyUI con `Load Checkpoint` (sin nodos extra).
- Tres niveles de cuantizacion seleccionables por calidad/huella.
- No se documentan: tool calling, agentes, reasoning multietapa, capacidades multilingues explicitas ni thinking mode (no aplica a un modelo de difusion).

## Casos de uso

- Despliegue en GPU consumer de 8-12 GB: con INT8 (1,87 GB) o INT4 (1,75 GB) cabe holgadamente junto al VAE y CLIP en FP16 y el overhead de ComfyUI, permitiendo generar a 512x512 con latencia en torno a 1,7-2,8 s/imagen en RTX 5070.
- Prototipado rapido en ComfyUI: al cargar con el nodo estandar y empaquetar todo en un solo `.safetensors`, se reduce la friccion de instalar nodos y permite versionar checkpoints en pipelines existentes.
- Generacion por lotes en produccion grafica: INT8 reporta 1,68 s/imagen warm (mejor que el baseline FP16 de 1,71 s) y la menor huella libera VRAM para batching, adecuado para catalogos o variantes.
- Image-to-image para retoque ligero: los casos I2I de la evaluacion muestran SSIM/LPIPS comparables al baseline en INT8, util para upscales menores o cambios de estilo controlados.
- Generacion de bocetos e ilustracion a 512x512 y formatos 768x512/512x768 para redes sociales y mockups, aprovechando las comparativas visuales del repo como referencia de calidad.
- Entornos con requisitos de almacenamiento: INT4 a 1,75 GB reduce el espacio en imagenes de contenedor o snapshots de modelos de terceros (por ejemplo, demos publicas o entornos embebidos).
- Benchmarking de cuantizacion: sirve como referencia reproducible (cosine, SSIM, PSNR, LPIPS frente a FP16) para comparar tecnicas de cuantizacion en UNet de difusion.

## Benchmarks y rendimiento

Evaluacion en RTX 5070 12 GB, 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I), 30 pasos, sampler `euler`/`normal`. Referencia: FP16 `v1-5-pruned-emaonly`.

| Tier | Cosine media / min | SSIM media / min | PSNR media / min (dB) | LPIPS media | Tiempo warm/imagen |
|---|---|---|---|---|---|
| FP16 baseline | ref | ref | ref | ref | 1,71 s |
| BF16 referencia | 0,99203 / 0,94569 | 0,90432 / 0,73946 | 27,85 / 19,32 | 0,0629 | 1,70 s |
| INT8 ConvRot | 0,99677 / 0,98331 | 0,94144 / 0,84314 | 29,89 / 20,69 | 0,0323 | 1,68 s |
| INT6 ConvRot | 0,99448 / 0,98438 | 0,87074 / 0,64944 | 25,11 / 16,02 | 0,0738 | 2,80 s |
| INT4 ConvRot | 0,98090 / 0,94559 | 0,74307 / 0,55958 | 20,16 / 15,43 | 0,1557 | 2,62 s |

Observaciones: INT8 supera al BF16 de referencia en todas las metricas frente a FP16; INT6 e INT4 degradan SSIM/PSNR/LPIPS de forma progresiva. No se han publicado benchmarks en tareas humanas (FID, CLIP score, evaluaciones tipo leaderboard) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: INT8 ~1,87 GB de pesos + CLIP/VAE en FP16 + overhead CUDA/ComfyUI; en la practica debe caber en GPU de 6-8 GB. INT6/INT4 ligeramente menores (1,82 y 1,75 GB).
- GPU recomendadas: cualquier CUDA GPU compatible con `comfy-kitchen`; validado en RTX 5070 12 GB. GPUs de 8 GB (RTX 3060 Ti/4060) y superiores son el objetivo realista.
- Consumer GPU: si, cabe en GPUs consumer de 8 GB o mas. Una RTX 4090 o modelos superiores no son necesarios, pero aceleran la generacion.
- Opciones de despliegue: ComfyUI >= v0.45.0 con nodo `Load Checkpoint` y soporte `comfy-kitchen` (requiere CUDA). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusion single-file de esta forma).
- Latencia y throughput: segun la tabla, warm time de 1,68 s (INT8), 2,80 s (INT6) y 2,62 s (INT4) por imagen a 512x512, 30 pasos, en RTX 5070 12 GB. No se documenta throughput en batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.5-ConvRot (este) | no disponible (base SD 1.5) | N/A; safetensors single-file 1,75-1,87 GB | cosine INT8 0,99677 vs FP16; ~1,68-2,80 s/img | creativeml-openrail-m | HF, 629 descargas |
| stable-diffusion-v1-5/stable-diffusion-v1-5 | 860M UNet aprox. (no verificado en la info disponible) | N/A; safetensors/ckpt 2,13 GB FP16 | baseline FP16, 1,71 s/img | creativeml-openrail-m | HF |
| SUSSYEATING/SD-1.4-ConvRot | no disponible | N/A; safetensors | no disponible (misma tecnica ConvRot) | creativeml-openrail-m | HF |
| SUSSYEATING/SD-1.3-ConvRot | no disponible | N/A; safetensors | no disponible (misma tecnica ConvRot) | creativeml-openrail-m | HF |
| SUSSYEATING/SD-1.2-ConvRot | no disponible | N/A; safetensors | no disponible | creativeml-openrail-m | HF |
| SUSSYEATING/SD-1.1-ConvRot | no disponible | N/A; safetensors | no disponible | creativeml-openrail-m | HF |

Alternativas de cuantizacion SD 1.5 (por ejemplo otros formatos GGUF o FP8) no estan recogidas en la informacion disponible; no se puede comparar con datos verificados.

## Limitaciones y advertencias

- Cuantizacion agresiva: INT4 reduce SSIM a 0,743 de media (min 0,560) y LPIPS a 0,156; INT6 tambien degrada (SSIM 0,871). Para calidad visual realista, preferir INT8 o baseline FP16.
- Latencia: INT6 e INT4 son mas lentos que FP16 en los datos reportados (2,80 y 2,62 s frente a 1,71 s), por lo que la ganancia es de huella, no de velocidad.
- Sesgos: SD 1.5 hereda sesgos del dataset de imagen-texto original; no hay evaluacion de sesgos en el repo.
- Alucinacion visual y artefactos de prompt: propio de SD 1.5, puede generar manos, texto y anatomias incorrectas; la cuantizacion puede amplificar artefactos finos.
- Idiomas: no se documentan; los prompts de SD 1.5 suelen rendir mejor en ingles.
- Licencia: CreativeML Open RAIL-M impone restricciones de uso (Attachment A) y obligacion de propagar LICENSE y NOTICE en redistribuciones; verificar cláusulas antes de uso comercial.
- Requiere ComfyUI >= v0.45.0 y GPU CUDA con `comfy-kitchen`; no funciona en entornos sin soporte de kernels nativos.
- Repo grande (5,4 GB): incluye los tres tiers y activos auxiliares; al descargar, seleccionar solo el `.safetensors` deseado.
- Autor con 0 likes y nombre no institucional: no hay garantias de mantenimiento ni soporte; usar con cautela en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repos relacionados: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot, https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot, https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot, https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Licencia: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/LICENSE.md
- Avisos de atribucion: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/NOTICE
- Metricas: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/metrics/sd_v1_5_int8.json, https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/metrics/sd_v1_5_int6.json, https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/metrics/sd_v1_5_int4.json
- Workflow T2I: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/workflows/sd_1_5_t2i.json
- Checkpoints: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/sd-v1-5-int8-convrot.safetensors, https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/sd-v1-5-int6-convrot.safetensors, https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/sd-v1-5-int4-convrot.safetensors
