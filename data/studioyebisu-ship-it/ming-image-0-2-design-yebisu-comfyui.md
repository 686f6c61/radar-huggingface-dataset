# StudioYebisu-ship-it/Ming-Image-0.2-Design-Yebisu-ComfyUI

## Resumen

Ming-Image-0.2-Design-Yebisu-ComfyUI es un paquete de cuantizacion mixta por capas ("All-Fine Quantization") del modelo de generacion de imagenes inclusionAI/Ming-Image-0.2-Design, publicado por el usuario StudioYebisu-ship-it. No es un modelo nuevo, sino un conjunto de 9 variantes cuantizadas de los dos componentes del modelo base (el text encoder y el diffusion model) empaquetadas en formatos nativos de ComfyUI (`comfy_quant`), de modo que puedan cargarse en una instalacion estandar de ComfyUI sin nodos personalizados ni parches del nucleo.

El modelo base incluye un text encoder multimodal de 16B parametros totales con 2.8B activos (arquitectura MoE `Ling-Mini-2.0` junto con un `Qwen2.5-ViT`, un conector `Qwen2-1.5B` de 28 capas y cabezas MLP `DirectVLM`) y un diffusion model `Next-DiT` de 6B parametros con 30 bloques transformer, refinadores de contexto y de ruido, y un VAE BF16 de 0.24 GiB. El paquete reduce el text encoder de 33.56 GiB en BF16 a un rango de 9.43–18.80 GiB y el diffusion model de 11.46 GiB a 4.14–8.17 GiB, permitiendo ejecutar el pipeline completo en GPUs consumer de 12 a 32 GB.

La relevancia practica reside en que ofrece variantes calibradas con GPTQ ConvRot-256 y formatos nativos FP8/MXFP8/NVFP4, con proteccion selectiva de capas sensibles en BF16, todo bajo licencia MIT y con la misma interfaz de carga que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Next-DiT (30 bloques transformer + `context_refiner` / `noise_refiner`) para el diffusion model; MoE `Ling-Mini-2.0` 16B-A2.8B + `Qwen2.5-ViT` + conector `Qwen2-1.5B` (28 capas) + `DirectVLM` MLP para el text encoder |
| Parametros totales | 6B (diffusion model) + 16B (text encoder, 2.8B activos) |
| Parametros activos | 2.8B en el text encoder MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT/ConvRot-256 GPTQ: `w4a8_mix`, `w5a8_mix`, `w6a8`, `int8`, `int8_bf16mix`, `int8_bf16hq`; FP nativo: `nvfp4_fp8mix`, `fp8_e4m3fn`, `mxfp8_bf16mix`; VAE en BF16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors con layouts nativos `comfy_quant` (`AsymW4A8Int8Layout`, `TensorWiseINT8Layout` con `convrot=True`, `TensorCoreFP8E4M3Layout`, `TensorCoreMXFP8Layout`, `TensorCoreNVFP4Layout` con `pre_quant_scale` AWQ) |

## Arquitectura y entrenamiento

El diffusion model del modelo base es un `Next-DiT` de 6B parametros con 30 bloques transformer, acompanado de refinadores de contexto y de ruido. El text encoder combina un modelo MoE `Ling-Mini-2.0` de 16B parametros totales y 2.8B activos, un `Qwen2.5-ViT` para vision, un conector `Qwen2-1.5B` de 28 capas y cabezas MLP `DirectVLM`. El VAE se distribuye en BF16 sin cuantizar (`vae/ming_image_vae_bf16.safetensors`, 0.2364 GiB).

