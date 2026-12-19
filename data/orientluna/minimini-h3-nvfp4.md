# OrientLuna/MiniMini-H3-NVFP4

## Resumen

MiniMini-H3-NVFP4 es una versión cuantizada en NVFP4 del modelo MiniMax-H3 de MiniMaxAI, orientada a generación de vídeo a partir de imagen (image-to-video) con audio sincronizado. El autor, OrientLuna, publica dos checkpoints (`FL2VA` y `Ref2VA`) de 11,95 GiB cada uno, cuantizados con NVFP4 nativo de Blackwell y SVDQuant con rango 32 sobre las capas FFN de ancho completo (14336) en los 50 bloques del modelo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de generación de vídeo y audio de gran tamaño en GPUs consumer de la serie RTX 50 (Blackwell, `sm_120`) con 16 GB de VRAM, e incluso bajo un límite simulado de 12 GB si se sustituye el codificador de texto de 32B por el conjunto "Plato's Key" basado en Qwen3.5-2B/9B. No es un modelo de lenguaje: es un modelo de difusión para vídeo con audio, por lo que las capacidades de texto, razonamiento o código no aplican.

El modelo requiere obligatoriamente el runtime OrbitX2V (CLI o extensión de ComfyUI) y no funciona en GPUs anteriores a Blackwell sin recurrir a otras builds del mismo autor (W4A8/W3A8). Los idiomas soportados no están declarados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo con audio (DiT, 50 bloques, FFN de ancho completo 14336); cuantización NVFP4 + SVDQuant r=32 |
| Parametros totales | no disponible (dos checkpoints de 11,95 GiB cada uno en NVFP4) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo (Blackwell) con SVDQuant r=32; builds alternativas del autor en W4A8/W3A8 para GPUs pre-Blackwell |
| Idiomas soportados | no disponible (la model card menciona diálogo en inglés y mandarín en los ejemplos) |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (repo de 25,7 GB; checkpoints de 11,95 GiB) |

## Arquitectura y entrenamiento

MiniMini-H3-NVFP4 es una cuantización de MiniMax-H3, un modelo de difusión tipo DiT para generación de vídeo con audio sincronizado. La cuantización emplea NVFP4 nativo de Blackwell combinado con SVDQuant con rango 32 aplicado a las capas FFN de ancho completo (14336) en los 50 bloques, con auditoría estricta que reporta 0 claves base ausentes y 0 inesperadas. El modelo se distribuye en dos variantes: `FL2VA` (first-last frame to video+audio) y `Ref2VA` (reference to video+audio).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card se centra en la cuantización y el despliegue, no en el entrenamiento del modelo base. La innovación técnica destacable es la ejecución NVFP4 nativa mediante `scaled_mm_nvfp4` sin fallbacks a `dequantize_nvfp4`, junto con optimizaciones de runtime: atención SageFP8, StepCache con guarda de deriva de audio (`audio_drift_guard`) y decodificación VAE rápida (`OrbitX2VFastVAEDecode` con VAE de 24 capas en INT8).

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con dos variantes: `FL2VA` (primer y último fotograma) y `Ref2VA` (vídeo de referencia).
- Generación de audio sincronizado con el vídeo, incluyendo diálogo hablado (inglés y mandarín en los ejemplos de la model card) y efectos de sonido ambientales.
- Generación multi-imagen con 20 pasos de muestreo (`simple`/`euler`, `BasicGuider`).
- Ejecución bajo límites estrictos de VRAM: 12,0–13,8 GiB en etapa 2 con `keep=44/50` bloques, y E2E completo bajo un límite externo simulado de 12 GB con "Plato's Key".
- Aceleración opcional con SageFP8, StepCache y VAE rápida (hasta 1,72× E2E según telemetría del autor).
- No dispone de capacidades de texto, razonamiento, código, tool calling ni agentes: es un modelo de generación audiovisual.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo con audio sincronizado (por ejemplo, diálogo breve en inglés) en 20 pasos, adecuado para prototipado rápido de anuncios en GPUs de 16 GB.
- Interpolación de primer y último fotograma (`FL2VA`): útil para animar transiciones entre dos imágenes fijas en flujos de postproducción o storyboards.
- Vídeo de referencia a vídeo con audio (`Ref2VA`): permite transferir estilo o movimiento de un clip de referencia y añadir diálogo sincronizado, aplicable a doblaje o reestilización.
- Prototipado en equipos con RTX 5060 Ti 16 GB: el modelo cabe en VRAM consumer con 12,0–13,8 GiB en etapa 2, lo que facilita iteración local sin GPUs de datacenter.
- Integración en ComfyUI: el flujo `workflow_comfyui_16g.json` permite a artistas y equipos de contenido generar clips sin escribir código, cargando los pesos vía `OrbitX2VLoadDiT` o `OrbitX2VLoadH3UNET`.
- Despliegue con presupuesto de 12 GB: combinado con "Plato's Key" (Qwen3.5-2B/9B INT8) y 24 GB de RAM de host, permite ejecutar el pipeline completo en equipos con 12 GB de VRAM, útil para entornos con hardware limitado.
- Evaluación de cuantización NVFP4: el modelo sirve como referencia para medir el impacto de NVFP4 + SVDQuant r=32 en calidad audiovisual (28,42 dB PSNR reportado en el escenario Dawn Viaduct).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje. La model card sí incluye telemetría de rendimiento en RTX 5060 Ti 16 GB para `832×480 × 124f` a 20 pasos:

| Escenario | Baseline (Exact + FP16 VAE) | v0.7.0 (SageFP8 + AV StepCache + FastVAE) | Ganancia |
|---|---|---|---|
| FL2VA NVFP4 (Dawn Viaduct) | 276,89 s (DiT 248,30 s, VAE 21,74 s) | 161,28 s (DiT 149,17 s, VAE 6,25 s) | 1,72× E2E (−41,8 %), PSNR 28,42 dB |
| Ref2VA NVFP4 (Terminal Arrival A+V Speech) | 276,93 s (DiT 248,78 s, VAE 21,36 s) | 166,07 s (DiT 153,92 s, VAE 6,21 s) | 1,67× E2E, RMS de audio 0,1442 |

## Requisitos de hardware

- VRAM estimada: 12,0–13,8 GiB en etapa 2 con `keep=44/50` bloques; 11,95 GiB por checkpoint; E2E completo verificado bajo un límite externo simulado de 12 GB (11,964 GiB libres) con "Plato's Key" y al menos 24 GB de RAM de host.
- GPU recomendadas: RTX 5060 Ti 16 GB (`sm_120`, hardware probado); DGX Spark (`sm_121`) es objetivo pendiente de verificación en dispositivo.
- GPUs consumer: sí, en RTX 50-series de 16 GB; en GPUs pre-Blackwell (`sm_86`/`sm_89`) el autor recomienda builds alternativas (MiniMini-H3-FastOmni, TriPrism, FL2VA v1.1, Ref2VA v1.1 en W4A8/W3A8).
- Opciones de despliegue: CLI `OrientLuna/OrbitX2V` (>= 0.7.0 recomendado, mínimo >= 0.5.7) y ComfyUI con `OrientLuna/ComfyUI-OrbitX2V` (>= 0.7.0 recomendado) y `comfy-kitchen >= 0.2.42`; ComfyUI probado en v0.47.0, v0.49.0 y master (`d01a947`).
- Latencia y throughput: 161,28 s (FL2VA) y 166,07 s (Ref2VA) para un clip de 832×480×124f a 20 pasos en RTX 5060 Ti 16 GB con las optimizaciones v0.7.0.
- Modelos complementarios: codificador de texto `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (16 GB+) o "Plato's Key" (Qwen3.5-2B/9B + LoRA de visión, 12 GB); VAEs `minimax_h3_video_vae_fp16.safetensors` o Fast 24L VAE, y `minimax_h3_audio_vae_fp32.safetensors`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El autor menciona builds alternativas del mismo modelo base para otras arquitecturas (MiniMini-H3-FastOmni, TriPrism, FL2VA v1.1, Ref2VA v1.1 en W4A8/W3A8), pero no se ofrecen métricas comparativas entre ellas ni frente a otros modelos de generación de vídeo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-NVFP4 | no disponible (11,95 GiB por checkpoint) | no disponible | 161–166 s por clip 832×480×124f en RTX 5060 Ti | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Requiere hardware Blackwell (`sm_120`) y el runtime OrbitX2V; en GPUs pre-Blackwell no funciona sin builds alternativas del autor.
- La licencia es la "minimax-h3-community-license-agreement", no una licencia open source estándar; deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de producción.
- El E2E completo con 12 GB es una simulación mediante ocupación externa de CUDA, no una verificación en hardware físico de 12 GB; el E2E de `Ref2VA` a 12 GB está pendiente de verificación.
- Con "Plato's Key" (Qwen3.5-2B) la calidad es inferior para diálogo en mandarín; el autor recomienda el codificador de 32B para habla nítida en mandarín.
- El guardado de deriva de audio (`audio_drift_guard`) puede vetar pasos de caché (6 vetos en el ejemplo de Ref2VA), lo que afecta al rendimiento.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados más allá de los ejemplos en inglés y mandarín.
- El repo ocupa 25,7 GB y requiere modelos complementarios (codificador de texto, VAEs) que añaden VRAM y espacio en disco.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-NVFP4
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-NVFP4
- Repositorio CLI OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Extensión ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Codificador de texto alternativo "Plato's Key": https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
