# OrientLuna/MiniMini-H3-Regen2K

## Resumen

MiniMini-H3-Regen2K es un modelo de superresolucion de video (pipeline `video-to-video`) desarrollado por OrientLuna que actua como etapa 2 de refinamiento de latentes para llevar videos generados a 1080p/2K. Se construye fusionando el modelo `Efficient-Large-Model/Open-H3-Regenerate-2K` dentro de la arquitectura MiniMax-H3, e incorpora esquemas de muestreo (schedules de sigma) disenados para preservar texto CJK/hanzi en rotulos y carteles.

El modelo se distribuye en dos variantes v1.1: una "flagship" full-width de 11,68 GiB con cuantizacion W4A8 compatible con ComfyUI estandar, y una compacta de 8,75 GiB con poda de canales y SVDQuant que requiere el runtime OrbitX2V. Su relevancia actual radica en que permite refinar videos generados a resolucion 2K con un pico de VRAM de ~19,4 GiB, verificado en una RTX 3080 de 20 GB, lo que lo hace viable en hardware de consumo alto en lugar de requerir GPUs de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion de video derivado de MiniMax-H3 y Open-H3-Regenerate-2K; refinamiento de latentes) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (asym_w4a8_int8 ConvRot) en la variante full-width; W3A8/W4A8 mixto con SVDQuant en la variante compacta |
| Idiomas soportados | No disponibles (orientado a preservacion de texto CJK: chino, japones e ingles en rotulos) |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors |

Datos adicionales de los checkpoints:

| Variante | Tamano | Formato | Motor requerido |
|---|---|---|---|
| `minimini-h3-regen2k-fullwidth-w4a8-v1.1.safetensors` | 11,68 GiB | Full-width 14336, W4A8 puro | ComfyUI estandar (`Load Diffusion Model` + comfy-kitchen) y OrbitX2V >= 0.5.1 |
| `minimini-h3-regen2k-svdq-v1.1.safetensors` | 8,75 GiB | Poda [8960, 14336], W3A8/W4A8 mixto + SVDQuant | Solo OrbitX2V >= 0.5.1 (no soportado por ComfyUI estandar) |

## Arquitectura y entrenamiento

El modelo es un refinador de latentes de etapa 2 que se integra en el pipeline de generacion de video MiniMax-H3. Toma el resultado de una etapa previa (Stage-1 FL2VA) y, tras un `LatentUpscaler` 3D conv, aplica el refinamiento Regen2K para producir video a 1080p/2K. La variante compacta emplea poda de canales (de 14336 a 8960) combinada con SVDQuant y cuantizacion mixta W3A8/W4A8; la full-width mantiene el ancho completo con cuantizacion W4A8 asimetrica (`asym_w4a8_int8 ConvRot`).

En la version v1.1 se reentreno la variante podada con supervision de gradiente espacial y laplaciano para eliminar el emborronamiento observado en v1.0 a 1080p, y se introdujo la variante full-width con aproximadamente el doble de nitidez en microtextura. El modelo se acompana de perfiles de sigma (`regen_profiles.json`) con schedules `balanced` ([0.50, 0.30, 0.12, 0.0]), `text_preserve` ([0.30, 0.18, 0.08, 0.0]) y `creative`, orientados a mantener legible el texto CJK. No se dispone de datos sobre numero de tokens, composicion del dataset de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Superresolucion de video de etapa 2: refinamiento de latentes de 1088 a 1080p/2K con recorte automatico.
- Preservacion de texto CJK/hanzi en rotulos y carteles (ejemplos citados: 居酒屋, ラーメン, RAMEN) mediante schedules especificos.
- Compatibilidad con LoRA de la comunidad al 100% en la variante full-width.
- Flujo de dos etapas: Stage-1 FL2VA, LatentUpscaler, Stage-2 Regen2K y VAE rapido no causal de 24 capas.
- Soporte de streaming multi-etapa en OrbitX2V >= 0.5.5.
- Generacion de video a partir de un fotograma clave (first-frame keyframe) con prompt de texto.
- No se indican capacidades de tool calling, agentes, razonamiento multi-paso ni otros dominios.

## Casos de uso

