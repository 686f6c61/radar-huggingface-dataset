# OrientLuna/MiniMini-H3-Singularity-V3-4-bit

## Resumen

MiniMini-H3-Singularity-V3-4-bit es una cuantización no oficial de baja VRAM del checkpoint `DataifyResearch/Minimax-h3_Singularity_V3` (variante `Ref2VA` de MiniMax-H3), publicada por el usuario OrientLuna. El objetivo es comprimir el checkpoint podado en INT8 (20,97 GB / 19,53 GiB) en un único archivo safetensors de 12,75 GiB (13.694.192.488 bytes) que pueda cargarse en GPUs NVIDIA RTX 30/40/50 y DGX Spark sin nodos personalizados.

Se trata de un modelo de difusión para generación conjunta de vídeo y audio (pipeline `Ref2VA`, referencia a vídeo y audio), con un DiT de 50 bloques y un text encoder Qwen3-VL de 32B en el ecosistema MiniMax-H3. La cuantización emplea una receta mixta ConvRot LDLQ: 48 bloques en `w6a8_int8` (bordes 2 y cola 10) y 152 capas en `asym_w4a8_int8` (centro 38), calibrada sobre 6 escenas Ref2VA diversas y 4 sigmas Euler.

Su relevancia radica en que reduce el pico de VRAM del DiT de 20,29 GiB (profesor INT8) a 13,97 GiB, permitiendo inferencia en GPUs de 16 GB como la RTX 5060 Ti con fidelidad casi idéntica al profesor (correlación de vídeo 0,9775, PSNR 25,77 dB). Es una ficha de cuantización, no un modelo base nuevo: los pesos y la semántica del ajuste fino original no se modifican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de 50 bloques con text encoder Qwen3-VL 32B; pipeline Ref2VA (vídeo + audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta ConvRot LDLQ: `w6a8_int8` (48 bloques) y `asym_w4a8_int8` (152 capas); también referenciado `w6a8` y `SageFP8` en el runtime |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (`minimini-h3-singularity-v3-w4a8-ldlq-r2.safetensors`, 12,75 GiB) |

## Arquitectura y entrenamiento

El modelo base es MiniMax-H3 en su variante `Ref2VA` (referencia a vídeo y audio), un pipeline de difusión que genera vídeo y audio sincronizados a partir de una referencia. La arquitectura del DiT consta de 50 bloques; el text encoder es un Qwen3-VL de 32B cuantizado en NVFP4 AWQ (`qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`). El checkpoint original de DataifyResearch fue podado y cuantizado a INT8 (19,53 GiB); esta ficha aplica una cuantización adicional de pesos y activaciones.

La receta de cuantización es ConvRot LDLQ de rango completo, calibrada sobre 6 escenas Ref2VA diversas y 4 sigmas Euler (376.916 tokens de rango completo por capa, sin submuestreo), con SQNR medio de 20,43 dB para W4 y 31,36 dB para W6. La distribución mixta asigna `w6a8_int8` a los bloques de borde (2) y cola (10), y `asym_w4a8_int8` a los 38 bloques centrales, priorizando precisión en las zonas más sensibles del DiT. No se dispone de datos sobre el número de tokens de entrenamiento del modelo base, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de vídeo y audio sincronizados en modo Ref2VA (referencia a vídeo y audio).
- Generación de vídeo a resoluciones de 832×480 (preview rápido) y 1344×768 (alta definición).
- Generación de audio estéreo a 32 kHz (AAC) junto con el vídeo.
- Inferencia en ComfyUI estándar sin nodos personalizados mediante `Load Diffusion Model`.
- Soporte de aceleración con `Sol-Attn` (atención dispersa, tau=1.0) vía OrbitX2V v0.9.0+, con hasta 2,14× de speedup en RTX 5060 Ti.
- Soporte de `SageFP8` y `StepCache` con protección AV en OrbitX2V v0.8.0+.
- Carga en GPUs NVIDIA CUDA RTX 30/40/50 y DGX Spark.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo en la información disponible.

## Casos de uso

- Generación de vídeo con referencia visual y sonora: el pipeline Ref2VA permite producir clips de 124 frames a 24 fps y 832×480 con audio estéreo a 32 kHz a partir de una referencia, adecuado para prototipado de contenido audiovisual.
- Inferencia en GPUs de consumo de 16 GB: con 12,75 GiB de pesos y 11,92–13,97 GiB de pico de VRAM del DiT, cabe en RTX 5060 Ti 16 GB, RTX 4080/4090 y DGX Spark, habilitando generación de vídeo local sin servidores.
- Aceleración de previews con `Sol-Attn`: en RTX 5060 Ti reduce el tiempo de denoising de 249,05 s a 116,63 s (2,14×) y en RTX 4090 D de 98,62 s a 56,34 s (1,75×), útil para iteración rápida de escenas antes de render final con SDPA exacto.
- Flujos de trabajo en ComfyUI: los workflows `singularity_v3_480p_fast.json` y `singularity_v3_768p_hq.json` permiten arrastrar y soltar para generar a 480p rápido o 768p alta definición sin cambiar de checkpoint entre GPUs.
- Pipeline de generación audiovisual con text encoder offload: en VRAM ajustada (10–16 GB) se carga el Qwen3-VL 32B con `mode="auto"` y `unload_after_encode="always"`, descargándolo antes de cargar el DiT, lo que permite encadenar codificación de texto y difusión en una sola GPU.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia de fidelidad (v_corr 0,9775, audio env corr 0,9739) para validar recetas LDLQ frente al profesor INT8 en escenas holdout.

## Benchmarks y rendimiento

Fidelidad en holdout no visto (Scene D v4, Ref2VA, 832×480, 124 frames, 20 pasos, seed 4207, SDPA exacto, RTX 4090 D 24 GB):

| Modelo | Tamano | Tiempo denoising | Pico VRAM | Video PSNR ↑ | Video MAE ↓ | v_corr ↑ | Audio RMS | Audio Env Corr ↑ | Audio WAV MAE ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| INT8 Teacher (baseline) | 19,53 GiB | 108,70 s | 20,29 GiB | — | — | — | 0,01463 | — | — |
| w4a8-ldlq-r2 (este repo) | 12,75 GiB | 98,62 s | 13,97 GiB | 25,77 dB | 0,0227 | 0,9775 | 0,01519 | 0,9739 | 0,00212 |

Comparativa de aceleración (misma escena, Scene B, Ref2VA, 832×480, 124 frames, 20 pasos, seed 4207, solo denoising):

| Dispositivo | Modo | Atención | Tiempo denoising | Velocidad/paso | Pico VRAM DiT | Speedup |
|---|---|---|---:|---:|---:|---:|
| RTX 5060 Ti 16 GB | Sin acelerar | SDPA exacto | 249,05 s | 12,27 s/it | 11,92 GiB (41/50 bloques) | — |
| RTX 5060 Ti 16 GB | OrbitX2V v0.9.0+ | Sol-Attn (tau=1.0) | 116,63 s | 5,70 s/it | 12,91 GiB | 2,14× |
| RTX 4090 D 24 GB | Sin acelerar | SDPA exacto | 98,62 s | 4,04 s/it | 13,97 GiB | — |
| RTX 4090 D 24 GB | OrbitX2V v0.9.0+ | Sol-Attn (tau=1.0) | 56,34 s | 2,00 s/it | 15,05 GiB | 1,75× |

Calibración: 6 escenas Ref2VA × 4 sigmas Euler, 376.916 tokens de rango completo por capa, SQNR medio W4 = 20,43 dB y W6 = 31,36 dB. En RTX 5060 Ti 16 GB el holdout reprodujo el encuadre del profesor (248,00 s, 11,92 GiB de pico DiT, env0 = 0,9773, wav_mae = 0,00191, 0 NaN).

## Requisitos de hardware

- VRAM estimada para inferencia: 11,92 GiB de pico DiT en RTX 5060 Ti 16 GB (41/50 bloques) y 13,97 GiB en RTX 4090 D 24 GB; el text encoder Qwen3-VL 32B requiere offload en GPUs de 10–16 GB.
- GPUs recomendadas: RTX 5060 Ti 16 GB, RTX 4090 D 24 GB, DGX Spark; compatible con todas las NVIDIA CUDA RTX 30/40/50.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB con 11,92–12,91 GiB de pico DiT; en GPUs de 10–16 GB se recomienda cargar el text encoder con `mode="auto"` y `unload_after_encode="always"`.
- Opciones de despliegue: ComfyUI estándar (Load Diffusion Model), ComfyUI-OrbitX2V (OrbitX2VLoadDiT), OrbitX2V CLI/TUI v0.8.0+ (v0.9.0+ para Sol-Attn).
- Latencia y throughput: denoising de 249,05 s (SDPA) o 116,63 s (Sol-Attn) en RTX 5060 Ti 16 GB; 98,62 s (SDPA) o 56,34 s (Sol-Attn) en RTX 4090 D 24 GB, para 124 frames a 832×480 y 20 pasos.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Singularity-V3-4-bit (este repo) | 12,75 GiB | no disponible | v_corr 0,9775; PSNR 25,77 dB; 13,97 GiB pico VRAM | minimax-h3-community-license-agreement | Hugging Face, ComfyUI estándar |
| INT8 Teacher (DataifyResearch/Minimax-h3_Singularity_V3) | 19,53 GiB | no disponible | baseline; 20,29 GiB pico VRAM; 108,70 s denoising | no disponible | Hugging Face |
| MiniMax-H3 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (MiniMaxAI) |

No se dispone de datos de benchmarks de MiniMax-H3 base ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización no oficial: no procede del equipo de MiniMax ni de DataifyResearch; la fidelidad depende de la receta LDLQ y puede degradarse en escenas fuera de la distribución de calibración.
- `Sol-Attn` (atención dispersa, tau=1.0) puede introducir deriva de encuadre o trayectoria respecto a SDPA exacto; usar SDPA nativo o `SageFP8` cuando se requiera encuadre de referencia estricto.
- El workflow `singularity_v3_768p_hq.json` deriva de la plantilla 480p verificada y no ha sido benchmarkeado de extremo a extremo.
- La licencia `minimax-h3-community-license-agreement` (license: other) impone restricciones de uso comercial; es necesario revisar el archivo LICENSE antes de producción.
- El text encoder Qwen3-VL 32B exige offload en GPUs de 10–16 GB; sin esa configuración la inferencia puede fallar por falta de VRAM.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Singularity-V3-4-bit
- Modelo base (DataifyResearch): https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo base (MiniMaxAI): https://huggingface.co/MiniMaxAI/MiniMax-H3
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Demo: https://huggingface.co/OrientLuna/MiniMini-H3-Singularity-V3-4-bit/resolve/main/demos/5060ti_w4a8_ref2va_r2.mp4
- README en chino: README_zh.md (en el repositorio de Hugging Face)
