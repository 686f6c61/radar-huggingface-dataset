# SUSSYEATING/BAGEL-7B-MoT-ConvRot

## Resumen

BAGEL-7B-MoT-ConvRot es una familia de checkpoints cuantizados en un solo archivo del modelo multimodal ByteDance-Seed/BAGEL-7B-MoT, publicada por el usuario SUSSYEATING para su uso en ComfyUI. Se ofrecen tres niveles de cuantizacion (INT8, INT6 y INT4) generados con el metodo ConvRot, que comprime las capas lineales del backbone Mixture-of-Transformers mientras mantiene en BF16 los codificadores de vision, conectores, normalizaciones y embeddings.

El modelo base es un modelo any-to-any de 7.000 millones de parametros que combina generacion de imagen, edicion de imagen y comprension imagen-texto en una sola arquitectura de tipo Mixture-of-Transformers. La version ConvRot reduce el peso de los checkpoints de 29,21 GB (BF16) a 16,18 GB en INT8, 13,73 GB en INT6 y 10,47 GB en INT4, lo que permite ejecutar tareas de generacion y edicion de imagen en GPUs de 12-18 GB de VRAM con una degradacion de calidad controlada y medible.

La relevancia practica de esta ficha es que incluye metricas comparativas frente al BF16 sin cuantizar (tiempo, similitud coseno, SSIM y PSNR), lo que permite elegir el nivel de cuantizacion segun el presupuesto de VRAM y la tolerancia a perdida de calidad. La licencia es Apache 2.0, igual que el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (backbone multimodal any-to-any con codificadores de vision) |
| Parametros totales | 7B (modelo base BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) con ConvRot |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento

El modelo base BAGEL-7B-MoT emplea una arquitectura Mixture-of-Transformers orientada a tareas any-to-any: generacion de texto a imagen, edicion de imagen, comprension imagen-texto y generacion intercalada. Esta variante ConvRot no reentrena el modelo, sino que cuantiza las capas lineales del backbone MoT y deja en BF16 los codificadores de vision, los conectores, las normalizaciones y los embeddings. El metodo ConvRot aplica rotaciones en el espacio de pesos/activaciones para reducir el error de cuantizacion en los rangos de 8, 6 y 4 bits.

Los checkpoints se cargan a traves del nodo personalizado ComfyUI-BAGEL, que depende de `comfy-kitchen` y de kernels Triton, y requiere ComfyUI >= v0.45.0 con GPU CUDA. Ademas del checkpoint se necesita el VAE oficial de FLUX (`ae.safetensors`) en `ComfyUI/models/vae/`. No se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) a 1024x1024 con 50 pasos, `cfg_text_scale=4.0` y `timestep_shift=3.0` en los ejemplos publicados.
- Generacion de texto a imagen con razonamiento en cadena (etiquetas think), es decir, modo de pensamiento previo a la generacion visual.
- Edicion de imagen (image editing) a partir de una imagen de entrada y una instruccion.
- Comprension imagen-texto (image-text-to-text) y evaluacion de imagenes (metrica `understand_cabin`).
- Generacion intercalada de imagen y texto (any-to-any).
- Integracion en ComfyUI mediante el nodo BAGEL Model Loader con soporte de DynamicVRAM.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de imagenes en produccion creativa con VRAM limitada: usando el checkpoint INT4 (10,47 GB) o INT6 (13,73 GB) se puede generar a 1024x1024 en GPUs consumer de 12-16 GB, con una similitud coseno de 0,988 en INT4 y 0,996 en INT6 frente al BF16 en el caso `t2i_cabin_s42`.
- Edicion de imagenes con instrucciones en lenguaje natural: el checkpoint INT8 mantiene un PSNR de 32,38 dB y SSIM de 0,957 en `edit_cabin_winter_s42`, practicamente identico al BF16, por lo que es adecuado para flujos de retoque y edicion semiautomatica.
- Generacion con razonamiento previo (etiquetas think): el modo de cadena de pensamiento permite generar imagenes complejas a partir de prompts que requieren descomposicion; en INT6 la similitud coseno sube a 0,944 frente a 0,860 en INT8, aunque el PSNR cae a 19,53 dB.
- Comprension de imagenes en pipelines de etiquetado o moderacion: la tarea `understand_cabin` se resuelve en 1,71-1,96 segundos con los checkpoints cuantizados, lo que permite procesar lotes de imagenes con baja latencia.
- Despliegue en entornos ComfyUI existentes: al ser single-file safetensors y usar el nodo ComfyUI-BAGEL, se integra en flujos de trabajo de ComfyUI >= v0.45.0 sin reescribir el pipeline.
- Prototipado en estaciones de trabajo con RTX PRO 6000 Blackwell de 96 GB o GPUs inferiores: con INT8 el pico de VRAM baja de 30,30 GB (BF16) a 17,17 GB en T2I y de 31,32 GB a 18,19 GB en edicion, lo que permite ejecutar el modelo en GPUs de 24 GB.
- Evaluacion comparativa de cuantizacion: los JSON de metricas incluidos (`bagel_bf16.json`, `bagel_int8.json`, `bagel_int6.json`, `bagel_int4.json`) permiten reproducir la comparativa de calidad y tiempo entre niveles.

## Benchmarks y rendimiento

Metricas medidas en RTX PRO 6000 Blackwell de 96 GB a 1024x1024 frente al BF16 sin cuantizar:

