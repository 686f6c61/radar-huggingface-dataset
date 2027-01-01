# SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot

## Resumen

BAGEL-7B-MoT-Turbo-ConvRot es una familia de checkpoints cuantizados en un solo archivo (`diffusion-single-file`) derivados de SUSSYEATING/BAGEL-7B-MoT-Turbo, un modelo multimodal de tipo any-to-any basado en una arquitectura Mixture-of-Transformers (MoT) de 7.000 millones de parametros y 28.000 millones de parametros activos. El modelo cubre generacion de imagenes a partir de texto, edicion de imagenes, comprension imagen-texto y razonamiento con etiquetas think.

La aportacion de esta publicacion es la cuantizacion ConvRot de las capas lineales del backbone MoT en tres niveles (INT8 tensorwise, INT6 w6a8_int8 e INT4 asym_w4a8_int8), manteniendo en BF16 los codificadores de vision, conectores, normalizaciones y embeddings. El resultado son archivos de 16,18 GB (INT8), 13,73 GB (INT6) y 10,47 GB (INT4) frente a los 29,21 GB del BF16 de referencia, lo que permite ejecutar el modelo en GPUs de 12 a 24 GB con generacion en 8 pasos Euler y CFG = 1.0.

Es relevante ahora porque habilita inferencia multimodal de calidad casi identica al BF16 en hardware de consumo: el INT6 y el INT8 igualan practicamente al modelo de referencia en PSNR/SSIM y en comprension de imagen, mientras que el INT4 reduce el uso de VRAM a 11,41-12,42 GB. La integracion se realiza mediante el nodo personalizado ComfyUI-BAGEL-ConvRot, publicado tambien en el registro oficial de nodos de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Transformers (MoT) multimodal con difusion para generacion de imagen |
| Parametros totales | 7.000.000.000 (7B) |
| Parametros activos | 28.000.000.000 (28B, equivalente reportado del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 tensorwise, INT6 w6a8_int8, INT4 asym_w4a8_int8 (ConvRot) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file, para ComfyUI) |

Tamanos de archivo y formatos por tier:

| Tier | Archivo | Tamano | Formato |
|---|---|---|---|
| INT8 ConvRot | `bagel-7b-mot-turbo-int8-convrot.safetensors` | 16,18 GB (-44,6%) | `int8_tensorwise` |
| INT6 ConvRot | `bagel-7b-mot-turbo-int6-convrot.safetensors` | 13,73 GB (-53,0%) | `w6a8_int8` |
| INT4 ConvRot | `bagel-7b-mot-turbo-int4-convrot.safetensors` | 10,47 GB (-64,2%) | `asym_w4a8_int8` |

## Arquitectura y entrenamiento

Kaliwatan de un backbone Mixture-of-Transformers multimodal que combina capacidades de comprension (image-text-to-text) y de generacion mediante difusion (text-to-image, image-to-image e image-editing). La cuantizacion ConvRot se aplica exclusivamente a las capas lineales del backbone MoT; los codificadores de vision, conectores, normalizaciones y embeddings permanecen en BF16. Los kernels CUDA de cuantizacion provienen de `comfy-kitchen` y requieren ComfyUI >= v0.45.0.

