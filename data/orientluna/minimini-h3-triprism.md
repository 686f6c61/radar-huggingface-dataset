# OrientLuna/MiniMini-H3-TriPrism

## Resumen

MiniMini-H3-TriPrism (`v1.0`) es una versión destilada y cuantizada de un modelo de generación de vídeo con audio (pipeline image-to-video) derivado de un merge comunitario de tres variantes del modelo MiniMax-H3: Sulphur-3, 10Eros-Max y Singularity, con aceleración de 8 pasos DMAD/PDMD. Lo publica el usuario OrientLuna en Hugging Face y ModelScope, y su propósito es reducir los requisitos de VRAM del modelo original sin perder calidad perceptual.

El checkpoint ocupa 13,05 GiB y emplea un formato mixto de cuantización W6W4 (`w6a8_int8` + `asym_w4a8_int8`) combinado con SVDQuant de rango 32 (200 adaptadores) sobre los 50 bloques del transformer, con un ancho de FFN de 14336. Frente al checkpoint upstream INT8-ConvRot de 19,6 GiB, reduce el uso de VRAM en Stage-2 alrededor de un 30 %, lo que permite ejecutar la generación en GPUs de 16 GB y, con un text encoder ligero alternativo, en GPUs de 12 GB.

Su relevancia actual radica en que hace accesible la generación de vídeo con audio sincronizado en hardware de consumo, manteniendo la compatibilidad con el ecosistema ComfyUI y con el runtime OrbitX2V. El modelo está orientado a la generación a partir de una imagen (first-frame) con prompt textual, con soporte de diálogo hablado y efectos de sonido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (derivado de MiniMax-H3) con cuantización mixta W6W4 y SVDQuant r=32; 50 bloques, FFN width 14336 |
| Parametros totales | no disponible (peso del checkpoint: 13,05 GiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión image-to-video, no basado en contexto textual largo) |
| Tipos de cuantizacion | Mixed-W6W4 (`w6a8_int8` + `asym_w4a8_int8`) + SVDQuant r=32 (200 adaptadores), `adaln_t_table` de rango 8 |
| Idiomas soportados | no disponible (el prompt admite inglés; el modelo card recomienda el text encoder de 32B para mandarín nítido) |
| Licencia | MiniMax H3 Community License Agreement (`license: other`) |
| Formato de pesos | safetensors (`triprism_fullwidth_mixed_w6_w4_svdq32_distilled.safetensors`) |
| Tamano del repo | 14,0 GB |
| Pipeline | image-to-video (con generación de audio) |
| Modelo base | MiniMaxAI/MiniMax-H3, SulphurAI/Sulphur-3 |
| Runtime requerido | OrbitX2V / ComfyUI-OrbitX2V >= 0.5.5, ComfyUI >= 0.47.0, `comfy-kitchen >= 0.2.42` |
| Descargas | 762 |

## Arquitectura y entrenamiento

El modelo es un derivado destilado de un merge comunitario de tres variantes de MiniMax-H3 (Sulphur-3, 10Eros-Max y Singularity) al que se ha aplicado aceleración de 8 pasos mediante DMAD/PDMD. La arquitectura subyacente es un transformer de difusión para generación de vídeo con audio, con 50 bloques y un ancho de FFN de 14336 en todos ellos. Sobre esa base se ha aplicado una cuantización mixta W6W4 (pesos de 6 y 4 bits con activaciones int8, en modalidades simétrica y asimétrica) junto con SVDQuant de rango 32, que introduce 200 adaptadores de bajo rango para compensar la pérdida de precisión. La tabla `adaln_t_table` se almacena con rango 8.

El proceso de destilación reduce el número de pasos de muestreo a 8 con un scheduler `simple`, sampler `euler` y `BasicGuider` con CFG=1.0. El modelo card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; estos datos figuran como no disponibles. La innovación técnica destacable es la combinación de cuantización mixta de pesos con SVDQuant y un streamer de bloques (`FixedSlotBlockStreamer` con `keep=21-22/50` bloques en un presupuesto de 11,2 GiB) que permite mantener residente solo una parte de los bloques en GPUs de 12 GB, recuperando residencia con `auto_rebind=True`.

