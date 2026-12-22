# TrevSpacer/minimax-h3_p150x3

## Resumen

TrevSpacer/minimax-h3_p150x3 es un paquete de ejecución (runtime bundle) para hardware Tenstorrent Blackhole P150, publicado por TrevSpacer, que permite ejecutar el modelo de difusión audio-vídeo MiniMax H3 (20.110 millones de parámetros) de forma nativa sobre dos tarjetas Blackhole P150 en malla `MeshShape(1, 2)` con tensor-parallel `TP=2`, más una tercera tarjeta opcional para mantener residente el codificador de texto multimodal Qwen3-VL-32B.

El repositorio no redistribuye pesos: referencia los modelos base `MiniMaxAI/MiniMax-H3` y `Comfy-Org/MiniMax-H3` mediante un manifiesto `tt-model.yaml`. El interés del proyecto radica en que demuestra inferencia de vídeo con audio de alta resolución (1280×704 a 24 fps, con audio estéreo a 32 kHz) en aceleradores Tenstorrent, con cifras de rendimiento medidas sobre silicio: entre 89,0 y 91,7 s para 141 fotogramas (5,9 s de vídeo) y 166,1 s para 243 fotogramas (10,1 s).

La arquitectura subyacente es un transformer de difusión DiT de 50 bloques con atención dispersa (sparse attention), acompañado de un TokenRefiner, un VAE de vídeo y un codificador de texto Qwen3-VL-32B. El paquete incluye seis kernels C++ `ttnn.generic_op` compilados JIT para Blackhole, además de un nodo personalizado y plantillas para ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) de 50 bloques con atencion dispersa; incluye TokenRefiner, VAE de video y codificador de texto Qwen3-VL-32B |
| Parametros totales | 20.110 millones (MiniMax H3 20.11B Audio-Video Diffusion) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint `minimax_h3_fl2va_pruned_bf16.safetensors`), FP16 (VAE `minimax_h3_video_vae_fp16.safetensors`), BFP8 (perfil `bfp8_sparse`, kernels `v_split_bfp8`, `add_rmsnorm_bfp8`) |
| Idiomas soportados | no disponible |
| Licencia | trevspacer-no-anthropic-1.0 (licencia propia del bundle); los pesos subyacentes se rigen por la licencia upstream de MiniMax |
| Formato de pesos | safetensors (no redistribuidos; referenciados via `tt-model.yaml`) |

## Arquitectura y entrenamiento

El modelo base es MiniMax H3, un modelo de difusion audio-video de 20.110 millones de parametros con una columna vertebral DiT de 50 bloques y atencion dispersa. El paquete de TrevSpacer implementa la inferencia sobre Tenstorrent Blackhole con tensor-parallel `TP=2` para el DiT y el TokenRefiner, y data-parallel `DP=2` para el VAE de video (encoder y decoder). El VAE alcanza 0,999979 de PCC en el encoder y 56,14 dB de PSNR en el decoder respecto a la referencia. El TokenRefiner opera en BF16 con 0,99997 de PCC frente a FP32 en CPU.

Entre las innovaciones tecnicas del runtime destacan seis kernels C++ `ttnn.generic_op` compilados JIT para Blackhole: un `addcmul_rmsnorm_tilerow` con L1 fijado parcialmente (120 de 168 tiles, 1.493 de 1.507 KiB, con una reduccion del 71,4 % en lecturas de DRAM de forma bit-identica), un router multi-referencia en RISC-V con min-heap $O(N \log K)$ que tarda 0,327 ms, una FlashAttention-2 dispersa adaptativa en HiFi2 (`QK_SB=2×4`), `v_split_bfp8`, `add_rmsnorm_bfp8` y un `pool_qk_256` en LoFi. El runtime se construye sobre `ttnn==0.81.1` y `tt-metal v0.81.1` sin recompilar wheels. No se proporcionan datos sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (`t2va`: texto a video con audio).
- Generacion de video a partir de imagen (`fl2va`: first-last frame a video con audio).
- Generacion multi-referencia (`ref2va`): hasta 9 imagenes, 3 videos y 3 audios como referencias (S = 66.366 en carga maxima).
- Generacion de audio estereo a 32 kHz sincronizado con el video.
- Soporte de playblasts 3D de Blender como referencia (39 fotogramas), con 0 % de fuga de clay y 0 picos.
- Acondicionamiento multimodal mediante Qwen3-VL-32B residente en una tercera tarjeta (0 GiB de RAM de host, 0,55 s para `fl2va`).
- Integracion con ComfyUI mediante nodos personalizados y plantillas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Generacion de clips de video cortos con audio para prototipado creativo: el modelo produce 1280×704 a 24 fps durante 5,9 s (141 fotogramas) en 89,0-91,7 s, lo que permite iterar en diseno de anuncios o storyboards sin salir de un entorno local con dos P150.
- Animacion de imagen inicial y final (`fl2va`): util para interpolar transiciones entre dos fotogramas clave en flujos de postproduccion, con audio generado de forma conjunta.
- Composicion multi-referencia: con hasta 9 imagenes, 3 videos y 3 audios como referencias, el modelo sirve para mantener coherencia de personaje, estilo y banda sonora en series de clips.
- Integracion en pipelines de Blender: los playblasts 3D se usan como referencia para generar video final con coherencia de movimiento, util en previsualizacion de animacion.
- Flujos en ComfyUI: los nodos personalizados y plantillas permiten a artistas tecnicos encadenar generacion de video, audio y acondicionamiento con Qwen3-VL sin escribir codigo.
- Investigacion en aceleradores Tenstorrent: el bundle sirve como referencia de implementacion de DiT con atencion dispersa y kernels personalizados en `ttnn`, con metricas de MFU (54,0 % ponderado por precision) y eficiencia energetica (416 TFLOPS sostenidos a 135 W por tarjeta).
- Evaluacion de modelos de difusion audio-video en entornos con restricciones de memoria: el runtime mantiene 18,4-19,0 GiB de DRAM libres por tarjeta, lo que deja margen para cargar referencias adicionales.

