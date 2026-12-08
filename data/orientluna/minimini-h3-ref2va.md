# OrientLuna/MiniMini-H3-Ref2VA

## Resumen

MiniMini-H3-Ref2VA es un checkpoint derivado y compactado del modelo multimodal MiniMax-H3 de MiniMax, especializado en generacion de video y audio a partir de referencias visuales y sonoras (reference-to-video). Lo desarrolla el usuario independiente OrientLuna y se publica bajo la MiniMax H3 Community License Agreement. El modelo parte de la base de 33B parametros de MiniMax-H3 y la reduce a un motor de 8,8 GiB mediante cuantizacion mixta W3A8/W4A8 combinada con SVDQuant, manteniendo las anchuras FFN de `[8960, 14336]` en los 50 bloques DiT.

El objetivo es hacer viable la inferencia de un modelo de generacion de video con audio en GPUs de consumo. Segun las mediciones del autor, el checkpoint completo de 50 bloques cabe de forma residente en una RTX 4090 con un pico de 11,50-11,52 GiB de VRAM a `1024×576 × 124f` y 20 pasos, frente a los 13,35-13,43 GiB del INT8 oficial. La validacion fisica en tarjetas de 12G/16G esta pendiente.

El modelo acepta condicionamiento multi-imagen, imagen+audio y video+audio, y genera audio estereo a 32 kHz sincronizado con el video. Requiere el runtime OrbitX2V (v0.4.1) y el plugin ComfyUI-OrbitX2V para desempaquetar las capas residuales de SVDQuant. Es relevante ahora porque demuestra que es posible ejecutar un modelo de referencia de 33B para video+audio en hardware consumer con perdida de calidad minima en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 50 bloques, derivada de MiniMax-H3; cuantizacion mixta W3A8/W4A8 con SVDQuant |
| Parametros totales | 33B (modelo base); checkpoint derivado de 8,8 GiB |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8 y W4A8 mixtas, SVDQuant, `w3a8_int8` (codebook de 8 entradas) |
| Idiomas soportados | no disponible (la model card no detalla cobertura; los demos incluyen dialogo en ingles) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | safetensors (`minimini-h3-ref2va-svdq-v1.0.safetensors`, 8,8 GiB) |

## Arquitectura y entrenamiento

El modelo es un derivado del MiniMax-H3 Ref2VA de 33B, un modelo multimodal de referencia a video con audio. La arquitectura subyacente es un Diffusion Transformer (DiT) de 50 bloques con anchuras FFN de `[8960, 14336]`, que se conservan intactas tras la compresion. La innovacion principal es la cuantizacion mixta W3A8/W4A8 combinada con SVDQuant, que reduce el peso a 8,8 GiB permitiendo mantener los 50 bloques residentes en memoria (estrategia `keep=50`) en lugar de recurrir a offloading por slots.

El checkpoint no incorpora LoRAs de destilacion de pocos pasos: usa el calendario base de 20 pasos. La model card advierte que `load_lora_for_models` de ComfyUI solo engancha 210 de 310 claves directamente porque 100 capas cuantizadas `qkv_proj`/`mlp.fc1` envuelven `.base.weight`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de video a partir de referencias: condicionamiento multi-imagen, imagen+audio y video+audio (reference-to-video).
- Generacion de audio estereo a 32 kHz sincronizado con el video, incluyendo dialogo con movimiento labial coherente.
- Generacion de escenas ambientales sin voz (nivel medio de -38,0 dB en el demo multi-imagen ambient).
- Reproduccion de dialogo hablado claro (nivel medio de -17,2 dB en el demo multi-imagen speech), con sincronizacion labial.
- Condicionamiento por audio de referencia (por ejemplo, audio de rueda/clay) para guiar la generacion sonora.
- Salida de video a resolucion `1024×576` con 124 frames en 20 pasos.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Generacion de clips publicitarios con personajes consistentes: usando varias imagenes de referencia se puede mantener la identidad visual de un producto o personaje a lo largo de un clip de 124 frames, con audio ambiente o locucion sincronizada.
- Doblaje y lip-sync automatizado: el condicionamiento imagen+audio permite generar video con dialogo y movimiento labial coherente, util para localizacion de contenido audiovisual.
- Creacion de videojuegos y prototipado rapido: generar animaciones de personajes con audio a partir de referencias visuales en una RTX 4090 sin infraestructura de datacenter.
- Postproduccion y efectos sonoros: el condicionamiento por audio de referencia (caso "raw clay + wheel audio") permite generar video reactivo a una pista sonora concreta.
- Generacion de escenas ambientales para stock o fondos: clips sin dialogo con nivel sonoro controlado (-38 dB) para su uso como material de relleno.
- Investigacion en modelos de difusion multimodal: el checkpoint sirve como caso de estudio de cuantizacion mixta W3A8/W4A8 + SVDQuant aplicada a un DiT de 33B, con mediciones reproducibles de VRAM y tiempo de denoising.
- Despliegue en estaciones de trabajo con GPU consumer: integrable en ComfyUI mediante el plugin OrbitX2V para flujos de trabajo de estudio pequeno.

