# OrientLuna/MiniMini-H3-FastOmni

## Resumen

MiniMini-H3-FastOmni es un derivado destilado y cuantizado de FastH3-Omni (8-Step), a su vez construido sobre MiniMax-H3, orientado a generación sincronizada de vídeo y audio (pipeline image-to-video / FL2VA / Ref2VA). Lo publica el usuario OrientLuna en Hugging Face y ModelScope. El objetivo principal es reducir los pesos originales en BF16 (41,2 GiB, que requieren unos 48 GB de VRAM residente) hasta 12,09 GiB mediante cuantización W4A8 con SVDQuant de rango 32, de modo que el pipeline pueda ejecutarse en GPUs NVIDIA de 16 GB sin necesidad de hardware Blackwell.

La relevancia actual del modelo radica en que permite generar vídeo con audio estéreo a 32 kHz en 8 pasos de difusión (con shifts desacoplados `video_shift=12.0`, `audio_shift=3.0` y `CFG=1.0`) en hardware de consumo, manteniendo según el autor una estabilidad superior en escenas de alto movimiento frente a FastVideo NVFP4 QAD. No es un modelo de lenguaje: es un modelo generativo multimodal de vídeo y audio, y su uso está restringido a un runtime concreto (OrbitX2V >= 0.5.4 o ComfyUI-OrbitX2V >= 0.5.4), no siendo compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo y audio (derivado de MiniMax-H3 / FastH3-Omni), con cuantización W4A8 + SVDQuant r=32 y 258 adaptadores SVDQ; ancho FFN de 14336 en los 50 bloques |
| Parametros totales | No disponible (el checkpoint destilado pesa 12,09 GiB en W4A8; el upstream BF16 pesa 41,2 GiB) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 con SVDQuant r=32 (checkpoint distribuido ya cuantizado) |
| Idiomas soportados | No disponible (la model card menciona diálogo en chino en las demos) |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors (`fasth3_omni_8step_w4a8_svdq32_distilled.safetensors`, 12,09 GiB) |

## Arquitectura y entrenamiento

El modelo es un derivado destilado de FastH3-Omni (8-Step), que a su vez parte de MiniMax-H3. La arquitectura subyacente es un modelo de difusión para generación conjunta de vídeo y audio, con 50 bloques y ancho FFN completo de 14336. La innovación técnica principal es la compresión mediante W4A8 + SVDQuant de rango 32 con 258 adaptadores SVDQ, que reduce los pesos BF16 originales (41,2 GiB) en torno a un 70 % hasta 12,09 GiB. El checkpoint incorpora shifts desacoplados para vídeo y audio (`video_shift=12.0`, `audio_shift=3.0`) y opera con `CFG=1.0` en 8 pasos.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se emplearon técnicas de RLHF o DPO. La model card indica que el proceso de destilación SVDQ preserva la calidad frente al modelo BF16 de referencia y mejora la estabilidad en movimiento rápido respecto a FastVideo NVFP4 QAD. El pipeline completo requiere modelos auxiliares: un codificador de texto (Qwen3-VL-32B NVFP4-AWQ por defecto, o alternativas ligeras como Plato's Key con Qwen3.5-9B INT8 o Qwen3.5-2B), un VAE de vídeo en FP16 y un VAE de audio en FP32.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) en modos FL2VA (first-last frame to video+audio) y Ref2VA (referencia multi-imagen a vídeo+audio).
- Generación de audio sincronizado en estéreo a 32 kHz junto con el vídeo.
- Generación en 8 pasos de difusión con CFG=1.0, lo que reduce el coste computacional.
- Soporte de escenas multi-shot (2-Shot) con coherencia entre planos.
- Diálogo hablado con sincronización labial (la model card menciona diálogo en chino nítido en las demos).
- Estabilidad en escenas de alto movimiento, superior según el autor a FastVideo NVFP4 QAD.
- Streaming de bloques mediante `FixedSlotBlockStreamer` para ejecución en GPUs de 12-16 GB.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no aplica a este tipo de modelo).

## Casos de uso

- Generación de vídeo publicitario a partir de una imagen clave: el modelo convierte un fotograma inicial en un clip animado con audio sincronizado en 8 pasos, adecuado para prototipado rápido en GPUs de 16 GB.
- Creación de avatares parlantes: el modo Ref2VA con múltiples imágenes de referencia permite mantener la identidad de un sujeto mientras se genera diálogo con sincronización labial.
- Animación de storyboards en dos planos: el soporte 2-Shot (FL2VA) permite generar transiciones entre dos fotogramas clave con audio continuo, útil en previsualización de animación.
- Producción de contenido para redes sociales en hardware de consumo: con 12,09 GiB de pesos y ejecución en 16 GB de VRAM, es viable en estaciones con RTX 5060 Ti u similares.
- Doblaje y localización de clips cortos: la generación de audio estéreo a 32 kHz sincronizado con el vídeo permite sustituir pistas de audio en clips de 832×480.
- Investigación en destilación y cuantización de modelos de difusión: el checkpoint sirve como referencia reproducible de W4A8 + SVDQuant r=32 sobre un modelo de vídeo-audio.
- Evaluación comparativa de cuantizaciones: útil para comparar calidad frente a BF16 (41,2 GiB) y frente a FastVideo NVFP4 QAD en condiciones de alto movimiento.

## Benchmarks y rendimiento