## Benchmarks y rendimiento

| Tarea | Configuracion | Tiempo | Referencia BF16 | Mejora |
|---|---|---|---|---|
| `fl2va` corto | 1280×704 × 141f (5,9 s @ 24fps + audio 32 kHz estereo) | 89,0-91,7 s | 440,9 s | 4,95× |
| `fl2va` corto sin guia | 1280×704 × 141f | ~63 s | no disponible | no disponible |
| `fl2va` largo | 1280×704 × 243f (10,1 s @ 24fps + audio estereo) | 166,1 s | no disponible | no disponible |
| `ref2va` + Blender | 4 refs + 39f playblast + audio | 133,2 s en frio / 119,9 s en cache | 348,2 s | 2,61×-2,90× |
| `ref2va` carga maxima | 9 pics + 3 vids + 3 audios (S = 66.366) | 185-189 s en frio / 169,3 s en cache | no disponible | no disponible |

Metricas de silicio: 416 TFLOPS sostenidos en 2× P150b a 135 W y 1140 MHz, con 54,0 % de MFU ponderado por precision, 74,5 % de pico FPU en `FC1+SwiGLU` y 72,2 % en Dense SDPA. El router multi-referencia tarda 0,327 ms. El acondicionamiento `fl2va` con Qwen3-VL-32B tarda 0,55 s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- GPU recomendadas: 2× Tenstorrent Blackhole P150 (malla `MeshShape(1, 2)`, QSFP-DD `TP=2`) como minimo; 3× P150 si se quiere mantener residente Qwen3-VL-32B.
- VRAM/DRAM: 18,4-19,0 GiB libres por tarjeta tras cargar el modelo en el perfil `bfp8_sparse`.
- Consumo: 135 W por tarjeta con limite de 1140 MHz.
- No es compatible con GPU de consumo (NVIDIA/AMD); requiere aceleradores Tenstorrent Blackhole.
- Software: `ttnn==0.81.1` y `tt-metal v0.81.1` (commit d80d9482), sin recompilacion de wheels; `pip install -e .` sobre el repositorio.
- Despliegue: servidor propio `tt-minimax-h3-server` y `tt-minimax-h3-qwen3vl`; integracion con ComfyUI mediante nodos personalizados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks (89,0-91,7 s para 141 fotogramas; 166,1 s para 243 fotogramas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrevSpacer/minimax-h3_p150x3 | 20,11B (DiT + TokenRefiner + VAE + Qwen3-VL-32B) | no disponible | 89-91,7 s para 5,9 s de video en 2× P150 | trevspacer-no-anthropic-1.0 + licencia upstream MiniMax | Hugging Face (bundle sin pesos) |
| MiniMaxAI/MiniMax-H3 | 20,11B | no disponible | no disponible | licencia upstream MiniMax | Hugging Face |
| Comfy-Org/MiniMax-H3 | 20,11B | no disponible | no disponible | licencia upstream MiniMax | Hugging Face |

No se dispone de datos de rendimiento de los modelos base en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El bundle no redistribuye pesos: el usuario debe descargar `MiniMaxAI/MiniMax-H3` o `Comfy-Org/MiniMax-H3` y cumplir la licencia upstream de MiniMax, que puede restringir el uso comercial.
- La licencia `trevspacer-no-anthropic-1.0` es una licencia propia del autor; conviene revisar su texto completo antes de cualquier uso en produccion.
- Requiere hardware Tenstorrent Blackhole P150 especifico; no hay soporte documentado para GPU NVIDIA, AMD ni CPU.
- Dependencia de versiones concretas de `ttnn` y `tt-metal` (0.81.1); cambios de version pueden romper la compatibilidad.
- El modelo es de generacion de video y audio; no se documentan capacidades de texto, codigo, razonamiento ni tool calling.
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni limites de contexto.
- Los tiempos reportados corresponden a mediciones del autor sobre su configuracion; no hay verificacion independiente en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TrevSpacer/minimax-h3_p150x3
- Repositorio fuente: https://github.com/TrevSpacer/tt-minimax-h3-3p150
- Release v3.0.0: https://github.com/TrevSpacer/tt-minimax-h3-3p150/releases/tag/v3.0.0
- Licencia: https://github.com/TrevSpacer/tt-minimax-h3-3p150/blob/main/LICENSE
- Modelo base MiniMaxAI: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