El proceso de cuantizacion aplica GPTQ con ConvRot-256 para la serie INT y calibra el diffusion model a lo largo de trayectorias Flow-Matching Euler de 12 pasos (`ModelSamplingFlux(1.15, 0.5)`). La innovacion principal es la "All-Fine Quantization": en lugar de usar una precision uniforme, se realiza un perfilado de sensibilidad por capa y por experto y se protegen en BF16 o FP8 las capas criticas (refinadores y bloques intermedios concretos, como `layers.15..24` en la variante `mxfp8_bf16mix`). Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 con 12 pasos Euler Simple y `cfg=1.0`.
- Pipeline multimodal: el text encoder integra un `Qwen2.5-ViT`, por lo que el modelo base admite entrada visual ademas de texto.
- Soporte de prompts complejos de diseno grafico: la model card muestra escenas de landing pages SaaS, posters de exhibicion, infograficos de Flow Matching y posters retro.
- Carga nativa en ComfyUI mediante `CLIPLoader` (text encoder) y `UNETLoader` (diffusion model), con metadatos `config: {"transformer": {"image_model": "ming_image"}}`.
- Descarga secuencial de componentes: ComfyUI carga text encoder y diffusion model de forma secuencial, no simultanea, lo que permite offloading automatico en GPUs de 12–16 GB.
- Compatibilidad con formatos nativos FP8, MXFP8 y NVFP4 para GPUs Blackwell.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso: es un modelo de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en equipos con GPU de 12 GB: usando la variante `w4a8_mix` para text encoder y diffusion model (13.57 GiB combinados) se puede ejecutar el pipeline completo con offloading automatico de ComfyUI, algo inviable con el modelo base en BF16 (45 GiB).
- Despliegue en produccion con GPUs de 24 GB: la variante `int8_bf16mix` (21.27 GiB combinados, PSNR 21.95 dB / SSIM 0.9115) es la recomendada por el autor para uso general, manteniendo calidad cercana a BF16 con un footprint reducido a la mitad.
- Servicios de generacion de diseno grafico y mockups: la model card demuestra renders de landing pages SaaS, posters e infograficos, por lo que es adecuado para pipelines de marketing que generan variaciones visuales a partir de prompts de texto.
- Integracion en instalaciones existentes de ComfyUI sin mantenimiento de nodos: al usar layouts `comfy_quant` nativos, el paquete se integra en workflows estandar sin parches del nucleo, reduciendo el coste de mantenimiento en produccion.
- Optimizacion para GPUs Blackwell: las variantes `nvfp4_fp8mix` (15.26 GiB) y `mxfp8_bf16mix` (25.93 GiB) aprovechan los formatos FP4 y MXFP8 nativos del hardware para mayor throughput.
- Evaluacion comparativa de cuantizaciones: los grids de comparacion visual (escenas 0–5) permiten a investigadores medir el impacto de cada esquema de cuantizacion sobre calidad perceptiva antes de elegir una variante.
- Prototipado rapido en estaciones de trabajo de 32 GB: la variante `int8_bf16hq` (26.97 GiB combinados, ~27.2 GiB con VAE) mantiene aproximadamente la mitad de las capas en BF16 para maxima fidelidad en entornos con VRAM suficiente.

## Benchmarks y rendimiento

La model card reporta metricas de calidad de reconstruccion (PSNR y SSIM) frente a BF16 para las variantes cuantizadas, no benchmarks estandar de generacion de imagenes como FID o CLIP score.

