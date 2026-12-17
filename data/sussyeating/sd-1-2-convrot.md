# SUSSYEATING/SD-1.2-ConvRot

## Resumen

SD-1.2-ConvRot es un conjunto de checkpoints single-file de Stable Diffusion 1.2 (modelo base de CompVis) cuantizados con la técnica ConvRot en tres precisiones: INT8, INT6 (w6a8_int8) e INT4 (asym_w4a8_int8). Lo publica el usuario SUSSYEATING en Hugging Face y está pensado para ejecutarse de forma nativa en ComfyUI mediante los kernels de comfy-kitchen, sin nodos adicionales.

El objetivo es reducir el peso de los pesos del UNet manteniendo las capas Conv2d, el codificador de texto CLIP y el VAE en FP16, de modo que el checkpoint pase de 2,13 GB (FP16) a entre 1,75 y 1,87 GB según el nivel de cuantización. Es relevante porque permite desplegar SD 1.2 en GPUs de consumo con menos de 12 GB de VRAM manteniendo el nodo estándar `Load Checkpoint` de ComfyUI.

La cuantización es estrictamente de un solo ancho de bit por tier (sin capas de fallback INT8 mezcladas). El repositorio incluye comparativas visuales y métricas objetivas frente al modelo FP16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.2 (UNet + CLIP text encoder + VAE), cuantización ConvRot |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión text-to-image) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (el prompt de CLIP está entrenado principalmente en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de CompVis/stable-diffusion-v1-2, un modelo de difusión de tipo UNet con codificador de texto CLIP y VAE. La cuantización ConvRot se aplica a los pesos del UNet en tres niveles (INT8 tensorwise, INT6 con activaciones INT8, INT4 asimétrico con activaciones INT8), dejando las capas Conv2d, el text encoder CLIP y el VAE en FP16 para preservar calidad. Cada checkpoint es de ancho de bit único, sin capas de fallback INT8 mezcladas.

No se proporciona información sobre datos de entrenamiento adicionales (el modelo no se ha reentrenado, solo cuantizado). La innovación técnica principal es la integración nativa con los kernels de comfy-kitchen que permiten cargar los checkpoints con el nodo `Load Checkpoint` estándar de ComfyUI (versión >= v0.45.0) sin nodos externos, requiriendo GPU CUDA.

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) con prompts en inglés.
- Generación imagen-a-imagen (I2I), incluyendo casos fotográficos evaluados por el autor.
- Resoluciones cuadradas (512x512) y no cuadradas (768x512, 512x768).
- Compatible con el pipeline estándar de ComfyUI (nodo `Load Checkpoint`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del prompt en inglés.
- No dispone de modo thinking, visión ni audio (es un modelo de difusión, no un LLM).

## Casos de uso

- Generación de ilustraciones y conceptos en local con ComfyUI en GPUs de 8-12 GB: el tier INT8 (1,87 GB) o INT6 (1,82 GB) permite cargar el checkpoint en el nodo estándar con kernels CUDA nativos.
- Prototipado rápido de pipelines text-to-image con Stable Diffusion 1.2 sin reentrenar: útil para comparar resultados frente al FP16 de referencia usando las métricas del repositorio.
- Despliegue en entornos con VRAM limitada (RTX 3060 8 GB, RTX 4060, RTX 5070 12 GB): el tier INT4 (1,75 GB) reduce el peso del UNet a costa de pérdida de calidad medible (LPIPS 0,1418).
- Evaluación de técnicas de cuantización post-entrenamiento en modelos de difusión: el repo publica métricas (coseno, SSIM, PSNR, LPIPS) y comparativas visuales que sirven de referencia.
- Generación de imágenes no cuadradas (768x512, 512x768) en flujos ComfyUI con el mismo nodo `Load Checkpoint`.
- Integración en flujos I2I (por ejemplo, retoque fotográfico) usando los casos foto I2I evaluados por el autor, siempre que se acepte la degradación del tier elegido.
- Benchmarking de kernels comfy-kitchen frente a FP16/BF16 en la misma GPU: el repo incluye tiempos medios por imagen (1,91 s FP16, 2,12 s INT8, 3,42 s INT6, 3,28 s INT4 en RTX 5070 12 GB).

## Benchmarks y rendimiento

Evaluación del autor sobre RTX 5070 12 GB, 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 foto I2I), frente a FP16 sin cuantizar:

