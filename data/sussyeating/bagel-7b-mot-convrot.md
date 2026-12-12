# SUSSYEATING/BAGEL-7B-MoT-ConvRot

## Resumen

BAGEL-7B-MoT-ConvRot es una familia de checkpoints cuantizados del modelo multimodal ByteDance-Seed/BAGEL-7B-MoT, publicada por el usuario SUSSYEATING. BAGEL es un modelo any-to-any de tipo Mixture-of-Transformers (MoT) que combina un transformer de lenguaje con un experto de difusion para generacion y edicion de imagenes, ademas de comprension visual. Esta variante aplica cuantizacion ConvRot a las capas lineales del backbone manteniendo en BF16 los codificadores de vision, conectores, normalizaciones y embeddings.

El objetivo del repositorio es ofrecer checkpoints de un solo archivo (single-file) listos para ComfyUI, con niveles INT8, INT6, INT4 e INT2 que reducen el peso desde los 29,21 GB del BF16 hasta 7,20 GB en el caso INT2. Incluye el nodo personalizado ComfyUI-BAGEL con soporte de DynamicVRAM y kernels Triton, lo que permite ejecutar generacion texto-imagen, edicion de imagenes, comprension visual y generacion intercalada en hardware de consumo.

La relevancia actual reside en que permite desplegar un modelo multimodal de 7B con capacidades de difusion en GPUs de gama alta consumer, a costa de una degradacion medible de calidad que el autor documenta con metricas de similitud coseno, SSIM y PSNR frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT), transformer multimodal con experto de difusion |
| Parametros totales | 7B (heredados de BAGEL-7B-MoT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8), INT2 (w2a8_int8, WIP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo base BAGEL-7B-MoT emplea una arquitectura Mixture-of-Transformers en la que distintos expertos procesan modalidades diferentes: un backbone de lenguaje y un experto de difusion para la generacion de imagenes, junto con codificadores de vision para tareas de comprension. Esta variante cuantizada no reentrena el modelo, sino que aplica la tecnica ConvRot a las capas lineales del backbone, manteniendo en BF16 las partes sensibles (vision encoders, conectores, norms y embeddings) para preservar la calidad de las representaciones visuales.

Los datos de entrenamiento del modelo original no se detallan en la informacion disponible. El autor documenta que la cuantizacion INT2 esta en estado WIP (work in progress) y que la calidad de texto-imagen aun no es la definitiva, mientras que razonamiento, comprension VLM y edicion de imagen se mantienen operativos en ese nivel. Se incluyen kernels Triton y soporte de DynamicVRAM a traves del nodo ComfyUI-BAGEL.

## Capacidades

- Generacion de texto a imagen (T2I) con resolucion de 1024x1024 y 50 pasos por defecto.
- Edicion de imagenes guiada por instrucciones, con imagen de entrada en BF16.
- Comprension visual (VLM) de imagenes.
- Generacion intercalada de texto e imagen.
- Modo de razonamiento con etiquetas think para cadena de pensamiento en tareas de generacion.
- Soporte de cuantizacion INT8, INT6, INT4 e INT2 con distintos compromisos de calidad y VRAM.
- Integracion nativa con ComfyUI mediante el nodo ComfyUI-BAGEL.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes en local con ComfyUI: cargar el checkpoint INT8 o INT6 en `ComfyUI/models/bagel/` y usar el BAGEL Model Loader para producir imagenes de 1024x1024 con calidad cercana al BF16 (coseno 0,99687 en INT8) en GPUs de 17-18 GB de VRAM.
- Edicion de imagenes por instrucciones en flujos creativos: el checkpoint INT4 mantiene un coseno de 0,99254 y PSNR de 28,92 dB en la tarea de edicion de cabana invernal, suficiente para retoques iterativos con menor huella de memoria (11,47 GB en pico).
- Prototipado de pipelines any-to-any en investigacion: permite experimentar con generacion intercalada y comprension visual sin necesidad de un A100, usando una RTX PRO 6000 o GPUs consumer con 12-18 GB.
- Despliegue en estaciones de trabajo con VRAM limitada: el checkpoint INT2 (7,20 GB) permite ejecutar razonamiento, comprension y edicion en GPUs de 8-10 GB, aunque la calidad T2I es inferior y esta marcada como WIP.
- Automatizacion de generacion de assets visuales: integrado en ComfyUI, se puede encadenar con otros nodos para producir variaciones de imagen a partir de prompts, con tiempos de 26-36 s por imagen segun el nivel de cuantizacion.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye metricas JSON por nivel (BF16, INT8, INT6, INT4, INT2), util para estudiar el impacto de ConvRot en modelos multimodales con experto de difusion.
- Comprension de imagenes en asistentes visuales: la tarea `understand_cabin` se resuelve en 1,13-1,96 s segun el nivel, lo que permite usar el modelo como componente de analisis de imagen en tiempo casi interactivo.

## Benchmarks y rendimiento

Metricas medidas en RTX PRO 6000 Blackwell 96 GB, 1024x1024, frente a BF16 sin cuantizar:

| Nivel | VRAM pico (T2I / Edit) | t2i_cabin_s42 (tiempo / cos / SSIM / PSNR) | t2i_watch_s1337 (tiempo / cos / SSIM / PSNR) | t2i_think_s42 (tiempo / cos / SSIM / PSNR) | edit_cabin_winter_s42 (tiempo / cos / SSIM / PSNR) | understand_cabin |
|---|---|---|---|---|---|---|
| BF16 baseline | 30,30 / 31,32 GB | 36,60 s / ref | 31,58 s / ref | 34,72 s / ref | 40,48 s / ref | 1,59 s |
| INT8 ConvRot | 17,17 / 18,19 GB | 28,53 s / 0,99687 / 0,96509 / 32,21 dB | 25,96 s / 0,99041 / 0,95838 / 26,71 dB | 29,93 s / 0,86022 / 0,65112 / 15,18 dB | 33,97 s / 0,99611 / 0,95728 / 32,38 dB | 1,96 s |
| INT6 ConvRot | 14,74 / 15,76 GB | 29,35 s / 0,99627 / 0,96011 / 31,38 dB | 27,20 s / 0,97862 / 0,91515 / 23,32 dB | 30,86 s / 0,94435 / 0,80724 / 19,53 dB | 35,56 s / 0,99584 / 0,95983 / 32,46 dB | 1,73 s |
| INT4 ConvRot | 11,47 / 12,48 GB | 28,71 s / 0,98822 / 0,92394 / 28,02 dB | 26,78 s / 0,95403 / 0,84440 / 20,30 dB | 35,53 s / 0,71399 / 0,56152 / 12,12 dB | 35,08 s / 0,99254 / 0,94893 / 28,92 dB | 1,71 s |
| INT2 ConvRot (WIP) | 8,24 / 9,25 GB | 29,42 s / 0,39500 / 0,29581 / 9,32 dB | 27,69 s / 0,58873 / 0,31820 / 9,96 dB | 34,71 s / 0,37770 / 0,39292 / 7,95 dB | 36,00 s / 0,89627 / 0,66833 / 16,95 dB | 1,13 s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (T2I / edicion): INT8 17,17 / 18,19 GB; INT6 14,74 / 15,76 GB; INT4 11,47 / 12,48 GB; INT2 8,24 / 9,25 GB. BF16 de referencia: 30,30 / 31,32 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB para todas las variantes con margen; A100 40/80 GB y H100 para INT8 en adelante.
- Cabe en GPU consumer: INT6 e INT4 en RTX 4090 (24 GB) y RTX 3090 (24 GB); INT2 en GPUs de 10-12 GB con margen ajustado. INT8 requiere al menos 18 GB libres, por lo que encaja en 4090/3090 con gestion de memoria cuidadosa.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo ComfyUI-BAGEL, `comfy-kitchen` y kernels Triton. Requiere GPU CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 25,96-36,00 s por imagen de 1024x1024 a 50 pasos segun nivel; comprension visual en 1,13-1,96 s. El throughput no se especifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Capacidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-ConvRot (este) | 7B | no disponible | T2I, edicion, VLM, intercalado, thinking | Apache 2.0 | Hugging Face, ComfyUI |
| ByteDance-Seed/BAGEL-7B-MoT (base) | 7B | no disponible | T2I, edicion, VLM, intercalado | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-Turbo | 7B | no disponible | T2I, edicion, VLM en 8 pasos BF16 | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot | 7B | no disponible | T2I, edicion, VLM en 8 pasos, INT8/INT6/INT4 | Apache 2.0 | Hugging Face |

Las diferencias principales entre estas variantes son el nivel de cuantizacion, el numero de pasos de muestreo (50 frente a 8 en Turbo) y el peso del checkpoint. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La variante INT2 esta marcada como WIP: la calidad de texto a imagen es claramente inferior (coseno 0,39500-0,58873 en T2I) y no debe usarse en produccion para generacion desde prompt.
- El modo de razonamiento con etiquetas think degrada notablemente en INT4 (coseno 0,71399, PSNR 12,12 dB) y en INT2; para tareas con cadena de pensamiento conviene INT8 o INT6.
- La cuantizacion afecta de forma distinta a cada tarea: la edicion de imagen es mas robusta que el T2I puro en niveles bajos.
- Riesgo de alucinacion y sesgos del modelo base no documentados en la informacion disponible.
- Idiomas soportados no especificados; no se garantiza cobertura multilingue.
- Requiere ComfyUI >= v0.45.0, GPU CUDA, `comfy-kitchen` y kernels Triton; no hay soporte documentado para otros runtimes.
- El VAE oficial de FLUX (`ae.safetensors`) debe descargarse por separado.
- Licencia Apache 2.0 permite uso comercial, pero se debe consultar el archivo NOTICE para la atribucion completa al modelo upstream.
- El repositorio ocupa 47,6 GB por incluir todos los niveles de cuantizacion; la descarga selectiva de un solo archivo es posible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Modelo base: https://huggingface.co/ByteDance-Seed/BAGEL-7B-MoT
- Variante Turbo BF16: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- Variante Turbo cuantizada: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Nodo ComfyUI incluido en el repo: `ComfyUI-BAGEL/` (ruta relativa dentro del repositorio)
- Metricas por nivel: `metrics/bagel_bf16.json`, `metrics/bagel_int8.json`, `metrics/bagel_int6.json`, `metrics/bagel_int4.json`, `metrics/bagel_int2.json`
- Paper, blog o demo del modelo base: no disponibles en la informacion proporcionada.
