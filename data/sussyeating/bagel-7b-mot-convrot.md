# SUSSYEATING/BAGEL-7B-MoT-ConvRot

## Resumen

BAGEL-7B-MoT-ConvRot es una familia de checkpoints cuantizados de un solo archivo del modelo multimodal ByteDance-Seed/BAGEL-7B-MoT, publicada por el usuario SUSSYEATING. El modelo base es un Mixture-of-Transformers (MoT) de 7.000 millones de parametros de tipo any-to-any, capaz de generar texto e imagenes, editar imagenes y razonar con cadena de pensamiento. Esta variante aplica cuantizacion ConvRot a las capas lineales del backbone MoT, manteniendo en BF16 los codificadores de vision, los conectores, las normalizaciones y los embeddings.

La relevancia de esta publicacion es practica: reduce el peso del modelo desde los 29,21 GB del BF16 hasta 10,47 GB en INT4, un 64,2 % menos, lo que permite ejecutar el modelo en GPUs de consumo y en flujos de ComfyUI con DynamicVRAM. Se ofrecen tres niveles (INT8, INT6 y INT4) con metricas de fidelidad frente al BF16 original (similitud coseno, SSIM y PSNR), de modo que el usuario puede elegir el compromiso entre calidad y memoria.

El paquete incluye el nodo personalizado ComfyUI-BAGEL, que requiere ComfyUI v0.45.0 o superior, `comfy-kitchen` y kernels Triton. La licencia es Apache 2.0, igual que la del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), multimodal any-to-any |
| Parametros totales | 7.000 millones (modelo base BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un solo archivo por nivel) |
| Tamanio de los checkpoints | INT8: 16,18 GB; INT6: 13,73 GB; INT4: 10,47 GB (BF16 de referencia: 29,21 GB) |
| Libreria | diffusion-single-file (nodo ComfyUI-BAGEL) |
| Modelo base | ByteDance-Seed/BAGEL-7B-MoT |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Transformers que unifica la comprension y la generacion de texto e imagen en un unico backbone. La cuantizacion ConvRot se aplica exclusivamente a las capas lineales del backbone MoT; los codificadores de vision, los conectores, las capas de normalizacion y los embeddings permanecen en BF16 para preservar la calidad de la representacion visual. Los tres niveles disponibles usan esquemas distintos: INT8 con cuantizacion tensorwise, INT6 con pesos de 6 bits y activaciones de 8 bits (`w6a8_int8`), e INT4 asimetrico con pesos de 4 bits y activaciones de 8 bits (`asym_w4a8_int8`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineamiento como RLHF o DPO en la informacion proporcionada. El modelo base soporta generacion de imagen a texto, edicion de imagen, comprension de imagen y generacion intercalada de texto e imagen, ademas de un modo de razonamiento con cadena de pensamiento (etiquetas think) que se puede activar durante la generacion de imagen.

## Capacidades

- Generacion de texto a imagen (T2I) a 1024x1024 con configuracion de 50 pasos, `cfg_text_scale=4.0` y `timestep_shift=3.0`.
- Edicion de imagen condicionada por una imagen de entrada.
- Comprension de imagen (image understanding) y respuesta en texto.
- Generacion intercalada de texto e imagen (any-to-any).
- Modo de razonamiento con cadena de pensamiento (etiquetas think) aplicable a la generacion de imagen.
- Integracion nativa con ComfyUI mediante el nodo personalizado ComfyUI-BAGEL, con soporte de DynamicVRAM.
- Carga de checkpoints en un solo archivo safetensors por nivel de cuantizacion.
- Soporte de kernels Triton y `comfy-kitchen` para la inferencia cuantizada.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- Generacion de imagenes en ComfyUI: cargar el checkpoint INT8 o INT6 en `ComfyUI/models/bagel/` y usar el nodo BAGEL Model Loader para producir imagenes de 1024x1024 con el VAE oficial de FLUX. Es adecuado porque el formato single-file y el nodo incluido eliminan la necesidad de ensamblar componentes manualmente.
- Edicion de imagenes con memoria limitada: el nivel INT4 reduce el pico de VRAM a 11,47-12,48 GB frente a 30,30-31,32 GB del BF16, lo que permite editar imagenes en GPUs de consumo de 16 GB o menos con una fidelidad coseno de 0,99254 en el caso de prueba `edit_cabin_winter_s42`.
- Razonamiento visual con cadena de pensamiento: activar el modo think para tareas que requieren planificacion antes de generar una imagen; el nivel INT6 mantiene una similitud coseno de 0,94435 en la prueba `t2i_think_s42`, frente a 0,86022 del INT8 y 0,71399 del INT4.
- Comprension de imagenes en pipelines de automatizacion: usar el modelo para describir o analizar imagenes de entrada; el tiempo medido en la prueba `understand_cabin` es de 1,71-1,96 s en los niveles cuantizados, comparable al 1,59 s del BF16.
- Prototipado de aplicaciones any-to-any: generar texto e imagen de forma intercalada en un mismo flujo, aprovechando que el checkpoint unico incluye el backbone completo y no requiere descargar el modelo BF16 de 29,21 GB.
- Despliegue en entornos con VRAM restringida: el nivel INT4 cabe en 11,47 GB para T2I y 12,48 GB para edicion, lo que permite ejecutar el modelo en GPUs de consumo de 12-16 GB que no pueden cargar el BF16.
- Evaluacion comparativa de cuantizaciones: los archivos de metricas incluidos (`bagel_bf16.json`, `bagel_int8.json`, `bagel_int6.json`, `bagel_int4.json`) permiten reproducir la comparacion de calidad y latencia frente al BF16 en un entorno propio.

## Benchmarks y rendimiento

Las metricas se midieron en una RTX PRO 6000 Blackwell de 96 GB a 1024x1024, comparando cada nivel cuantizado con el BF16 de referencia. Se reportan tiempo, similitud coseno (Cos), SSIM y PSNR.

| Nivel | VRAM pico T2I / Edit | `t2i_cabin_s42` (Tiempo / Cos / SSIM / PSNR) | `t2i_watch_s1337` (Tiempo / Cos / SSIM / PSNR) | `t2i_think_s42` (Tiempo / Cos / SSIM / PSNR) | `edit_cabin_winter_s42` (Tiempo / Cos / SSIM / PSNR) | `understand_cabin` |
|---|---|---|---|---|---|---|
| BF16 (referencia) | 30,30 / 31,32 GB | 36,60 s / ref | 31,58 s / ref | 34,72 s / ref | 40,48 s / ref | 1,59 s |
| INT8 ConvRot | 17,17 / 18,19 GB | 28,53 s / 0,99687 / 0,96509 / 32,21 dB | 25,96 s / 0,99041 / 0,95838 / 26,71 dB | 29,93 s / 0,86022 / 0,65112 / 15,18 dB | 33,97 s / 0,99611 / 0,95728 / 32,38 dB | 1,96 s |
| INT6 ConvRot | 14,74 / 15,76 GB | 29,35 s / 0,99627 / 0,96011 / 31,38 dB | 27,20 s / 0,97862 / 0,91515 / 23,32 dB | 30,86 s / 0,94435 / 0,80724 / 19,53 dB | 35,56 s / 0,99584 / 0,95983 / 32,46 dB | 1,73 s |
| INT4 ConvRot | 11,47 / 12,48 GB | 28,71 s / 0,98822 / 0,92394 / 28,02 dB | 26,78 s / 0,95403 / 0,84440 / 20,30 dB | 35,53 s / 0,71399 / 0,56152 / 12,12 dB | 35,08 s / 0,99254 / 0,94893 / 28,92 dB | 1,71 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (medida en RTX PRO 6000 Blackwell 96 GB): INT8, 17,17 GB en T2I y 18,19 GB en edicion; INT6, 14,74 GB y 15,76 GB; INT4, 11,47 GB y 12,48 GB. El BF16 de referencia requiere 30,30 GB y 31,32 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB para las mediciones publicadas. El nivel INT4 cabe en GPUs de consumo de 12-16 GB; el INT6 en GPUs de 16 GB; el INT8 requiere al menos 18-20 GB, por lo que encaja en GPUs de 24 GB como la RTX 4090.
- Cabe en GPU de consumo: si, en los niveles INT4 e INT6 para GPUs de 12-16 GB, y en INT8 para GPUs de 24 GB.
- Opciones de despliegue: nodo personalizado ComfyUI-BAGEL con ComfyUI v0.45.0 o superior, `comfy-kitchen` y kernels Triton; requiere GPU CUDA y el VAE oficial de FLUX (`ae.safetensors`) en `ComfyUI/models/vae/`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en la prueba `t2i_cabin_s42`, 28,53 s (INT8), 29,35 s (INT6) y 28,71 s (INT4) frente a 36,60 s del BF16; en `understand_cabin`, 1,96 s, 1,73 s y 1,71 s frente a 1,59 s del BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-ConvRot (este) | 7.000 M | no disponible | safetensors single-file, INT8 / INT6 / INT4 | Apache 2.0 | Hugging Face, 573 descargas |
| ByteDance-Seed/BAGEL-7B-MoT (base) | 7.000 M | no disponible | BF16, 29,21 GB | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-Turbo | 7.000 M | no disponible | BF16, 8 pasos | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot | 7.000 M | no disponible | INT8 / INT6 / INT4, 8 pasos | Apache 2.0 | Hugging Face |

El modelo base y las variantes Turbo comparten arquitectura y licencia; la diferencia principal de esta publicacion es la cuantizacion ConvRot con metricas de fidelidad publicadas y el nodo ComfyUI incluido. No se dispone de datos de otros modelos any-to-any comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modo de razonamiento con cadena de pensamiento (etiquetas think) es el mas sensible a la cuantizacion: la similitud coseno cae a 0,86022 en INT8, 0,94435 en INT6 y 0,71399 en INT4, con PSNR de 15,18 dB, 19,53 dB y 12,12 dB respectivamente.
- El nivel INT4 degrada de forma apreciable la generacion de imagen sin razonamiento en `t2i_watch_s1337` (Cos 0,95403, SSIM 0,84440, PSNR 20,30 dB) frente al INT8 (Cos 0,99041, SSIM 0,95838, PSNR 26,71 dB).
- La cuantizacion solo afecta al backbone MoT; los codificadores de vision, conectores, normas y embeddings permanecen en BF16, por lo que el ahorro de memoria tiene un limite inferior.
- Requiere ComfyUI v0.45.0 o superior, GPU CUDA, `comfy-kitchen`, kernels Triton y el VAE oficial de FLUX; no funciona en entornos sin esos requisitos.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con atribucion; el archivo NOTICE recoge la atribucion upstream y el resumen de modificaciones.
- El repositorio ocupa 40,4 GB en total, aunque cada checkpoint individual pesa entre 10,47 GB y 16,18 GB.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Variante Turbo BF16: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Variante Turbo ConvRot: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Nodo ComfyUI-BAGEL: ./ComfyUI-BAGEL (incluido en el repositorio)
- Metricas: ./metrics/bagel_bf16.json, ./metrics/bagel_int8.json, ./metrics/bagel_int6.json, ./metrics/bagel_int4.json (incluidas en el repositorio)
- Licencia: ./LICENSE y ./NOTICE (incluidos en el repositorio)
