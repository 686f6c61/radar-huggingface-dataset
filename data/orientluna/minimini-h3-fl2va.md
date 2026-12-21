# OrientLuna/MiniMini-H3-FL2VA

## Resumen

MiniMini-H3-FL2VA es una versión cuantizada y compacta (9,29 GiB) del modelo MiniMax-H3 FL2VA de MiniMaxAI, publicada por el usuario OrientLuna. Se trata de un modelo de generación de vídeo y audio que cubre tres tareas: texto a vídeo (T2V), imagen a vídeo (I2V) y generación conjunta de vídeo con audio estéreo a 32 kHz a partir de primer y último fotograma (FL2VA, first-last-frame to video+audio). El problema que resuelve es claro: MiniMax-H3 original es un modelo de gran tamaño que no cabe en GPUs de consumo, y esta derivada lo reduce a 9,29 GiB mediante cuantización SVDQuant con formato mixto W3A8/W4A8, permitiendo ejecutar el pipeline completo en GPUs de 16 GB e incluso de 12 GB con un encoder de texto ligero.

La relevancia actual del modelo reside en su enfoque de despliegue: no es un checkpoint autónomo, sino que requiere el runtime específico OrbitX2V (y su integración ComfyUI-OrbitX2V) para cargar los pesos cuantizados y gestionar el streaming de bloques por VRAM. La versión v1.1 corrige el ritmo de movimiento lento mediante re-destilación con pérdidas de velocidad y aceleración temporal, y verifica compatibilidad con LoRA y con GPUs Ampere (RTX 3080 20 GB, CMP 90HX 10 GB) y Blackwell (RTX 5060 Ti 16 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base MiniMax-H3; DiT con VAE de vídeo y VAE de audio; ancho FFN de 14336 en 50 bloques) |
| Parámetros totales | no disponible (checkpoint cuantizado de 9,29 GiB; el modelo base MiniMax-H3 no detalla parámetros en la información disponible) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | SVDQuant con formato mixto W3A8/W4A8 (full-width, ancho FFN 14336 en los 50 bloques) |
| Idiomas soportados | no disponible (la model card menciona inglés y mandarín en el contexto del encoder de texto) |
| Licencia | minimax-h3-community-license-agreement (licencia "other" con nombre propio) |
| Formato de pesos | safetensors (`minimini-h3-fl2va-svdq-v1.1.safetensors`, 9,29 GiB) |

## Arquitectura y entrenamiento

El modelo es una derivada cuantizada del MiniMax-H3 FL2VA, un modelo de difusión con arquitectura DiT (Diffusion Transformer) que integra un VAE de vídeo y un VAE de audio para generar vídeo y audio estéreo de forma conjunta. La cuantización emplea SVDQuant en formato mixto W3A8/W4A8, manteniendo el ancho completo de la FFN (14336) en los 50 bloques, lo que permite aplicar LoRA y adaptadores pi-H3 sin degradar la arquitectura. El checkpoint no es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI: exige el runtime OrbitX2V (`>= 0.5.1`, recomendado `>= 0.7.0`) o su extensión ComfyUI-OrbitX2V.

La versión v1.1 se re-destiló con pérdidas de velocidad y aceleración temporal para corregir el ritmo de movimiento lento (en el caso `cyberpunk_rain`, la ratio de movimiento pasó de 0,768× a 0,965× y el PSNR de 12,02 a 13,20 dB). El modelo base MiniMax-H3 se entrenó presumiblemente con datos de vídeo y audio, aunque la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. El runtime OrbitX2V incorpora innovaciones de despliegue como `StepCache` con supresión de bloques H2D, `OrbitX2VFastVAEDecode`, fallback automático de atención segura en `sm_86` y streaming de bloques con `FixedSlotBlockStreamer(auto_rebind=True)`.

## Capacidades

