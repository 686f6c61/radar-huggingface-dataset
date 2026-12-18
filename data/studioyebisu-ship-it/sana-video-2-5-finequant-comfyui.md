# StudioYebisu-ship-it/SANA-Video-2.5-FineQuant-ComfyUI

## Resumen

SANA-Video 2.5 FineQuant ComfyUI es un paquete de cuantizaciones preparadas para ComfyUI del modelo de generación conjunta de vídeo y audio SANA-Video 2.5 (variante few-step, 16,94B parámetros) de Efficient-Large-Model, junto con el codificador de texto Qwen3-VL-4B-Instruct. El autor del repositorio es StudioYebisu-ship-it, que distribuye nueve variantes cuantizadas del DiT (entre 10,86 y 23,68 GiB) y dos codificadores de texto cuantizados (~4,0 GiB) en formato `comfy_quant`.

El objetivo es hacer viable la inferencia de un modelo de vídeo con audio estéreo a 32 kHz en GPU de consumo de 12, 16, 20-24 y 32 GB, aplicando cuantización selectiva: los bloques de vídeo (14,1B parámetros, con `K % 256 == 0`) usan ConvRot-256 Hessian-GPTQ, MSE clipping o AWQ-NVFP4, mientras que los bloques de audio (`K = 1408`) se protegen con `int8_row`, `fp8`, `mxfp8` o `bf16` para preservar la calidad de voz y audio.

Es relevante porque demuestra que es posible reducir un modelo de 16,94B a ~11 GiB con pérdidas de calidad medidas (PSNR/SSIM y Log-Mel Cosine) y ofrecer una guía explícita de qué variante usar según la VRAM disponible, algo poco habitual en el ecosistema de modelos de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con bloques de vídeo y audio separados; codificador de texto Qwen3-VL-4B-Instruct |
| Parametros totales | 16,94B (modelo conjunto vídeo + audio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (e4m3fn), MXFP8, NVFP4, INT8, W4A8, W5A8, W6A8, ConvRot-256 GPTQ, AWQ-NVFP4, int8_row, bf16 mix |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 y MiniMax-H3 Community (dual) |
| Formato de pesos | safetensors (layouts `comfy_quant` / `comfy-kitchen`) |

## Arquitectura y entrenamiento

El modelo base SANA-Video 2.5 es un modelo de difusión de tipo DiT que genera vídeo y audio estéreo a 32 kHz de forma conjunta. La arquitectura separa los bloques de vídeo (14,1B parámetros, dimensiones múltiplo de 256) de los bloques de audio (`K = 1408`), lo que permite aplicar esquemas de cuantización distintos a cada modalidad. El codificador de texto es Qwen3-VL-4B-Instruct, un modelo multimodal de 4B parámetros.

El paquete FineQuant no reentrena el modelo: aplica cuantización post-entrenamiento (PTQ) con GPTQ basado en Hessian y rotaciones ConvRot-256 sobre los bloques de vídeo, y técnicas específicas (AWQ-NVFP4, MSE clipping, `int8_row`) sobre los bloques de audio. El autor indica que se validó con generaciones comparativas de tres escenas usando la misma semilla (seed=42, 8 pasos, 1344×768, 24 FPS, 5 s), midiendo PSNR, SSIM, Latent Cosine para vídeo y Stereo Log-Mel Cosine y diferencia RMS en dB para audio. No se proporcionan datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución 1344×768, 24 FPS y duración de 5 segundos en los ejemplos.
- Generación conjunta de audio estéreo a 32 kHz sincronizado con el vídeo (text-to-audio-video).
- Generación de diálogo hablado en inglés y chino, además de efectos de sonido y música (guitarra acústica, piano, violonchelo en los ejemplos).
- Modo few-step: los ejemplos se generan con 8 pasos de difusión.
- Integración nativa con ComfyUI mediante layouts `comfy_quant` y `comfy.ops.mixed_precision_ops`.
- Codificador de texto multimodal Qwen3-VL-4B-Instruct (con capacidades de visión en su versión original).
- No se menciona soporte de tool calling, agentes ni modo thinking.

## Casos de uso

- **Generación de vídeo publicitario con audio integrado**: el modelo produce clips de 5 segundos a 1344×768 y 24 FPS con pista de audio estéreo a 32 kHz, lo que permite generar anuncios cortos con locución y música en una sola pasada sin pipeline separado de TTS.
- **Prototipado en GPU de consumo (12-16 GB)**: la variante `w4a8_mix` (10,86 GiB) o `nvfp4_fp8mix` (11,50 GiB) permite ejecutar el modelo en tarjetas como RTX 4070 Ti o RTX 4080, algo inviable con el modelo en bf16.
- **Producción en estación de trabajo de 24 GB**: la variante `int8_bf16mix` (19,20 GiB, PSNR 26,37 dB) está pensada para RTX 3090/4090 y ofrece un equilibrio calidad/VRAM con los 8 bloques superiores de vídeo y audio en bf16.
- **Generación de escenas anime con diálogo**: los ejemplos incluyen una escena anime 2D con diálogo en inglés y música, lo que muestra su uso en doblaje o cortos animados generados automáticamente.
- **Contenido en chino con audio ambiental**: la escena 2 (faro costero con habla en chino, tormenta y violonchelo) valida el soporte multilingüe para mercados de habla china.
- **Investigación en cuantización de modelos de difusión**: el repositorio publica métricas comparativas por variante (PSNR, SSIM, Mel Cosine) que sirven como referencia para estudiar el impacto de GPTQ, AWQ-NVFP4 y ConvRot-256 en modelos de vídeo-audio.
- **Pipelines ComfyUI existentes**: al usar el formato `comfy_quant`, los checkpoints se cargan directamente en flujos de ComfyUI sin conversión adicional, facilitando la integración en flujos de trabajo ya montados.

## Benchmarks y rendimiento

Métricas publicadas por el autor sobre tres escenas comparativas (seed=42, 8 pasos, 1344×768, 24 FPS, 5 s):

| Variante | Tamano (GiB) | Video PSNR (dB) | Video SSIM | Audio Mel Cos |
|---|---|---|---|---|
| nvfp4_fp8mix | 11,50 | 18,80 | 0,7235 | 0,9994 |
| w4a8_mix | 10,86 | 22,92 | 0,8520 | 0,9987 |
| w5a8_mix | 12,81 | 24,11 | 0,8842 | 0,9993 |
| w6a8 | 13,65 | 24,93 | 0,9021 | 0,9989 |
| fp8_e4m3fn | 16,09 | 23,25 | 0,8754 | 0,9997 |
| int8 | 16,11 | 25,06 | 0,9036 | 0,9989 |
| int8_bf16mix | 19,20 | 26,37 | 0,9237 | 0,9996 |
| mxfp8_bf16mix | 19,57 | 23,62 | 0,8773 | 0,9993 |
| int8_bf16hq | 23,68 | 27,90 | 0,9402 | 0,9999 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, VBench, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo DiT): entre 10,86 GiB (`w4a8_mix`) y 23,68 GiB (`int8_bf16hq`); añadir ~4,0 GiB por el codificador de texto cuantizado y el espacio de activaciones y VAE.
- GPU recomendadas por tramo según el autor:
  - 12-16 GB: `nvfp4_fp8mix` (Blackwell FP4) o `w4a8_mix` (universal).
  - 16 GB: `w5a8_mix` o `w6a8`.
  - 20-24 GB: `fp8_e4m3fn`, `int8`, `int8_bf16mix` (recomendada) o `mxfp8_bf16mix` (Blackwell).
  - 32 GB: `int8_bf16hq` (casi sin pérdida).
