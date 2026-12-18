# SUSSYEATING/FLUX.2-klein-base-4B-ConvRot

## Resumen

FLUX.2-klein-base-4B-ConvRot es una familia de checkpoints de difusion cuantizados en un solo fichero (single-file) derivados del modelo base black-forest-labs/FLUX.2-klein-base-4B, un modelo de generacion y edicion de imagenes de aproximadamente 4B de parametros desarrollado por Black Forest Labs. La publicacion corre a cargo del usuario SUSSYEATING y ofrece tres niveles de cuantizacion (INT8, INT6 e INT4) mediante la tecnica ConvRot, todos ellos con un ancho de bit uniforme en las 80 capas lineales de los bloques DiT (grupo de cuantizacion de 256).

El objetivo es reducir el peso de 7,75 GB en BF16 a 4,07 GB (INT8), 3,38 GB (INT6) o 2,46 GB (INT4), manteniendo las capacidades completas del modelo original: text-to-image en resoluciones cuadradas y no cuadradas, edicion con una referencia y edicion con multiples referencias. Los ficheros son drop-in nativos para ComfyUI y se ejecutan sobre los kernels CUDA de comfy-kitchen sin nodos personalizados.

Su relevancia actual radica en que permite desplegar FLUX.2 Klein en GPUs de consumo con VRAM limitada: el pico medido baja de 10,21 GB (BF16) a 6,58 GB (INT8), 5,91 GB (INT6) y 4,99 GB (INT4) en una NVIDIA L4 de 24 GB, con tiempos de generacion aproximadamente un 27 % menores que la linea base BF16. La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con 80 bloques lineales; modelo base FLUX.2-klein-base-4B |
| Parametros totales | aproximadamente 4B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); `convrot_groupsize=256` |
| Idiomas soportados | no disponible (prompts de texto; el text encoder es Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors single-file para ComfyUI (`diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.2-klein-base-4B, un modelo de difusion basado en transformer (DiT) de unos 4B de parametros. Esta publicacion no entrena un modelo nuevo: cuantiza los pesos del checkpoint original `flux-2-klein-base-4b.safetensors` (7,75 GB en BF16) mediante ConvRot, una tecnica de cuantizacion de pesos con rotacion y agrupacion (`convrot_groupsize=256`). Cada tier mantiene un unico ancho de bit en las 80 de 80 capas lineales de los bloques DiT, sin capas de fallback en precision mixta.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens de imagen o si hubo etapas de ajuste (RLHF, DPO u otras). La innovacion tecnica destacable de esta publicacion es la cuantizacion uniforme por tier con kernels CUDA especificos (comfy-kitchen) que permiten ejecutar los pesos INT8/INT6/INT4 directamente en ComfyUI sin nodos personalizados, conservando las capacidades de T2I, edicion con una referencia y edicion con dos referencias.

## Capacidades

- Generacion de imagenes texto-a-imagen (text-to-image) en resoluciones cuadradas (1024x1024) y no cuadradas (1344x768, 768x1344).
- Edicion de imagenes con una imagen de referencia (single-reference image editing).
- Edicion de imagenes con multiples referencias (multi-reference, validado con 2 referencias).
- Control de estilo, composicion y tipografia mediante prompts de texto.
- Integracion directa en ComfyUI mediante `Load Diffusion Model`, con text encoder Qwen3-4B (tipo `flux2`) y VAE oficial de FLUX.2.
- Ejecucion sobre kernels CUDA de comfy-kitchen sin nodos personalizados.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusion).

## Casos de uso

- Generacion de imagenes en produccion con VRAM limitada: el tier INT8 (4,07 GB) o INT6 (3,38 GB) permite ejecutar FLUX.2 Klein en GPUs de 8-12 GB con un pico de 5,91-6,58 GB, adecuado para servidores de inferencia economicos.
- Edicion de imagenes por lotes con una referencia: el modelo conserva la edicion single-reference (PSNR de 37,4-40,0 dB en INT8 frente a BF16), util para retoques automatizados de catalogo de producto o fotografia.
- Composicion con multiples referencias: la edicion 2-ref permite combinar dos imagenes de entrada (por ejemplo, un objeto y un entorno) para generar variaciones, con tiempos de 47-80 s por muestra segun el tier.
- Prototipado rapido en ComfyUI: al ser drop-in single-file sin nodos extra, se puede sustituir el checkpoint BF16 por el cuantizado en flujos existentes de FLUX.2 Klein cambiando solo el fichero en `ComfyUI/models/diffusion_models/`.
- Generacion de material grafico y tipografia: los ejemplos de la model card incluyen prompts de tipografia y posters, utiles para borradores de diseno grafico.
- Despliegue en estaciones de trabajo con RTX 4090 o L4: el tier INT4 (2,46 GB, pico 4,99 GB) permite inferencia en GPUs de consumo con margen amplio de VRAM, a costa de una perdida de calidad notable (SSIM medio 0,7979, LPIPS 0,1420).
- Evaluacion comparativa de cuantizaciones: los informes de metricas incluidos (coseno, SSIM, PSNR, LPIPS, tiempos y VRAM) sirven para elegir el tier segun el compromiso calidad/recursos en un pipeline concreto.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre NVIDIA L4 24 GB, 20 pasos, CFG=5.0, frente a BF16 de referencia (6 casos T2I, 2 ediciones 1-ref, 2 ediciones 2-ref):

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / ediciones | LPIPS medio / ediciones | Tiempo estable T2I / 1-ref / 2-ref | Tiempo medio en caliente | VRAM pico |
|---|---|---|---|---|---|---|---|
| BF16 baseline | referencia | referencia | referencia | referencia | 30,6 s / 65,2 s / 107,2 s | 55,35 s | 10,21 GB |
| INT8 ConvRot | 0,99390 / 0,9836 | 0,9328 / 0,8146 | 30,50 dB / 37,4-40,0 dB | 0,0352 / 0,0028-0,0037 | 21,1 s / 48,1 s / 79,9 s | 40,15 s (-27 %) | 6,58 GB |
| INT6 ConvRot | 0,98877 / 0,9695 | 0,8943 / 0,7427 | 27,94 dB / 36,3-38,5 dB | 0,0612 / 0,0035-0,0048 | 21,7 s / 47,3 s / 79,9 s | 40,32 s (-27 %) | 5,91 GB |
| INT4 ConvRot | 0,96922 / 0,9068 | 0,7979 / 0,5127 | 22,18 dB / 27,2-32,1 dB | 0,1420 / 0,0141-0,0366 | 21,6 s / 47,3 s / 79,9 s | 40,30 s (-27 %) | 4,99 GB |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, etc.) en la informacion disponible; las metricas anteriores son comparativas frente al BF16 del mismo modelo.

## Requisitos de hardware

- VRAM pico medida en NVIDIA L4 24 GB: 6,58 GB (INT8), 5,91 GB (INT6), 4,99 GB (INT4), frente a 10,21 GB en BF16. Hay que anadir la memoria del text encoder Qwen3-4B y del VAE de FLUX.2, no cuantificados en esta publicacion.
- GPU recomendadas: NVIDIA L4 24 GB (entorno de medida), RTX 4090 y GPUs con 12 GB o mas para INT8/INT6; el tier INT4 (2,46 GB de pesos) es el mas adecuado para GPUs de consumo de 8 GB, siempre que la suma con text encoder y VAE quepa en memoria.
- Cabe en GPU de consumo: si, en particular el tier INT4; INT8/INT6 requieren comprobar el presupuesto total de VRAM con Qwen3-4B y el VAE.
- Opciones de despliegue: ComfyUI >= v0.45.0 con CUDA y comfy-kitchen (unico soportado oficialmente por el autor); no se documentan vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de difusion.
- Latencia y throughput: 21,1-21,7 s por imagen T2I de 1024x1024, 47,3-48,1 s por edicion 1-ref y 79,9 s por edicion 2-ref en L4 (20 pasos), aproximadamente un 27 % mas rapido que BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-base-4B (BF16) | ~4B | T2I hasta 1344x768 / 768x1344 | Referencia: 30,6 s T2I, 10,21 GB VRAM | Apache 2.0 | Hugging Face (black-forest-labs) |
| FLUX.2-klein-base-4B-ConvRot INT8 | ~4B | Igual que el base | Coseno 0,9939; SSIM 0,9328; 21,1 s; 6,58 GB | Apache 2.0 | Este repositorio |
| FLUX.2-klein-base-4B-ConvRot INT6 | ~4B | Igual que el base | Coseno 0,9888; SSIM 0,8943; 21,7 s; 5,91 GB | Apache 2.0 | Este repositorio |
| FLUX.2-klein-base-4B-ConvRot INT4 | ~4B | Igual que el base | Coseno 0,9692; SSIM 0,7979; 21,6 s; 4,99 GB | Apache 2.0 | Este repositorio |

No se dispone de datos de otros modelos de difusion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada la calidad de forma apreciable: SSIM minimo 0,5127, LPIPS medio 0,1420 y PSNR minimo en ediciones de 27,2 dB; no es recomendable para produccion con requisitos altos de fidelidad.
- El tier INT6 tambien pierde detalle (SSIM minimo 0,7427, LPIPS 0,0612); el INT8 es el unico que mantiene metricas muy cercanas al BF16 (coseno minimo 0,9836, SSIM minimo 0,8146).
- Los picos de VRAM publicados corresponden solo al checkpoint de difusion; hay que sumar la memoria de Qwen3-4B y del VAE oficial de FLUX.2, que pueden elevar el requisito total notablemente.
- Dependencia de ComfyUI >= v0.45.0 con CUDA y los kernels comfy-kitchen; no hay soporte documentado para otros runtimes.
- El autor es un usuario individual (SUSSYEATING) con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las metricas publicadas.
- No se documentan sesgos, idiomas del text encoder ni comportamiento con prompts fuera de dominio.
- No se proporciona informacion sobre el dataset de entrenamiento del modelo base ni sobre riesgos de alucinacion visual o sesgos de generacion.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar tambien las condiciones del modelo base y de los componentes auxiliares (Qwen3-4B, VAE).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/FLUX.2-klein-base-4B-ConvRot
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Informe de metricas: `metrics/flux2_klein_base_4b_eval_summary.json` (dentro del repositorio)
- Comparativas visuales: carpeta `comparisons/` del repositorio
- Licencia: `LICENSE.md` del repositorio
- Atribucion: `NOTICE` del repositorio