- Generación de vídeo a partir de texto (T2V).
- Generación de vídeo a partir de imagen (I2V).
- Generación conjunta de primer y último fotograma a vídeo (FL2VA), con audio estéreo a 32 kHz.
- Generación de audio sincronizado con el vídeo (T2VA y FL2VA).
- Soporte de LoRA y adaptadores pi-H3 (`OrbitX2VLoRALoader`, `OrbitX2VApplyPiH3Adapter`).
- Compatibilidad con `StepCache` para acelerar la inferencia con umbral configurable (`step_cache_thresh`).
- Decodificación rápida de VAE (`OrbitX2VFastVAEDecode`).
- Fallback automático de atención segura en GPUs Ampere (`sm_86`).
- Capacidades multilingües: no disponibles como especificación formal; la model card distingue entre inglés y mandarín para la calidad del habla según el encoder de texto.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión general más allá de la imagen de entrada para I2V.

## Casos de uso

- Generación de clips publicitarios cortos en GPU de consumo: con 16 GB de VRAM se pueden generar clips de 5 s a 1024×576 y 124 fotogramas en modo T2V, I2V o FL2VA, lo que permite a estudios pequeños y creadores individuales producir material promocional sin infraestructura de datacenter.
- Prototipado de vídeo con audio integrado: la generación conjunta de vídeo y audio estéreo a 32 kHz elimina la necesidad de un pipeline separado de doblaje o efectos de sonido, útil para demos de producto y vídeos explicativos.
- Interpolación de primer y último fotograma en postproducción: el modo FL2VA permite construir transiciones controladas entre dos imágenes fijas, adecuado para animación de storyboards y previsualización de escenas.
- Creación de contenido para redes sociales en equipos con 12 GB de VRAM: usando el encoder ligero Plato's Key (TE-PK-Minimax-H3 con Qwen3.5-9B INT8 o 2B) el pipeline completo cabe en 12 GB, lo que habilita la generación de clips cortos en GPUs de gama media.
- Generación de clips de 0,9 s con pi-H3 en 10 GB de VRAM: el modo T2V corto con `pi-H3` de 4 pasos DWD permite generar clips breves en GPUs de 10 GB como la CMP 90HX, útil para pruebas rápidas y generación de variaciones.
- Investigación en cuantización de modelos de difusión: el checkpoint sirve como caso de estudio reproducible de SVDQuant W3A8/W4A8 en un DiT de vídeo, con telemetría publicada de PSNR, correlación de audio y tiempos de inferencia.
- Integración en flujos de ComfyUI para artistas técnicos: los workflows JSON incluidos (`workflow_comfyui_16g.json`, `workflow_comfyui_12g_platos_key.json`, `workflow_comfyui_10g_pi_h3.json`) permiten arrastrar y ejecutar el modelo sin escribir código.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de rendimiento en GPUs físicas, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K, etc.):

| GPU | Configuración | Resultado |
|---|---|---|
| RTX 3080 20 GB (`sm_86`) | 832×480 × 124f, 20 pasos FL2VA, encoder 32B, `sage_fp8_attention=True`, `step_cache_thresh=0.10`, `OrbitX2VFastVAEDecode` | Aceleración 1,505× en DiT y 1,462× E2E (575,83 s → 393,75 s); DiT 13,11 GiB, VAE 5,40 GiB; PSNR 41,59 dB (MAE 0,0037); correlación de audio 0,984 |
| CMP 90HX 10 GB (`sm_86`) | 832×480 × 56f, 20 pasos T2VA, Plato's Key 8B INT8, `keep_gpu_blocks=-1` (auto → 24/50), `step_cache_thresh=0.10`, `OrbitX2VFastVAEDecode` | Pico DiT 7,46 GiB, VAE de vídeo 5,40 GiB; `StepCache` omite 7/20 pasos (2 vetos de audio) y suprime 34.211 MiB (33,41 GiB) de transferencia H2D (182 bloques suprimidos); 241,13 s totales |

Además, la model card reporta para la corrección de movimiento de v1.1: ratio de movimiento `0.768× → 0.965×` y PSNR `12.02 → 13.20 dB` en el caso `cyberpunk_rain`.

## Requisitos de hardware