| Variante | Tamano DiT | Tamano TE | PSNR | SSIM | Notas |
|---|---|---|---|---|---|
| `w4a8_mix` | 4.14 GiB | 9.43 GiB | no disponible | no disponible | +0.81 dB PSNR frente a Comfy-Org w4a8+int8 |
| `nvfp4_fp8mix` | 4.28 GiB | 10.98 GiB | no disponible | no disponible | 22 capas AWQ-NVFP4, 8 capas sensibles en FP8 |
| `w5a8_mix` | 5.23 GiB | 12.48 GiB | 18.33 dB | 0.8397 | W4–INT8 DP mixto |
| `w6a8` | 4.94 GiB | 15.20 GiB | 18.76 dB | 0.8590 | ConvRot-256 W6A8 uniforme |
| `fp8_e4m3fn` | 5.86 GiB | 17.81 GiB | no disponible | no disponible | 13.40 s/imagen |
| `int8` | 5.87 GiB | 17.87 GiB | 20.64 dB | 0.8941 | INT8 ConvRot uniforme |
| `int8_bf16mix` | 6.33 GiB | 14.94 GiB | 21.95 dB | 0.9115 | Recomendada por el autor |
| `mxfp8_bf16mix` | 7.63 GiB | 18.30 GiB | 19.51 dB | no disponible | Block-32 MXFP8, `layers.15..24` en BF16 |
| `int8_bf16hq` | 8.17 GiB | 18.80 GiB | no disponible | no disponible | ~50% de capas en BF16 |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, GenEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13.57 GiB combinados (TE + DiT, sin VAE) para la configuracion mas ligera (`w4a8_mix`) hasta 26.97 GiB para `int8_bf16hq`; el VAE anade 0.24 GiB.
- GPU de 12 GB: viable con `w4a8_mix` (13.57 GiB combinados) gracias a la carga secuencial de ComfyUI y al offloading automatico.
- GPU de 16 GB: `nvfp4_fp8mix` (15.26 GiB) o `w5a8_mix` (17.71 GiB) con offloading.
- GPU de 24 GB: `int8_bf16mix` (21.27 GiB) es la opcion recomendada; `int8` (23.74 GiB) y `fp8_e4m3fn` (23.67 GiB) tambien caben.
- GPU de 32 GB: `int8_bf16hq` (26.97 GiB combinados, ~27.2 GiB con VAE) permite operacion casi residente.
- GPUs Blackwell: formatos `nvfp4_fp8mix` y `mxfp8_bf16mix` aprovechan FP4 y MXFP8 nativos.
- Despliegue: ComfyUI estandar con `CLIPLoader` y `UNETLoader`; no requiere nodos personalizados ni parches del nucleo. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion).
- Latencia: 13.40 s/imagen reportados para `fp8_e4m3fn` a 1024x1024, 12 pasos Euler Simple, `cfg=1.0`; el resto de variantes no reporta tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Yebisu-ComfyUI | 6B DiT + 16B-A2.8B TE | 1024x1024, 12 pasos | safetensors `comfy_quant` (9 variantes) | MIT | Hugging Face, 202.5 GB de repo |
| inclusionAI/Ming-Image-0.2-Design (base) | 6B DiT + 16B-A2.8B TE | 1024x1024 | BF16 safetensors | no disponible en esta ficha | Hugging Face (modelo base) |
| Cuantizaciones Comfy-Org de Ming-Image | no disponible | no disponible | w4a8 + int8 | no disponible | Referenciadas en la model card como linea base de comparacion (+0.81 dB PSNR inferior a `w4a8_mix`) |

No se dispone de datos suficientes para comparar con modelos de difusion de otras familias (Flux, SDXL, etc.) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El paquete es una cuantizacion, no un modelo nuevo: hereda todos los sesgos y limitaciones del modelo base inclusionAI/Ming-Image-0.2-Design, que no se detallan en la informacion disponible.
- Riesgo de alucinacion visual y artefactos propios de la cuantizacion: las variantes de menor precision (`w4a8_mix`, `nvfp4_fp8mix`) presentan menor PSNR/SSIM frente a BF16; la model card no reporta PSNR para `w4a8_mix` ni para `nvfp4_fp8mix`.
- Las metricas PSNR/SSIM miden fidelidad de reconstruccion frente a BF16, no calidad perceptiva ni adherencia al prompt; no sustituyen a evaluaciones con FID o CLIP score.
- El repo ocupa 202.5 GB, lo que implica descargas muy pesadas; conviene descargar solo la variante deseada.
- La model card esta redactada mayoritariamente en japones e ingles; la documentacion en castellano no existe.
- Licencia MIT declarada, pero el modelo base tiene su propia licencia no verificada en esta ficha; conviene revisar las condiciones del modelo base antes de uso comercial.
- No se documentan idiomas soportados ni longitud de contexto del text encoder.
- El modelo esta orientado exclusivamente a generacion de imagenes; no debe usarse para tareas de texto, codigo o razonamiento.
- El autor del paquete (StudioYebisu-ship-it) no es el desarrollador del modelo base (inclusionAI); la calidad de la cuantizacion depende de su calibracion y no ha sido auditada por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/StudioYebisu-ship-it/Ming-Image-0.2-Design-Yebisu-ComfyUI
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design
- Grid de comparacion INT/ConvRot: `./benchmarks/summary_grid.png` (relativo al repo)
- Grid de comparacion FP nativo: `./benchmarks/fp_summary_grid.png` (relativo al repo)