El modelo base Turbo esta disenado para generacion rapida: 8 pasos Euler (`num_timesteps=9`), CFG = 1.0 y `timestep_shift=3.0`, lo que reduce drasticamente el coste de inferencia respecto al BAGEL base de 50 pasos. Dispone de modo de razonamiento con etiquetas think: antes del proceso de denoising el modelo genera un plan de razonamiento de unas 90-140 palabras. No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto a imagen (1024x1024) en 8 pasos con CFG = 1.0.
- Edicion de imagenes a partir de instrucciones en lenguaje natural (image-editing con variaciones como cambio de hora del dia y clima).
- Traduccion imagen-a-imagen (image-to-image).
- Comprension imagen-texto: descripcion de imagenes (por ejemplo `understand_cabin`, con coincidencia palabra por palabra para INT8 e INT6).
- Razonamiento multimodal con etiquetas think para planificar la generacion.
- Pipeline any-to-any: acepta y produce modalidades mixtas texto e imagen.
- Integracion nativa con ComfyUI mediante el nodo ComfyUI-BAGEL-ConvRot y soporte de DynamicVRAM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Comportamiento de agente multi-paso: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de imagenes a 1024x1024 en equipos de consumo: con INT6 o INT4 cabe en GPUs de 16-24 GB y produce imagenes en unos 3,4-3,5 s por muestra (RTX PRO 6000 Blackwell 96 GB), lo que permite uso interactivo en escritorios de trabajo.
- Edicion de imagenes por instruccion: el modelo transforma una escena existente (por ejemplo, una cabana en hora dorada a crepusculo nevado) en 2,7-2,8 s, con PSNR de 35-38 dB respecto a la referencia BF16 en los tiers INT8 e INT6.
- Prototipado de pipelines creativos en ComfyUI: al ser un unico archivo safetensors que se carga con el nodo BAGEL-ConvRot y el VAE oficial de FLUX, permite montar flujos de generacion y edicion sin servidor adicional.
- Optimizacion de costes en despliegue self-hosted: el tier INT4 reduce el archivo a 10,47 GB y pico de VRAM a 11,41-12,42 GB, adecuado para compartir GPU con otros procesos en entornos de 12 GB.
- Analisis y descripcion automatica de imagenes: el modo de comprension (por ejemplo `understand_cabin`) permite generar descripciones textuales con coincidencia exacta respecto al BF16 en los niveles cuantizados altos.
- Generacion con planificacion explicita: el modo con etiquetas think produce un plan de 90-140 palabras antes de denoising, util para composiciones con varios objetos y posiciones controladas.
- Evaluacion comparativa de cuantizaciones: los informes JSON incluidos en `metrics/` y las comparaciones visuales `comparisons/` sirven como material de referencia para medir cualidad y rendimiento entre tiers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de conjuntos como MMLU, HumanEval o GSM8K en la informacion proporcionada. La model card si reproduce metricas internas de fidelidad de imagen frente a BF16 Turbo, medido en una RTX PRO 6000 Blackwell de 96 GB a 1024x1024 con `num_timesteps=9`, `timestep_shift=3.0` y `CFG=1.0`.

Fidelidad de imagen frente a BF16 Turbo:

| Tier | T2I Cabin (PSNR / SSIM / Cos) | T2I Watch (PSNR / SSIM / Cos) | Image Edit (PSNR / SSIM / Cos) | T2I + think (Cos / SSIM) |
|---|---|---|---|---|
| BF16 Turbo | referencia | referencia | referencia | referencia |
| INT8 ConvRot | 32,05 dB / 0,9653 / 0,9967 | 32,48 dB / 0,9858 / 0,9984 | 38,48 dB / 0,9930 / 0,9996 | 0,7653 / 0,6405 |
| INT6 ConvRot | 32,22 dB / 0,9677 / 0,9974 | 30,98 dB / 0,9806 / 0,9974 | 35,62 dB / 0,9912 / 0,9990 | 0,7056 / 0,6016 |
| INT4 ConvRot | 23,53 dB / 0,8389 / 0,9708 | 25,89 dB / 0,9486 / 0,9892 | 28,18 dB / 0,9728 / 0,9943 | 0,8012 / 0,6741 |

Velocidad, VRAM y comprension:

| Tier | Carga | T2I Watch | Image Edit | VRAM pico (T2I / Edit) | Comprension (`understand_cabin`) |
|---|---|---|---|---|---|
| BF16 Turbo | 16,38 s | 3,98 s | 3,09 s | 30,25 / 31,26 GB | 1,53 s, referencia |
| INT8 ConvRot | 9,41 s | 3,35 s | 2,69 s | 17,12 / 18,13 GB | 1,74 s, coincidencia palabra a palabra |
| INT6 ConvRot | 8,22 s | 3,50 s | 2,80 s | 14,69 / 15,70 GB | 1,63 s, coincidencia palabra a palabra |
| INT4 ConvRot | 6,51 s | 3,47 s | 2,76 s | 11,41 / 12,42 GB | 1,86 s, descripcion precisa |

## Requisitos de hardware

