# OrientLuna/MiniMini-H3-Realita-4-bit

## Resumen

MiniMini-H3-Realita-4-bit es una cuantizacion no oficial en 4 bits puros del modelo SenseNova-Realita-V1.0 (variante FL2VA, generacion de video y audio a partir de texto) realizada por el usuario OrientLuna. El checkpoint de partida es la version podada INT8-ConvRot publicada por Comfy-Org (20,97 GB / 19,53 GiB), que a su vez deriva de los pesos originales de sensenova y de la familia MiniMax-H3. La cuantizacion comprime ese checkpoint en un unico archivo de 11,68 GiB (12.540.906.028 bytes), pensado para ejecutarse en GPUs NVIDIA RTX 30, 40 y 50 series y en DGX Spark.

El objetivo es hacer viable la inferencia de un modelo de difusion de video con audio integrado en tarjetas de consumo de 16 GB de VRAM. Segun la model card, el checkpoint se carga directamente en ComfyUI estandar sin nodos personalizados, usando el layout `AsymW4A8Int8Layout`, y mantiene sin cambios los pesos y la semantica del modelo original. La relevancia practica esta en que permite ejecutar un DiT de gran tamano con 44 de 50 bloques residentes en GPU en una RTX 5060 Ti de 16 GB, con un tiempo de denoising de 153,51 s para un clip de 832 x 480, 124 frames y 20 pasos.

No es un modelo de lenguaje, sino un modelo generativo multimodal de video y audio condicionado por texto, por lo que las capacidades descritas en esta ficha corresponden a generacion audiovisual y no a razonamiento, codigo o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) sobre la familia MiniMax-H3, variante FL2VA con atencion `comfy_kitchen_int8` en 52 capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 puro (4 bits en pesos, 8 bits en activaciones), receta LDLQ en base ConvRot; 200 capas `asym_w4a8_int8` |
| Idiomas soportados | no disponibles |
| Licencia | MiniMax H3 Community License Agreement (licencia `other`) |
| Formato de pesos | safetensors (`minimini-h3-realita-w4a8-ldlq.safetensors`) |

Datos adicionales del repositorio: tamano total del repo 39,3 GB; tamano del checkpoint 11,68 GiB; fecha de creacion 2026-12-20.

## Arquitectura y entrenamiento

El modelo base es SenseNova-Realita-V1.0 en su variante FL2VA, un modelo de difusion con backbone transformer (DiT) que genera video y audio de forma conjunta condicionado por texto. La model card indica que el checkpoint cuantizado conserva la configuracion de atencion `comfy_kitchen_int8` en 52 capas del checkpoint prunado de Comfy-Org, que OrbitX2V respeta para mantener el encuadre y la calidad. El pipeline completo requiere un text encoder Qwen3-VL de 32B (en formato NVFP4 AWQ), un VAE de video en fp16 y un VAE de audio en fp32.

La cuantizacion se realizo con un solver LDLQ en base ConvRot sobre 200 capas `asym_w4a8_int8`, usando modulos Python Apache-2.0 de ComfyUI-FITQ y fitq. La calibracion se hizo mediante acumulacion streaming de rango completo sobre 6 escenas FL2VA diversas y 4 sigmas de Euler, con 376.652 tokens por capa y sin subsampling, en una RTX 5060 Ti de 16 GB con 30 GiB de DDR5. El pico de CUDA durante la calibracion fue de 4,87 GiB, sin swap, con un SQNR medio de pesos W4 de 20,39 dB. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de video condicionada por texto (pipeline FL2VA) con resoluciones de 832 x 480 y 1344 x 768.
- Generacion de audio sincronizado con el video, con salida estereo a 32 kHz (AAC en el demo).
- Generacion de clips de 124 frames a 24 fps con 20 pasos de denoising.
- Carga directa en ComfyUI estandar mediante el nodo `Load Diffusion Model`, sin nodos personalizados.
- Compatibilidad con los nodos `OrbitX2VLoadH3UNET` y `OrbitX2VLoadDiT` de ComfyUI-OrbitX2V, y con la CLI/TUI de OrbitX2V v0.8.0 o superior.
- Soporte de `StepCache` con guarda AV en OrbitX2V v0.8.0+ para acelerar la inferencia.
- No dispone de tool calling, function calling, modo thinking, razonamiento multi-paso ni capacidades de agente.

