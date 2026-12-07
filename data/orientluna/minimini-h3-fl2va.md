# OrientLuna/MiniMini-H3-FL2VA

## Resumen

MiniMini-H3-FL2VA es un checkpoint derivado y cuantizado de MiniMax-H3 FL2VA, publicado por el usuario OrientLuna sobre el modelo base MiniMaxAI/MiniMax-H3. Se trata de una version compacta (9,29 GiB) del motor original pensada para generar video y audio estereo a 32 kHz de forma conjunta, incluyendo text-to-video (T2V), image-to-video (I2V) y generacion con primer y ultimo fotograma, en GPUs de consumo con 12-16 GiB de VRAM.

La relevancia del modelo reside en su estrategia de compresion: combina cuantizacion mixta W3A8/W4A8 con SVDQuant y destilacion de movimiento para reducir el peso del checkpoint en aproximadamente un 54% respecto al INT8 oficial (20 GiB), manteniendo los 50 bloques del DiT, los 14336 canales de FFN y las 56 cabezas de atencion. El resultado es un modelo que cabe de forma residente en unos 12,1 GiB de VRAM en una RTX 4090, con un coste de entre el 5 y el 15% de velocidad frente al checkpoint INT8 con streaming asincrono.

No es un modelo de lenguaje: es un motor de generacion video-audio con pipeline image-to-video, y requiere el runtime OrbitX2V (v0.4.1) o el plugin ComfyUI-OrbitX2V para cargar las capas empaquetadas W3A8/W4A8 junto con las ramas residuales LoRA. La licencia es la MiniMax H3 Community License Agreement, con restricciones territoriales aplicables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) derivado de MiniMax-H3 FL2VA, con 50 bloques, FFN de 14336 y 56 cabezas de atencion |
| Parametros totales | no disponible (checkpoint de 9,29 GiB en precision mixta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta W3A8 / W4A8 (128 capas `w3a8_int8` y 80 capas `asym_w4a8_int8`), mas 100 bypasses residuales SVDQuant de rango 32 |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (`minimini-h3-fl2va-svdq-v1.0.safetensors`, 9,29 GiB) |

## Arquitectura y entrenamiento

El modelo es un derivado co-disenado del DiT de MiniMax-H3 FL2VA. Mantiene la estructura completa del transformer de difusion original: 50 bloques, anchura de FFN de 14336 y 56 cabezas de atencion. La compresion se logra cuantizando las capas lineales del DiT a precision mixta W3A8 y W4A8 (128 capas `w3a8_int8` y 80 capas `asym_w4a8_int8` segun los metadatos de cuantizacion), a las que se anaden 100 bypasses residuales SVDQuant de rango 32 que recuperan parte de la informacion perdida por la cuantizacion agresiva.

El entrenamiento incluye una fase de destilacion de movimiento con objetivos de primera diferencia temporal y velocity-RMS contra el checkpoint oficial MiniMax-H3 INT8. Esta destilacion busca preservar la coherencia temporal del movimiento tras la cuantizacion. El modelo genera conjuntamente video y audio estereo a 32 kHz, y soporta los modos T2V, I2V y first-last-frame. Requiere modelos acompanantes: el text encoder `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, el VAE de video `minimax_h3_video_vae_fp16.safetensors` (o la variante rapida `fast_h3_vae_noncausal_24l_bf16.safetensors`) y el VAE de audio `minimax_h3_audio_vae_fp32.safetensors`.

## Capacidades

- Generacion de video a partir de texto (T2V) con resoluciones como 1024x576 y secuencias de 124 fotogramas.
- Generacion de video a partir de imagen (I2V) usando un fotograma clave como condicionamiento.
- Generacion conjunta con primer y ultimo fotograma (FL2VA), interpolando la secuencia intermedia.
- Generacion de audio estereo a 32 kHz sincronizada con el video en la misma pasada.
- Destilacion de movimiento orientada a preservar trayectorias y coherencia temporal.
- Integracion con ComfyUI mediante el nodo `OrbitX2VLoadH3UNET` y flujos de trabajo predefinidos.
- Ejecucion en GPUs de consumo de 12-16 GiB, con modo de streaming por bloques para presupuestos de VRAM inferiores a 12 GiB u 8 GiB.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Prototipado de video generativo en estaciones de trabajo con una sola RTX 4090: el checkpoint cabe residente en 12,1 GiB y permite iterar en local sin depender de APIs, con tiempos de denoise de 147-161 s por clip de 1024x576 y 124 fotogramas.
- Produccion de clips con audio integrado para redes sociales o previsualizaciones: la generacion conjunta de video y audio estereo a 32 kHz evita un pipeline separado de doblaje o Foley.
- Animacion de fotogramas clave en preproduccion audiovisual: el modo FL2VA interpola entre primer y ultimo fotograma, util para storyboards animados y pruebas de continuidad.
- Generacion image-to-video para catalogos de producto o demos de e-commerce: a partir de una imagen fija se obtiene un clip corto con movimiento controlado por prompt.
- Investigacion en cuantizacion de modelos de difusion: el checkpoint sirve como referencia reproducible de W3A8/W4A8 con SVDQuant y destilacion de movimiento, con mediciones de PSNR y motion ratio frente al INT8 oficial.
- Despliegue en entornos con VRAM limitada mediante streaming por bloques: con `--vram-budget-gb 12.0` (keep=20) o `--vram-budget-gb 8.0` (keep=0) se activa el `FixedSlotBlockStreamer` de 2 slots para GPUs por debajo de 12 GiB.
- Integracion en flujos ComfyUI existentes: el workflow `minimini_h3_fl2va_16g.json` permite incorporar el modelo a pipelines de nodos ya montados sin reescribir la infraestructura.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 con resolucion 1024x576, 124 fotogramas y 20 pasos de denoise, comparando contra el checkpoint oficial INT8 con streaming asincrono (`keep=24`):

| Escena | Modelo | VRAM pico | Tiempo de denoise | Motion ratio vs INT8 | PSNR vs INT8 |
|---|---|---|---|---|---|
| Blacksmith Forge | Official INT8 (`keep=24`) | 13,42 GiB | 140,48 s | 1,000x | — |
| Blacksmith Forge | MiniMini-H3-FL2VA v1.0 | 12,12 GiB | 159,94 s | 1,099x | 21,38 dB |
| Cyberpunk Rain | Official INT8 (`keep=24`) | 13,41 GiB | 139,80 s | 1,000x | — |
| Cyberpunk Rain | MiniMini-H3-FL2VA v1.0 | 12,10 GiB | 147,42 s | 0,768x | 12,02 dB |
| Raw Clay Pottery | Official INT8 (`keep=24`) | 13,43 GiB | 140,19 s | 1,000x | — |
| Raw Clay Pottery | MiniMini-H3-FL2VA v1.0 | 12,10 GiB | 161,15 s | 0,840x | 23,19 dB |
| Midnight Cafe (FL2VA) | Official INT8 (`keep=24`) | 13,53 GiB | 152,39 s | 1,000x | — |
| Midnight Cafe (FL2VA) | MiniMini-H3-FL2VA v1.0 | 12,16 GiB | 161,25 s | 0,988x | 20,36 dB |

El autor senala que el PSNR bajo de Cyberpunk Rain (12,02 dB) se debe a trayectorias de camara y multitud ligeramente distintas respecto al profesor INT8 en un plano de seguimiento, no a una perdida de detalle de fotograma. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,10-12,16 GiB con los 50 bloques residentes en RTX 4090; 13,4-13,5 GiB para el INT8 oficial con streaming.
- GPUs recomendadas: RTX 4090 (medido), RTX 5060 Ti 16G (mencionado por el autor para el modo Ref2VA con `--reserve-vram 3.5` o `--lowvram`), y en general GPUs de 12-16 GiB.
- Cabe en GPU de consumo: si, en el rango de 12-16 GiB. Para GPUs de menos de 12 GiB u 8 GiB se activa el `FixedSlotBlockStreamer` de 2 slots con `--vram-budget-gb 12.0` (keep=20) o `--vram-budget-gb 8.0` (keep=0).
- Opciones de despliegue: runtime OrbitX2V v0.4.1 (`pip install orbit-x2v[dense]`) o plugin ComfyUI `OrientLuna/ComfyUI-OrbitX2V` con el nodo `OrbitX2VLoadH3UNET`. Requiere `comfy-kitchen>=0.2.42` para soportar `w3a8_int8`; versiones `<=0.2.40` fallan con `Unsupported quantization format: w3a8_int8` o `codebook must have shape (16,), got (8,)`.
- Latencia y throughput medidos: denoise de 147-161 s por clip de 1024x576 y 124 fotogramas en RTX 4090, aproximadamente un 5-15% mas lento que el INT8 oficial con streaming, con una reduccion de tamano en disco de cerca del 54%.
- Modelos acompanantes necesarios: text encoder Qwen3-VL 32B en NVFP4 AWQ, VAE de video FP16 (o variante rapida no causal de 24 capas en BF16) y VAE de audio FP32, ubicados bajo los subdirectorios de `--models-dir`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-FL2VA v1.0 | no disponible (9,29 GiB) | no disponible | Denoise 147-161 s; VRAM pico 12,10-12,16 GiB en RTX 4090 | MiniMax H3 Community License | Hugging Face y ModelScope |
| MiniMax-H3 FL2VA INT8 oficial | no disponible (20 GiB) | no disponible | Denoise 139,80-152,39 s; VRAM pico 13,41-13,53 GiB en RTX 4090 | MiniMax H3 Community License | Hugging Face (MiniMaxAI/MiniMax-H3) |
| Otros modelos de generacion video-audio | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base oficial, unico punto de referencia documentado en la informacion disponible. No se dispone de datos de otros modelos de la misma categoria para una comparacion cuantitativa.

## Limitaciones y advertencias

- El PSNR frente al INT8 oficial varia mucho segun la escena (de 12,02 dB en Cyberpunk Rain a 23,19 dB en Raw Clay Pottery); en planos con movimiento de camara o multitudes la divergencia de trayectorias puede ser perceptible.
- El motion ratio oscila entre 0,768x y 1,099x respecto al INT8, lo que indica que la intensidad del movimiento no se preserva de forma uniforme entre escenas.
- Requiere un runtime especifico (OrbitX2V v0.4.1) y una version concreta de `comfy-kitchen`; no es cargable con herramientas estandar como llama.cpp, Ollama, vLLM o TGI.
- Depende de tres modelos acompanantes (text encoder Qwen3-VL 32B, VAE de video y VAE de audio) que no vienen incluidos en el repositorio de 10 GB.
- La licencia MiniMax H3 Community License Agreement incluye restricciones territoriales aplicables; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingue en la informacion disponible.
- No hay datos publicados sobre tasa de alucinacion, ya que no es un modelo de lenguaje sino un generador video-audio.
- El checkpoint se publico en diciembre de 2026 (fechas del repositorio) y cuenta con 2482 descargas y 9 likes, por lo que la validacion comunitaria es todavia limitada.
- En GPUs fisicas de 16 GiB ejecutando Ref2VA multi-imagen en ComfyUI sin `comfy_aimdo` DynamicVRAM puede ser necesario `--reserve-vram 3.5` o `--lowvram`.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-FL2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-FL2VA
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Plugin ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Modelos acompanantes: https://huggingface.co/Comfy-Org/MiniMax-H3
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face
