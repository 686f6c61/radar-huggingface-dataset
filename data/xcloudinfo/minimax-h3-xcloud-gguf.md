# xCloudinfo/MiniMax-H3-xCloud-GGUF

## Resumen

MiniMax-H3-xCloud-GGUF es la cuantización a formato GGUF del modelo de generación de vídeo y audio MiniMax H3, publicada por xCloudinfo el 24 de diciembre de 2026. MiniMax H3 genera simultáneamente fotogramas de vídeo y una pista de audio estéreo sincronizada a partir de texto, de una imagen inicial o de imágenes y audio de referencia, por lo que cubre las modalidades text-to-video, image-to-video y reference-to-video. El paquete incluye dos variantes del modelo principal —`fl2va` para texto y primer fotograma, y `ref2va` para referencias— junto con cuantizaciones del codificador de texto Qwen3-VL-32B recortado a 50 capas.

El interés de esta publicación es práctico: el modelo principal bf16 ocupa 40,2 GB y el codificador de texto 51,5 GB, lo que impide su despliegue en GPU de consumo. xCloudinfo ofrece seis niveles de cuantización (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS e IQ2_M) generados con stable-diffusion.cpp, con matrices de importancia (imatrix) para Q8_0 y niveles inferiores, de modo que un mismo nivel combinado ocupa desde 49,3 GB (Q8_0) hasta 17,6 GB (IQ2_M).

Todos los datos de memoria y velocidad publicados se midieron en una única NVIDIA RTX 6000 Ada de 48 GB; los valores para GPUs de 8 a 32 GB se obtuvieron limitando el uso de VRAM con `--max-vram`, no ejecutando el modelo en esas tarjetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video con pista de audio, destilado en pasos; codificador de texto Qwen3-VL-32B truncado a 50 capas; detalle de la arquitectura del difusor no disponible |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y el autor advierte de no inferir tamano a partir de el) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M (con imatrix en todos los niveles; los VAE no se cuantizan) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | minimax-h3-community-license-agreement (campo `license: other`) |
| Formato de pesos | GGUF (libreria gguf); VAE en safetensors (`minimax_h3_video_vae_fp16.safetensors` y `minimax_h3_audio_vae_fp32.safetensors`) |

Tamano de los ficheros por nivel (identico para `fl2va` y `ref2va`):

| Nivel | Modelo principal | Codificador de texto |
|---|---|---|
| Q8_0 | 21,41 GB | 27,92 GB |
| Q6_K | 16,56 GB | 22,02 GB |
| Q5_K_M | 14,26 GB | 19,23 GB |
| Q4_K_M | 12,09 GB | 16,61 GB |
| IQ4_XS | 10,99 GB | 14,97 GB |
| IQ2_M | 7,61 GB | 9,94 GB |

## Arquitectura y entrenamiento

MiniMax H3 es un modelo de difusion para generacion de video que produce de forma conjunta imagen y audio estereo. La version oficial podada (`pruned`) en bf16 ocupa 40,2 GB para el modelo principal y 51,5 GB para el codificador de texto, un Qwen3-VL-32B truncado a 50 capas. El autor solo cuantiza la variante podada, senalando que los pesos principales son identicos a los de la version sin podar y que la unica diferencia esta en la proyeccion adaln.

La cuantizacion se realizo con stable-diffusion.cpp (`master-1300-43c763e`) a partir del reempaquetado oficial en bf16 de Comfy-Org/MiniMax-H3. Las matrices de importancia se recogieron ejecutando el nivel Q8_0 sobre 12 videos para `fl2va` y 10 para `ref2va`, con 10 pasos cada uno, cubriendo avisos en chino e ingles, formatos horizontal, vertical y cuadrado, primer y ultimo fotograma, imagenes de referencia, audio de referencia y video de referencia, con pesos iguales por video y sin solapamiento con los avisos de prueba. En Q5_K_M y Q4_K_M se eleva a Q6_K el `mlp.fc2` de las capas primera, ultima y una de cada tres intermedias (en el codificador de texto, `down_proj` y `v_proj`). En IQ2_M, sobre base IQ2_S, los `qkv_proj` de atencion (en el codificador de texto `v_proj`) y el `fc2` de las seis primeras capas (`down_proj`) usan IQ3_S. La proyeccion de condicion y los embeddings se mantienen siempre en Q8_0 y la parte del codificador visual en bf16.