## Casos de uso

- Generacion de clips cortos en local con GPU de consumo: el checkpoint de 11,68 GiB permite producir clips de 832 x 480 y 124 frames en una RTX 5060 Ti de 16 GB con 44 de 50 bloques residentes en GPU, util para creadores que no tienen acceso a GPUs de datacenter.
- Previsualizacion rapida de prompts audiovisuales: el flujo de 480p esta pensado para iterar rapido sobre descripciones de texto antes de lanzar una generacion a mayor resolucion.
- Produccion de video con audio integrado: al generar video y audio conjuntamente, sirve para piezas cortas con voz o ambiente sin necesidad de un pipeline separado de TTS y mezcla.
- Prototipado de flujos ComfyUI: al cargarse en ComfyUI estandar, se puede integrar en grafos existentes de difusion de video sin instalar nodos adicionales, lo que simplifica el despliegue en equipos de terceros.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio documenta la receta LDLQ, los datos de calibracion y las metricas de fidelidad frente al teacher INT8, lo que lo convierte en una referencia reproducible para estudiar W4A8 en DiT.
- Evaluacion comparativa de calidad frente al checkpoint INT8: la model card publica PSNR, MAE, correlacion de video y metricas de audio sobre un holdout no visto, lo que permite medir la perdida de fidelidad de la cuantizacion en un caso concreto.
- Despliegue en DGX Spark: el checkpoint esta declarado como compatible con DGX Spark ademas de las RTX 30, 40 y 50 series, lo que facilita entornos de desarrollo con memoria unificada.

## Benchmarks y rendimiento

Datos de fidelidad publicados en la model card sobre un holdout no visto (Scene D v4, FL2VA, 832 x 480, 124 frames, 20 pasos, seed 4207, RTX 5060 Ti 16 GB, 0 NaN, `strict_ok=true`, `clip=0.0`):

| Modelo | Tamano | Bloques en GPU | Tiempo de denoising | VRAM pico | Video PSNR | Video MAE | `v_corr` | Audio RMS | Audio Env Corr | Audio WAV MAE |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| INT8 Teacher (baseline) | 19,53 GiB | 24/50 | 155,54 s | 12,20 GiB | no disponible | no disponible | no disponible | 0,00706 | no disponible | no disponible |
| w4a8-ldlq (este repo) | 11,68 GiB | 44/50 | 153,51 s | 12,19 GiB | 29,11 dB | 0,0159 | 0,9883 | 0,00722 (1,02x) | 0,8665 | 0,00188 |

Metricas de calibracion: SQNR medio de pesos W4 de 20,39 dB; 376.652 tokens por capa; pico de CUDA de 4,87 GiB; 0,0 MiB de swap.