- VRAM estimada: 16–20 GB para clips completos de 5 s (1024×576 × 124f) en T2V, I2V o FL2VA, con `--reserve-vram 3.5` en GPUs físicas de 16 GB; 12 GB para pipeline end-to-end con Plato's Key; 10 GB para clips cortos de 0,9 s (640×384 × 22f) con pi-H3.
- GPUs verificadas: RTX 4090, RTX 3080 20 GB (`sm_86`), RTX 5060 Ti 16 GB (Blackwell, `cu130`), CMP 90HX 10 GB (`sm_86`).
- Cabe en GPU de consumo: sí, en RTX 3080 20 GB, RTX 4090, RTX 5060 Ti 16 GB y GPUs de 10–12 GB con los workflows reducidos.
- Opciones de despliegue: ComfyUI con `ComfyUI-OrbitX2V >= 0.5.1` (recomendado `>= 0.7.0`) y `orbit-x2v >= 0.5.1` (recomendado `>= 0.7.0`), `comfy-kitchen >= 0.2.42`; no compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.
- Modelos auxiliares necesarios: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (encoder de texto por defecto), `minimax_h3_video_vae_fp16.safetensors` (o `fast_h3_vae_noncausal_24l_bf16.safetensors`), `minimax_h3_audio_vae_fp32.safetensors`; alternativa ligera `Alissonerdx/TE-PK-Minimax-H3` (Plato's Key) con Qwen3.5-9B INT8 o 2B.
- Latencia y throughput: 575,83 s → 393,75 s para 832×480 × 124f en RTX 3080 20 GB; 241,13 s para 832×480 × 56f en CMP 90HX 10 GB.
- RAM de sistema: `>= 24 GB` recomendado en configuraciones de 12 GB de VRAM con Plato's Key.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-FL2VA v1.1 | no disponible (checkpoint 9,29 GiB) | no disponible | PSNR 41,59 dB, audio corr 0,984 (RTX 3080 20 GB); 393,75 s E2E | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| MiniMax-H3 FL2VA (base) | no disponible | no disponible | no disponible en la información proporcionada | minimax-h3-community-license-agreement | Hugging Face (`MiniMaxAI/MiniMax-H3`) |
| HunyuanVideo 1.5 | no disponible | no disponible | no disponible; la model card reporta handoff en el mismo proceso con 5,30 GiB | no disponible | no disponible |

La comparativa se limita a los modelos mencionados en la información disponible; no se han publicado datos de benchmarks comparativos entre MiniMini-H3-FL2VA y alternativas como HunyuanVideo 1.5 más allá de la verificación de liberación de memoria en el mismo proceso.

## Limitaciones y advertencias

- Requiere un runtime específico (OrbitX2V / ComfyUI-OrbitX2V) y no funciona con el nodo estándar `Load Diffusion Model` de ComfyUI; el formato W3A8/W4A8 y el ancho FFN de 14336 impiden la carga con herramientas genéricas.
- La licencia es `minimax-h3-community-license-agreement`, una licencia "other" con términos propios; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- El modelo base MiniMax-H3 no detalla parámetros totales, longitud de contexto ni composición del dataset de entrenamiento en la información disponible.
- La calidad del habla en mandarín es inferior con el encoder ligero Plato's Key; la model card recomienda el encoder 32B para habla nítida en mandarín y Plato's Key para visuales, efectos de sonido e inglés.
- El modo de 10 GB (clips de 0,9 s con pi-H3) está limitado a clips muy cortos y a 4 pasos DWD, con menor calidad que los clips completos de 5 s.
- El fallback de atención segura en `sm_86` implica que `sage_fp8_attention` no se ejecuta (0 fast / 657 fallback en RTX 3080 20 GB), por lo que la aceleración depende de `StepCache` y no de la atención FP8.
- Riesgo de alucinación visual y artefactos de movimiento: la propia v1.1 corrige un problema de ritmo lento detectado en v1.0, lo que indica que la fidelidad temporal del modelo es un punto sensible.
- La información disponible no documenta sesgos conocidos, limitaciones de idioma formales ni restricciones adicionales de producción más allá de las derivadas de la licencia y del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-FL2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-FL2VA
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Encoder ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelos auxiliares: https://huggingface.co/Comfy-Org/MiniMax-H3
- Notas de versión: `RELEASE_NOTES.md` en el repositorio de Hugging Face
- Workflows ComfyUI: `workflow_comfyui_16g.json`, `workflow_comfyui_12g_platos_key.json`, `workflow_comfyui_10g_pi_h3.json` en el repositorio de Hugging Face
