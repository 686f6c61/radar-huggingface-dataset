# sfumato-ai/MiniMax-H3-Singularity

## Resumen

MiniMax-H3-Singularity es un paquete de pesos cuantizados en INT4 (`W4A8`) y NVFP4 (Blackwell) generados por Sfumato a partir del fine-tune comunitario `WarmBloodAban/Minimax-h3_Singularity` v1.3, una variante Ref2VA (referencia a vídeo con audio) del modelo base `MiniMaxAI/MiniMax-H3`. No es un modelo entrenado desde cero: es una cuantizacion calibrada de un checkpoint de difusion para generacion de video y audio a partir de imagenes y videos de referencia.

El problema que resuelve es la huella de memoria: el checkpoint original en precision alta es inviable en GPU de consumo, y estas variantes reducen el repo a 24,6 GB con ficheros de 11,77 GB (W4A8) y 12,83 GB (NVFP4), permitiendo inferencia en una RTX 4090 con un pico de 17,02 GiB de VRAM. La relevancia tecnica esta en la calibracion nativa con Hessians de audio y video capturados sobre 64 clips (5,13 M de tokens de video y 122,6 k de audio por capa en las 200 capas lineales del DiT), que segun el autor reduce la deriva de sonoridad de `+4,98 dB` a `+0,64 dB` frente a la cuantizacion INT4 anterior.

El modelo se distribuye bajo `minimax-h3-community-license` y esta pensado para ejecutarse con la herramienta `tela` de Sfumato, no como un LLM de texto: su pipeline es `image-to-video`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) para generacion conjunta de video y audio; 200 capas lineales en el DiT segun la calibracion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 INT4 (fichero de 11,77 GB) y NVFP4 Blackwell `sm_120`/`sm_121` (fichero de 12,83 GB); checkpoint de origen en INT8 |
| Idiomas soportados | no disponible |
| Licencia | `minimax-h3-community-license` (etiqueta `license: other`) |
| Formato de pesos | safetensors (cuantizacion nativa en C++ dentro de `tela`) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un modelo de difusion con backbone transformer (DiT) que genera video y audio de forma conjunta; la variante Singularity es un fine-tune Ref2VA orientado a tareas de referencia a video con audio, donde se aportan imagenes y videos de guia para sustituir o guiar contenido. Sfumato no entrena: cuantiza el checkpoint `Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8.safetensors` mediante captura de Hessians nativos de audio y video sobre el dataset `sfumato-ai/tela-calibration-suite` v2 (64 clips), con condicionamiento de rango completo en las 200 capas lineales del DiT.

La innovacion tecnica es la calibracion conjunta audio-video con un parametro `--av-lambda` que pondera el coste de cuantizacion entre ambas modalidades (`0,25` para W4A8, `0,35` para NVFP4), junto con `K=0` y un esquema `hessian_nvfp4_schur_r32_v2` para la variante NVFP4. Se soporta ademas cuantizacion del decodificador VAE de video a INT8 (`--quant vae-video-dec=int8`) y el uso de LoRAs de rama como `pika_h3_flex_ref2va_v1_bf16.safetensors`. No se indican datos de entrenamiento, numero de tokens de preentrenamiento ni si hubo RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de video condicionada por imagen de referencia y por video de guia (pipeline `image-to-video`, tarea Ref2VA).
- Generacion conjunta de audio y video, con modo de audio forzado (`--audio forced`) para conservar la pista original.
- Reemplazo de sujetos entre videos e imagenes mediante prompts en lenguaje natural (por ejemplo, "Replace the person in <Video 1> with the woman from <Picture 1>").
- Control de resolucion y duracion: tamanos `544x960`, `960x544`, `736x736` y `736x1312`; numero de frames configurable (`141`, `158`, `175`).
- Muestreo con `knots` configurables (`1.0,0.8,0.333333,0.0`) y pasos de difusion reducidos (6 pasos con LoRA de rama Pika).
- Compatibilidad con LoRAs de rama y con cuantizacion selectiva por componente (`dit`, `text`, `vae-video-dec`).
- Capacidades de tool calling, agentes, razonamiento o multilingues: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Reemplazo de personajes en video: usar el modelo con una imagen de referencia y un video de guia para sustituir un sujeto manteniendo la pista de audio forzada, gracias al modo `--audio forced` y a la calibracion conjunta audio-video.
- Edicion de video con audio generado: generar clips cortos de 3 a 5 segundos con audio sintetizado a partir de un prompt y una referencia visual, con la fidelidad de envolvente de audio medida en `Env r = 0,940` en el probe `Cara` de 5 segundos.
- Prototipado de anuncios y piezas cortas: renderizar variantes de un plano a 736x1312 en una RTX 4090 con 17,02 GiB de pico, suficiente para produccion de clips en un puesto de trabajo con GPU de consumo.
- Postproduccion en estudios pequenos: sustituir actores o dobles en planos rodados usando un video de guia y una hoja de referencia (`--ref sheet.png:0.92mp`), sin necesidad de infraestructura de centro de datos.
- Iteracion de guiones visuales: usar `--knots` y LoRAs de rama para explorar estilos o movimientos de camara con 6 pasos de difusion, reduciendo el coste por iteracion.
- Despliegue local en Blackwell: en GPUs `sm_120`/`sm_121` usar la variante NVFP4 con `--quant dit=nvfp4` o `nvfp4a8` para obtener el formato nativo de tensor cores FP4.
- Reproduccion de la cuantizacion en un pipeline propio: reutilizar el bucle de captura de Hessians y los comandos `tela quantize` sobre el checkpoint INT8 para generar variantes con otros valores de `--av-lambda`.

## Benchmarks y rendimiento