- Refinamiento de video generado por IA a 1080p: se usa como etapa 2 tras la generacion inicial, aplicando el `LatentUpscaler` y el schedule `balanced` para obtener detalle nitido en microtextura.
- Produccion de video con rotulacion en chino o japones: el schedule `text_preserve` mantiene legibles letreros y carteles, util para escenas ambientadas en entornos asiaticos.
- Postproduccion en ComfyUI: la variante full-width se integra directamente con el nodo `Load Diffusion Model` y el workflow `workflow_comfyui_1080p_balanced.json`, sin requerir runtimes adicionales.
- Despliegue en hardware de consumo: con un pico de ~19,4 GiB de VRAM verificado en RTX 3080 de 20 GB, permite refinar clips 1920x1080 de 124 fotogramas en unos 944 s.
- Pipelines de video-to-video con control de memoria: la variante compacta de 8,75 GiB reduce el uso de VRAM y RAM de host (14,42 GiB de pico en refinamiento) para entornos con presupuesto ajustado.
- Investigacion en superresolucion de video: los schedules configurables y las comparativas 1:1 publicadas permiten evaluar el efecto de la cuantizacion y la poda sobre la nitidez.
- Prototipado de escenas anime/cel-shading a 1080p: los demos incluyen escenas de cel-shading de 56 fotogramas con comparativa de tres vias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento disponibles son operativos:

| Metrica | Valor |
|---|---|
| Resolucion y duracion verificadas | 1920x1080 x 124 fotogramas |
| Tiempo de ejecucion | 943,66 s |
| Pico de VRAM | 19,355 GiB |
| GPU de verificacion | RTX 3080 20 GB |
| Nitidez relativa (full-width vs v1.0) | ~2x en microtextura |
| Nitidez variante podada | 1,060x (demo cel-shading) |
| Pico de RAM de host (variante podada) | 14,42 GiB |

## Requisitos de hardware

- VRAM estimada: pico de 19,355 GiB para el pipeline completo de dos etapas a 1080p; la variante podada reduce el consumo respecto a la full-width.
- GPU recomendadas: NVIDIA con CUDA; verificado en RTX 3080 de 20 GB. No se especifican otras GPU.
- Cabe en GPU de consumo: si, en RTX 3080 de 20 GB; en GPU de 16 GB se recomienda `--reserve-vram 3.5`.
- Opciones de despliegue: ComfyUI (variante full-width), ComfyUI-OrbitX2V y CLI `orbit-x2v` >= 0.5.1 (ambas variantes); requiere `comfy-kitchen >= 0.2.42`.
- Latencia y throughput: 943,66 s para 124 fotogramas a 1920x1080 en RTX 3080 20 GB (aproximadamente 7,6 s por fotograma en ese entorno).
- Modelos auxiliares necesarios: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_fp16.safetensors`, `minimax_h3_audio_vae_fp32.safetensors` (de Comfy-Org/MiniMax-H3) y `minimax_h3_latent_upscaler_3d_conv_v1_bf16.safetensors`, `fast_h3_vae_noncausal_24l_bf16.safetensors` (de Efficient-Large-Model/Open-H3-Regenerate-2K).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniMini-H3-Regen2K v1.1 (full-width) | Refinador de latentes video 2K | 11,68 GiB | No disponible | ~2x nitidez vs v1.0; 19,4 GiB pico | minimax-h3-community-license-agreement | Hugging Face, ModelScope |
| MiniMini-H3-Regen2K v1.1 (SVDQuant) | Refinador de latentes video 2K | 8,75 GiB | No disponible | 1,060x nitidez en demo; 14,42 GiB RAM pico | minimax-h3-community-license-agreement | Hugging Face, ModelScope |
| Efficient-Large-Model/Open-H3-Regenerate-2K | Modelo base de refinamiento 2K | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| MiniMaxAI/MiniMax-H3 | Modelo base de generacion de video | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros superresolutores de video de la misma categoria.

## Limitaciones y advertencias

- La variante compacta SVDQuant no funciona con el nodo `Load Diffusion Model` de ComfyUI estandar; requiere OrbitX2V >= 0.5.1.
- Requiere entorno NVIDIA CUDA, ComfyUI actualizado y `comfy-kitchen >= 0.2.42`; la version >= 0.5.5 corrige la carga de pesos en Windows y el prefetch SVDQuant en ComfyUI 0.48/0.49.
- Es un modelo de etapa 2: no genera video por si solo, necesita un pipeline previo (Stage-1 FL2VA) y modelos auxiliares (VAE, upscaler, Qwen3-VL 32B).
- La licencia `minimax-h3-community-license-agreement` es de tipo comunitario y no estandar; hay que revisar sus terminos antes de uso comercial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni cobertura linguistica fuera del texto CJK/ingles en rotulos.
- El repo ocupa 31,4 GB en total, lo que implica requisitos de almacenamiento considerables.
- Los datos de entrenamiento y la arquitectura interna no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Regen2K
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Regen2K
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base Open-H3-Regenerate-2K: https://huggingface.co/Efficient-Large-Model/Open-H3-Regenerate-2K
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
