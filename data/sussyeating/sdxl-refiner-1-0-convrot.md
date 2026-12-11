# SUSSYEATING/SDXL-Refiner-1.0-ConvRot

## Resumen

SDXL Refiner 1.0 ConvRot es una versión cuantizada del modelo de difusión Stability AI SDXL Refiner 1.0, publicada por el usuario SUSSYEATING en Hugging Face. Se distribuye como checkpoints single-file en formato safetensors listos para cargar directamente en ComfyUI, con tres niveles de precisión: INT8, INT6 (W6A8) e INT4 (W4A8). El objetivo es reducir el peso en disco y la huella de memoria del refiner sin degradar de forma apreciable la calidad de imagen respecto al modelo original en FP16.

El modelo base, SDXL Refiner 1.0, es el módulo de refinado de la familia Stable Diffusion XL: se emplea en la segunda fase del pipeline de generación, refinando los latentes producidos por SDXL Base para mejorar detalle y coherencia a alta resolución (1024x1024). Esta versión mantiene las capas Conv2d, los codificadores de texto (CLIP-L y OpenCLIP-G) y el VAE sin cuantizar en FP16, y solo cuantiza las capas lineales del UNet mediante la técnica ConvRot, ejecutable con los kernels nativos de ComfyUI (comfy-kitchen).

La relevancia práctica es doble: por un lado, reduce el tamaño del checkpoint de 6,08 GB (FP16) a 4,64 GB (INT8), 4,37 GB (INT6) y 4,02 GB (INT4); por otro, el autor reporta métricas de similitud muy altas frente al original (SSIM de 0,9928 en INT8 y PSNR de 43,72 dB), lo que convierte a esta variante en una opción viable para entornos con VRAM ajustada que quieran mantener el flujo Base+Refiner en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (SDXL Refiner 1.0) con capas lineales cuantizadas ConvRot; Conv2d, text encoders y VAE en FP16 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | INT8 (W8A8), INT6 (W6A8), INT4 (W4A8 asimétrico) |
| Idiomas soportados | no disponible (modelo texto-a-imagen; los prompts dependen de CLIP-L y OpenCLIP-G) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file, diffusion-single-file) |

Tamaños de checkpoint publicados:

| Nivel de precisión | Archivo | Tamaño | Lineales cuantizadas |
|---|---|---|---|
| INT8 ConvRot | `sdxl-refiner-1.0-int8-convrot.safetensors` | 4,64 GB (-23,6 %) | 484 / 484 INT8 |
| INT6 ConvRot | `sdxl-refiner-1.0-int6-convrot.safetensors` | 4,37 GB (-28,0 %) | 483 / 484 INT6 (W6A8) + 1 INT8 |
| INT4 ConvRot | `sdxl-refiner-1.0-int4-convrot.safetensors` | 4,02 GB (-33,9 %) | 483 / 484 INT4 (W4A8) + 1 INT8 |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del SDXL Refiner 1.0 de Stability AI. No se ha reentrenado: se parte de los pesos originales en FP16 y se aplica la técnica ConvRot sobre las capas lineales del UNet. Las capas convolucionales (Conv2d), los dos codificadores de texto (CLIP-L y OpenCLIP-G) y el VAE permanecen en FP16, de modo que la pérdida de calidad se concentra únicamente en las transformaciones lineales del UNet.

ConvRot produce checkpoints ejecutables con los kernels nativos `comfy-kitchen` integrados en ComfyUI (versión >= v0.45.0), sin necesidad de nodos personalizados ni desempaquetado previo. En el caso del Refiner se conserva una clave de detección de arquitectura en ConvRot INT8 para que el nodo `Load Checkpoint` de ComfyUI identifique correctamente la arquitectura Refiner. El autor no detalla en la model card la composición del dataset de entrenamiento original ni el proceso de alineación del modelo base, por lo que esa información debe consultarse en la model card de stabilityai/stable-diffusion-xl-refiner-1.0.

## Capacidades

- Refinado de imágenes en pipeline image-to-image: recibe latentes generados por SDXL Base y mejora detalle y coherencia a 1024x1024.
- Generación de imagen condicionada por texto a través del pipeline completo Base+Refiner (handoff típico en el paso 0,8 de 40 pasos).
- Compatibilidad directa con ComfyUI mediante el nodo `Load Checkpoint` estándar (ComfyUI >= v0.45.0).
- Tres niveles de precisión seleccionables según el compromiso calidad/VRAM.
- Ejecución con kernels CUDA nativos de ComfyUI (comfy-kitchen), sin nodos extra.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es un modelo de difusión de imagen.

## Casos de uso

