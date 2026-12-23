# SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot

## Resumen

BAGEL-7B-MoT-Turbo-ConvRot es una coleccion de checkpoints cuantizados en un solo archivo (INT8, INT6 y INT4) del modelo multimodal BAGEL-7B-MoT-Turbo, publicados por el usuario SUSSYEATING para su uso en ComfyUI. El modelo base es un Mixture-of-Transformers (MoT) de 7.000 millones de parametros que combina generacion de imagen a partir de texto, edicion de imagen y comprension imagen-texto (pipeline any-to-any), y que ha sido destilado para generar en 8 pasos de Euler con CFG = 1.0.

La variante ConvRot aplica cuantizacion de rotacion por convolucion a las capas lineales del backbone MoT, manteniendo los codificadores de vision, conectores, normalizaciones y embeddings en BF16. El resultado son ficheros de 10,47 GB (INT4), 13,73 GB (INT6) y 16,18 GB (INT8), frente a los 29,21 GB del BF16 original, lo que permite ejecutar el modelo completo en GPU de 12 a 24 GB de VRAM.

Es relevante ahora porque reduce el umbral de hardware para un modelo any-to-any de 7B con modo de razonamiento, y porque el repositorio incluye el nodo personalizado ComfyUI-BAGEL y soporte de DynamicVRAM, de modo que el flujo de trabajo queda autocontenido. La licencia declarada es Apache 2.0 y el repositorio ocupa 40,4 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) con codificadores de vision; backbone cuantizado con ConvRot |
| Parametros totales | 7B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors de archivo unico (`diffusion-single-file`) para ComfyUI |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Transformers de 7B que unifica generacion y comprension de imagen en un mismo backbone, con codificadores de vision, conectores, normalizaciones y embeddings que en esta version cuantizada permanecen en BF16. La cuantizacion ConvRot se aplica exclusivamente a las capas lineales del backbone MoT, con tres niveles de precision: INT8 tensorwise (reduccion del 44,6 % frente a los 29,21 GB del BF16), INT6 w6a8_int8 (reduccion del 53,0 %) e INT4 asym_w4a8_int8 (reduccion del 64,2 %).

La variante Turbo del modelo base esta ajustada para muestreo rapido: 8 pasos de Euler (`num_timesteps=9`), `timestep_shift=3.0`, `cfg_text_scale=1.0`, `cfg_img_scale=1.0` y `cfg_interval=0.0`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Los pesos se cargan mediante el nodo `ComfyUI-BAGEL` con kernels CUDA de `comfy-kitchen`, requiriendo ComfyUI >= v0.45.0 y un VAE FLUX (`ae.safetensors`).

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en resolucion 1024x1024 con 8 pasos de difusion.
- Edicion de imagen (image-to-image) guiada por instrucciones en lenguaje natural.
- Comprension imagen-texto (image-text-to-text) con descripciones precisas: en la evaluacion del autor, INT8 e INT6 reproducen literalmente la salida del BF16 y INT4 produce una descripcion precisa.
- Modo de razonamiento con etiquetas think: el modelo redacta un plan de entre 90 y 140 palabras antes de iniciar el denoising.
- Flujo any-to-any, combinando entrada y salida de texto e imagen en un mismo pipeline.
- Integracion nativa con ComfyUI mediante nodo personalizado y DynamicVRAM.
- No se documenta soporte de tool calling, function calling ni capacidades de audio.

## Casos de uso

- Generacion de ilustraciones en produccion con ComfyUI: el checkpoint INT6 o INT8 permite obtener imagenes 1024x1024 en 3,35-3,50 s con un pico de 14,69-17,12 GB de VRAM, adecuado para granjas de render en GPU de 16-24 GB.
- Edicion de imagen por instrucciones en flujos creativos: la modalidad image edit funciona en 2,69-2,80 s con CFG = 1.0, lo que simplifica los grafos de ComfyUI al eliminar el guidance negativo.
- Prototipado en GPU de consumo: el checkpoint INT4 (10,47 GB, pico de 11,41-12,42 GB) cabe en tarjetas de 12 GB y permite iterar sobre prompts sin acceso a hardware de datacenter.
- Comprension y etiquetado de imagenes: la modalidad image-text-to-text responde en 1,63-1,86 s y sirve para generar descripciones o metadatos de un catalogo de imagenes.
- Razonamiento visual previo al render: el modo con etiquetas think genera un plan textual de 90-140 palabras que mejora la coherencia de escenas complejas antes del denoising.
- Despliegue en estaciones de trabajo con VRAM limitada: la carga del checkpoint INT4 tarda 6,51 s frente a 16,38 s del BF16, reduciendo el tiempo de arranque en entornos con reinicios frecuentes.
- Evaluacion comparativa de cuantizaciones: los informes JSON incluidos (`metrics/bagel_turbo_int8.json`, `int6`, `int4`, `bf16`) permiten reproducir la comparacion PSNR/SSIM frente al BF16 en un hardware de referencia.

## Benchmarks y rendimiento

Evaluacion del autor en RTX PRO 6000 Blackwell de 96 GB, 1024x1024, `num_timesteps=9`, `timestep_shift=3.0`, `CFG=1.0`, tomando BF16 Turbo como referencia:

