# SUSSYEATING/Show-o2-1.5B-HQ-ConvRot

## Resumen

Show-o2 1.5B-HQ ConvRot es una version cuantizada del modelo multimodal any-to-any showlab/show-o2-1.5B-HQ, publicada por el usuario SUSSYEATING. Integra en un unico checkpoint de safetensors tres capacidades: generacion de imagen texto-a-imagen mediante flow matching con resoluciones nativas de 512x512 y 1024x1024, comprension multimodal (VQA) bilingue en ingles y chino, y generacion de lenguaje. El modelo base combina un backbone Qwen2.5 de 1.5B parametros con un cabezal de difusion inspirado en Wan2.1 y un codificador visual SigLIP.

La aportacion relevante de esta variante es la cuantizacion ConvRot aplicada de forma estricta a un solo ancho de bit en las 276 capas lineales del transformer (196 lineales del backbone Qwen2.5 y 80 del cabezal de difusion), sin capas mixtas de respaldo. Se ofrecen tres niveles: INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), con tamanos de 3.50 GB, 3.09 GB y 2.55 GB frente a los 5.66 GB del BF16. El objetivo es ejecutar generacion de imagen de alta resolucion y comprension multimodal en GPU de consumo (el autor reporta pruebas en una RTX 5070 de 12 GB) a traves de ComfyUI o de Python con kernels CUDA de comfy-kitchen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: backbone Qwen2.5 (transformer decoder) + cabezal de difusion flow-matching estilo Wan2.1 + codificador visual SigLIP So400m |
| Parametros totales | 1.5B (modelo base show-o2-1.5B-HQ) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 `int8_tensorwise`, INT6 `w6a8_int8`, INT4 `asym_w4a8_int8` (276/276 capas lineales) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint unico por nivel, libreria `diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo base show-o2-1.5B-HQ unifica comprension y generacion en una arquitectura multimodal: un backbone de lenguaje Qwen2.5 de 1.5B parametros, un codificador visual semantico SigLIP So400m (patch 14, resolucion 384) con capas de proyeccion, y un cabezal de difusion con flow matching en el que participan 80 capas lineales. La generacion de imagen se realiza con VAE de Wan2.1 (Wan2.1_VAE.pth), con resoluciones nativas de 512x512 y 1024x1024, `do_shift=True`, `time_shifting_factor=3.0`, 50 pasos Euler y `guidance_scale=7.5`.

Esta variante ConvRot no reentrena el modelo: cuantiza los pesos del base en un unico ancho de bit por checkpoint, dejando sin cuantizar las embeddings (con `lm_head` atado), las capas de normalizacion, el codificador visual, las capas de proyeccion, la cabeza de salida final y el VAE. El autor no detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen en 512x512 y 1024x1024 (flow matching, 50 pasos, CFG 7.5, time shifting 3.0).
- Comprension multimodal imagen-texto: respuesta a preguntas visuales (VQA) en ingles y chino.
- Generacion de texto y lenguaje en ingles y chino.
- Arquitectura any-to-any: el mismo checkpoint cubre T2I, MMU y LM.
- Inferencia en ComfyUI mediante el nodo personalizado ComfyUI-Show-o (`Showo2T2I`, entre otros) y en Python con `showo2_convrot.py` y kernels CUDA de comfy-kitchen.
- Tres niveles de cuantizacion intercambiables sin dependencias adicionales (no requiere JSON auxiliar).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de ilustraciones y assets 512x512 en local: con 5.14-6.12 GB de pico de VRAM y unos 10 s por imagen en una RTX 5070 de 12 GB, el modelo permite prototipado artistico y generacion de conceptos dentro de ComfyUI sin GPU de datacenter.
- Produccion de imagenes 1024x1024: el nivel INT8 conserva SSIM 0.8871 y LPIPS 0.0708 frente al BF16 con un pico de 8.52 GB, adecuado para packaging, mockups o fondos a resolucion final en una GPU de consumo de 12 GB.
- Asistentes de VQA bilingues EN/ZH: el checkpoint INT8 mantiene un 97.40% de acuerdo Top-1 con el BF16 en comprension multimodal, lo que permite desplegar un asistente visual en ingles y chino con calidad cercana al original y menos memoria.
- Chatbot multimodal integrado con generacion de imagen: al compartir checkpoint para LM y T2I, un unico servidor puede alternar conversacion textual, analisis de imagen y creacion de imagenes en el mismo proceso.
- Pipelines de ComfyUI para estudios pequeños: la disponibilidad del nodo en el ComfyUI Registry (`comfy node install comfyui-show-o`) simplifica la instalacion y la carga automatica de VAE, tokenizer Qwen2.5 y configuracion SigLIP.
- Evaluacion y comparacion de cuantizaciones: el autor publica un informe JSON con metricas por nivel (coseno, SSIM, PSNR, LPIPS, KL y acuerdo Top-1), util como referencia para decidir el equilibrio memoria/calidad en produccion.
- Generacion de imagen en equipos con menos de 8 GB de VRAM: el nivel INT4 reduce el peso a 2.55 GB (-55.0% frente a BF16) con un pico de 5.14 GB a 512x512, habilitando GPUs consumer de gama media.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en NVIDIA RTX 5070 (12 GB) frente al baseline BF16:

Texto-a-imagen 512x512 (8 prompts no vistos, 50 pasos Euler):

| Nivel | VRAM pico | Tiempo | T2I Cos | SSIM | PSNR | LPIPS |
|---|---:|---:|---:|---:|---:|---:|
| BF16 baseline | 8.23 GB | 14.22 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 6.12 GB | 10.11 s/img (1.41x) | 0.9869 | 0.8625 | 22.44 dB | 0.0745 |
| INT6 ConvRot | 5.68 GB | 10.40 s/img (1.37x) | 0.9805 | 0.8246 | 20.35 dB | 0.1005 |
| INT4 ConvRot | 5.14 GB | 10.33 s/img (1.38x) | 0.9581 | 0.7127 | 16.75 dB | 0.1828 |

Texto-a-imagen 1024x1024 HQ (4 prompts no vistos, 50 pasos Euler):

| Nivel | VRAM pico | Tiempo | T2I Cos | SSIM | PSNR | LPIPS |
|---|---:|---:|---:|---:|---:|---:|
| BF16 baseline | 8.52 GB | 74.33 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 8.52 GB | 59.55 s/img (1.25x) | 0.9927 | 0.8871 | 25.34 dB | 0.0708 |
| INT6 ConvRot | 8.53 GB | 60.29 s/img (1.23x) | 0.9810 | 0.8198 | 20.24 dB | 0.1539 |
| INT4 ConvRot | 8.53 GB | 60.13 s/img (1.24x) | 0.9566 | 0.7222 | 16.01 dB | 0.2625 |

Comprension multimodal y lenguaje (EN + ZH):

| Nivel | MMU KL | MMU Top-1 | LM KL | LM Top-1 |
|---|---:|---:|---:|---:|
| BF16 baseline | ref | ref | ref | ref |
| INT8 ConvRot | 0.00158 | 97.40% | 0.00173 | 98.95% |
| INT6 ConvRot | 0.00212 | 98.31% | 0.00435 | 98.68% |
| INT4 ConvRot | 0.01113 | 96.42% | 0.02427 | 93.46% |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 5.14 GB (INT4, 512x512) y 8.53 GB (todos los niveles a 1024x1024), segun las mediciones del autor en RTX 5070.
- GPU recomendadas: cualquier GPU NVIDIA consumer de 12 GB o mas (el autor usa RTX 5070); no se aportan datos para A100, H100 o RTX 4090.
- Cabe en GPU consumer de 12 GB con los tres niveles; a 1024x1024 los picos son practicamente identicos entre niveles (8.52-8.53 GB), por lo que el margen de 12 GB es suficiente.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-Show-o (via ComfyUI Manager o ComfyUI Registry), o Python con `showo2_convrot.py` y kernels CUDA de comfy-kitchen. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Dependencias externas: Wan2.1_VAE.pth (de Wan-AI/Wan2.1-T2V-1.3B), tokenizer/config Qwen/Qwen2.5-1.5B-Instruct y config de google/siglip-so400m-patch14-384; se cargan desde `ComfyUI/models/showo/` o se descargan de Hugging Face Hub en el primer uso.
- Latencia y throughput: 10.11-10.40 s/imagen a 512x512 y 59.55-60.29 s/imagen a 1024x1024 en RTX 5070 con 50 pasos Euler.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| show-o2-1.5B-HQ (base, showlab) | 1.5B | no disponible | Apache 2.0 | Hugging Face | Baseline BF16 de 5.66 GB; referencia de calidad |
| Show-o2 1.5B-HQ INT8 ConvRot (este) | 1.5B | no disponible | Apache 2.0 | Hugging Face | 3.50 GB, SSIM 0.8625 a 512x512 |
| Show-o2 1.5B-HQ INT6 ConvRot (este) | 1.5B | no disponible | Apache 2.0 | Hugging Face | 3.09 GB |
| Show-o2 1.5B-HQ INT4 ConvRot (este) | 1.5B | no disponible | Apache 2.0 | Hugging Face | 2.55 GB, mayor perdida perceptual (LPIPS 0.1828) |

No se proporcionan comparativas con otros modelos any-to-any de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Cobertura de idiomas limitada a ingles y chino; no se declara soporte de otros idiomas, incluido el castellano.
- La longitud de contexto no esta documentada.
- La cuantizacion INT4 degrada notablemente la calidad visual (SSIM 0.7127, LPIPS 0.1828 a 512x512) y la fidelidad del lenguaje (LM Top-1 93.46%), por lo que no es recomendable para produccion sin evaluacion previa.
- El nivel INT8 mantiene calidad cercana al BF16 (LPIPS 0.0708 a 1024x1024) y es el mas seguro de los tres.
- No se han publicado datos sobre sesgos, tasa de alucinacion en VQA/LM ni restricciones adicionales de licencia; la licencia Apache 2.0 permite uso comercial sin restricciones declaradas, pero los tamanos de peso y dependencias externas (VAE Wan2.1, tokenizer Qwen2.5, SigLIP) pueden tener sus propias condiciones.
- Requiere descargas adicionales en el primer uso (VAE de unos varios GB, tokenizer y config visual), no incluidas en el safetensors.
- El modelo esta etiquetado como `diffusion-single-file` y depende de kernels CUDA de comfy-kitchen; la ejecucion fuera de ComfyUI se limita al script Python proporcionado.
- Las mediciones se han realizado en una unica GPU (RTX 5070 12 GB) con pocos prompts (8 a 512x512, 4 a 1024x1024), por lo que los valores de calidad tienen muestras limitadas.
- No se detalla si la cuantizacion introduce artefactos especificos en casos concretos o si hubo calibracion sobre datos de uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-HQ-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o2-1.5B-HQ
- Nodo ComfyUI: https://github.com/SUSSYEATING/ComfyUI-Show-o
- Registro de ComfyUI: https://registry.comfy.org/nodes/comfyui-show-o
- Script de inferencia: `showo2_convrot.py` (en el repositorio del modelo)
- Informe de metricas: `metrics/showo2_1_5b_hq_eval_report.json` (en el repositorio del modelo)
- VAE Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Tokenizer/config Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codificador visual SigLIP: https://huggingface.co/google/siglip-so400m-patch14-384