## Benchmarks y rendimiento

Mediciones del autor en RTX 4090 a `1024×576 × 124f` y 20 pasos (tiempo de denoising y VRAM pico via `nvidia-smi`):

| Escena | Modelo | Estrategia | VRAM pico | Tiempo denoise | Audio medio |
|---|---|---|---|---|---|
| Multi-imagen (ambient) | INT8 oficial (20G) | FixedSlot(k=24) | 13,43 GiB | 151,52 s | -37,9 dB |
| Multi-imagen (ambient) | MiniMini-H3-Ref2VA v1.0 | Resident (keep=50) | 11,52 GiB | 153,56 s | -38,0 dB |
| Multi-imagen (speech) | INT8 oficial (20G) | FixedSlot(k=24) | 13,43 GiB | 151,89 s | -17,8 dB |
| Multi-imagen (speech) | MiniMini-H3-Ref2VA v1.0 | Resident (keep=50) | 11,52 GiB | 153,92 s | -17,2 dB |
| Imagen + audio de rueda | INT8 oficial (20G) | FixedSlot(k=24) | 13,35 GiB | 142,03 s | -46,6 dB |
| Imagen + audio de rueda | MiniMini-H3-Ref2VA v1.0 | Resident (keep=50) | 11,50 GiB | 144,25 s | -48,6 dB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,50-11,52 GiB pico en RTX 4090 con los 50 bloques residentes (`keep=50`) a `1024×576 × 124f` y 20 pasos.
- GPU recomendadas: RTX 4090 (medido). Validacion fisica en tarjetas de 12G/16G pendiente por el autor; se menciona RTX 5060 Ti 16G como objetivo.
- Cabe en GPU consumer: si, segun las mediciones del autor en RTX 4090; en GPUs de 16 GB se recomienda lanzar ComfyUI con `--reserve-vram 3.5` o `--lowvram` si no se usa `comfy_aimdo` DynamicVRAM.
- Modelos acompanantes necesarios: `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (text encoder), `minimax_h3_video_vae_fp16.safetensors` (o `fast_h3_vae_noncausal_24l_bf16.safetensors`) y `minimax_h3_audio_vae_fp32.safetensors`.
- Opciones de despliegue: ComfyUI con el plugin `OrientLuna/ComfyUI-OrbitX2V` (v0.4.1) y el runtime `orbit-x2v>=0.4.1` (`pip install orbit-x2v[dense]`); tambien via CLI `orbit-x2v dense --preset configs/minimini_h3_ref2va_svdq_16g.json --ref-image ...`.
- Dependencias criticas: ComfyUI con soporte de `w3a8_int8` (codebook de 8 entradas) y `comfy-kitchen>=0.2.42`; versiones `<=0.2.40` fallan con `Unsupported quantization format: w3a8_int8`.
- Latencia y throughput: ~142-154 s de denoising por clip de 124 frames a 20 pasos en RTX 4090 (medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | VRAM pico (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Ref2VA v1.0 | 33B base, 8,8 GiB en disco | `1024×576 × 124f`, 20 pasos | 11,50-11,52 GiB | MiniMax H3 Community License | Hugging Face, ModelScope |
| MiniMax-H3 Ref2VA INT8 oficial (20G) | 33B base | `1024×576 × 124f`, 20 pasos | 13,35-13,43 GiB | MiniMax H3 Community License | Comfy-Org/MiniMax-H3 |
| Otros modelos de reference-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa se limita al checkpoint INT8 oficial del mismo modelo base, que es la referencia usada por el autor. No se dispone en la informacion proporcionada de datos de terceros comparables.

## Limitaciones y advertencias

- La validacion fisica en GPUs de 12G/16G esta pendiente; las mediciones solo se han realizado en RTX 4090.
- El checkpoint no incluye LoRAs de destilacion de pocos pasos; requiere el calendario base de 20 pasos, lo que limita la reduccion de latencia.
- La integracion con `load_lora_for_models` de ComfyUI es parcial: solo engancha 210 de 310 claves porque 100 capas cuantizadas envuelven `.base.weight`.
- Dependencia estricta de versiones: requiere `comfy-kitchen>=0.2.42` y ComfyUI con soporte de `w3a8_int8`; versiones anteriores fallan.
- La licencia MiniMax H3 Community License Agreement impone restricciones territoriales; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- No se documentan sesgos conocidos, tasas de alucinacion ni cobertura de idiomas en la informacion disponible.
- El modelo esta orientado a generacion de video/audio, no a tareas de texto, codigo o razonamiento; no se deben extrapolar capacidades de los modelos de lenguaje.
- El repo tiene un tamano de 9,4 GB y solo 191 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria todavia limitada.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Ref2VA
- Plugin ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelos acompanantes: https://huggingface.co/Comfy-Org/MiniMax-H3
- README en chino: README_zh.md (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Aviso legal: NOTICE (en el repositorio)