- Cabe en GPU de consumo: sí, desde 12 GB con las variantes w4a8/nvfp4; RTX 4090 (24 GB) admite la variante flagship `int8_bf16mix`.
- Opciones de despliegue: ComfyUI con `comfy_quant` / `comfy-kitchen` y `comfy.ops.mixed_precision_ops`; VAE de vídeo LTX-2.3 y VAE de audio MiniMax-H3.
- Latencia y throughput: no disponibles. Los ejemplos usan 8 pasos de difusión, pero no se publican tiempos por paso ni FPS de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SANA-Video 2.5 FineQuant (este) | 16,94B (DiT) + Qwen3-VL-4B | No disponible | Vídeo + audio 32 kHz | Apache-2.0 + MiniMax-H3 Community | Hugging Face, ComfyUI |
| SANA-Video 2.5 (base, bf16) | 16,94B | No disponible | Vídeo + audio 32 kHz | Apache-2.0 + MiniMax-H3 Community | Hugging Face |
| Qwen3-VL-4B-Instruct (codificador) | 4B | No disponible | Texto + visión | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos de generación de vídeo con audio (por ejemplo, Veo, Sora, Wan) en la información proporcionada.

## Limitaciones y advertencias

- Licencia dual Apache-2.0 y MiniMax-H3 Community: es necesario revisar los términos de la licencia MiniMax-H3 antes de uso comercial, ya que puede imponer restricciones adicionales.
- Las variantes más agresivas (`nvfp4_fp8mix`, `w4a8_mix`) muestran pérdidas notables de calidad de vídeo (PSNR 18,80 y 22,92 dB frente a 27,90 dB de la variante casi sin pérdida); el audio se mantiene estable en todas (Mel Cos ≥ 0,9987).
- El modelo solo soporta inglés y chino según la model card; no hay evidencia de soporte para castellano.
- Riesgo de alucinación visual y de audio inherente a los modelos de difusión: no se documentan mecanismos de mitigación.
- No se publican datos de sesgos, composición del dataset de entrenamiento ni evaluaciones de seguridad.
- El repositorio ocupa 164,2 GB por incluir las nueve variantes y los codificadores; es necesario descargar solo el checkpoint correspondiente a la VRAM objetivo.
- La variante `nvfp4_fp8mix` requiere GPU Blackwell para aprovechar FP4; en hardware anterior puede degradar o no ejecutarse.
- No se proporcionan tiempos de inferencia ni requisitos de RAM del sistema, lo que dificulta planificar despliegues en producción.
- El modelo base es una variante few-step; no se documenta el comportamiento con más pasos de difusión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StudioYebisu-ship-it/SANA-Video-2.5-FineQuant-ComfyUI
- Modelo base SANA-Video 2.5: https://huggingface.co/Efficient-Large-Model/SANA-Video_2.5
- Codificador de texto Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Licencia MiniMax-H3: https://huggingface.co/StudioYebisu-ship-it/SANA-Video-2.5-FineQuant-ComfyUI/blob/main/LICENSE_MiniMax_H3