| Tier | Coseno medio / mínimo | SSIM medio / mínimo | PSNR medio / mínimo | LPIPS medio | Tiempo medio/imagen |
|---|---|---|---|---|---|
| FP16 Baseline | referencia | referencia | referencia | referencia | 1,91 s |
| BF16 Reference | 0,99767 / 0,99495 | 0,94878 / 0,84262 | 30,24 / 22,28 dB | 0,0270 | 1,95 s |
| INT8 ConvRot | 0,99765 / 0,98910 | 0,96393 / 0,93201 | 30,58 / 23,04 dB | 0,0175 | 2,12 s |
| INT6 ConvRot | 0,99713 / 0,99457 | 0,92286 / 0,79549 | 27,09 / 17,11 dB | 0,0356 | 3,42 s |
| INT4 ConvRot | 0,98390 / 0,96555 | 0,75713 / 0,57614 | 20,20 / 15,22 dB | 0,1418 | 3,28 s |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor reporta mediciones en una RTX 5070 de 12 GB. El peso del checkpoint varía entre 1,75 GB (INT4) y 1,87 GB (INT8), más el overhead del VAE, CLIP y activaciones en FP16.
- GPU recomendadas: el autor requiere GPU CUDA con kernels `comfy-kitchen`; los benchmarks se hicieron en RTX 5070 12 GB.
- Cabe en GPU de consumo: sí, al menos en RTX 5070 12 GB; no se especifica comportamiento en GPUs de 8 GB o menos.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo `Load Checkpoint` estándar y kernels `comfy-kitchen` (requiere CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican, es un modelo de difusión).
- Latencia y throughput: 1,91 s/imagen FP16, 2,12 s INT8, 3,42 s INT6 y 3,28 s INT4 en RTX 5070 12 GB (30 pasos, sampler `euler`/`normal`).

## Comparativa con modelos similares

| Modelo | Tipo | Peso | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.2-ConvRot (INT8) | SD 1.2 cuantizado | 1,87 GB | INT8 ConvRot | creativeml-openrail-m | Hugging Face (SUSSYEATING) |
| SD-1.2-ConvRot (INT6) | SD 1.2 cuantizado | 1,82 GB | INT6 w6a8_int8 | creativeml-openrail-m | Hugging Face (SUSSYEATING) |
| SD-1.2-ConvRot (INT4) | SD 1.2 cuantizado | 1,75 GB | INT4 asym_w4a8_int8 | creativeml-openrail-m | Hugging Face (SUSSYEATING) |
| CompVis/stable-diffusion-v1-2 (FP16) | SD 1.2 original | 2,13 GB | sin cuantizar | creativeml-openrail-m | Hugging Face (CompVis) |
| SUSSYEATING/SD-1.5-ConvRot | SD 1.5 cuantizado | no disponible | ConvRot | creativeml-openrail-m | Hugging Face (SUSSYEATING) |

No se dispone de comparativas frente a otros esquemas de cuantización (por ejemplo, bitsandbytes, SVDQuant, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Modelo base antiguo (Stable Diffusion 1.2): calidad inferior a SD 1.5, SDXL o modelos de difusión más recientes.
- El tier INT4 muestra degradación significativa: SSIM medio 0,75713 y LPIPS 0,1418 frente a FP16, por lo que no es recomendable para producción con requisitos de calidad.
- El tier INT6 también degrada (PSNR medio 27,09 dB, mínimo 17,11 dB) y es más lento (3,42 s/imagen) que INT8 (2,12 s/imagen).
- Requiere ComfyUI >= v0.45.0 y kernels `comfy-kitchen` con GPU CUDA; no funciona en CPU ni en versiones anteriores.
- Licencia CreativeML Open RAIL-M: incluye restricciones de uso (Attachment A) y obligación de propagar `LICENSE.md` y `NOTICE` en redistribuciones.
- No se especifican sesgos ni riesgos de alucinación propios (es un modelo de difusión, no un LLM); los sesgos heredados de SD 1.2 no se documentan en la información disponible.
- Idiomas soportados no disponibles; el CLIP de SD 1.2 está entrenado principalmente en inglés.
- Repositorio con 305 descargas y 0 likes: sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-2
- Repositorios relacionados del autor:
  - https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Licencia (CreativeML Open RAIL-M): https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot/blob/main/LICENSE.md
- Aviso de atribución: https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot/blob/main/NOTICE
- Métricas: `metrics/sd_v1_2_int8.json`, `metrics/sd_v1_2_int6.json`, `metrics/sd_v1_2_int4.json` dentro del repositorio
- Comparativas visuales: `comparisons/sd_v1_2_p2_nature_4way.png`, `comparisons/sd_v1_2_p3_macro_4way.png`, `comparisons/sd_v1_2_p5_urban_4way.png`, `comparisons/sd_v1_2_p6_wide_4way.png`, `comparisons/sd_v1_2_p7_tall_4way.png` dentro del repositorio
