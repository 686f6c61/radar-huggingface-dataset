# OrientLuna/MiniMini-H3-Regen2K

## Resumen

MiniMini-H3-Regen2K (v1.1) es un conjunto de checkpoints de refinamiento latente en etapa 2 para superresolucion de video a 1080p/2K, desarrollado por OrientLuna. Se construye fusionando el modelo Efficient-Large-Model/Open-H3-Regenerate-2K dentro de MiniMax-H3, con el objetivo de eliminar el emborronamiento que presentaba la version v1.0 en 1080p y preservar texto CJK (chino, japones, ingles) en rotulos y carteles.

El modelo se distribuye en dos variantes con requisitos de motor distintos: una variante "full-width" W4A8 de 11,68 GiB compatible con ComfyUI estandar, y una variante compacta podada con SVDQuant de 8,75 GiB que requiere OrbitX2V. El pipeline asociado es video-to-video, orientado a refinamiento de latentes tras una primera etapa de generacion FL2VA, con soporte para escalado de latentes y VAE rapido de 24 capas.

Su relevancia actual radica en que ofrece una via de superresolucion de video 1080p/2K verificada en hardware consumer (RTX 3080 de 20 GB), con picos de VRAM de 19,355 GiB para clips de 1920x1080 x 124 fotogramas, y con preservacion de texto CJK mediante perfiles de sigma especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de refinamiento latente sobre MiniMax-H3; se menciona ConvRot en la variante W4A8) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (asym_w4a8_int8), W3A8/W4A8 mixto con SVDQuant en la variante podada |
| Idiomas soportados | No disponibles (preservacion de texto CJK: chino, japones, ingles) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors |
| Tamano del repo | 31,4 GB |
| Pipeline | video-to-video |
| Libreria | minimax-h3 |
| Modelo base | MiniMaxAI/MiniMax-H3 y Efficient-Large-Model/Open-H3-Regenerate-2K |
| Descargas | 157 |
| Likes | 0 |
| Creado | 2026-12-04 |
| Actualizado | 2026-12-14 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MiniMax-H3 ni el numero de parametros o tokens de entrenamiento. Lo que si se describe es que MiniMini-H3-Regen2K es un checkpoint de refinamiento latente de etapa 2 que fusiona Open-H3-Regenerate-2K dentro de MiniMax-H3. La variante full-width emplea una representacion de ancho completo de 14336 con cuantizacion asimetrica W4A8 (asym_w4a8_int8) y ConvRot. La variante compacta poda la matriz a [8960, 14336] y aplica cuantizacion mixta W3A8/W4A8 junto con SVDQuant.

El entrenamiento de la version v1.1 anade supervision con gradiente espacial y laplaciano a la variante podada, lo que segun la model card elimina el emborronamiento de la v1.0 en 1080p y produce microdetalle aproximadamente 2 veces mas nitido en la variante full-width. No se especifican datos sobre RLHF, DPO, composicion del dataset ni numero de tokens de entrenamiento.

## Capacidades

- Superresolucion y refinamiento de video a 1080p y 2K en etapa 2 del pipeline.
- Video-to-video: refinamiento de latentes generados por una etapa previa FL2VA.
- Preservacion de texto CJK (chino, japones, ingles) en rotulos y carteles mediante perfiles de sigma (`balanced`, `text_preserve`, `creative`).
- Compatibilidad con LoRA de la comunidad al 100 % en la variante full-width.
- Integracion con ComfyUI (variante full-width mediante `Load Diffusion Model` + `comfy-kitchen`) y con OrbitX2V / ComfyUI-OrbitX2V (ambas variantes, version >= 0.5.1).
- Pipeline de dos etapas con LatentUpscaler y VAE rapido no causal de 24 capas (Fast 24L VAE).
- Recorte automatico 1088 a 1080.
- No se documentan capacidades de tool calling, agentes, razonamiento textual ni vision en el sentido VLM.

## Casos de uso