| Tier | VRAM pico T2I / Edit (GB) | `t2i_cabin_s42` (tiempo / cos / SSIM / PSNR) | `t2i_watch_s1337` (tiempo / cos / SSIM / PSNR) | `t2i_think_s42` (tiempo / cos / SSIM / PSNR) | `edit_cabin_winter_s42` (tiempo / cos / SSIM / PSNR) | `understand_cabin` |
|---|---|---|---|---|---|---|
| BF16 baseline | 30,30 / 31,32 | 36,60 s / ref | 31,58 s / ref | 34,72 s / ref | 40,48 s / ref | 1,59 s |
| INT8 ConvRot | 17,17 / 18,19 | 28,53 s / 0,99687 / 0,96509 / 32,21 dB | 25,96 s / 0,99041 / 0,95838 / 26,71 dB | 29,93 s / 0,86022 / 0,65112 / 15,18 dB | 33,97 s / 0,99611 / 0,95728 / 32,38 dB | 1,96 s |
| INT6 ConvRot | 14,74 / 15,76 | 29,35 s / 0,99627 / 0,96011 / 31,38 dB | 27,20 s / 0,97862 / 0,91515 / 23,32 dB | 30,86 s / 0,94435 / 0,80724 / 19,53 dB | 35,56 s / 0,99584 / 0,95983 / 32,46 dB | 1,73 s |
| INT4 ConvRot | 11,47 / 12,48 | 28,71 s / 0,98822 / 0,92394 / 28,02 dB | 26,78 s / 0,95403 / 0,84440 / 20,30 dB | 35,53 s / 0,71399 / 0,56152 / 12,12 dB | 35,08 s / 0,99254 / 0,94893 / 28,92 dB | 1,71 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas son las comparativas de calidad de imagen y latencia frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia (pico medido en RTX PRO 6000 Blackwell, 1024x1024):
  - INT8: 17,17 GB en T2I y 18,19 GB en edicion.
  - INT6: 14,74 GB en T2I y 15,76 GB en edicion.
  - INT4: 11,47 GB en T2I y 12,48 GB en edicion.
  - BF16 de referencia: 30,30 GB en T2I y 31,32 GB en edicion.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB para los datos publicados; en la practica, INT8 cabe en GPUs de 24 GB (RTX 4090, RTX 3090, A10G), INT6 en GPUs de 16 GB (RTX 4080, RTX 4070 Ti Super) e INT4 en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070).
- Cabe en GPU consumer: si, segun el tier elegido, siempre que se use ComfyUI >= v0.45.0 con GPU CUDA y `comfy-kitchen`.
- Opciones de despliegue: ComfyUI mediante el nodo ComfyUI-BAGEL (BAGEL Model Loader) con kernels Triton; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: en RTX PRO 6000 Blackwell, 28,53-35,53 s por generacion a 1024x1024 con 50 pasos (T2I y edicion) y 1,71-1,96 s para la tarea de comprension `understand_cabin`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-ConvRot (esta ficha) | 7B | no disponible | Cos 0,988-0,997 y PSNR 28-32 dB frente a BF16 en T2I y edicion; 1,71-1,96 s en comprension | Apache 2.0 | HF (SUSSYEATING), 604 descargas |
| ByteDance-Seed/BAGEL-7B-MoT (BF16) | 7B | no disponible | Referencia sin cuantizar; pico de 30,30-31,32 GB de VRAM | Apache 2.0 | HF (ByteDance-Seed) |
| SUSSYEATING/BAGEL-7B-MoT-Turbo | 7B | no disponible | Variante BF16 de 8 pasos (rapida), sin metricas en esta ficha | Apache 2.0 | HF (SUSSYEATING) |
| SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot | 7B | no disponible | Variante de 8 pasos en INT8/INT6/INT4, sin metricas en esta ficha | Apache 2.0 | HF (SUSSYEATING) |

## Limitaciones y advertencias

- La cuantizacion INT4 degrada de forma notable las tareas con razonamiento previo (etiquetas think): similitud coseno de 0,71399 y PSNR de 12,12 dB en `t2i_think_s42`, frente a 0,94435 y 19,53 dB en INT6. No se recomienda INT4 para ese modo.
- INT8 tambien muestra una caida fuerte en `t2i_think_s42` (cos 0,86022, PSNR 15,18 dB), por lo que el modo think es el mas sensible a la cuantizacion en todos los tiers.
- En T2I y edicion, INT6 e INT4 pierden calidad de forma progresiva: en `t2i_watch_s1337`, INT4 baja a cos 0,95403 y PSNR 20,30 dB.
- La cuantizacion solo afecta a las capas lineales del backbone; el resto de componentes permanece en BF16, lo que explica que el ahorro de VRAM no sea proporcional al numero de bits.
- Requiere ComfyUI >= v0.45.0, GPU CUDA y `comfy-kitchen`; no funciona en entornos sin Triton ni en CPU.
- Es necesario descargar aparte el VAE oficial de FLUX (`ae.safetensors`), que no esta incluido en el repositorio.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion en la informacion proporcionada.
- El repositorio ocupa 40,4 GB en total, aunque cada checkpoint individual pesa entre 10,47 y 16,18 GB.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` para la atribucion completa y el resumen de modificaciones respecto al modelo upstream.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Variante Turbo BF16: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Variante Turbo ConvRot: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Nodo ComfyUI-BAGEL (incluido en el repositorio): `./ComfyUI-BAGEL/`
- Informes de metricas: `./metrics/bagel_bf16.json`, `./metrics/bagel_int8.json`, `./metrics/bagel_int6.json`, `./metrics/bagel_int4.json`
- Licencia: `./LICENSE`
- Atribucion y modificaciones: `./NOTICE`
