# SUSSYEATING/Show-o2-1.5B-HQ-ConvRot

## Resumen

Show-o2 1.5B-HQ ConvRot es un paquete de checkpoints cuantizados en un unico fichero `.safetensors` del modelo multimodal any-to-any **showlab/show-o2-1.5B-HQ**, publicado por el usuario SUSSYEATING. El modelo base integra un backbone de lenguaje Qwen2.5 de 1.5B parametros con una cabeza de difusion basada en Wan2.1 para generacion de imagen por flow-matching, ademas de un encoder visual SigLIP-so400m, lo que permite generar texto, imagen y comprender imagenes desde un mismo modelo.

La aportacion de esta publicacion es la cuantizacion ConvRot, que reduce los 276 lineares del transformer (196 del backbone Qwen2.5 y 80 de la cabeza de difusion) a un unico ancho de bits estricto, sin capas mixtas: INT8 (`int8_tensorwise`, 3,50 GB), INT6 (`w6a8_int8`, 3,09 GB) e INT4 (`asym_w4a8_int8`, 2,55 GB), frente a los 5,66 GB del BF16 original. Las capas de embedding, normalizacion, encoders visuales, proyecciones y la VAE Wan2.1 permanecen sin cuantizar.

Es relevante porque permite ejecutar generacion de imagen a 512x512 y 1024x1024, VQA bilingue EN/ZH y generacion de lenguaje en GPUs de consumo de 12 GB (probado en una RTX 5070) mediante nodos personalizados para ComfyUI o directamente en Python con kernels CUDA de `comfy-kitchen`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: backbone LLM Qwen2.5 (transformer) + cabeza de difusion flow-matching Wan2.1 + encoder visual SigLIP-so400m-patch14-384 + VAE Wan2.1 |
| Parametros totales | 1.500 millones (modelo base show-o2-1.5B-HQ); 276 capas lineales cuantizadas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); BF16 como referencia |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en un unico fichero (libreria `diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo base combina tres componentes: un backbone de lenguaje Qwen2.5-1.5B-Instruct, una cabeza de difusion derivada de Wan2.1 que genera imagenes mediante flow-matching, y un encoder visual SigLIP-so400m-patch14-384 para la comprension de imagenes. La generacion de imagen funciona con muestreo Euler de 50 pasos, `guidance_scale=7.5`, `time_shifting_factor=3.0` y `do_shift=True`, y soporta de forma nativa resoluciones de 512x512 y 1024x1024. La comprension multimodal (VQA, captioning) utiliza cache KV sobre el backbone de lenguaje.

La cuantizacion ConvRot aplica un esquema de rotacion/transformacion previa a la cuantizacion para reducir el error de redondeo, y mantiene un ancho de bits uniforme en las 276 capas lineales (196 en el backbone Qwen2.5 y 80 en la cabeza de difusion), sin capas de respaldo en precision mixta. No se especifican en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO).

## Capacidades

- Generacion de imagen texto-a-imagen por flow-matching a 512x512 y 1024x1024 (resolucion HQ).
- Comprension multimodal: image-to-text, captioning y VQA con cache KV.
- Generacion de texto en ingles y chino.
- Pipeline any-to-any: combinacion de entrada texto/imagen y salida texto/imagen en un mismo modelo.
- Integracion con ComfyUI mediante nodos personalizados (`Showo2T2I` y `Showo2Understanding`) y uso directo en Python con `showo2_convrot.py`.
- Ejecucion con kernels CUDA nativos de `comfy-kitchen`.
- Descarga automatica de dependencias auxiliares (VAE Wan2.1, tokenizer/config de Qwen2.5-1.5B-Instruct, config de SigLIP) desde Hugging Face Hub.
- Soporte de offload automatico de VAE/modelo por encima de 512px para mantenerse dentro de 12 GB de VRAM.

## Casos de uso

- Generacion de ilustraciones y assets a 512x512 en equipos de consumo: con el checkpoint INT8 (3,50 GB) se generan imagenes en 10,11 s/imagen con 6,12 GB de VRAM pico en una RTX 5070, adecuado para prototipado rapido de arte conceptual o placeholders en pipelines de diseno.
- Generacion de imagen en alta resolucion 1024x1024: el checkpoint INT8 mantiene 0,9927 de similitud coseno frente a BF16 y 59,55 s/imagen, util para material grafico final en entornos con GPU de 12 GB mediante el offload automatico de la VAE.
- VQA y captioning bilingue EN/ZH: el nodo `Showo2Understanding` con cache KV permite etiquetar imagenes o responder preguntas sobre ellas en aplicaciones de accesibilidad, moderacion de contenido o catalogacion automatica de productos.
- Despliegue en ComfyUI para flujos creativos: al cargar un unico `.safetensors` sin fichero JSON auxiliar, se simplifica la gestion de modelos en instalaciones de ComfyUI con nodos `Showo2T2I` y `Showo2Understanding`.
- Generacion de texto y conversacion en ingles y chino: el backbone Qwen2.5-1.5B permite tareas de generacion de lenguaje integradas en el mismo pipeline que la generacion de imagen.
- Prototipado en Python con CUDA: el script `showo2_convrot.py` y los kernels de `comfy-kitchen` permiten integrar el modelo en servicios propios sin depender de la interfaz de ComfyUI.
- Evaluacion de impacto de cuantizacion: los tres niveles INT8/INT6/INT4 con metricas publicadas (coseno, SSIM, PSNR, LPIPS, KL y acuerdo top-1) sirven como referencia para decidir el compromiso calidad/memoria en produccion.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 5070 de 12 GB, 50 pasos Euler, CFG 7.5, `do_shift=True`, frente a la linea base BF16):

Text-to-Image 512x512 (8 prompts no vistos):

| Tier | VRAM pico | Tiempo | T2I Cos | T2I SSIM | T2I PSNR | T2I LPIPS |
|---|---|---|---|---|---|---|
| BF16 Baseline | 8,23 GB | 14,22 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 6,12 GB | 10,11 s/img (1,41x) | 0,9869 | 0,8625 | 22,44 dB | 0,0745 |
| INT6 ConvRot | 5,68 GB | 10,40 s/img (1,37x) | 0,9805 | 0,8246 | 20,35 dB | 0,1005 |
| INT4 ConvRot | 5,14 GB | 10,33 s/img (1,38x) | 0,9581 | 0,7127 | 16,75 dB | 0,1828 |

Text-to-Image 1024x1024 HQ (4 prompts no vistos):

| Tier | VRAM pico | Tiempo | T2I Cos | T2I SSIM | T2I PSNR | T2I LPIPS |
|---|---|---|---|---|---|---|
| BF16 Baseline | 8,52 GB | 74,33 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 8,52 GB | 59,55 s/img (1,25x) | 0,9927 | 0,8871 | 25,34 dB | 0,0708 |
| INT6 ConvRot | 8,53 GB | 60,29 s/img (1,23x) | 0,9810 | 0,8198 | 20,24 dB | 0,1539 |
| INT4 ConvRot | 8,53 GB | 60,13 s/img (1,24x) | 0,9566 | 0,7222 | 16,01 dB | 0,2625 |

Multimodal Understanding y Language (EN + ZH):

| Tier | MMU KL | MMU Top-1 Agreement | LM KL | LM Top-1 Agreement |
|---|---|---|---|---|
| BF16 Baseline | ref | ref | ref | ref |
| INT8 ConvRot | 0,00158 | 97,40% | 0,00173 | 98,95% |
| INT6 ConvRot | 0,00212 | 98,31% | 0,00435 | 98,68% |
| INT4 ConvRot | 0,01113 | 96,42% | 0,02427 | 93,46% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,14 GB y 6,12 GB pico a 512x512 segun tier (INT4 a INT8); en torno a 8,5 GB pico a 1024x1024 con offload automatico de la VAE/modelo.
- GPU recomendadas: RTX 5070 de 12 GB es la GPU de referencia en las mediciones publicadas; cualquier GPU NVIDIA con CUDA y al menos 12 GB de VRAM deberia poder ejecutar los tres tiers.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o superiores (con 8 GB el margen a 1024x1024 es reducido y no esta confirmado en la informacion disponible).
- Opciones de despliegue: ComfyUI con el paquete `ComfyUI-Show-o` (nodos `Showo2T2I` y `Showo2Understanding`), o Python directo con `showo2_convrot.py` sobre `comfy-kitchen`, `transformers`, `safetensors` y `timm`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,11 s/imagen (INT8) a 512x512 y 59,55 s/imagen (INT8) a 1024x1024 en RTX 5070; aceleracion de 1,23x a 1,41x frente a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Generacion de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Show-o2 1.5B-HQ ConvRot (esta ficha) | 1,5B | no disponible | Si (512 y 1024, flow-matching) | Apache 2.0 | Hugging Face, ComfyUI, Python |
| showlab/show-o2-1.5B-HQ (BF16) | 1,5B | no disponible | Si (512 y 1024, flow-matching) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible | No (solo texto) | Apache 2.0 | Hugging Face |

Los tres comparten el backbone Qwen2.5-1.5B; la diferencia de Show-o2 frente a Qwen2.5-1.5B-Instruct es la cabeza de difusion Wan2.1 y el encoder SigLIP que anaden capacidades de imagen. Frente al BF16 de show-o2-1.5B-HQ, esta version ConvRot reduce el peso de 5,66 GB a 2,55-3,50 GB y acelera la inferencia entre 1,23x y 1,41x con perdida de calidad controlada, especialmente en INT8. No hay mas datos de comparativas publicados en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada notablemente la calidad de imagen (SSIM 0,7127 y LPIPS 0,1828 a 512x512; PSNR 16,75 dB) y el acuerdo top-1 de lenguaje baja al 93,46%; INT8 es el tier con menor perdida.
- Idiomas limitados a ingles y chino; no se garantiza buen rendimiento en castellano.
- No se dispone de datos sobre sesgos del modelo base ni sobre tasas de alucinacion en VQA o generacion de texto.
- La longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con entradas largas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: es una publicacion reciente sin validacion comunitaria independiente.
- Requiere `comfy-kitchen` y kernels CUDA especificos; no hay soporte documentado para CPU, Apple Silicon ni backends alternativos.
- Las dependencias auxiliares (VAE Wan2.1, tokenizer/config de Qwen2.5, config de SigLIP) se descargan de Hugging Face Hub en el primer uso, lo que exige conectividad o su colocacion manual en `ComfyUI/models/showo/`.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base (Qwen2.5, Wan2.1, SigLIP) por si imponen requisitos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-HQ-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o2-1.5B-HQ
- VAE Wan2.1: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Tokenizer/config Qwen2.5: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Config SigLIP: https://huggingface.co/google/siglip-so400m-patch14-384
