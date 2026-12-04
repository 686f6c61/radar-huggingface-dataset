# OrientLuna/MiniMini-H3-FL2VA

## Resumen

MiniMini-H3-FL2VA es un checkpoint derivado y cuantizado de MiniMax-H3 FL2VA, desarrollado por OrientLuna, orientado a la generacion conjunta de video y audio estereo a 32 kHz en GPUs de consumo de 12 a 16 GiB. El modelo base, MiniMax-H3, es un sistema de difusion con arquitectura DiT (Diffusion Transformer) de 50 bloques que combina generacion de video (texto a video, imagen a video y condicionamiento por primer y ultimo fotograma) con sintesis de audio sincronizada. La contribucion de esta variante es reducir el peso en disco hasta 9,29 GiB (un 54% menos que el checkpoint INT8 oficial de 20 GiB) manteniendo la anchura completa de la FFN (14336) y las 56 cabezas de atencion en los 50 bloques.

La relevancia de este lanzamiento radica en que permite ejecutar un modelo de generacion de video con audio en GPUs consumer de gama alta (RTX 4090, RTX 3090) con el modelo completo residente en VRAM (12,10-12,16 GiB), sin necesidad de streaming asincrono de bloques. Para GPUs con menos de 12 GiB o menos de 8 GiB, el autor proporciona un mecanismo de streaming por slots (`FixedSlotBlockStreamer`) con presupuestos de VRAM configurables.

El modelo se distribuye bajo la MiniMax H3 Community License Agreement, con restricciones territoriales aplicables, y requiere el runtime OrbitX2V v0.4.0 o el plugin de ComfyUI ComfyUI-OrbitX2V para cargar las capas empaquetadas W3A8/W4A8 junto con las ramas residuales LoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 50 bloques, derivada de MiniMax-H3 FL2VA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion, no de texto) |
| Tipos de cuantizacion | Mixta W3A8 / W4A8 (128 capas `w3a8_int8` y 80 capas `asym_w4a8_int8`) + 100 bypasses residuales SVDQuant de rango 32 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | safetensors (`minimini-h3-fl2va-svdq-v1.0.safetensors`, 9,29 GiB) |
| Anchura FFN | 14336 en los 50 bloques |
| Cabezas de atencion | 56 en los 50 bloques |
| Audio | 32 kHz estereo |
| Resolucion de video de referencia | 1024x576, 124 fotogramas, 20 pasos |
| Tamano del repo | 10,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DiT de MiniMax-H3, un transformer de difusion con 50 bloques, anchura FFN de 14336 y 56 cabezas de atencion. Sobre esa base, OrientLuna aplica una cuantizacion de precision mixta combinada con SVDQuant: las capas lineales del DiT se cuantizan a W3A8 (128 capas) y W4A8 asimetrico (80 capas), y se anaden 100 bypasses residuales SVDQuant de rango 32 que compensan la perdida de informacion de la cuantizacion. La metadata de cuantizacion se almacena en `_quantization_metadata`.