Demo en RTX 5060 Ti 16 GB: 832 x 480, 124 frames, 20 pasos, 24 fps, audio estereo AAC a 32 kHz, 153,51 s de denoising (aproximadamente 7,2 s por iteracion), 12,19 GiB de VRAM pico en el DiT, 44/50 bloques residentes en GPU, `audio_rms=0.00722`, `clip=0.0`.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,19 GiB de pico en el DiT segun el demo con la RTX 5060 Ti de 16 GB; el checkpoint ocupa 11,68 GiB en disco.
- GPU recomendadas: todas las NVIDIA CUDA de las series RTX 30, 40 y 50, ademas de DGX Spark. El demo se ejecuto en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas, con 44 de 50 bloques residentes en GPU.
- Text encoder: Qwen3-VL de 32B en NVFP4 AWQ; en equipos de 10 a 16 GB se recomienda cargarlo con `OrbitX2VLoadTextEncoder` en `mode="auto"` y `unload_after_encode="always"` para que se descargue antes de cargar el DiT.
- Opciones de despliegue: ComfyUI estandar (nodo `Load Diffusion Model`), ComfyUI-OrbitX2V (`OrbitX2VLoadH3UNET` / `OrbitX2VLoadDiT`) y OrbitX2V CLI/TUI v0.8.0+.
- Componentes adicionales necesarios: VAE de video `minimax_h3_video_vae_fp16.safetensors` y VAE de audio `minimax_h3_audio_vae_fp32.safetensors`.
- Latencia y throughput: aproximadamente 7,2 s por iteracion y 153,51 s de denoising para 20 pasos en una RTX 5060 Ti de 16 GB a 832 x 480 y 124 frames. El flujo de 768p (1344 x 768) se describe como mas lento y no ha sido medido por separado segun la model card.

## Comparativa con modelos similares

| Modelo | Tamano | Bloques en GPU (16 GB) | Tiempo de denoising | VRAM pico | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Comfy-Org/SenseNova-Realita (INT8-ConvRot, teacher) | 19,53 GiB | 24/50 | 155,54 s | 12,20 GiB | MiniMax H3 Community License | Hugging Face (Comfy-Org) |
| OrientLuna/MiniMini-H3-Realita-4-bit (este repo) | 11,68 GiB | 44/50 | 153,51 s | 12,19 GiB | MiniMax H3 Community License | Hugging Face (OrientLuna) |
| sensenova/SenseNova-Realita-V1.0 (original) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (sensenova) |

La ventaja medible del checkpoint cuantizado frente al teacher INT8 es una reduccion de 7,85 GiB en disco (de 19,53 a 11,68 GiB) y el paso de 24 a 44 bloques residentes en GPU en una tarjeta de 16 GB, con un tiempo de denoising ligeramente inferior (153,51 s frente a 155,54 s). No se han publicado datos de benchmarks comparativos frente a otros modelos de generacion de video en la informacion disponible.

## Limitaciones y advertencias

- La licencia MiniMax H3 Community License Agreement excluye su uso en la Union Europea, Reino Unido, Republica de Corea y Estados Unidos, y exige autorizacion previa por escrito de MiniMax para productos comerciales con ingresos anuales superiores a 20 millones de USD.
- Es una cuantizacion no oficial: el autor no es MiniMax ni SenseNova, y los pesos derivan de un checkpoint prunado de terceros (Comfy-Org).
- La cuantizacion W4A8 introduce perdida de fidelidad frente al teacher INT8: PSNR de video de 29,11 dB y MAE de 0,0159 en el holdout publicado; no hay datos de PSNR ni MAE del teacher para cuantificar la diferencia exacta.
- El flujo de alta resolucion (1344 x 768) esta derivado del flujo de 480p y no ha sido evaluado por separado segun la model card.
- El text encoder necesario es un modelo de 32B, lo que anade requisitos de memoria y tiempo de codificacion considerables en equipos de 10 a 16 GB.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion visual o auditoria de contenido del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) porque no es un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Realita-4-bit
- Modelo base sensenova: https://huggingface.co/sensenova/SenseNova-Realita-V1.0
- Checkpoint prunado de Comfy-Org: https://huggingface.co/Comfy-Org/SenseNova-Realita
- Familia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- OrbitX2V (CLI/TUI): https://github.com/OrientLuna/OrbitX2V
- ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- fitq: https://github.com/Morrowmake/fitq
- Demo en video: https://huggingface.co/OrientLuna/MiniMini-H3-Realita/resolve/main/demos/5060ti_w4a8_fl2va.mp4
- Flujo ComfyUI 480p: workflows/realita_480p_fast.json (en el repositorio)
- Flujo ComfyUI 768p: workflows/realita_768p_hq.json (en el repositorio)
