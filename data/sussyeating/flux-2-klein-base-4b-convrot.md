# SUSSYEATING/FLUX.2-klein-base-4B-ConvRot

## Resumen

FLUX.2-klein-base-4B-ConvRot es un conjunto de checkpoints de difusion cuantizados en un unico archivo (single-file) derivados de `black-forest-labs/FLUX.2-klein-base-4B`, publicados por el usuario SUSSYEATING. Se trata de versiones cuantizadas mediante ConvRot en tres niveles —INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`)— pensadas para ejecutarse de forma nativa en ComfyUI sobre los kernels CUDA de `comfy-kitchen`, sin nodos personalizados.

El modelo resuelve un problema concreto: reducir huella de memoria y tiempo de inferencia del modelo base FLUX.2 Klein de 4B manteniendo calidad visual y soporte completo de text-to-image, edicion con una imagen de referencia y edicion con multiples referencias. Cada tier aplica un unico ancho de bits a las 80/80 capas lineales de los bloques DiT (`convrot_groupsize=256`), sin capas de respaldo en precision mixta.

Es relevante ahora porque permite desplegar un modelo de difusion de calidad en GPUs consumer y en GPUs de 24 GB con margen de sobra (el tier INT4 consume 2,46 GB en disco frente a los 7,75 GB del BF16), manteniendo un pipeline identico al del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer, FLUX.2 Klein) con cuantizacion ConvRot en bloques lineales |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); grupo ConvRot de 256 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `flux-2-klein-base-4b.safetensors` de FLUX.2 Klein base (4B), un modelo de difusion basado en transformer (DiT). No se ha reentrenado: la modificacion consiste en empaquetar las 80 capas lineales de los bloques DiT de cada checkpoint con cuantizacion ConvRot de tamano de grupo 256, aplicando un unico ancho de bits por tier (80/80 capas) para evitar capas en precision superior mezcladas.

Los detalles adicionales de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO o metodos de guiado como flow matching) no estan disponibles en la informacion proporcionada. El tier INT8 tiene un tamano de archivo de 4,07 GB (-47,4 % respecto a BF16), INT6 de 3,38 GB (-56,3 %) e INT4 de 2,46 GB (-68,2 %). El modelo base utilizado para el encoder de texto en ComfyUI es Qwen3-4B y el VAE es el oficial de FLUX.2.

## Capacidades

- Generacion de imagenes text-to-image en formato cuadrado (1024x1024) y no cuadrado (1344x768, 768x1344).
- Edicion de imagen con una referencia (single-reference image editing).
- Edicion de imagen con multiples referencias (evaluado con 2 referencias).
- Ejecucion nativa en ComfyUI mediante el nodo estandar `Load Diffusion Model`, sin nodos personalizados.
- Compatible con workflows estandar de FLUX.2 Klein (ComfyUI >= v0.45.0, GPU CUDA con `comfy-kitchen`).
- Acepta parametros recomendados de 20-50 pasos y CFG 4,0-5,0.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento textual: es un modelo de difusion de imagenes.

## Casos de uso

- Generacion de imagenes de producto en 1024x1024 con el tier INT8: la perdida de calidad medida es minima (SSIM medio 0,9328, LPIPS medio 0,0352) y el tiempo en estado estacionario por T2I es de 21,1 s frente a 30,6 s del BF16.
- Edicion de imagenes con una referencia en flujos de ComfyUI: el modelo mantiene edicion single-reference y permite cargar el archivo directamente en `ComfyUI/models/diffusion_models/` sin nodos adicionales.
- Edicion con dos referencias para composicion creativa: evaluado con 2 casos, con PSNR en ediciones de 37,4-40,0 dB en INT8 y 36,3-38,5 dB en INT6.
- Despliegue en GPUs de 24 GB (por ejemplo, L4): el tier INT4 alcanza un pico de VRAM de 4,99 GB, dejando espacio para el encoder de texto Qwen3-4B y el VAE.
- Ejecucion en GPUs consumer con presupuesto de VRAM ajustado: los checkpoints INT6 e INT4 (3,38 GB y 2,46 GB en disco) reducen los requisitos frente al BF16 de 7,75 GB.
- Entornos de produccion con requisito de licencia permisiva: el modelo se distribuye bajo Apache 2.0, al igual que el modelo base, con NOTICE de atribucion al upstream.
- Prototipado rapido en ComfyUI: se pueden descargar los workflows T2I y de edicion en JSON/PNG incluidos y reutilizarlos directamente sobre cada tier.

## Benchmarks y rendimiento

Evaluacion publicada por el autor frente a BF16 (20 pasos, CFG=5,0) en una NVIDIA L4 de 24 GB, sobre 6 prompts T2I (1024x1024, 1344x768, 768x1344), 2 ediciones con una referencia y 2 ediciones con dos referencias. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) porque el modelo es generativo de imagenes.

| Tier | Cosine medio/min | SSIM medio/min | PSNR medio / ediciones | LPIPS medio / ediciones | Tiempo T2I / 1-Ref / 2-Ref | Tiempo medio en caliente | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 baseline | referencia | referencia | referencia | referencia | 30,6 s / 65,2 s / 107,2 s | 55,35 s | 10,21 GB |
| INT8 ConvRot | 0,99390 / 0,9836 | 0,9328 / 0,8146 | 30,50 dB / 37,4-40,0 dB | 0,0352 / 0,0028-0,0037 | 21,1 s / 48,1 s / 79,9 s | 40,15 s (-27 %) | 6,58 GB |
| INT6 ConvRot | 0,98877 / 0,9695 | 0,8943 / 0,7427 | 27,94 dB / 36,3-38,5 dB | 0,0612 / 0,0035-0,0048 | 21,7 s / 47,3 s / 79,9 s | 40,32 s (-27 %) | 5,91 GB |
| INT4 ConvRot | 0,96922 / 0,9068 | 0,7979 / 0,5127 | 22,18 dB / 27,2-32,1 dB | 0,1420 / 0,0141-0,0366 | 21,6 s / 47,3 s / 79,9 s | 40,30 s (-27 %) | 4,99 GB |

## Requisitos de hardware

- VRAM pico medida en NVIDIA L4 (24 GB): 6,58 GB (INT8), 5,91 GB (INT6), 4,99 GB (INT4), 10,21 GB (BF16 baseline). Debe sumarse el consumo del encoder de texto Qwen3-4B y del VAE FLUX.2.
- GPU recomendada para pruebas: NVIDIA L4 24 GB, entorno sobre el que se han publicado las metricas.
- GPUs consumer: con los picos de VRAM medidos (4,99-6,58 GB solo el DiT), los tiers son aptos para GPUs consumer de 8-12 GB de VRAM si se dimensiona el resto del pipeline; el modelo card no detalla GPUs consumer concretas.
- Despliegue: nativo en ComfyUI >= v0.45.0 con `comfy-kitchen` (kernels CUDA), usando `Load Diffusion Model`, `Load CLIP` tipo `flux2` (Qwen3-4B) y `Load VAE` (FLUX.2 VAE). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput conocidos (L4, 20 pasos, CFG=5,0): en estado estacionario, 21,1 s (INT8) frente a 30,6 s (BF16) para T2I; 47,3-48,1 s (cuantizados) frente a 65,2 s (BF16) para edicion con una referencia; 79,9 s frente a 107,2 s para edicion con dos referencias. Reduccion de tiempo medio en caliente del 27 %.
- Tamano de artefacto: 4,07 GB (INT8), 3,38 GB (INT6), 2,46 GB (INT4), frente a 7,75 GB del BF16.
- Herramientas de edicion recomendadas: 20-50 pasos y CFG 4,0-5,0.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | VRAM pico en el mismo entorno | Calidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FLUX.2-klein-base-4B (BF16 original) | 4B | safetensors BF16, 7,75 GB | 10,21 GB (L4) | referencia | Apache 2.0 | Hugging Face (black-forest-labs) |
| FLUX.2-klein-base-4B-ConvRot INT8 | 4B | safetensors `int8_tensorwise`, 4,07 GB | 6,58 GB (L4) | Cosine 0,99390, SSIM 0,9328, PSNR 30,50 dB | Apache 2.0 | Hugging Face (SUSSYEATING) |
| FLUX.2-klein-base-4B-ConvRot INT6 | 4B | safetensors `w6a8_int8`, 3,38 GB | 5,91 GB (L4) | Cosine 0,98877, SSIM 0,8943, PSNR 27,94 dB | Apache 2.0 | Hugging Face (SUSSYEATING) |
| FLUX.2-klein-base-4B-ConvRot INT4 | 4B | safetensors `asym_w4a8_int8`, 2,46 GB | 4,99 GB (L4) | Cosine 0,96922, SSIM 0,7979, PSNR 22,18 dB | Apache 2.0 | Hugging Face (SUSSYEATING) |

No se dispone de comparativa con otros modelos de la misma categoria (otras cuantizaciones de FLUX.2 Klein o modelos de difusion alternativos de 4B) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion publicada se limita a 6 prompts T2I y 4 casos de edicion (2 de una referencia, 2 de dos referencias), por lo que las metricas son un indicador acotado y no una evaluacion exhaustiva.
- En el tier INT4 la degradacion es notable: SSIM minimo de 0,5127, PSNR medio de 22,18 dB y LPIPS medio de 0,1420 frente a 0,0352 en INT8. En ediciones con una referencia el PSNR baja a 27,2-32,1 dB. Para uso donde la fidelidad visual sea critica, conviene usar INT8 o INT6.
- Los tiers cuantizados requieren ComfyUI >= v0.45.0 con `comfy-kitchen`, GPU CUDA y el encoder de texto Qwen3-4B mas el VAE FLUX.2; no hay ruta documentada para otras librerias.
- No se detallan sesgos conocidos del modelo base ni riesgos de alucinacion o de atributos en imagenes generadas en la informacion disponible.
- No se documentan limitaciones de contexto de texto, idiomas soportados ni requisitos de idioma de los prompts.
- La licencia Apache 2.0 se mantiene respecto al modelo base, pero el autor incluye un `NOTICE` con la atribucion upstream y el resumen de modificaciones que debe conservarse al redistribuir.
- La cuantizacion es post-entrenamiento: no se ha reentrenado el modelo, por lo que los efectos en dominios no evaluados (por ejemplo, tipografia fina, texto denso en imagenes o ediciones complejas) no estan cuantificados.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/FLUX.2-klein-base-4B-ConvRot
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Licencia del repositorio: https://huggingface.co/SUSSYEATING/FLUX.2-klein-base-4B-ConvRot/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/SUSSYEATING/FLUX.2-klein-base-4B-ConvRot/blob/main/NOTICE
- Informe de metricas: https://huggingface.co/SUSSYEATING/FLUX.2-klein-base-4B-ConvRot/blob/main/metrics/flux2_klein_base_4b_eval_summary.json
- Workflow text-to-image (JSON): https://huggingface.co/SUSSYEATING/FLUX.2-klein-base-4B-ConvRot/blob/main/workflows/flux2_klein_base_4b_t2i.json
- Workflow edicion (JSON): https://huggingface.co/SUSSYEATING/FLUX.2-klein-base-4B-ConvRot/blob/main/workflows/flux2_klein_base_4b_edit.json