El modelo base esta destilado, por lo que el autor recomienda `--cfg-scale 1.0` fijo. Comfy-Org publica LoRA de aceleracion de 8 pasos compatibles con estos GGUF: `minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16` (se aplican 624 de 777 tensores sobre `fl2va` Q8_0 y Q4_K_M; los 153 tensores no aplicados son de adaln y el motor los omite) y `minimax_h3_ref2v_turbo_8step_v1.1_768p_comfyui_bf16` (se aplican los 624 tensores sobre `ref2va` Q8_0). No se documentan en la model card detalles de entrenamiento como numero de tokens, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto a video sincronizado con audio estereo, con control del formato y de la duracion.
- Generacion condicionada por primer fotograma (`-i first.png`) mediante la variante `fl2va`.
- Generacion con imagenes de referencia (`-r picture.png`, repetible) y audio de referencia (`--ref-audio sound.wav`), invocadas en el aviso con `<Picture 1>` y `<Audio 1>`, mediante la variante `ref2va`.
- Capacidad de especificar el ultimo fotograma y de usar video de referencia, aunque el autor indica que solo se probaron con Q8_0 durante la recogida de imatrix y sin evaluacion de calidad.
- Generacion de audio integrada en el mismo pase, no como etapa posterior.
- Avisos en chino e ingles.
- Compatibilidad con LoRA de aceleracion a 8 pasos de Comfy-Org mediante `--lora-model-dir` y `<lora:nombre:1>` en el aviso.
- Ejecucion controlada por memoria con `--max-vram` y `--params-backend disk`, que limita el uso de VRAM a costa de velocidad.
- No dispone de tool calling, function calling, modo agente ni capacidades de razonamiento multi-paso: es un modelo de generacion visual, no un LLM conversacional.

## Casos de uso

- Prototipado de generacion de clips cortos con audio: el nivel Q4_K_M permite generar videos de 864x480, 56 fotogramas (unos 2,3 segundos) y 20 pasos en 81 segundos con techo de 14 GiB de VRAM, lo que sirve para iterar ideas de guion o storyboards sin recurrir a un proveedor externo.
- Generacion de clips musicales o con ambiente sonoro: el modelo produce imagen y pista estereo en la misma inferencia, adecuado para pruebas de concepto de contenido con sonido sin sincronizar manualmente audio y video.
- Insercion de un personaje o producto concreto en un plano: la variante `ref2va` admite `-r picture.png` y referencias de audio, util para generar tomas de producto o de marca a partir de una foto existente.
- Animacion de un fotograma fijo: `fl2va` acepta `-i first.png`, de modo que un diseno o ilustracion se convierte en un plano animado de 2,3 segundos sin edicion manual.
- Generacion de piezas en formato vertical o cuadrado: la recogida de imatrix y las pruebas cubren formato horizontal, vertical y cuadrado, por lo que puede usarse para contenido de redes en 9:16 con el mismo motor.
- Despliegue local en estacion de trabajo con 24 GB de VRAM: el nivel Q6_K opera con 19,9 GiB de pico y 82 segundos por clip sin necesidad de `--max-vram`, adecuado para un estudio pequeno con una RTX 4090 o similar (no medido en esa tarjeta).
- Reduccion de pasos para iteracion rapida: con los LoRA turbo de 8 pasos y Q4_K_M se reduce el coste computacional del bucle de pruebas frente a los 20 pasos, manteniendo el uso de memoria del nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El autor solo publica comparativas de similitud estructural (SSIM) contra la salida bf16 con la misma semilla, que miden divergencia de la trayectoria de muestreo y no calidad absoluta.

Modelo principal:

| Nivel | Texto a video (5 clips) | Referencia a video (3 clips) | Observacion |
|---|---|---|---|
| Q8_0 | 0,876 | 0,909 | Normal |
| Q6_K | 0,744 | 0,899 | Normal |
| Q5_K_M | 0,732 | 0,834 | Normal |
| Q4_K_M | 0,679 | 0,800 | Normal |
| IQ4_XS | 0,683 | 0,793 | Normal |
| IQ2_M | 0,585 | 0,636 | Claramente peor |