- Superresolucion de video generado a 1080p: tras una etapa FL2VA que produce latentes de baja resolucion, el modelo refina a 1080p con microdetalle nitido; la variante full-width ofrece aproximadamente 2 veces mas nitidez de microtextura que la v1.0.
- Restauracion de rotulos y carteles con texto CJK: usando el perfil `text_preserve` (`[0.30, 0.18, 0.08, 0.0]`) se mantienen legibles letreros como "居酒屋", "ラーメン" o "RAMEN" en escenas generadas.
- Produccion de clips 1080p en hardware consumer: el pipeline de dos etapas esta verificado en RTX 3080 de 20 GB para 1920x1080 x 124 fotogramas con un pico de 19,355 GiB y 943,66 s de tiempo total.
- Refinamiento de video en flujos ComfyUI: la variante full-width se carga directamente con `Load Diffusion Model` y `comfy-kitchen >= 0.2.42`, lo que permite integrarla en workflows existentes de ComfyUI sin motores adicionales.
- Despliegue con restricciones de VRAM y RAM: la variante podada de 8,75 GiB con SVDQuant reduce el pico de refinamiento a 14,42 GiB, adecuada para GPUs de 16 GB con `--reserve-vram 3.5`.
- Pipelines de video-to-video con escalado de latentes: combinando `minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors` y `fast_h3_vae_noncausal_24l_bf16.safetensors` se encadena Stage-1 FL2VA, LatentUpscaler, Stage-2 Regen2K y Fast 24L VAE.
- Investigacion en cuantizacion de modelos de difusion: las dos variantes (W4A8 full-width y W3A8/W4A8 mixto con SVDQuant) permiten comparar calidad frente a compresion en tareas de superresolucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a `RELEASE_NOTES.md` para metricas completas, no incluidas en la informacion proporcionada.

Datos de rendimiento operativo disponibles:

| Metrica | Valor |
|---|---|
| Resolucion y duracion verificadas | 1920x1080 x 124 fotogramas |
| Tiempo total (RTX 3080 20 GB) | 943,66 s |
| Pico de VRAM | 19,355 GiB |
| Pico de refinamiento (variante podada) | 14,42 GiB |
| Pico de refinamiento (variante full-width, demo) | 14,49 GiB |
| Pico de refinamiento (variante podada, demo) | 12,92 GiB |
| SSIM full-width vs podada (demo) | 0,9985 |
| Nitidez relativa full-width (demo) | 1,056x |
| Nitidez relativa podada (demo) | 1,060x |

## Requisitos de hardware

- VRAM estimada: pico de 19,355 GiB para el pipeline completo de dos etapas a 1920x1080 x 124 fotogramas en RTX 3080 de 20 GB; pico de refinamiento de 14,42 GiB con la variante podada y 14,49 GiB con la full-width en demos.
- GPU recomendadas: RTX 3080 de 20 GB verificada; en GPUs de 16 GB se recomienda `--reserve-vram 3.5`; no se especifican A100 ni H100.
- Cabe en GPU consumer: si, verificado en RTX 3080 de 20 GB; en 16 GB con la variante podada y reserva de VRAM.
- Entorno: GPU NVIDIA con CUDA, ComfyUI actualizado y `comfy-kitchen >= 0.2.42`.
- Opciones de despliegue: ComfyUI estandar (solo variante full-width), ComfyUI-OrbitX2V y OrbitX2V CLI (>= 0.5.1, >= 0.5.4 recomendado para streaming multi-etapa). La variante podada no es compatible con `Load Diffusion Model` de ComfyUI estandar.
- Latencia y throughput: 943,66 s para 124 fotogramas a 1920x1080 en RTX 3080 20 GB con el pipeline de dos etapas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Regen2K (v1.1) | No disponible | No disponible | Pico 19,355 GiB en RTX 3080 20 GB; SSIM 0,9985 full-width vs podada | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| Efficient-Large-Model/Open-H3-Regenerate-2K | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| MiniMaxAI/MiniMax-H3 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere GPU NVIDIA con CUDA; no se documenta soporte para otros aceleradores.
- La variante podada de 8,75 GiB no funciona con `Load Diffusion Model` de ComfyUI estandar; exige OrbitX2V >= 0.5.1.
- La licencia es `minimax-h3-community-license-agreement` (licencia "other"); deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de desplegar en produccion.
- El modelo es un checkpoint de refinamiento de etapa 2, no un generador autonomo: necesita modelos companeros (Qwen3VL 32B NVFP4 AWQ, VAE de video FP16, VAE de audio FP32, LatentUpscaler 3D Conv BF16 y Fast 24L VAE) para funcionar.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad subjetiva mas alla de las demos publicadas.
- Los datos de rendimiento provienen de una unica configuracion verificada (RTX 3080 20 GB, 1920x1080 x 124 fotogramas); no se garantiza el mismo comportamiento en otras GPUs o resoluciones.
- El repo ocupa 31,4 GB, lo que implica requisitos de almacenamiento considerables.
- No se especifican idiomas soportados formalmente; la preservacion de texto CJK se limita a los perfiles de sigma incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Regen2K
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Open-H3-Regenerate-2K: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Modelos companeros Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Notas de version (RELEASE_NOTES.md): https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K/blob/main/RELEASE_NOTES.md
- Perfiles de sigma (regen_profiles.json): https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K/blob/main/regen_profiles.json
- Workflow ComfyUI 1080p: https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K/blob/main/workflow_comfyui_1080p_balanced.json