- Refinado de alta resolución en flujos SDXL Base+Refiner: se carga el checkpoint INT8 en `ComfyUI/models/checkpoints/` y se conecta como segunda etapa tras el Base, aprovechando el handoff en el paso 0,8 para obtener imágenes de 1024x1024 con mayor detalle.
- Despliegue en GPUs con VRAM limitada: la variante INT4 (4,02 GB) reduce la huella del refiner un 33,9 % frente a FP16, lo que permite mantener el pipeline completo en tarjetas de gama media.
- Entornos de producción con almacenamiento restringido: los tres checkpoints pesan entre 4,02 y 4,64 GB, lo que facilita alojar varias variantes en un mismo servidor o contenedor.
- Iteración rápida en estudios de ilustración: la velocidad reportada de 0,53-0,57 s por imagen (en caliente) permite probar variaciones de prompt y semilla con retroalimentación casi inmediata.
- Automatización de pipelines de generación de imágenes por lotes: al ser un single-file safetensors compatible con ComfyUI estándar, se integra en flujos headless o scripts de automatización sin dependencias adicionales.
- Evaluación comparativa de cuantizaciones: las métricas publicadas (cosine, SSIM, PSNR) permiten elegir el nivel de precisión adecuado según el requisito de fidelidad frente al original FP16.

## Benchmarks y rendimiento

Evaluación del autor sobre 8 prompts a 1024x1024 en ComfyUI v0.45.3, comparada contra el SDXL Refiner 1.0 sin cuantizar en FP16. Referencia BF16 sin cuantizar frente a FP16: cosine 0,99991 (mín. 0,99987), SSIM 0,99072 (mín. 0,98573), PSNR 42,85 dB (mín. 39,97 dB).

| Nivel de precisión | Cosine media / mín. | SSIM media / mín. | PSNR media / mín. | Velocidad en caliente |
|---|---|---|---|---|
| INT8 ConvRot | 0,99992 / 0,99985 | 0,99280 / 0,98939 | 43,72 / 41,02 dB | 0,53 s/imagen |
| INT6 ConvRot | 0,99985 / 0,99973 | 0,99041 / 0,98686 | 42,08 / 40,52 dB | 0,56 s/imagen |
| INT4 ConvRot | 0,99904 / 0,99849 | 0,97662 / 0,96690 | 37,68 / 35,40 dB | 0,57 s/imagen |

No se han publicado resultados de benchmarks estándar de calidad de imagen (FID, CLIP score) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de checkpoint orientativo es de 4,64 GB (INT8), 4,37 GB (INT6) y 4,02 GB (INT4), a lo que hay que sumar el VAE, los text encoders en FP16 y los latentes del pipeline.
- GPU recomendadas: no especificadas por el autor; por tamaño de checkpoint, tarjetas consumer con 8 GB o más de VRAM son el objetivo razonable, y A100/H100 para despliegues de mayor volumen.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas de 8 GB o superior, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels nativos comfy-kitchen; no se mencionan otros backends (vLLM, llama.cpp, TGI no aplican a este tipo de modelo).
- Latencia y throughput: 0,53 s/imagen (INT8), 0,56 s/imagen (INT6) y 0,57 s/imagen (INT4) en caliente, según las mediciones del autor en ComfyUI v0.45.3.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL Refiner 1.0 ConvRot (este) | Refiner SDXL cuantizado | 4,02-4,64 GB | INT8 / INT6 / INT4 | Open RAIL++-M | Hugging Face, ComfyUI |
| stabilityai/stable-diffusion-xl-refiner-1.0 | Refiner SDXL original | ~6,08 GB FP16 | FP16 | Open RAIL++-M | Hugging Face, diffusers, ComfyUI |
| SUSSYEATING/SDXL-Base-1.0-ConvRot | Base SDXL cuantizado | no disponible | ConvRot | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SDXL-Turbo-ConvRot | Turbo SDXL cuantizado | no disponible | ConvRot | Stability AI Community License | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de refinado, no un generador autónomo: requiere un modelo Base (SDXL Base 1.0 o compatible) para producir latentes de partida.
- La cuantización introduce pérdida de fidelidad respecto al FP16; la variante INT4 es la que más se aleja (SSIM 0,97662, PSNR 37,68 dB), por lo que conviene reservarla para casos donde el ahorro de VRAM prime sobre la fidelidad.
- No se han publicado evaluaciones con métricas estándar de calidad de imagen (FID, CLIP score), solo similitud frente al original.
- Licencia CreativeML Open RAIL++-M: incluye restricciones de uso (cláusulas de uso aceptable) que deben revisarse antes de un despliegue comercial; es obligatorio redistribuir `LICENSE.md` y `NOTICE` junto con el modelo.
- El modelo es un derivado del SDXL Refiner 1.0 de Stability AI; los sesgos del modelo original se heredan y no se documentan en esta ficha.
- Requiere ComfyUI >= v0.45.0 para cargar los checkpoints con los kernels nativos; versiones anteriores no son compatibles.
- No se dispone de información sobre idiomas soportados ni sobre el comportamiento multilingüe de los prompts más allá de lo que ofrecen CLIP-L y OpenCLIP-G.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-refiner-1.0
- Repositorio relacionado SDXL Base ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- Repositorio relacionado SDXL Lightning ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Repositorio relacionado SDXL Turbo ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Turbo-ConvRot
- Licencia (CreativeML Open RAIL++-M): https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot/blob/main/LICENSE.md
- Atribuciones: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot/blob/main/NOTICE