Resultados publicados por el autor comparando la cuantizacion W4A8 v2 (calibracion nativa de 64 clips, `K=0, λ=0,25`) frente al oraculo INT8 y a la cuantizacion INT4 v1, medidos en RTX 4090 a `736×1312` con LoRA de rama Pika de 6 pasos:

| Probe | Variante | Audio ΔdBFS | Centroid Δ | MR-STFT L1 ↓ | Env r ↑ | Video PSNR ↑ | Video SSIM ↑ |
|---|---|---:|---:|---:|---:|---:|---:|
| `Cara` 3s · gen audio | Old v1 INT4 | +4,98 dB | +2,66 % | 0,668 | 0,641 | 19,74 dB | 0,781 |
| `Cara` 3s · gen audio | Native 64-clip v2 | +0,64 dB | -0,98 % | 0,342 | 0,929 | 22,56 dB | 0,809 |
| `Cara` 5s · gen audio | Old v1 INT4 | +1,33 dB | +15,04 % | 1,160 | 0,363 | 16,86 dB | 0,749 |
| `Cara` 5s · gen audio | Native 64-clip v2 | +0,72 dB | +4,51 % | 0,473 | 0,940 | 21,43 dB | 0,816 |
| `2 · crush` 3s · forced | Old v1 INT4 | 0,00 dB | 0,00 % | 0,000 | 1,000 | 21,72 dB | 0,849 |
| `2 · crush` 3s · forced | Native 64-clip v2 | 0,00 dB | 0,00 % | 0,000 | 1,000 | 19,92 dB | 0,821 |
| `2 · crush` 3s · gen audio | Old v1 INT4 | +0,99 dB | -4,35 % | 1,157 | 0,175 | 17,67 dB | 0,776 |
| `2 · crush` 3s · gen audio | Native 64-clip v2 | +0,09 dB | +5,55 % | 0,653 | 0,932 | 18,08 dB | 0,785 |

Resumen de mejoras declaradas: deriva de sonoridad de `+4,98 dB` a `+0,64 dB`, correlacion de envolvente conversacional de `0,363` a `0,940` y mejora de PSNR de video de `+4,57 dB` en el clip `Cara` de 5 segundos. No hay benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,02 GiB de pico en RTX 4090 con el checkpoint W4A8 de 11,77 GB, VAE de video en INT8 y LoRA de rama a 6 pasos.
- GPU recomendadas: RTX 4090 (escenario medido), GPUs Blackwell `sm_120` y `sm_121` para la variante NVFP4; el autor menciona "RTX 30/40/Blackwell" para el render con W4A8.
- Cabe en GPU de consumo: si, en RTX 4090 con 24 GB; no se especifica comportamiento en GPUs de 16 GB o menos.
- Opciones de despliegue: la herramienta `tela` (repositorio `github.com/sfumato-ai/tela`), con soporte de cuantizacion INT8, W4A8, NVFP4 y NVFP4A8. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; solo se indica el numero de pasos (6 con LoRA de rama Pika) y los tamanos de salida.

## Comparativa con modelos similares

| Modelo | Precision | Tamano del checkpoint | Contexto / resolucion | Licencia | Notas |
|---|---|---|---|---|---|
| sfumato-ai/MiniMax-H3-Singularity (W4A8) | INT4 W4A8 | 11,77 GB | 736x1312, 141-175 frames | minimax-h3-community-license | Calibracion nativa 64 clips, `λ=0,25` |
| sfumato-ai/MiniMax-H3-Singularity (NVFP4) | NVFP4 | 12,83 GB | 736x1312, 141-175 frames | minimax-h3-community-license | Solo Blackwell `sm_120`/`sm_121`, `λ=0,35` |
| sfumato-ai/MiniMax-H3-INT4 | INT4 | no disponible | no disponible | minimax-h3-community-license | Variante para el base oficial `MiniMaxAI/MiniMax-H3` |
| sfumato-ai/MiniMax-H3-NVFP4 | NVFP4 | no disponible | no disponible | minimax-h3-community-license | Variante NVFP4 para el base oficial |
| WarmBloodAban/Minimax-h3_Singularity | BF16/INT8 (origen) | no disponible | no disponible | no disponible | Fine-tune comunitario Ref2VA v1.3 del que derivan estos pesos |

No se dispone de comparativas con modelos de generacion de video de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license` es de tipo comunitario y puede imponer restricciones al uso comercial; hay que revisar el fichero `LICENSE` antes de desplegar en produccion.
- Es una cuantizacion: la calidad queda por debajo del checkpoint INT8 de referencia, con perdidas medibles en PSNR, SSIM y envolvente de audio; en el probe `2 · crush` con audio forzado el PSNR baja de 21,72 dB a 19,92 dB.
- La variante NVFP4 solo funciona en GPUs Blackwell `sm_120`/`sm_121`; en arquitecturas anteriores hay que usar W4A8.
- El modelo depende de la herramienta `tela` y de un formato de cuantizacion propio; no es directamente cargable en otros runners de difusion sin conversion.
- Requiere ficheros auxiliares adicionales, como las escalas de activacion `h3-singularity-v1.3-act-scales.safetensors` (3,2 GB, tamano parcial en la informacion disponible).
- El proceso de calibracion exige capturar Hessians sobre 64 clips, lo que implica un coste de computo considerable para reproducir la cuantizacion.
- No hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del contenido generado.
- El numero de descargas (27) y de likes (0) indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-Singularity
- Modelo base oficial: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Fine-tune comunitario de origen: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- Variante INT4 del base oficial: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Variante NVFP4 del base oficial: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Dataset de calibracion: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
- Repositorio de la herramienta `tela`: https://github.com/sfumato-ai/tela
