# SUSSYEATING/SD-2.0-Base-ConvRot

## Resumen

SD-2.0-Base-ConvRot es una familia de checkpoints de Stable Diffusion 2.0 Base cuantizados mediante la técnica ConvRot, publicados por el usuario SUSSYEATING en Hugging Face. El modelo deriva de `sd2-community/stable-diffusion-2-base` (los pesos oficiales 512-base-ema de Stability AI) y se distribuye como ficheros únicos `.safetensors` listos para cargar en ComfyUI sin nodos adicionales. El objetivo es reducir el peso en disco y la huella de memoria del modelo original manteniendo la calidad visual lo más cerca posible del baseline en FP16.

Se ofrecen tres niveles de cuantización: INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), con tamaños de 2,31 GB, 2,25 GB y 2,18 GB respectivamente, frente a los 2,61 GB del FP16 y los 5,21 GB del FP32. Las capas Conv2d, el codificador de texto OpenCLIP ViT-H/14 y el VAE se mantienen en FP16, de modo que la cuantización se aplica solo a los bloques de atención y lineales del UNet. Es relevante porque permite ejecutar SD 2.0 Base en GPUs de gama media con 12 GB o menos usando kernels nativos de `comfy-kitchen` en ComfyUI >= v0.45.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (latent diffusion) con text encoder OpenCLIP ViT-H/14 y VAE, modelo base Stable Diffusion 2.0 Base (512-base-ema, predicción epsilon) |
| Parametros totales | no disponible (el repo declara tamaños de fichero, no recuento de parámetros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; resolución nativa 512x512, admite no cuadradas como 512x768) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, text encoder y VAE en FP16 |
| Idiomas soportados | no disponible (el prompt se procesa con el text encoder OpenCLIP ViT-H/14 del modelo base) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors single-file (diffusion-single-file), tres ficheros: `sd-v2-0-base-int8-convrot.safetensors` (2,31 GB), `sd-v2-0-base-int6-convrot.safetensors` (2,25 GB), `sd-v2-0-base-int4-convrot.safetensors` (2,18 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (PTQ) de Stable Diffusion 2.0 Base, un modelo de difusión latente con UNet, text encoder OpenCLIP ViT-H/14 y VAE. La innovación principal es ConvRot, un esquema de rotación aplicado a los pesos antes de cuantizarlos, que reduce el error de cuantización en las capas lineales del UNet. Cada tier está empaquetado con un único ancho de bits estricto, sin capas de fallback mixtas a INT8. Las capas Conv2d, el text encoder y el VAE se dejan en FP16 para preservar la fidelidad de la reconstrucción latente y de la codificación del prompt.

No se documenta en la información disponible ningún reentrenamiento ni fine-tuning adicional: los pesos provienen directamente del checkpoint FP32 upstream de `sd2-community/stable-diffusion-2-base` y se transforman mediante la cuantización ConvRot. El modelo base SD 2.0 Base fue entrenado por Stability AI con el pipeline de difusión latente estándar y predicción epsilon a 512x512; los detalles de dataset y número de tokens no se incluyen en esta ficha porque no aparecen en la información proporcionada.

## Capacidades

- Generación de imágenes text-to-image a partir de prompts en lenguaje natural, resolución nativa 512x512 y soporte de resoluciones no cuadradas (la evaluación incluye casos 512x768).
- Image-to-image (I2I): la evaluación del autor incluye dos casos de foto I2I además de los T2I.
- Integración directa en ComfyUI mediante el nodo `Load Checkpoint` estándar (ComfyUI >= v0.45.0), sin nodos personalizados.
- Ejecución con kernels nativos `comfy-kitchen` en GPU CUDA.
- Tres perfiles de precisión intercambiables (INT8, INT6, INT4) para ajustar calidad frente a tamaño y velocidad.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no un LLM.
- Capacidades multilingües: no disponibles explícitamente; dependen del text encoder OpenCLIP ViT-H/14 del modelo base.

## Casos de uso

- Generación de ilustraciones y concept art en local: con 2,18-2,31 GB por checkpoint, el modelo cabe en GPUs consumer de 8-12 GB y permite iterar prompts en ComfyUI con latencias de 1,6-3,4 s por imagen según el tier.
- Prototipado rápido de pipelines de difusión: al ser un single-file safetensors cargable con `Load Checkpoint`, sirve para validar flujos de trabajo en ComfyUI antes de migrar a un modelo mayor o a un fine-tuning.
- Despliegue en entornos con VRAM limitada: el tier INT8 (2,31 GB) ofrece una relación calidad/tamaño muy cercana al FP16 (SSIM medio 0,954 frente a 0,938 del BF16 de referencia) y es adecuado para estaciones de trabajo con 8-12 GB.
- Evaluación comparativa de técnicas de cuantización: los tres tiers con métricas publicadas (coseno, SSIM, PSNR, LPIPS) permiten reproducir y comparar el impacto de INT8, INT6 e INT4 en un mismo modelo base.
- Generación de imágenes para documentación técnica o assets internos: el modelo base SD 2.0 tiene licencia Open RAIL++-M con restricciones de uso, adecuada para contenido interno no sensible.
- Investigación en compresión de modelos de difusión: ConvRot como técnica de rotación de pesos es un objeto de estudio reproducible con los scripts y métricas JSON publicados en el repo.
- Image-to-image para retoque o variaciones: los casos I2I de la evaluación muestran que el modelo mantiene coherencia estructural suficiente para tareas de variación de imagen.

## Benchmarks y rendimiento

Evaluación publicada por el autor en RTX 5070 de 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotográficos), comparando contra el FP16 sin cuantizar de `sd2-community/stable-diffusion-2-base`. Tiempos medidos en warm (por imagen, 30 pasos, sampler `euler` / `normal`).

