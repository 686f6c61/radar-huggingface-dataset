# OrientLuna/MiniMini-H3-Ref2VA

## Resumen
MiniMini-H3-Ref2VA es un checkpoint derivado y cuantizado del modelo multimodal de referencia a vídeo MiniMax-H3 (33B) de MiniMaxAI, publicado por OrientLuna. Se trata de una destilación de compresión que reduce el motor a 8,8 GiB mediante una combinación co-diseñada de SVDQuant y formatos mixtos W3A8/W4A8, manteniendo las anchuras FFN de [8960, 14336] en los 50 bloques DiT del modelo base. El objetivo es claro: hacer viable la generación de vídeo con audio de referencia en GPUs de consumo de 16 GB, algo imposible con el modelo original.

El modelo acepta condicionamiento multimodal (múltiples imágenes, imagen + audio, vídeo + audio) y genera vídeo con audio estéreo a 32 kHz, integrando la síntesis de voz y sonido ambiente en el mismo pipeline de difusión. Su relevancia actual radica en que demuestra que técnicas de cuantización agresiva combinadas con kernels específicos pueden llevar modelos de vídeo de 33B a hardware consumer sin sacrificar de forma apreciable la calidad perceptible.

La ficha se centra en el checkpoint publicado, no en el modelo base. Es importante señalar que requiere un runtime específico (OrbitX2V >= 0.5.0) y no funciona con el cargador estándar de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de 50 bloques, derivado del base MiniMax-H3; cuantización mixta W3A8/W4A8 con SVDQuant |
| Parametros totales | 33B (modelo base); checkpoint derivado de 8,8 GiB en disco |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A8 y W4A8 mixtos, SVDQuant |
| Idiomas soportados | no disponible (la model card menciona reproducción de diálogo en inglés en las pruebas) |
| Licencia | MiniMax H3 Community License Agreement (con restricciones territoriales) |
| Formato de pesos | safetensors (`minimini-h3-ref2va-svdq-v1.0.safetensors`, 8,8 GiB) |

## Arquitectura y entrenamiento
El checkpoint es un derivado del modelo base MiniMax-H3, un sistema multimodal de referencia a vídeo con audio. La arquitectura subyacente es un Diffusion Transformer de 50 bloques con anchuras FFN de [8960, 14336], que procesa condicionamiento multimodal (imágenes de referencia, audio y vídeo) y genera vídeo junto con audio estéreo a 32 kHz. El autor no detalla el proceso de entrenamiento del modelo base ni el número de tokens o composición del dataset.

La innovación técnica principal es la compresión mediante SVDQuant combinado con formatos mixtos W3A8/W4A8, co-diseñado con el runtime OrbitX2V. Este enfoque permite mantener los 50 bloques residentes en memoria (estrategia `keep=50`) con un pico de VRAM de 11,50–11,52 GiB en RTX 4090, frente a los 13,35–13,43 GiB del checkpoint INT8 oficial que usa `FixedSlot(k=24)`. No se menciona RLHF/DPO ni detalles de decodificación especulativa; el foco está en la eficiencia de memoria y la fidelidad del audio generado.

## Capacidades
- Generación de vídeo a partir de referencias multimodales: múltiples imágenes, imagen + audio, y vídeo + audio.
- Generación de audio integrada: audio estéreo a 32 kHz, con capacidad de reproducir diálogo con sincronización labial (lip motion) y sonido ambiente.
- Condicionamiento de referencia a vídeo (reference-to-video): el modelo toma referencias visuales y de audio para guiar la generación.
- Síntesis de voz en el vídeo generado: en las pruebas del autor, un clip de diálogo reproduce claramente una línea en inglés con movimiento labial coincidente.
- Generación de sonido ambiente: en el clip ambiental multi-imagen, el audio se mantiene como ambiente sin palabras habladas.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo generativo de vídeo/audio, no un LLM conversacional.
- Capacidades multilingües: no documentadas; las pruebas de audio se limitan al inglés.

## Casos de uso
- Generación de vídeo publicitario con referencias de producto: se pueden aportar varias imágenes del producto y audio de marca para generar un clip coherente con el material de referencia, aprovechando el condicionamiento multi-imagen y la síntesis de audio integrada.
- Doblaje y sincronización labial automatizada: dado un vídeo o imagen de referencia más una pista de audio, el modelo genera vídeo con movimiento labial alineado, útil para localización de contenido sin regrabar.
- Creación de contenido para redes sociales en hardware consumer: con 11,5 GiB de VRAM en una RTX 4090 o GPUs de 16 GB, un estudio pequeño puede generar clips de 1024×576 y 124 frames en unos 150 segundos, sin depender de infraestructura en la nube.
- Prototipado rápido de escenas con audio ambiente: el modo multi-imagen ambiental permite generar clips de atmósfera (por ejemplo, paisajes o interiores) con sonido de fondo coherente para previsualizaciones.
- Previsualización de storyboards animados: partiendo de imágenes clave y una locución, el modelo produce una versión animada con audio para validar ritmo y puesta en escena antes de producción final.
- Investigación en compresión de modelos generativos: el checkpoint sirve como caso de estudio reproducible de SVDQuant + W3A8/W4A8 sobre un DiT de 33B, con métricas de VRAM y tiempos de denoising publicadas.
- Generación de contenido con restricciones de hardware en entornos educativos: al caber en GPUs de 16 GB, permite demostraciones docentes de generación multimodal sin clústeres dedicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo generativo de vídeo/audio. El autor sí publica mediciones de VRAM y tiempo de denoising en RTX 4090 a 1024×576 × 124 frames con 20 pasos:

| Escena | Modelo | Estrategia | VRAM pico (nvidia-smi) | Tiempo de denoising | Audio medio |
|---|---|---|---|---|---|
| Multi-imagen (ambiente) | INT8 oficial (20G) | FixedSlot(k=24) | 13,43 GiB | 151,52 s | -37,9 dB |
| | MiniMini-H3-Ref2VA v1.0 | Resident (keep=50) | 11,52 GiB | 153,56 s | -38,0 dB |
| Multi-imagen (habla) | INT8 oficial (20G) | FixedSlot(k=24) | 13,43 GiB | 151,89 s | -17,8 dB |
| | MiniMini-H3-Ref2VA v1.0 | Resident (keep=50) | 11,52 GiB | 153,92 s | -17,2 dB |
| Imagen + audio de rueda (arcilla cruda) | INT8 oficial (20G) | FixedSlot(k=24) | 13,35 GiB | 142,03 s | -46,6 dB |
| | MiniMini-H3-Ref2VA v1.0 | Resident (keep=50) | 11,50 GiB | 144,25 s | -48,6 dB |

## Requisitos de hardware
- VRAM estimada para inferencia: 11,50–11,52 GiB de pico en RTX 4090 con los 50 bloques residentes; verificado también en GPUs consumer físicas de 16 GB (lanzar ComfyUI con `--reserve-vram 3.5` o usar `OrbitX2VLoadTextEncoder` con auto-unload para la etapa 1).
- GPU recomendadas: RTX 4090 (mediciones oficiales) y GPUs de 16 GB o más; se requiere GPU NVIDIA con CUDA.
- Cabe en GPU consumer: sí, en RTX 4090 y en GPUs de 16 GB; no se documenta funcionamiento en GPUs de 8 o 12 GB.
- Opciones de despliegue: ComfyUI con el plugin `ComfyUI-OrbitX2V` (>= 0.5.0) o el runtime `OrbitX2V` (>= 0.5.0); requiere `comfy-kitchen >= 0.2.42` y soporte de `w3a8_int8` en ComfyUI. No es compatible con el cargador estándar `Load Diffusion Model` de ComfyUI.
- Modelos complementarios necesarios (de `Comfy-Org/MiniMax-H3`): `text_encoders/qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors`, `vae/minimax_h3_video_vae_fp16.safetensors` (o `fast_h3_vae_noncausal_24l_bf16.safetensors`) y `vae/minimax_h3_audio_vae_fp32.safetensors`.
- Latencia y throughput: denoising de ~142–154 s para 1024×576 × 124 frames con 20 pasos en RTX 4090; el tiempo total incluye etapas adicionales no cuantificadas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM pico (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-Ref2VA v1.0 | 33B (base), 8,8 GiB en disco | no disponible | 11,50–11,52 GiB | MiniMax H3 Community License | Hugging Face y ModelScope |
| MiniMax-H3 INT8 oficial (20G) | 33B | no disponible | 13,35–13,43 GiB | MiniMax H3 Community License | Comfy-Org/MiniMax-H3 |
| MiniMax-H3 base (sin cuantizar) | 33B | no disponible | no disponible (superior a 16 GB) | MiniMax H3 Community License | MiniMaxAI/MiniMax-H3 |

La comparativa se limita al ecosistema MiniMax-H3 porque la información proporcionada no incluye otros modelos de referencia a vídeo con audio comparables. El checkpoint destaca por su menor huella de VRAM (aproximadamente 1,9 GiB menos que el INT8 oficial) con un coste de tiempo de denoising de solo 1,5–2,2 s adicionales.

## Limitaciones y advertencias
- Requiere un runtime específico (OrbitX2V >= 0.5.0) y no funciona con el cargador estándar de ComfyUI; esto limita su portabilidad a otros frameworks (vLLM, llama.cpp, TGI no aplican a este tipo de modelo).
- La licencia MiniMax H3 Community License Agreement incluye restricciones territoriales aplicables; es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo generativo de vídeo y audio, puede reproducir estereotipos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinación visual y auditiva: la generación de diálogo y sonido ambiente puede producir contenido incoherente o no alineado con las referencias, especialmente fuera de los tres prompts de evaluación del autor.
- Las capacidades multilingües no están documentadas; las pruebas de audio se limitan al inglés.
- El rendimiento se ha verificado en RTX 4090 y GPUs de 16 GB; no hay datos para GPUs de menor VRAM ni para otros aceleradores.
- La cuantización W3A8/W4A8 puede degradar la fidelidad respecto al modelo base en escenas complejas; el autor solo reporta métricas de nivel de audio medio (dB) y tiempos, no métricas perceptuales estandarizadas.
- El repositorio tiene un tamaño de 9,4 GB y solo 227 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria todavía limitada.

## Enlaces
- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-Ref2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-Ref2VA
- Repositorio del runtime ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio del runtime OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelos complementarios: https://huggingface.co/Comfy-Org/MiniMax-H3
- Workflow listo para arrastrar: `workflow_comfyui_16g.json` (incluido en el repositorio)
- Demos: `demos/demo_ref_multi_img_ambient.mp4`, `demos/demo_ref_multi_img_speech.mp4`, `demos/demo_ref_img_audio_raw_clay.mp4` (incluidos en el repositorio)
- Licencia: `LICENSE` y `NOTICE` (incluidos en el repositorio)
