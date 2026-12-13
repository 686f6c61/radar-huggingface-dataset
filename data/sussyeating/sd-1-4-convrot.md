# SUSSYEATING/SD-1.4-ConvRot

## Resumen

SD-1.4-ConvRot es un conjunto de checkpoints cuantizados de Stable Diffusion 1.4 (CompVis/stable-diffusion-v1-4) publicados por el usuario SUSSYEATING. El modelo aplica una cuantizacion denominada ConvRot sobre los pesos del UNet, manteniendo las capas Conv2d, el codificador de texto CLIP y el VAE en FP16. Se ofrecen tres niveles de cuantizacion: INT8 (esquema int8_tensorwise), INT6 (w6a8_int8) e INT4 (asym_w4a8_int8), todos empaquetados como archivos safetensors unicos para ComfyUI.

El objetivo es reducir el peso en disco y, potencialmente, el uso de memoria del modelo base sin sacrificar demasiada calidad de generacion. Frente al checkpoint FP16 de referencia (2,13 GB), los archivos cuantizados ocupan entre 1,75 GB y 1,87 GB, lo que representa una reduccion de entre el 12,5 % y el 18 %. El modelo es relevante para entornos con VRAM limitada que quieran ejecutar SD 1.4 en ComfyUI con kernels nativos (comfy-kitchen) sin nodos adicionales.

Se trata de un modelo de difusion texto-a-imagen heredado de SD 1.4, con las mismas capacidades generativas que el original, pero con pesos comprimidos. La model card incluye una evaluacion cuantitativa frente a FP16 y BF16 en una RTX 5070 de 12 GB, con metricas de similitud perceptual (coseno, SSIM, PSNR, LPIPS) y tiempos de generacion por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet + VAE + CLIP text encoder (difusion latente, base Stable Diffusion 1.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; sin ventana de contexto de texto) |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (prompts en ingles por herencia de SD 1.4) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (diffusion-single-file) |
| Tamano del repo | 5,4 GB |
| Tamano de archivos | INT8: 1,87 GB; INT6: 1,82 GB; INT4: 1,75 GB (frente a 2,13 GB FP16 / 4,27 GB FP32) |
| Requisito de runtime | ComfyUI >= v0.45.0 con kernels comfy-kitchen y GPU CUDA |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es una derivacion cuantizada de CompVis/stable-diffusion-v1-4, un modelo de difusion latente compuesto por un UNet, un autoencoder variational (VAE) y un codificador de texto CLIP. La innovacion tecnica es el esquema de cuantizacion ConvRot, que aplica cuantizacion por tensor (int8_tensorwise) o esquemas peso-activacion (w6a8_int8 y asym_w4a8_int8) exclusivamente a las capas del UNet, dejando Conv2d, CLIP y VAE en FP16 para preservar calidad. La model card afirma que cada tier es estrictamente de un unico ancho de bits, sin capas de fallback mixtas en INT8.

No se dispone de informacion sobre el dataset de entrenamiento original de SD 1.4 en la documentacion proporcionada, ni sobre procesos de RLHF/DPO (no aplicables a un modelo de difusion de esta generacion). El proceso de cuantizacion se realizo presumiblemente mediante calibracion post-entrenamiento (PTQ), aunque los detalles del algoritmo ConvRot no se describen en la model card.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resoluciones tipicas de SD 1.4 (512x512, y variantes no cuadradas como 768x512 o 512x768).
- Generacion imagen-a-imagen (I2I), segun los casos de evaluacion reportados (2 casos de photo I2I).
- Compatibilidad nativa con ComfyUI mediante el nodo Load Checkpoint estandar (ComfyUI >= v0.45.0), sin nodos adicionales.
- Ejecucion con kernels CUDA comfy-kitchen para los tiers cuantizados.
- Tres niveles de calidad/rendimiento seleccionables (INT8, INT6, INT4) para adaptarse a la VRAM disponible.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking (no aplicables a este tipo de modelo).

## Casos de uso

- Generacion de imagenes en equipos con VRAM limitada: el tier INT4 (1,75 GB) permite cargar SD 1.4 en GPUs consumer modestas con ComfyUI, reduciendo el peso en disco y memoria frente al checkpoint FP16.
- Prototipado rapido de pipelines texto-a-imagen: al cargarse con el nodo Load Checkpoint estandar de ComfyUI, se puede integrar en flujos de trabajo existentes sin reescribir grafos.
- Evaluacion de impacto de cuantizacion: util para investigadores que quieran medir la degradacion de calidad (SSIM, PSNR, LPIPS) entre INT8, INT6 e INT4 sobre el mismo modelo base.
- Generacion de imagenes en produccion con restricciones de almacenamiento: los archivos de 1,75-1,87 GB facilitan el despliegue en contenedores o entornos con cuotas de disco ajustadas.
- Creacion de assets para videojuegos o prototipos de diseno: el modelo conserva las capacidades generativas de SD 1.4 para iterar sobre conceptos visuales (naturaleza, macro, urbano, segun los ejemplos de la model card).
- Flujos I2I para retoque o variaciones: los casos de evaluacion incluyen photo I2I, lo que sugiere uso en transformacion de imagenes existentes.
- Benchmarking de kernels de cuantizacion: comparar el rendimiento de comfy-kitchen frente a otras implementaciones (por ejemplo, llama.cpp o vLLM no aplican a difusion, pero si otras librerias de difusion cuantizada).