## Capacidades

- Generación de vídeo a partir de una imagen inicial (image-to-video / first-frame) con prompt textual.
- Generación de audio sincronizado con el vídeo, incluyendo diálogo hablado y efectos de sonido (SFX).
- Sincronización labial (lip-sync) en escenas de diálogo, según los benchmarks reportados.
- Generación en 8 pasos de muestreo con CFG=1.0, lo que reduce el coste computacional frente a muestreos más largos.
- Soporte de prompts en inglés; el modelo card recomienda el text encoder de 32B para mandarín nítido y el encoder ligero Plato's Key para inglés, SFX y visuales.
- Compatibilidad con el ecosistema ComfyUI mediante los workflows proporcionados (16 GB y 12 GB).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento; el modelo es de difusión para vídeo, no un LLM conversacional.

## Casos de uso

- Generación de vídeo publicitario a partir de un keyframe: el modelo produce clips de 832×480 con audio sincronizado en 8 pasos, adecuado para prototipado rápido de anuncios o piezas cortas donde se parte de una imagen de referencia.
- Creación de escenas de diálogo con lip-sync: los benchmarks `FL2VA` de dos tomas muestran sincronización labial y audio con pico de -0,36 dBFS, lo que lo hace útil para cortos animados o escenas con personajes hablando.
- Producción de contenido para redes sociales en hardware de consumo: al caber en GPUs de 16 GB (y en 12 GB con el encoder ligero), permite a creadores individuales generar vídeo con audio sin infraestructura de datacenter.
- Efectos de sonido generados junto al vídeo: la generación de SFX integrada evita pipelines separados de audio, útil para animáticas y previsualizaciones.
- Integración en flujos ComfyUI existentes: los workflows `workflow_comfyui_16g.json` y `workflow_comfyui_12g_platos_key.json` permiten incorporar el modelo a pipelines de postproducción ya basados en ComfyUI.
- Investigación sobre cuantización de modelos de difusión: el checkpoint sirve como caso de estudio de cuantización mixta W6W4 + SVDQuant con métricas de calidad frente al modelo INT8 de referencia (22,74 dB / SSIM 0,941 y 24,64 dB / SSIM 0,966).
- Despliegue en estaciones de trabajo con 12 GB de VRAM: mediante `orbit-x2v >= 0.5.5` y el encoder Plato's Key, se puede ejecutar el pipeline completo en GPUs de 12 GB con 24-32 GB de RAM de sistema.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo card y comparan el checkpoint de 13,05 GiB con el upstream INT8-ConvRot de 20 GiB, a 832×480 y 8 pasos con CFG=1.0.