| Tier | Coseno medio / mínimo | SSIM medio / mínimo | PSNR medio / mínimo | LPIPS medio | Tiempo/imagen |
|---|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | referencia | 1,60 s |
| BF16 referencia | 0,99755 / 0,99196 | 0,93849 / 0,71857 | 31,57 / 19,67 dB | 0,0271 | 1,58 s |
| INT8 ConvRot | 0,99756 / 0,99330 | 0,95433 / 0,86891 | 31,30 / 21,63 dB | 0,0215 | 1,87 s |
| INT6 ConvRot | 0,99362 / 0,98282 | 0,89965 / 0,67593 | 26,95 / 18,56 dB | 0,0507 | 3,40 s |
| INT4 ConvRot | 0,98001 / 0,94080 | 0,72551 / 0,46872 | 20,05 / 14,72 dB | 0,1668 | 3,17 s |

Lectura de los datos: INT8 iguala o mejora ligeramente al BF16 de referencia en SSIM y LPIPS con un coste de tiempo de +17 % sobre FP16. INT6 degrada de forma apreciable (SSIM medio 0,90, LPIPS 0,05) y además es el tier más lento (3,40 s), probablemente por el coste de los kernels w6a8. INT4 reduce el tamaño solo un 16 % respecto a FP16 pero hunde la calidad (SSIM 0,73, LPIPS 0,17), por lo que su uso en producción no está justificado frente a INT8.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada explícitamente; el autor reporta ejecución en una RTX 5070 de 12 GB. Por tamaño de pesos (2,18-2,31 GB) más activaciones y VAE en FP16, es razonable esperar que quepa en GPUs de 8 GB, aunque no hay medición publicada que lo confirme.
- GPU recomendadas: RTX 5070 12 GB (medida por el autor), RTX 4090, A100, H100. No hay datos para GPUs de gama inferior.
- Cabe en GPU consumer: sí, al menos en RTX 5070 12 GB; para 8 GB no hay confirmación en la información disponible.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels `comfy-kitchen` (requiere GPU CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput: 1,87 s/imagen (INT8), 3,40 s/imagen (INT6), 3,17 s/imagen (INT4) en RTX 5070 12 GB a 30 pasos; FP16 de referencia 1,60 s/imagen.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Resolución | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SD-2.0-Base-ConvRot INT8 | 2,31 GB (INT8) | 512x512 (admite no cuadradas) | Open RAIL++-M | safetensors single-file | Cuantizado con ConvRot, kernels comfy-kitchen |
| SD-2.0-Base-ConvRot INT6 | 2,25 GB (INT6) | 512x512 | Open RAIL++-M | safetensors single-file | Menor calidad (SSIM 0,90) y más lento (3,40 s) |
| SD-2.0-Base-ConvRot INT4 | 2,18 GB (INT4) | 512x512 | Open RAIL++-M | safetensors single-file | Calidad muy degradada (SSIM 0,73) |
| sd2-community/stable-diffusion-2-base (FP16) | 2,61 GB | 512x512 | Open RAIL++-M | safetensors | Baseline sin cuantizar |
| SD-2.0-768-ConvRot (mismo autor) | no disponible | 768x768 | Open RAIL++-M | safetensors single-file | Variante 768 con predicción v |
| SD-2.1-Base-ConvRot (mismo autor) | no disponible | 512x512 | Open RAIL++-M | safetensors single-file | Variante 2.1 |

La comparativa con alternativas de otros autores (por ejemplo, cuantizaciones GGUF de SD 2.0 o checkpoints de la familia SDXL) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El tier INT4 presenta degradación severa de calidad (SSIM medio 0,73, LPIPS 0,17, PSNR 20 dB): no es recomendable para producción salvo que la fidelidad no importe.
- El tier INT6 es más lento que INT8 en la medición del autor (3,40 s frente a 1,87 s) y pierde calidad, por lo que INT8 domina en la práctica.
- Requiere ComfyUI >= v0.45.0 y kernels `comfy-kitchen` con GPU CUDA; no hay soporte documentado para CPU, ROCm ni Metal.
- Licencia CreativeML Open RAIL++-M: impone restricciones de uso (Use-Based Restrictions de la Attachment A) y obliga a redistribuir `LICENSE.md` y `NOTICE` con cualquier copia derivada.
- El modelo hereda los sesgos y riesgos de alucinación visual del SD 2.0 Base original de Stability AI; no se han publicado evaluaciones específicas de sesgo para esta cuantización.
- No hay datos publicados de rendimiento en idiomas distintos del inglés ni de sensibilidad a prompts multilingües.
- El repo tiene 108 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-14: se trata de un artefacto reciente y poco validado por la comunidad.
- La evaluación se limita a 10 casos en una única GPU (RTX 5070 12 GB), por lo que las métricas tienen una base estadística reducida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-base
- Variante 768: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
- Variante 2.1 Base: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
- Variante 2.1 768: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Licencia (en el repo): `./LICENSE.md` y `./NOTICE`
- Métricas JSON (en el repo): `./metrics/sd_v2_0_base_int8.json`, `./metrics/sd_v2_0_base_int6.json`, `./metrics/sd_v2_0_base_int4.json`
- Comparativas visuales (en el repo): `./comparisons/sd_v2_0_base_p0_portrait_4way.png` y siguientes