Datos medidos por el autor a 832×480, 8 pasos, CFG=1.0:

| Benchmark | Upstream 42 GiB BF16 (pico) | MiniMini-H3-FastOmni 12,09 GiB (pico) | Calidad vs 42 GiB BF16 | Notas |
|---|---|---|---|---|
| FL2VA 2-Shot (Shot 1 + Shot 2) | 40,62 GiB / 40,44 GiB | 13,47 GiB / 13,19 GiB | S1 22,31 dB / SSIM 0,950; S2 20,55 dB / SSIM 0,926 | -67 % VRAM; picos de audio -1,47 / -5,39 dBFS |
| Ref2VA 90f Multi-Image 2-Shot | 40,10 GiB | 14,16 GiB | Encuadre limpio de un solo sujeto | El BF16 upstream alucinó un transeúnte y paraguas extra; el SVDQ destilado mantiene la escena limpia (-0,65 dBFS) |
| Estabilidad en alto movimiento (5060 Ti, 16 GB) | Referencia | 13,92-14,16 GiB | Supera a FastVideo NVFP4 QAD | Evita ghosting severo y objetos que desaparecen en movimiento rápido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia (Stage-2, el UNet destilado): 13,19-14,16 GiB en GPUs de 16 GB con el codificador Qwen3-VL-32B NVFP4-AWQ.
- VRAM en GPUs de 12 GB: ejecución en streaming con `FixedSlotBlockStreamer` (keep=23-24/50 bloques) a 11,2 GiB de presupuesto para 832×480, siempre que el Stage-1 use Plato's Key (Qwen3.5-9B INT8 a 8,55-8,90 GiB o Qwen3.5-2B a 3,53-4,18 GiB) y el host tenga 24-32 GB de RAM.
- GPU recomendadas: NVIDIA con CUDA; no se requiere hardware Blackwell. Verificado en RTX 5060 Ti de 16 GB. No se especifican A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo de 16 GB (recomendado) y, con streaming, en GPUs de 12 GB.
- Opciones de despliegue: OrbitX2V >= 0.5.4 (CLI `orbit-x2v dense`) o ComfyUI con el plugin OrientLuna/ComfyUI-OrbitX2V >= 0.5.4, sobre ComfyUI >= 0.47.0 y comfy-kitchen >= 0.2.42. No es compatible con el nodo estándar `Load Diffusion Model` de ComfyUI.
- Modelos auxiliares necesarios: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `minimax_h3_video_vae_fp16.safetensors`, `minimax_h3_audio_vae_fp32.safetensors` (de Comfy-Org/MiniMax-H3); alternativa ligera `Alissonerdx/TE-PK-Minimax-H3` con `Qwen/Qwen3.5-9B` INT8 o `Qwen3.5-2B`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | VRAM pico (832×480) | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-FastOmni (este) | 12,09 GiB (W4A8 + SVDQ r=32) | 13,19-14,16 GiB | 8 pasos, CFG=1,0 | minimax-h3-community-license-agreement | Hugging Face y ModelScope (OrientLuna) |
| FastH3-Omni 8-Step (BF16 upstream) | 41,2 GiB | 40,10-40,62 GiB | 8 pasos | heredada de MiniMax-H3 (no detallada) | FastVideo/FastVideo-FastH3-Omni-8-Step-V1 |
| MiniMax-H3 (base) | No disponible en BF16 | No disponible | No disponible | minimax-h3-community-license-agreement | MiniMaxAI/MiniMax-H3 |
| FastVideo NVFP4 QAD | No disponible | No disponible (requiere Blackwell) | No disponible | No disponible | FastVideo |

La ventaja diferencial del modelo es la reducción de VRAM (-67 %) manteniendo calidad cercana al BF16 y mejor estabilidad en alto movimiento que NVFP4 QAD, a cambio de depender de un runtime específico.

## Limitaciones y advertencias

- Dependencia estricta de runtime: requiere OrbitX2V >= 0.5.4 o ComfyUI-OrbitX2V >= 0.5.4; no funciona con el nodo estándar de ComfyUI. El formato W4A8 + SVDQuant r=32 con 258 adaptadores exige esta versión concreta.
- En GPUs de 12 GB el pipeline no es autónomo: el Stage-1 debe sustituirse por Plato's Key y se necesita un host con 24-32 GB de RAM.
- Licencia comunitaria (minimax-h3-community-license-agreement, etiquetada como `other`): es necesario revisar los términos antes de uso comercial; no es una licencia permisiva estándar.
- Riesgo de alucinación visual: la model card documenta que el BF16 upstream generó un transeúnte y paraguas inexistentes en una prueba Ref2VA; el destilado corrige ese caso, pero el riesgo persiste en escenas complejas.
- Idiomas: no se especifican; las demos mencionan diálogo en chino, sin garantía de cobertura multilingüe.
- Sesgos y limitaciones de contexto: no disponibles en la información proporcionada.
- El modelo no es un LLM: no soporta razonamiento textual, tool calling ni agentes; su uso está acotado a generación de vídeo y audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto comunitario reciente (creado el 14 de diciembre de 2026), sin validación externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-FastOmni
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-FastOmni
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base FastH3-Omni 8-Step: https://huggingface.co/FastVideo/FastVideo-FastH3-Omni-8-Step-V1
- Codificador ligero Plato's Key: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelos auxiliares Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