- VRAM estimada en inferencia: 17,12-18,13 GB para INT8, 14,69-15,70 GB para INT6 y 11,41-12,42 GB para INT4 (pico en T2I y edicion respectivamente, medido en RTX PRO 6000 Blackwell).
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB para medidas de referencia; para uso practico, GPUs de 16-24 GB (por ejemplo RTX 4090 de 24 GB o RTX 4080 de 16 GB) cubren los tiers INT6 e INT8; GPUs de 12 GB cubren justo el tier INT4.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB (INT4), 16 GB (INT6) y 24 GB (INT8 o INT6 con margen).
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo ComfyUI-BAGEL-ConvRot y kernels CUDA `comfy-kitchen`, con soporte de DynamicVRAM. No se documentan otros motores como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: tiempo de carga de 6,51 s (INT4) a 9,41 s (INT8); 3,35-3,50 s por generacion T2I y 2,69-2,80 s por edicion en RTX PRO 6000 Blackwell; 1,63-1,86 s para comprension. No se aporta medicion de throughput en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAGEL-7B-MoT-Turbo-ConvRot (este) | 7B (equivalente 28B) | no disponible | Fidelidad frente a BF16: PSNR 32-38 dB (INT8/INT6); VRAM pico 11,41-18,13 GB | Apache 2.0 | Hugging Face, Repo 40,4 GB, 219 descargas |
| SUSSYEATING/BAGEL-7B-MoT-Turbo (BF16) | 7B (equivalente 28B) | no disponible | Referencia; VRAM pico 30,25-31,26 GB | Apache 2.0 | Hugging Face |
| SUSSYEATING/BAGEL-7B-MoT-ConvRot (Base BAGEL cuantizado, 50 pasos) | 7B (equivalente 28B) | no disponible | Cuantizado sobre BAGEL Base, no sobre Turbo | Apache 2.0 | Hugging Face |

No se dispone de datos en la informacion proporcionada sobre modelos de la competencia comparables en arquitectura y tareas, por lo que no se ofrecen cifras adicionales.

## Limitaciones y advertencias

- El tier INT4 degrada claramente la fidelidad frente a BF16 en T2I: PSNR de 23,53 dB en la cabana alpina y 25,89 dB en el reloj, frente a 32 dB en INT8 e INT6. Es el tier a evitar si la calidad fotografica es critica.
- En modo con etiquetas think, pequenas variaciones de redaccion en el plan de razonamiento alteran la posicion de los objetos; la semantica de la escena y la nitidez se mantienen, pero el layout puede variar entre ejecuciones.
- La cuantizacion solo cubre las capas lineales del backbone; codificadores de vision, conectores, normalizaciones y embeddings siguen en BF16, por lo que el ahorro de VRAM tiene techo.
- Requiere ComfyUI >= v0.45.0, el nodo personalizado ComfyUI-BAGEL-ConvRot, kernels `comfy-kitchen` y el VAE oficial de FLUX (`ae.safetensors`). Sin esas dependencias no se carga.
- El repo acusa un tamano de 40,4 GB porque incluye los tres tiers, imagenes comparativas, metricas y el VAE; los archivos individuales pesan entre 10,47 y 16,18 GB.
- No se dispone de informacion sobre sesgos, cobertura idiomatica, riesgos de alucinacion en la comprension de imagen ni evaluaciones fuera de los casos publicados.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los archivos de atribucion y revisar los terminos del modelo base y del VAE de FLUX antes de redistribuir.
- Las metricas son internas, con un solo tama�o de salida (1024x1024) y seeds fijas (42, 1337, 102); no sustituyen a una evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo-ConvRot
- Modelo base BF16 Turbo: https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-Turbo
- BAGEL Base cuantizado (50 pasos): https://huggingface.co/SUSSYEATING/BAGEL-7B-MoT-ConvRot
- Nodo ComfyUI: https://github.com/SUSSYEATING/ComfyUI-BAGEL-ConvRot
- Registro de nodos de ComfyUI: https://registry.comfy.org/nodes/comfyui-bagel-convrot
- Comparaciones visuales: `./comparisons/t2i_cabin_s42_4way.png`, `./comparisons/t2i_watch_s1337_4way.png`, `./comparisons/t2i_think_s42_4way.png`, `./comparisons/edit_cabin_winter_s102_4way.png` (rutas relativas del repositorio)
- Informes de metricas: `./metrics/bagel_turbo_bf16.json`, `./metrics/bagel_turbo_int8.json`, `./metrics/bagel_turbo_int6.json`, `./metrics/bagel_turbo_int4.json`