| Tier | T2I Cabin (PSNR / SSIM / Cos) | T2I Watch (PSNR / SSIM / Cos) | Image Edit (PSNR / SSIM / Cos) | T2I + think (Cos / SSIM) |
|---|---|---|---|---|
| BF16 Turbo | referencia | referencia | referencia | referencia |
| INT8 ConvRot | 32,05 dB / 0,9653 / 0,9967 | 32,48 dB / 0,9858 / 0,9984 | 38,48 dB / 0,9930 / 0,9996 | 0,7653 / 0,6405 |
| INT6 ConvRot | 32,22 dB / 0,9677 / 0,9974 | 30,98 dB / 0,9806 / 0,9974 | 35,62 dB / 0,9912 / 0,9990 | 0,7056 / 0,6016 |
| INT4 ConvRot | 23,53 dB / 0,8389 / 0,9708 | 25,89 dB / 0,9486 / 0,9892 | 28,18 dB / 0,9728 / 0,9943 | 0,8012 / 0,6741 |

| Tier | Tiempo de carga | T2I Watch | Image Edit | VRAM pico (T2I / Edit) | Comprension (`understand_cabin`) |
|---|---|---|---|---|---|
| BF16 Turbo | 16,38 s | 3,98 s | 3,09 s | 30,25 / 31,26 GB | 1,53 s (referencia) |
| INT8 ConvRot | 9,41 s | 3,35 s | 2,69 s | 17,12 / 18,13 GB | 1,74 s (coincidencia literal) |
| INT6 ConvRot | 8,22 s | 3,50 s | 2,80 s | 14,69 / 15,70 GB | 1,63 s (coincidencia literal) |
| INT4 ConvRot | 6,51 s | 3,47 s | 2,76 s | 11,41 / 12,42 GB | 1,86 s (descripcion precisa) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las metricas anteriores miden fidelidad frente al BF16 y latencia, no calidad absoluta.

## Requisitos de hardware

- VRAM estimada: 11,41-12,42 GB (INT4), 14,69-15,70 GB (INT6), 17,12-18,13 GB (INT8) de pico en generacion y edicion a 1024x1024; el BF16 necesita 30,25-31,26 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB es el hardware de referencia del autor; cualquier GPU con 16-24 GB (RTX 4090, RTX 4080, A5000) ejecuta INT8 e INT6; tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070) quedan limitadas al checkpoint INT4.
- Cabe en GPU de consumo con INT4 (12 GB) e INT6 (16 GB); INT8 requiere al menos 18-20 GB para evitar desbordamientos.
- Despliegue: nodo personalizado `ComfyUI-BAGEL` con ComfyUI >= v0.45.0, kernels CUDA de `comfy-kitchen` y VAE FLUX (`ae.safetensors`). No se documentan rutas de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput medidos en la GPU de referencia: 3,35-3,50 s por imagen T2I, 2,69-2,80 s por edicion y 1,63-1,86 s por consulta de comprension; tiempos de carga de 6,51-9,41 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-Turbo-ConvRot (INT4/INT6/INT8) | 7B | no disponible | 10,47-16,18 GB de peso; PSNR 23,53-38,48 dB frente al BF16 | Apache 2.0 | Hugging Face, ComfyUI |
| BAGEL-7B-MoT-Turbo (BF16) | 7B | no disponible | 29,21 GB de peso; referencia de calidad y 30,25 GB de VRAM pico | Apache 2.0 | Hugging Face |
| BAGEL-7B-MoT-ConvRot (Base, 50 pasos) | 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El checkpoint INT4 degrada la fidelidad de forma apreciable: PSNR de 23,53 dB frente a 32,05 dB del INT8 en la escena Alpine Cabin, con SSIM de 0,8389.
- En modo con etiquetas think, pequenos cambios de redaccion del plan de razonamiento alteran la colocacion de objetos, aunque la escena mantenga su significado.
- El modelo solo se ha evaluado con 8 pasos de Euler y CFG = 1.0; no hay datos sobre otros regimenes de muestreo.
- No se informa de sesgos conocidos ni de la composicion del dataset de entrenamiento, por lo que no puede evaluarse el sesgo de los datos.
- No se documentan los idiomas soportados; la interfaz es en ingles y no hay evidencia de soporte multilingue.
- La licencia Apache 2.0 se declara en el repositorio, pero el autor remite a la atribucion del modelo base (ByteDance, segun el texto truncado de la model card); conviene verificar las condiciones de la licencia original antes de uso comercial.
- El repositorio depende de ComfyUI >= v0.45.0 y de los kernels CUDA de `comfy-kitchen`; no hay soporte documentado para entornos sin CUDA.
- El modelo tiene 181 descargas y 0 likes en el momento de la consulta: es una publicacion de terceros sin validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Modelo base BF16: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- BAGEL Base cuantizado (50 pasos): https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Nodo personalizado incluido en el repositorio: `./ComfyUI-BAGEL/`
- Informes de metricas: `./metrics/bagel_turbo_bf16.json`, `./metrics/bagel_turbo_int8.json`, `./metrics/bagel_turbo_int6.json`, `./metrics/bagel_turbo_int4.json`
- Comparativas visuales: `./comparisons/t2i_cabin_s42_4way.png`, `./comparisons/t2i_watch_s1337_4way.png`, `./comparisons/t2i_think_s42_4way.png`, `./comparisons/edit_cabin_winter_s102_4way.png`
