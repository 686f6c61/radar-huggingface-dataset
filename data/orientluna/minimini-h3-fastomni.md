# OrientLuna/MiniMini-H3-FastOmni

## Resumen

MiniMini-H3-FastOmni es una destilación cuantizada de FastH3-Omni (8-Step), un modelo de generación de vídeo y audio sincronizado derivado de MiniMax-H3. Lo publica el usuario OrientLuna bajo el paraguas del proyecto OrbitX2V, y su objetivo es claro: reducir los 41,2 GiB de pesos en BF16 del modelo upstream (que exigen 48 GB de VRAM residente) a un checkpoint de 12,09 GiB que funcione en GPUs NVIDIA de 16 GB e incluso, con streaming, en 12 GB.

Técnicamente emplea un formato W4A8 con SVDQuant de rango 32 (258 adaptadores SVDQ) y mantiene el ancho completo de FFN de 14.336 en los 50 bloques, junto con los desplazamientos desacoplados de FastH3-Omni (video_shift=12,0, audio_shift=3,0, CFG=1,0) en 8 pasos de muestreo. Genera vídeo y audio estéreo a 32 kHz de forma sincronizada en modos FL2VA (primer/último fotograma a vídeo+audio) y Ref2VA (referencia a vídeo+audio).

Su relevancia radica en que democratiza la inferencia de un modelo omni de vídeo+audio en hardware de consumo, sin requerir GPUs Blackwell, a cambio de depender de un runtime específico (ComfyUI-OrbitX2V >= 0.5.5) y de una licencia comunitaria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo+audio derivado de MiniMax-H3 (bloques con FFN de 14.336 de ancho, 50 bloques) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A8 con SVDQuant r=32 (258 adaptadores SVDQ); checkpoint destilado a 8 pasos |
| Idiomas soportados | no disponibles (la model card menciona diálogo en chino mandarín e inglés) |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (`fasth3_omni_8step_w4a8_svdq32_distilled.safetensors`, 12,09 GiB) |

## Arquitectura y entrenamiento

El checkpoint es una destilación de FastVideo/FastVideo-FastH3-Omni-8-Step-V1, a su vez derivado de MiniMaxAI/MiniMax-H3. La arquitectura subyacente es un modelo de difusión para generación conjunta de vídeo y audio, con 50 bloques y un ancho de FFN de 14.336, que en su versión BF16 upstream ocupa 41,2 GiB. La destilación reduce el número de pasos de muestreo a 8 con CFG=1,0 y separa los desplazamientos de ruido para vídeo (12,0) y audio (3,0).

La innovación principal es la cuantización W4A8 con SVDQuant de rango 32: se aplican 258 adaptadores SVDQ sobre las capas lineales, lo que comprime los pesos aproximadamente un 70 % respecto al BF16 manteniendo, según el autor, la calidad perceptual (SSIM 0,950 y 0,926 en dos planos de FL2VA a 832×480) y una estabilidad superior en movimiento rápido frente a FastVideo NVFP4 QAD. El modelo requiere un runtime específico (OrbitX2V >= 0.5.5) que implementa `SVDQuantBypassLinear` y `FixedSlotBlockStreamer` para gestionar la residencia de bloques en GPUs de 12-16 GB. No se detallan datos de entrenamiento (número de tokens, composición del dataset ni uso de RLHF/DPO).

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) en modo FL2VA (primer y último fotograma) y Ref2VA (imagen de referencia).
- Generación de audio estéreo a 32 kHz sincronizado con el vídeo, con diálogo hablado y efectos de sonido.
- Salida con lip-sync y diálogo en chino mandarín e inglés (según la model card).
- Estabilidad en escenas de alto movimiento, con menor aparición de objetos fantasma que la variante NVFP4 QAD.
- Ejecución en GPUs de 16 GB y, con streaming de bloques y un codificador de texto ligero, en GPUs de 12 GB.
- Compatibilidad con ComfyUI (>= 0.47.0) mediante los nodos OrbitX2VLoadH3UNET y OrbitX2VApplyFastH3Preset.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni visión general más allá de la condición de imagen de entrada.

## Casos de uso

- Generación de vídeo publicitario a partir de un fotograma clave: el modo FL2VA permite animar una imagen fija con movimiento controlado y audio sincronizado, útil para piezas cortas en redes sociales en GPUs de consumo.
- Creación de clips con diálogo y lip-sync: el modelo genera audio estéreo a 32 kHz junto al vídeo, lo que sirve para prototipos de escenas habladas en chino o inglés sin pipeline de audio separado.
- Animación de personajes con imagen de referencia: el modo Ref2VA mantiene la coherencia de un sujeto concreto a lo largo de varios planos, adecuado para avatares o personajes recurrentes.
- Efectos de sonido y SFX para vídeo corto: la generación conjunta de audio permite obtener ambiente y efectos alineados con la acción sin herramientas adicionales.
- Prototipado rápido en estaciones de trabajo con RTX 4060 Ti/4070/5060 Ti de 16 GB: al caber en 13-14 GiB de VRAM, permite iterar localmente sin alquilar GPUs de 48 GB.
- Integración en flujos de ComfyUI para artistas técnicos: los workflows incluidos (`workflow_comfyui_16g.json` y `workflow_comfyui_12g_platos_key.json`) permiten montar un pipeline reproducible de imagen a vídeo con audio.
- Evaluación de destilaciones y cuantizaciones: investigadores pueden comparar la calidad del W4A8+SVDQuant frente al BF16 upstream usando las métricas SSIM y PSNR reportadas.

