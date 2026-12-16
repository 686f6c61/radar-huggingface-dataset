# SUSSYEATING/SD-2.1-Base-ConvRot

## Resumen

SD-2.1-Base-ConvRot es un conjunto de checkpoints de Stable Diffusion 2.1 Base cuantizados en INT8, INT6 e INT4 mediante la tecnica ConvRot, publicados por el usuario SUSSYEATING. El modelo base es `sd2-community/stable-diffusion-2-1-base` (la variante `v2-1_512-ema-pruned` de Stability AI), un modelo de difusion text-to-image de 865 millones de parametros con codificador de texto OpenCLIP ViT-H/14 y VAE. La cuantizacion se aplica exclusivamente a las capas de atencion y convolucion del UNet, manteniendo Conv2d, el text encoder y el VAE en FP16.

El objetivo es reducir el peso de los checkpoints (de 2,61 GB en FP16 a entre 2,18 y 2,31 GB) para ejecucion nativa en ComfyUI mediante los kernels `comfy-kitchen`, sin necesidad de nodos adicionales. Cada tier es estrictamente de un unico ancho de bits, sin capas mixtas de fallback a INT8. El modelo es relevante para quienes despliegan SD 2.1 en GPUs con VRAM limitada y quieren minimizar la perdida de calidad respecto al baseline FP16, con metricas publicadas de similitud (coseno, SSIM, PSNR, LPIPS) frente al modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (latent diffusion) con text encoder OpenCLIP ViT-H/14 y VAE |
| Parametros totales | no disponible (modelo base SD 2.1 Base: ~865 M en UNet, ~340 M en text encoder, ~83 M en VAE) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin ventana de contexto definida) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible (prompts en ingles recomendados por el modelo base) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Stable Diffusion 2.1 Base: un UNet con bloques residuales y atencion cruzada, un text encoder OpenCLIP ViT-H/14 y un VAE que comprime imagenes a espacio latente. La innovacion de esta publicacion es la cuantizacion ConvRot aplicada a las capas del UNet, con tres niveles de precision: INT8 tensorwise, INT6 con activaciones INT8 (w6a8) e INT4 asimetrico con activaciones INT8 (w4a8). Las capas Conv2d, el text encoder y el VAE se mantienen en FP16 para preservar la calidad de la codificacion de texto y la reconstruccion del VAE.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en esta ficha (numero de tokens, composicion del dataset, RLHF/DPO). El modelo base SD 2.1 fue entrenado por Stability AI con datos de LAION-5B filtrados y un proceso de destilacion de la variante 768 a 512. La cuantizacion ConvRot no implica reentrenamiento: se aplica sobre los pesos FP32 originales.

## Capacidades

- Generacion de imagenes text-to-image a resolucion 512x512 (y resoluciones no cuadradas como 512x768).
- Ejecucion nativa en ComfyUI mediante el nodo `Load Checkpoint` (ComfyUI >= v0.45.0) con kernels `comfy-kitchen`.
- Tres niveles de compromiso calidad/tamano: INT8 (mayor fidelidad), INT6 (equilibrio) e INT4 (menor huella).
- Compatibilidad con el ecosistema de Stable Diffusion 2.1: LoRAs, ControlNet y pipelines que acepten checkpoints SD 2.1.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues destacadas (es un modelo de difusion, no un LLM).
- Sin modo thinking, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes en ComfyUI con VRAM limitada: el tier INT4 (2,18 GB) permite cargar el modelo en GPUs consumer de 8 GB o menos, manteniendo el flujo de trabajo estandar de ComfyUI sin nodos extra.
- Prototipado rapido de pipelines text-to-image: el tier INT8 ofrece la mayor fidelidad (coseno medio 0,99677, LPIPS 0,0327) con solo un 11,4% menos de peso que FP16, adecuado para iterar prompts y composiciones.
- Despliegue en entornos con almacenamiento restringido: los tres checkpoints reducen el peso entre un 55,7% y un 58,2% respecto a FP32, util en contenedores o repositorios con cuotas de disco.
- Evaluacion comparativa de tecnicas de cuantizacion: las metricas publicadas (coseno, SSIM, PSNR, LPIPS) permiten reproducir y comparar ConvRot frente a otras tecnicas de cuantizacion en SD 2.1.
- Generacion de imagenes no cuadradas (512x768) para ilustracion o retratos: el modelo base soporta resoluciones no cuadradas y los tiers cuantizados mantienen la coherencia estructural segun las comparativas visuales publicadas.
- Integracion en pipelines de generacion por lotes en produccion: el tier INT6 (3,10 s/imagen en RTX 5070) equilibra calidad y velocidad para tareas de generacion masiva donde el tier INT8 (1,78 s/imagen) no es necesario.

