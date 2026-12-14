# OrientLuna/MiniMini-H3-TriPrism

## Resumen

MiniMini-H3-TriPrism es un derivado cuantizado y destilado del modelo de generación de vídeo y audio MiniMax-H3, publicado por el usuario OrientLuna en Hugging Face. Se trata de una fusión comunitaria de tres variantes (Sulphur-3, 10Eros-Max y Singularity) con aceleración de destilación DMAD/PDMD que permite generar vídeo en 8 pasos con CFG=1.0, partiendo de una imagen inicial (pipeline image-to-video).

Su relevancia principal es la eficiencia de memoria: comprime el checkpoint a 13,05 GiB en formato Mixed-W6W4 con cuantización SVDQuant de rango 32, lo que reduce el uso de VRAM en la etapa de difusión aproximadamente un 30 % frente al checkpoint INT8-ConvRot de 19,6 GiB. Con ello, la etapa de difusión cabe en GPU de 16 GB y, combinando un codificador de texto ligero de la comunidad (Plato's Key) con streaming de bloques, el pipeline completo puede ejecutarse en GPUs de 12 GB.

No obstante, no es un modelo autónomo: requiere un runtime específico (OrbitX2V o ComfyUI-OrbitX2V, versión 0.5.4 o superior) y modelos auxiliares (VAE de vídeo, VAE de audio y codificador de texto) que no están incluidos en el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de MiniMax-H3; 50 bloques, anchura FFN de 14336, 200 adaptadores SVDQuant, tabla `adaln_t_table` de rango 8) |
| Parámetros totales | No disponible (el modelo base MiniMax-H3 se describe con un codificador Stage-1 de 32B) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Mixed-W6W4 (`w6a8_int8` + `asym_w4a8_int8`) con SVDQuant r=32 |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License Agreement (`license: other`) |
| Formato de pesos | safetensors (`triprism_fullwidth_mixed_w6_w4_svdq32_distilled.safetensors`, 13,05 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una fusión de tres modelos comunitarios derivados de MiniMax-H3 (Sulphur-3, 10Eros-Max y Singularity) a la que se ha aplicado destilación DMAD/PDMD para reducir el muestreo a 8 pasos. La arquitectura subyacente corresponde a MiniMax-H3, un modelo de generación de vídeo con audio (pipeline image-to-video), con 50 bloques de anchura FFN completa de 14336 y 200 adaptadores SVDQuant de rango 32 integrados en las capas lineales mediante el mecanismo `SVDQuantBypassLinear`.

La cuantización combina pesos de 6 y 4 bits con activaciones en int8 (esquema Mixed-W6W4) y descomposición de rango bajo SVDQuant r=32. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; la información disponible se centra en el proceso de cuantización, fusión y destilación, no en el entrenamiento desde cero.

## Capacidades

- Generación de vídeo a partir de una imagen inicial (image-to-video) con audio sincronizado.
- Generación de audio asociado al vídeo (picos de audio medidos en -0,36 dBFS en la demo de referencia).
- Sincronización labial (lip-sync) en escenas con diálogo, según la demo FL2VA de dos planos.
- Generación en 8 pasos de muestreo con CFG=1.0 mediante destilación DMAD/PDMD.
- Resolución de referencia 832×480 en los benchmarks publicados.
- Compatibilidad con LoRA (`zero_skipped_lora`).
- Ejecución con streaming de bloques (`FixedSlotBlockStreamer`) para GPUs de 12 GB.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo generativo de vídeo.

## Casos de uso

- Generación de vídeo publicitario a partir de un keyframe: el modelo parte de una imagen fija y produce un plano animado con audio en 8 pasos, adecuado para prototipado rápido de anuncios a 832×480.
- Animación de personajes con diálogo: la demo FL2VA de dos planos con sincronización labial muestra su uso para escenas conversacionales de animación 2D con estilo cel-shading.
- Prototipado en estaciones de trabajo de 16 GB: al caber la etapa de difusión en 14,03–14,32 GiB de VRAM, permite iterar localmente en GPUs consumer de gama alta sin depender de clústeres.
- Pipelines en ComfyUI: el workflow `workflow_comfyui_16g.json` permite integrar el modelo en flujos nodales de ComfyUI (versión 0.47.0 o superior) para producción de vídeo con control de primera imagen.
- Despliegue en GPUs de 12 GB con streaming: combinado con el codificador ligero Plato's Key (Qwen3.5-9B INT8 o Qwen3.5-2B) y `FixedSlotBlockStreamer`, permite ejecutar el pipeline completo en equipos de 12 GB con 24–32 GB de RAM de sistema.
- Investigación sobre cuantización de modelos de difusión: el checkpoint sirve como referencia reproducible de Mixed-W6W4 + SVDQuant r=32 con métricas de fidelidad (22,74 dB / SSIM 0,941 y 24,64 dB / SSIM 0,966 frente al INT8 de 20 GiB).
- Generación de vídeo con audio integrado para contenido corto: el modelo produce pista de audio junto al vídeo, reduciendo la necesidad de un pipeline de audio separado.

## Benchmarks y rendimiento

| Benchmark (832×480, 8 pasos, CFG=1.0) | Upstream 20 GiB INT8-ConvRot | MiniMini-H3-TriPrism (13,05 GiB) | Calidad frente a INT8 | Notas |
|---|---|---|---|---|
| FL2VA Shot 1 (Huaqiang) | 20,48 GiB | 14,32 GiB | 22,74 dB / SSIM 0,941 | Pico de audio -0,36 dBFS; trazo de tinta nítido y lip-sync |
| FL2VA Shot 2 (Vendor) | 20,28 GiB | 14,03 GiB | 24,64 dB / SSIM 0,966 | Elimina subtítulos alucinados presentes en el INT8 upstream (-4,11 dBFS) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM de la etapa de difusión: 14,03–14,32 GiB en GPU de 16 GB o superior con el codificador Qwen3-VL-32B NVFP4-AWQ; hasta 11,2 GiB con streaming de bloques (`keep=21–22/50`) en GPUs de 12 GB.
- Codificador Stage-1: el codificador por defecto de 32B requiere 15–22 GiB de VRAM por sí solo; en GPUs de 12 GB debe sustituirse por Plato's Key (Qwen3.5-9B INT8 a 8,55–8,90 GiB o Qwen3.5-2B a 3,53–4,18 GiB).
- RAM de sistema: 24–32 GB mínimo para el modo con streaming en 12 GB.
- GPUs recomendadas: 16 GB o más para ejecución extremo a extremo sin streaming; 12 GB con streaming y codificador ligero.
- Runtime obligatorio: OrbitX2V o ComfyUI-OrbitX2V versión 0.5.4 o superior; ComfyUI 0.47.0 o superior y `comfy-kitchen` 0.2.42 o superior. No es compatible con el nodo `Load Diffusion Model` estándar de ComfyUI.
- Modelos auxiliares necesarios (de `Comfy-Org/MiniMax-H3`): `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_fp16.safetensors` y `minimax_h3_audio_vae_fp32.safetensors`.
- Latencia y throughput: no disponibles; el muestreo se reduce a 8 pasos con CFG=1.0, pero no se publican tiempos por clip.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-TriPrism | No disponible (checkpoint de 13,05 GiB) | No disponible | 22,74–24,64 dB / SSIM 0,941–0,966 frente a INT8 | MiniMax H3 Community License | Hugging Face y ModelScope |
| MiniMax-H3 INT8-ConvRot (upstream) | No disponible (checkpoint de 19,6–20 GiB) | No disponible | Referencia de calidad; subtítulos alucinados en Shot 2 | MiniMax H3 Community License | Comfy-Org/MiniMax-H3 |
| Sulphur-3 | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base citado) |