## Benchmarks y rendimiento

Evaluacion reportada en la model card sobre RTX 5070 12 GB, 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos), frente a FP16 sin cuantizar:

| Tier | Coseno media/min | SSIM media/min | PSNR media/min | LPIPS media | Tiempo caliente/imagen |
|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,77 s |
| BF16 (referencia) | 0,99465 / 0,98838 | 0,92303 / 0,77204 | 28,23 / 18,30 dB | 0,0415 | 1,75 s |
| INT8 ConvRot | 0,99737 / 0,99061 | 0,95417 / 0,87059 | 31,00 / 22,72 dB | 0,0208 | 1,84 s |
| INT6 ConvRot | 0,99573 / 0,99188 | 0,89864 / 0,76801 | 25,86 / 19,85 dB | 0,0505 | 2,97 s |
| INT4 ConvRot | 0,98462 / 0,96940 | 0,76012 / 0,57324 | 20,49 / 16,70 dB | 0,1424 | 3,13 s |

Observaciones: el tier INT8 supera al BF16 en SSIM, PSNR y LPIPS segun los datos del autor; el tier INT4 presenta la mayor degradacion (SSIM 0,76012, LPIPS 0,1424) y el mayor tiempo por imagen (3,13 s). No se han publicado resultados de benchmarks estandar (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta pruebas en una RTX 5070 de 12 GB. Los pesos cuantizados ocupan 1,75-1,87 GB, pero la VRAM total depende de la resolucion, el batch y el VAE/CLIP en FP16.
- GPU recomendadas: cualquier GPU CUDA compatible con ComfyUI >= v0.45.0 y kernels comfy-kitchen; el autor valida en RTX 5070. Se espera compatibilidad con RTX 4090, A100, H100 y GPUs consumer con suficiente VRAM, aunque no se documenta explicitamente.
- Cabe en GPU consumer: si, segun la validacion en RTX 5070 12 GB; el tier INT4 es el mas ligero en disco.
- Opciones de despliegue: ComfyUI (nodo Load Checkpoint nativo, ComfyUI >= v0.45.0) con kernels comfy-kitchen y GPU CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion o no soportados por estos checkpoints).
- Latencia y throughput: tiempos por imagen reportados en RTX 5070 12 GB: FP16 1,77 s, INT8 1,84 s, INT6 2,97 s, INT4 3,13 s (30 pasos, sampler euler/normal).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.4-ConvRot (este) | no disponible | no aplica | INT8/INT6/INT4 | CreativeML Open RAIL-M | Hugging Face (SUSSYEATING) |
| CompVis/stable-diffusion-v1-4 | no disponible | no aplica | FP16/FP32 | CreativeML Open RAIL-M | Hugging Face (CompVis) |
| SUSSYEATING/SD-1.5-ConvRot | no disponible | no aplica | INT8/INT6/INT4 | CreativeML Open RAIL-M | Hugging Face (SUSSYEATING) |
| Otras cuantizaciones de SD 1.4 (por ejemplo, variantes GGUF/ONNX) | no disponible | no aplica | variable | variable | Hugging Face / repositorios comunitarios |

No se dispone de datos de rendimiento comparativo (FID, CLIP score) frente a estas alternativas en la informacion proporcionada; la unica comparacion cuantitativa es frente a FP16 y BF16 del mismo modelo base.

## Limitaciones y advertencias

- El tier INT4 muestra una degradacion notable de calidad (SSIM 0,76012, LPIPS 0,1424) y el mayor tiempo por imagen (3,13 s), por lo que no es recomendable para produccion con requisitos altos de fidelidad.
- El tier INT6 presenta tiempos por imagen superiores al INT8 (2,97 s frente a 1,84 s) y peor SSIM/PSNR que INT8, lo que sugiere que INT8 es la opcion mas equilibrada segun los datos del autor.
- Requiere ComfyUI >= v0.45.0 y GPU CUDA con kernels comfy-kitchen; no funciona en entornos sin CUDA ni en versiones anteriores de ComfyUI.
- Hereda los sesgos y limitaciones de Stable Diffusion 1.4, incluyendo sesgos sociales y culturales del dataset original (no documentados en detalle en la model card).
- Riesgo de alucinacion visual y artefactos propios de SD 1.4; la cuantizacion puede amplificar artefactos, especialmente en INT4.
- Idiomas soportados no documentados; SD 1.4 esta optimizado para prompts en ingles, con rendimiento limitado en otros idiomas.
- Licencia CreativeML Open RAIL-M: permite uso comercial con restricciones de uso (Use-Based Restrictions) y obliga a propagar LICENSE.md y NOTICE en redistribuciones; los checkpoints son derivados del modelo original.
- Modelo base de 2022 (SD 1.4), con resolucion nativa de 512x512; no compite en calidad con modelos de difusion mas recientes.
- No se documentan resultados de benchmarks estandar (FID, CLIP score) ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-4
- Repositorio relacionado SD 1.5 ConvRot: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Licencia CreativeML Open RAIL-M: incluida en el repositorio (LICENSE.md)
- ComfyUI: https://github.com/comfyanonymous/ComfyUI (referencia de runtime, no enlazada en la model card)