Codificador de texto (modelo principal fijado en Q8_0, 3 clips): bf16 0,848; Q8_0 0,840; Q6_K 0,805; Q5_K_M 0,774; Q4_K_M 0,736; IQ4_XS 0,620; IQ2_M 0,688. El autor advierte de que tres clips son una muestra demasiado pequena para interpretar que IQ4_XS sea peor que IQ2_M.

Rendimiento medido en RTX 6000 Ada (48 GB), clip de 864x480, 56 fotogramas y 20 pasos, con `--params-backend disk` y el modelo en disco en RAM (no incluye lecturas de SSD):

| Nivel | Sin limite | `--max-vram 22` | `--max-vram 14` | `--max-vram 10` | `--max-vram 7` |
|---|---|---|---|---|---|
| Q8_0 | 25,3 GiB / 72 s | 22,3 GiB / 88 s | 14,5 GiB / 105 s | 10,5 GiB / 127 s | no medido |
| Q6_K | 19,9 GiB / 82 s | no aplica | 14,6 GiB / 99 s | no medido | no medido |
| Q5_K_M | 17,3 GiB / 72 s | no aplica | 14,6 GiB / 86 s | no medido | no medido |
| Q4_K_M | 14,8 GiB / 74 s | no aplica | 13,6 GiB / 81 s | 10,6 GiB / 92 s | 7,6 GiB / 99 s |
| IQ4_XS | 13,3 GiB / 68 s | no aplica | no aplica | 10,6 GiB / 82 s | 7,5 GiB / 86 s |
| IQ2_M | 9,4 GiB / 75 s | no aplica | no aplica | no aplica | 7,6 GiB / 83 s |

Con 1280x720 y 124 fotogramas (unos 5 segundos), Q4_K_M tarda 629-644 segundos y alcanza 20,4 GiB de pico; el motor redondea 720 a 736.

## Requisitos de hardware

- VRAM estimada: de 25,3 GiB (Q8_0 sin limite) a 9,4 GiB (IQ2_M sin limite) para clips de 864x480, 56 fotogramas y 20 pasos. Con `--max-vram` los niveles Q8_0 a IQ2_M se pueden forzar hasta 7,5-10,6 GiB, con el pico real superando el limite en hasta 0,7 GiB.
- GPU recomendadas: los datos se midieron en una NVIDIA RTX 6000 Ada de 48 GB. El autor propone como orientacion Q8_0 para 32 GB o mas, Q6_K para 24 GB, Q4_K_M con `--max-vram 14` para 16 GB y Q4_K_M con `--max-vram 10` para 12 GB; estas cifras se obtuvieron simulando el limite de memoria en la RTX 6000 Ada, no ejecutando en esas tarjetas.
- GPU de consumo: el nivel IQ4_XS con `--max-vram 7` ocupa 7,5 GiB y Q4_K_M con `--max-vram 7` usa 7,6 GiB a 99 segundos, lo que en teoria deja margen para tarjetas de 8 GB despues de sumar el exceso de hasta 0,7 GiB. El autor no garantiza que quepa en 8 GB.
- Opciones de despliegue: stable-diffusion.cpp (`master-1300-43c763e`) con compilacion CUDA (`-DSD_CUDA=ON`) y `sd-cli -M vid_gen`. Se necesita `ffmpeg` en la maquina para escribir el MP4. Las herramientas de ComfyUI con nodos GGUF, ROCm, Vulkan y otras GPU no se probaron.
- Latencia y throughput: 68-82 segundos por clip de 2,3 segundos en RTX 6000 Ada segun nivel; 629-644 segundos por clip de 5 segundos a 720p con Q4_K_M. El autor indica que el tamano del fichero no determina la velocidad: con VRAM suficiente, los seis niveles tardan practicamente lo mismo.
- Almacenamiento y RAM: los tres ficheros necesarios son un modelo principal, un codificador de texto del mismo nivel y dos VAE sin cuantizar, descargados de Comfy-Org/MiniMax-H3. Con `--params-backend disk` cada generacion relee los pesos del disco, por lo que recomienda SSD; sin esa opcion el uso de VRAM puede subir (Q4_K_M con `--max-vram 22` pasa de 14,8 a 17,1 GiB).

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos de generacion de video en la informacion disponible. La unica comparacion interna es entre niveles de cuantizacion del propio modelo:

| Nivel | Tamano combinado | SSIM t2v | Pico de VRAM | Uso recomendado |
|---|---|---|---|---|
| Q8_0 | 49,33 GB | 0,876 | 25,3 GiB | GPU de 32 GB o mas |
| Q6_K | 38,58 GB | 0,744 | 19,9 GiB | GPU de 24 GB |
| Q5_K_M | 33,49 GB | 0,732 | 17,3 GiB | GPU de 24 GB con margen |
| Q4_K_M | 28,70 GB | 0,679 | 14,8 GiB (13,6 con limite 14) | GPU de 16 GB |
| IQ4_XS | 25,96 GB | 0,683 | 13,3 GiB | alternativa recomendada al nivel bajo |
| IQ2_M | 17,55 GB | 0,585 | 9,4 GiB | no recomendado por perdida de detalle |

Frente al repositorio original MiniMaxAI/MiniMax-H3, esta publicacion solo cambia el formato y la precision de los pesos; el comportamiento del modelo base y su licencia se heredan. Existe tambien una publicacion hermana para plataformas AI 395 (Strix Halo) y DGX Spark: MiniMax-H3-AI395-xCloud-GGUF.

## Limitaciones y advertencias

- La evaluacion se hizo exclusivamente en una NVIDIA RTX 6000 Ada. Otras GPU, AMD ROCm, Vulkan y los nodos GGUF de ComfyUI no se probaron.
- El autor califica el conjunto de pruebas como pequeno y de clips cortos: la comparativa de calidad usa 8 videos de 2,3 segundos por nivel y solo se probo 720p de 5 segundos con Q4_K_M.
- El nivel IQ2_M del modelo principal no se recomienda: los detalles se emborronan y aparecen omisiones, como dos cometas reducidas a una o un anden sin pasajeros. Para entornos con poca memoria recomienda IQ4_XS con `--max-vram`.
- El audio solo se verifico como pista presente; no se evaluo su calidad.
- El ultimo fotograma especificado y el video de referencia solo se probaron con Q8_0 durante la recogida de imatrix y sin evaluar calidad, y no se probaron en niveles Q6_K o inferiores.
- Las cifras para GPUs de 12, 16 y 24 GB proceden de ejecuciones limitadas con `--max-vram` en una tarjeta de 48 GB; el rendimiento real en hardware mas lento sera peor.
- El pico de VRAM real puede superar el valor configurado en hasta 0,7 GiB; el autor no asegura ejecucion fiable en tarjetas de 8 GB.
- Con `--params-backend disk` cada generacion relee los pesos; sin SSD el tiempo de generacion aumenta.
- Los VAE no estan cuantizados y deben descargarse aparte desde Comfy-Org/MiniMax-H3.
- El aviso debe ir en chino o en ingles; no se documenta soporte de otros idiomas.
- La licencia es minimax-h3-community-license-agreement, no una licencia abierta estandar; es necesario revisar el texto de `LICENSE` antes de cualquier uso comercial o de redistribucion.
- Al ser un modelo de difusion destilado, `--cfg-scale` debe fijarse en 1.0; otros valores alteran la generacion.
- El autor no documenta sesgos del modelo. Como cualquier generador de video, existe riesgo de producir contenido incoherente o alucinado en detalles bajo el nivel IQ4_XS y, de forma marcada, en IQ2_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/xCloudinfo/MiniMax-H3-xCloud-GGUF
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Reempaquetado oficial en bf16, VAE y LoRA: https://huggingface.co/Comfy-Org/MiniMax-H3
- Version para AI 395 (Strix Halo) y DGX Spark: https://huggingface.co/xCloudinfo/MiniMax-H3-AI395-xCloud-GGUF
- Motor de inferencia (stable-diffusion.cpp, commit `master-1300-43c763e`): https://github.com/leejet/stable-diffusion.cpp