El entrenamiento incluye una fase de destilacion de movimiento con objetivos de primera diferencia temporal y velocity-RMS contra el checkpoint INT8 oficial de MiniMax-H3. Esta destilacion busca preservar la coherencia temporal del movimiento tras la cuantizacion agresiva. El modelo requiere archivos complementarios del repositorio Comfy-Org/MiniMax-H3: el text encoder `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, el VAE de video `minimax_h3_video_vae_fp16.safetensors` (o la variante rapida `fast_h3_vae_noncausal_24l_bf16.safetensors`) y el VAE de audio `minimax_h3_audio_vae_fp32.safetensors`.

## Capacidades

- Generacion de video a partir de texto (T2V).
- Generacion de video a partir de imagen (I2V).
- Condicionamiento conjunto por primer y ultimo fotograma (FL2VA), que permite interpolar movimiento entre dos keyframes.
- Generacion simultanea de audio estereo a 32 kHz sincronizado con el video.
- Control de camara y composicion mediante prompts descriptivos (planos cinematograficos, movimientos de camara).
- Ejecucion en GPUs consumer de 12-16 GiB con el modelo completo residente en VRAM.
- Modo de streaming por slots para GPUs con menos de 12 GiB (`keep=20`) o menos de 8 GiB (`keep=0`).
- Integracion con ComfyUI mediante el nodo `OrbitX2VLoadH3UNET`.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Prototipado rapido de video generativo en estacion de trabajo: un estudio con una RTX 4090 puede generar clips de 1024x576 y 124 fotogramas en 147-161 segundos con el modelo completo en VRAM, sin depender de servicios en la nube ni de GPUs de datacenter.
- Interpolacion de keyframes para animacion: el modo FL2VA permite aportar un primer y un ultimo fotograma y generar la transicion intermedia, util para storyboards animados o prevision de planos.
- Generacion de video con audio para redes sociales: la sintesis conjunta de video y audio estereo a 32 kHz evita el paso separado de doblaje o Foley en clips cortos.
- Iteracion en ComfyUI para artistas tecnicos: el workflow `minimini_h3_fl2va_16g.json` permite encadenar el modelo con otros nodos de postproceso dentro del grafo habitual de ComfyUI.
- Evaluacion de modelos de difusion en hardware consumer: investigadores que necesiten medir calidad frente a INT8 con PSNR y motion ratio en escenas controladas (herramienta, retrato, naturaleza) sin acceso a A100/H100.
- Despliegue en equipos con 8 GiB de VRAM: mediante `--vram-budget-gb 8.0` y `keep=0`, el modelo puede ejecutarse en GPUs de gama media a costa de mayor latencia por el streaming de bloques.
- Generacion de material de prevision para produccion audiovisual: clips de 1024x576 con movimiento controlado por prompt para testear encuadres antes de rodaje real.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con resolucion 1024x576, 124 fotogramas y 20 pasos de denoising, comparando con el checkpoint INT8 oficial de MiniMax-H3 en modo streaming (`keep=24`):

| Escena | Modelo | VRAM pico | Tiempo de denoising | Motion ratio vs INT8 | PSNR vs INT8 |
|---|---|---|---|---|---|
| Blacksmith Forge | INT8 oficial (`keep=24`) | 13,42 GiB | 140,48 s | 1,000x | — |
| Blacksmith Forge | MiniMini-H3-FL2VA v1.0 | 12,12 GiB | 159,94 s | 1,099x | 21,38 dB |
| Cyberpunk Rain | INT8 oficial (`keep=24`) | 13,41 GiB | 139,80 s | 1,000x | — |
| Cyberpunk Rain | MiniMini-H3-FL2VA v1.0 | 12,10 GiB | 147,42 s | 0,768x | 12,02 dB |
| Raw Clay Pottery | INT8 oficial (`keep=24`) | 13,43 GiB | 140,19 s | 1,000x | — |
| Raw Clay Pottery | MiniMini-H3-FL2VA v1.0 | 12,10 GiB | 161,15 s | 0,840x | 23,19 dB |
| Midnight Cafe (FL2VA) | INT8 oficial (`keep=24`) | 13,53 GiB | 152,39 s | 1,000x | — |
| Midnight Cafe (FL2VA) | MiniMini-H3-FL2VA v1.0 | 12,16 GiB | 161,25 s | 0,988x | 20,36 dB |

El autor senala que el PSNR bajo en Cyberpunk Rain (12,02 dB) se debe a trayectorias de camara y multitud ligeramente distintas respecto al profesor INT8, no a una perdida de detalle por fotograma; la comparacion visual esta en `demos/compare_cyberpunk_rain.mp4`. No se han publicado resultados de benchmarks estandar (VBench, FVD, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,10-12,16 GiB con los 50 bloques residentes en RTX 4090 a 1024x576.
- GPUs recomendadas: RTX 4090 (mediciones oficiales), RTX 3090 (24 GiB, compatible por VRAM), A100/H100 (holgadas pero no necesarias).
- Cabe en GPU consumer: si, en RTX 4090 y RTX 3090 con 12-16 GiB. Para GPUs de menos de 12 GiB, usar `--vram-budget-gb 12.0` (`keep=20`); para menos de 8 GiB, `--vram-budget-gb 8.0` (`keep=0`) con `FixedSlotBlockStreamer` de 2 slots.
- Opciones de despliegue: runtime OrbitX2V v0.4.0 (`pip install orbit-x2v[dense]`) o plugin ComfyUI `OrientLuna/ComfyUI-OrbitX2V` con el nodo `OrbitX2VLoadH3UNET`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de video).
- Latencia: 147-161 s por clip de 124 fotogramas y 20 pasos en RTX 4090, entre un 5% y un 15% mas lento que el INT8 oficial con streaming.
- Throughput: no disponible mas alla de la latencia por clip.
- Variable de entorno recomendada: `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano en disco | VRAM pico (RTX 4090) | Contexto/modalidad | Licencia |
|---|---|---|---|---|---|
| MiniMini-H3-FL2VA v1.0 | DiT video+audio cuantizado | 9,29 GiB | 12,10-12,16 GiB | T2V/I2V/FL2VA + audio 32 kHz | MiniMax H3 Community |
| MiniMax-H3 INT8 oficial | DiT video+audio | ~20 GiB | 13,41-13,53 GiB (streaming `keep=24`) | T2V/I2V/FL2VA + audio 32 kHz | MiniMax H3 Community |
| MiniMax-H3 base (BF16/FP16) | DiT video+audio | no disponible | no disponible | T2V/I2V/FL2VA + audio 32 kHz | MiniMax H3 Community |

No se dispone de datos de otros modelos comparables de la misma categoria (generacion conjunta de video y audio en GPU consumer) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W3A8/W4A8 introduce perdida de fidelidad medible: PSNR de 12,02 a 23,19 dB frente al INT8 oficial, con variaciones de trayectoria de movimiento (motion ratio entre 0,768x y 1,099x).
- El PSNR bajo en escenas con movimiento de camara y multitud (Cyberpunk Rain) sugiere que la coherencia temporal puede degradarse en planos complejos.
- Requiere archivos complementarios (text encoder Qwen3-VL 32B, VAEs de video y audio) que suman varios GB adicionales y deben descargarse por separado desde Comfy-Org/MiniMax-H3.
- Depende de un runtime especifico (OrbitX2V v0.4.0) o del plugin de ComfyUI; no es compatible con cargadores genericos de safetensors sin las capas LoRA residuales.
- Licencia MiniMax H3 Community License Agreement con restricciones territoriales aplicables; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- No se documentan sesgos, idiomas soportados ni evaluaciones de seguridad en la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Modelo de generacion de video/audio: no apto para tareas de texto, codigo o razonamiento.
- La fecha de creacion del repositorio (2026-12-04) y el uso de un checkpoint base MiniMax-H3 deben verificarse contra la disponibilidad publica del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-FL2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-FL2VA
- Runtime OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Plugin ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Archivos complementarios: https://huggingface.co/Comfy-Org/MiniMax-H3