No se dispone de datos suficientes para comparar con otros modelos de generación de vídeo de la misma categoría.

## Limitaciones y advertencias

- Requiere un runtime no estándar (OrbitX2V 0.5.4 o superior); el nodo `Load Diffusion Model` de ComfyUI estándar no lo soporta.
- No incluye los modelos auxiliares (VAE de vídeo, VAE de audio y codificador de texto), que deben descargarse por separado.
- El codificador Stage-1 por defecto (32B) no cabe en GPUs de 12 GB; es obligatorio usar Plato's Key en ese escenario.
- En el modo de 12 GB se necesita RAM de sistema de 24–32 GB y el rendimiento puede degradarse por el streaming de bloques.
- La licencia MiniMax H3 Community License Agreement impone restricciones que deben revisarse en `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- Los benchmarks publicados se limitan a dos escenas a 832×480; no hay evaluación de sesgos, alucinación ni cobertura multilingüe.
- El modelo es una fusión comunitaria con destilación a 8 pasos; puede presentar artefactos en escenas no representadas en las demos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-TriPrism
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-TriPrism
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Codificador ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Workflow ComfyUI: `workflow_comfyui_16g.json` (en el repositorio)
- Demos: `demos/strong_buy_melon_fl2va_2shot.mp4`, `demos/strong_buy_melon_fl2va_2shot_compare_int8_vs_ours.mp4`, `demos/strong_buy_melon_fl2va_2shot_strip.png` (en el repositorio)