| Benchmark | Upstream 20 GiB INT8-ConvRot | MiniMini-H3-TriPrism (13,05 GiB) | Calidad vs 20 GiB INT8 | Notas |
|---|---|---|---|---|
| `FL2VA` Shot 1 (Huaqiang) | 20,48 GiB VRAM | 14,32 GiB VRAM | 22,74 dB / SSIM 0,941 | Pico de audio -0,36 dBFS; linework de tinta nítido y lip-sync |
| `FL2VA` Shot 2 (Vendor) | 20,28 GiB VRAM | 14,03 GiB VRAM | 24,64 dB / SSIM 0,966 | Elimina subtítulos alucinados observados en el upstream INT8 Shot 2 (-4,11 dBFS) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de generación de vídeo y no de un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,03-14,32 GiB en Stage-2 con el text encoder Qwen3-VL-32B NVFP4-AWQ (tier de 16 GB); 11,2 GiB de presupuesto para Stage-2 con `FixedSlotBlockStreamer` (`keep=21-22/50` bloques) en el tier de 12 GB.
- GPU recomendadas: NVIDIA con CUDA; el modelo card verifica 16 GB físicos y 12 GB con streaming. No se especifican modelos concretos de GPU (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB; en GPUs de 12 GB requiere el encoder ligero Plato's Key (Qwen3.5-9B INT8 con 8,55-8,90 GiB o Qwen3.5-2B con 3,53-4,18 GiB) y 24-32 GB de RAM de sistema.
- Opciones de despliegue: ComfyUI (>= 0.47.0) con el plugin ComfyUI-OrbitX2V (>= 0.5.5), o el runtime CLI OrbitX2V (>= 0.5.5) con `orbit-x2v dense`; requiere `comfy-kitchen >= 0.2.42`. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo de difusión.
- Latencia y throughput estimados: no disponibles. El modelo card indica 8 pasos de muestreo con scheduler `simple`, sampler `euler` y CFG=1.0, pero no reporta tiempos por clip.
- Modelos complementarios necesarios (de `Comfy-Org/MiniMax-H3`): `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `minimax_h3_audio_vae_fp32.safetensors`.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-TriPrism (13,05 GiB) | 13,05 GiB, 50 bloques, FFN 14336 | no aplica (image-to-video) | 22,74 dB / SSIM 0,941 (Shot 1); 24,64 dB / SSIM 0,966 (Shot 2) frente a INT8 de 20 GiB | MiniMax H3 Community License Agreement | Hugging Face y ModelScope |
| Upstream MiniMax-H3 INT8-ConvRot (20 GiB) | 19,6 GiB | no aplica | Referencia de calidad en los benchmarks del modelo card | MiniMax H3 Community License Agreement | Comfy-Org/MiniMax-H3 |
| Sulphur-3 (modelo base) | no disponible | no disponible | no disponible | no disponible | SulphurAI/Sulphur-3 |
| 10Eros-Max / Singularity (componentes del merge) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes de la misma familia MiniMax-H3 documentadas en la información proporcionada; no se dispone de datos de modelos de vídeo de otras familias (por ejemplo, modelos de difusión de vídeo de otros proveedores) para comparar en igualdad de condiciones.

## Limitaciones y advertencias

- Requiere un runtime específico: no es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI; necesita ComfyUI-OrbitX2V u OrbitX2V >= 0.5.5, ComfyUI >= 0.47.0 y `comfy-kitchen >= 0.2.42`. Cargarlo con herramientas estándar fallará.
- Restricciones de licencia: se distribuye bajo la MiniMax H3 Community License Agreement (`license: other`), con términos comunitarios que deben revisarse antes de cualquier uso comercial.
- Riesgo de alucinación: el modelo card documenta que el upstream INT8 generó subtítulos no deseados en el Shot 2; aunque esta versión los elimina según el autor, persiste el riesgo de artefactos textuales o visuales no solicitados en prompts complejos.
- Idiomas: el soporte de mandarín nítido depende del text encoder de 32B (tier de 16 GB); con el encoder ligero Plato's Key en 12 GB se recomienda inglés, SFX y visuales.
- Calidad dependiente de la cuantización: la cuantización mixta W6W4 + SVDQuant introduce pérdida frente al modelo en precisión completa; las métricas reportadas (SSIM 0,941-0,966) son frente a INT8, no frente a FP16/BF16.
- Hardware: en GPUs de 12 GB el rendimiento depende del streaming de bloques y de 24-32 GB de RAM de sistema; sin esos requisitos el pipeline no cabe.
- Resolución: los benchmarks se limitan a 832×480; no se documenta el comportamiento a resoluciones mayores.
- Datos de entrenamiento no disponibles: no se especifican tokens, composición del dataset ni etapas de alineación, lo que dificulta evaluar sesgos.
- Sin datos de sesgos conocidos ni de evaluación en dominios sensibles en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-TriPrism
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-TriPrism
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Text encoder ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base Sulphur-3: https://huggingface.co/SulphurAI/Sulphur-3
- Workflow ComfyUI 16 GB: `workflow_comfyui_16g.json` (en el repositorio del modelo)
- Workflow ComfyUI 12 GB: `workflow_comfyui_12g_platos_key.json` (en el repositorio del modelo)
- Demos: `demos/strong_buy_melon_fl2va_2shot.mp4`, `demos/strong_buy_melon_fl2va_2shot_compare_int8_vs_ours.mp4`, `demos/strong_buy_melon_fl2va_2shot_strip.png` (en el repositorio del modelo)