## Benchmarks y rendimiento

Datos medidos por el autor a 832×480, 8 pasos, CFG=1,0:

| Benchmark | Upstream 42 GiB BF16 (pico) | MiniMini-H3-FastOmni 12,09 GiB (pico) | Calidad frente a BF16 | Notas |
|---|---|---|---|---|
| FL2VA 2-Shot (plano 1 + plano 2) | 40,62 GiB / 40,44 GiB | 13,47 GiB / 13,19 GiB | S1: 22,31 dB / SSIM 0,950; S2: 20,55 dB / SSIM 0,926 | -67 % VRAM; picos de audio -1,47 / -5,39 dBFS |
| Ref2VA 90f multi-imagen 2-Shot | 40,10 GiB | 14,16 GiB | Encuadre limpio de un solo sujeto | El BF16 upstream alucinó un transeúnte extra y paraguas; el SVDQ destilado mantiene el plano limpio (-0,65 dBFS) |
| Estabilidad de alto movimiento en 16 GB (5060 Ti) | Referencia | 13,92-14,16 GiB | Supera a FastVideo NVFP4 QAD | Evita el ghosting severo y la desaparición de objetos de NVFP4 QAD en movimiento rápido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo generativo de vídeo y audio.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,19-14,16 GiB en etapa 2 (difusión) para 832×480 con el checkpoint de 12,09 GiB; el pipeline completo en 16 GB con el codificador Qwen3-VL-32B NVFP4-AWQ.
- GPU recomendadas: cualquier NVIDIA CUDA con 16 GB o más (no se requiere hardware Blackwell). Verificado en RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: sí, en modelos de 16 GB (RTX 4060 Ti 16 GB, 4070 Ti Super, 4080, 5060 Ti 16 GB). En 12 GB funciona con streaming de bloques (`FixedSlotBlockStreamer`, keep=23-24/50 bloques a 11,2 GiB) y cambiando el codificador de texto a "Plato's Key" (Qwen3.5-9B INT8 u 8,55-8,90 GiB, o Qwen3.5-2B de 3,53-4,18 GiB), con 24-32 GB de RAM de sistema.
- Opciones de despliegue: ComfyUI >= 0.47.0 con ComfyUI-OrbitX2V >= 0.5.5, o la CLI `orbit-x2v` >= 0.5.5 con el preset `configs/minimini_h3_fastomni_16g.json`. No es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.
- Latencia y throughput: no disponibles (solo se indica que son 8 pasos de muestreo con CFG=1,0).

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-FastOmni (este) | 12,09 GiB (W4A8+SVDQ r=32) | no disponible | SSIM 0,950/0,926 en FL2VA; estable en alto movimiento | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| FastH3-Omni 8-Step (upstream BF16) | 41,2 GiB BF16 | no disponible | Referencia de calidad; requiere 48 GB VRAM | licencia de MiniMax-H3 | Hugging Face (FastVideo) |
| FastVideo NVFP4 QAD | no disponible | no disponible | Peor estabilidad en alto movimiento según el autor | no disponible | Hugging Face |
| MiniMax-H3 (base) | no disponible | no disponible | Modelo base del que derivan los anteriores | minimax-h3-community-license-agreement | Hugging Face |

## Limitaciones y advertencias

- Dependencia estricta del runtime: sin ComfyUI-OrbitX2V >= 0.5.5 u OrbitX2V >= 0.5.5 el checkpoint no carga; el nodo estándar de ComfyUI no lo soporta.
- Licencia comunitaria de MiniMax-H3: es necesario revisar el acuerdo antes de cualquier uso comercial; no es una licencia permisiva tipo Apache o MIT.
- El modo de 12 GB exige sustituir el codificador de texto de 32B por "Plato's Key", lo que degrada la calidad del habla en chino mandarín; el autor recomienda el codificador de 32B para diálogo nítido en mandarín.
- Riesgo de alucinación visual: el propio BF16 upstream generó un transeúnte y paraguas inexistentes en Ref2VA; aunque la destilación lo mitiga, el riesgo persiste en escenas complejas.
- El checkpoint es una destilación a 8 pasos: la calidad puede ser inferior al modelo completo en prompts muy detallados o movimientos extremos.
- Idiomas: solo se documenta chino mandarín e inglés; no hay datos sobre otros idiomas.
- No se publican datos de sesgos, número de parámetros ni composición del dataset de entrenamiento.
- Requiere `comfy-kitchen >= 0.2.42` y una instalación actualizada de ComfyUI; en Windows hubo un hotfix de carga de pesos en la versión 0.5.5.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-FastOmni
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-FastOmni
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base FastH3-Omni 8-Step: https://huggingface.co/FastVideo/FastVideo-FastH3-Omni-8-Step-V1
- Codificador ligero "Plato's Key": https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelos complementarios (Comfy-Org/MiniMax-H3): https://huggingface.co/Comfy-Org/MiniMax-H3