## Benchmarks y rendimiento

Metricas publicadas por el autor en RTX 5070 12 GB, 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos), comparadas contra FP16 sin cuantizar:

| Tier | Coseno medio / min | SSIM medio / min | PSNR medio / min | LPIPS medio | Tiempo/imagen |
|---|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | referencia | 1,64 s |
| BF16 referencia | 0,99587 / 0,97486 | 0,92357 / 0,69071 | 30,94 / 18,69 dB | 0,0502 | 1,59 s |
| INT8 ConvRot | 0,99677 / 0,99154 | 0,93576 / 0,85527 | 29,21 / 22,67 dB | 0,0327 | 1,78 s |
| INT6 ConvRot | 0,99360 / 0,97303 | 0,87281 / 0,55707 | 25,87 / 16,00 dB | 0,0634 | 3,10 s |
| INT4 ConvRot | 0,97856 / 0,96461 | 0,70469 / 0,56239 | 19,25 / 16,52 dB | 0,1838 | 3,10 s |

No se han publicado resultados de benchmarks estandar (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta pruebas en RTX 5070 de 12 GB. Los checkpoints ocupan entre 2,18 y 2,31 GB en disco, pero la VRAM en ejecucion depende de la resolucion y del pipeline de ComfyUI.
- GPU recomendadas: cualquier GPU CUDA compatible con ComfyUI >= v0.45.0 y kernels `comfy-kitchen`; el autor valida en RTX 5070 12 GB.
- Cabe en GPU consumer: si, previsiblemente en GPUs de 8 GB o mas con el tier INT4 (2,18 GB de pesos), aunque la VRAM total en inferencia no se detalla.
- Opciones de despliegue: ComfyUI nativo (nodo `Load Checkpoint`, `comfy-kitchen`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a modelos de difusion de este formato).
- Latencia y throughput: 1,78 s/imagen (INT8), 3,10 s/imagen (INT6 e INT4) en RTX 5070 12 GB, 30 pasos, sampler `euler`/`normal`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-2.1-Base-ConvRot INT8 | ~865 M (UNet) | no aplica | Coseno 0,99677 vs FP16 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| SD-2.1-Base-ConvRot INT4 | ~865 M (UNet) | no aplica | Coseno 0,97856 vs FP16 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| sd2-community/stable-diffusion-2-1-base (FP16) | ~865 M (UNet) | no aplica | Referencia | Open RAIL++-M | Hugging Face |
| SD 2.1 Base FP32 (v2-1_512-ema-pruned) | ~865 M (UNet) | no aplica | Referencia | Open RAIL++-M | Hugging Face (Stability AI) |

No se dispone de datos de otros modelos cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada notablemente la calidad: SSIM medio 0,70469 y LPIPS 0,1838 frente a 0,0327 en INT8; no recomendado para produccion con requisitos de fidelidad alta.
- El tier INT6 presenta tiempos de inferencia de 3,10 s/imagen, similares a INT4 y casi el doble que INT8, sin una ganancia proporcional de calidad.
- Requiere ComfyUI >= v0.45.0 y una GPU CUDA con kernels `comfy-kitchen`; no funciona en otros backends (A1111, Diffusers) sin conversion adicional.
- Licencia CreativeML Open RAIL++-M con restricciones de uso basadas en el uso (Use-Based Restrictions, Seccion III y Anexo A); cualquier redistribucion debe incluir `LICENSE.md` y `NOTICE`.
- El modelo base SD 2.1 tiene sesgos conocidos de los datos de entrenamiento (LAION) y riesgo de generar contenido estereotipado o inapropiado; la cuantizacion no mitiga estos sesgos.
- No hay informacion sobre idiomas soportados; el modelo base esta orientado a prompts en ingles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-1-base
- Licencia: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/LICENSE.md
- Notice: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/NOTICE
- Metricas INT8: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/metrics/sd_v2_1_base_int8.json
- Metricas INT6: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/metrics/sd_v2_1_base_int6.json
- Metricas INT4: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot/blob/main/metrics/sd_v2_1_base_int4.json
