# WaveCut/MiniMax-H3-OrbitQuant-W4A4

## Resumen

MiniMax-H3-OrbitQuant-W4A4 es una conversion cuantizada del modelo MiniMaxAI/MiniMax-H3, un modelo de generacion de video a partir de texto e imagen con salida de audio sincronizado. La conversion la publica el usuario WaveCut y aplica el esquema OrbitQuant W4A4 (pesos y activaciones a 4 bits) sobre los pesos lineales elegibles de los bloques `transformer`, `transformer_ref` y del `text_encoder` Qwen3-VL, manteniendo los VAE visual y de audio en FP32 sin cuantizar.

El modelo base es un transformer de difusion para video con unos 17.190 millones de parametros (segun los metadatos del Hub) y una ventana de contexto textual heredada del text encoder Qwen3-VL. Su relevancia practica es que reduce el coste de memoria de un modelo de video de gran tamano hasta el punto de poder ejecutarse en una GPU de consumo como la RTX 3090 de 24 GB, con un tiempo de generacion de 115 s para 124 frames a 608x480 y 24 pasos de denoising.

La ficha es util para desarrolladores que quieran desplegar generacion de video con audio en ComfyUI sin hardware de datacenter, siempre teniendo en cuenta que la licencia del modelo base (minimax-h3-community-license-agreement) impone condiciones propias de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para video (bloques fused con QKV, RoPE rotate-half, SwiGLU) |
| Parametros totales | 17.192.650.496 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del text encoder Qwen3-VL del modelo base) |
| Tipos de cuantizacion | W4A4 (pesos y activaciones a 4 bits) en 300 lineales del denoiser; BF16 en fronteras no cuantizadas; VAE visual y audio en FP32 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (etiquetada como `other`) |
| Formato de pesos | safetensors (libreria `diffusers`, integracion ComfyUI) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 es un transformer de difusion para generacion conjunta de video y audio, con un `transformer` principal y un `transformer_ref` (usado en el modo Ref2VA), un `text_encoder` Qwen3-VL y dos VAE separados (visual y de audio). OrbitQuant sustituye los pesos lineales elegibles por codigos empaquetados de 4 bits y ejecuta los GEMM en un runtime nativo W4A4, manteniendo el calculo en BF16 en los limites no cuantizados.

La innovacion tecnica principal de esta conversion es el fusionado de bloques: los 300 lineales W4A4 de cada transformer se agrupan en 200 grupos fusionados con los mismos codigos de 4 bits, de modo que el tamano en disco no aumenta. Cada bloque ejecuta un unico GEMM Q|K|V W4A4 cuya prologo de cuantizacion de activaciones aplica RMSNorm y modulacion AdaLN; la atencion usa Q·Kᵀ en INT8 y P·V en FP16 en 47 de los 50 bloques (los tres restantes mantienen BF16 SDPA). El runner hace offloading a nivel de bloque y calcula el token refiner una vez por prompt. No se dispone de informacion sobre el dataset de entrenamiento ni sobre el proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de video a partir de texto (T2V) e imagen+texto a video (I2V).
- Generacion conjunta de audio sincronizado con el video (AAC estereo a 32 kHz en el ejemplo publicado).
- Modo Ref2VA: uso de una imagen de referencia para condicionar la generacion.
- Salida de video en resolucion 608x480 a 24 FPS con 124 frames en el ejemplo de referencia.
- Integracion con ComfyUI mediante nodos genericos `OrbitQuant Release Loader` y `OrbitQuant Generate Video`.
- Decodificacion visual con VAE FP32 en tiles (sin cuantizar).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje conversacional.

## Casos de uso

- Prototipado de video generativo en estacion de trabajo: un desarrollador con una RTX 3090 puede generar clips de 124 frames a 608x480 en unos 115 s, suficiente para iterar sobre prompts y estilos sin alquilar GPUs en la nube.
- Produccion de clips cortos con audio para redes sociales: el modelo genera video y audio sincronizado en una sola pasada, lo que evita pipelines separados de TTS y sincronizacion.
- Generacion de video condicionada por imagen (I2V) para marketing: a partir de una foto de producto se puede animar una escena con movimiento de camara y audio ambiental.
- Creacion de contenido con personaje de referencia (Ref2VA): el modo de referencia permite mantener coherencia de identidad entre planos, util en cortos narrativos o avatares.
- Investigacion sobre cuantizacion W4A4 en modelos de difusion: el repositorio sirve como caso de estudio reproducible de OrbitQuant aplicado a un transformer de video de 17B, con workflows y ejemplos publicados.
- Integracion en pipelines de ComfyUI para artistas tecnicos: el workflow JSON listo para importar y los nodos genericos permiten encadenar el modelo con otros nodos de postproceso o upscaling.
- Evaluacion comparativa de calidad de cuantizacion: los ejemplos publicados (HEVC CRF 10, H.264, master CRF 1 yuv444p, espectro de audio) permiten auditar artefactos de rejilla, ghosting y rotura de textura frente al modelo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son tiempos de ejecucion medidos por el autor:

| Escenario | Hardware | Tiempo |
|---|---|---|
| T2VA 608x480, 124 frames, 24 pasos, layout fused (OrbitQuant 0.19.1) | RTX 3090 24 GB | 115 s |
| T2VA 608x480, 124 frames, 24 pasos, layout per-projection (OrbitQuant 0.9.2) | RTX 3090 24 GB | 175 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor reporta ejecucion completa en una RTX 3090 de 24 GB con block-level group offloading.
- El decoder mantiene el VAE visual FP32 residente cuando hay 13 GiB libres (`--video-vae-placement auto`).
- GPU recomendadas: RTX 3090 24 GB (probado); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en RTX 3090; no hay datos para GPUs con menos de 24 GB.
- Opciones de despliegue: ComfyUI con el plugin ComfyUI-OrbitQuant; el runtime OrbitQuant se lanza como subproceso con flags especificos (`--disable-cuda-malloc`, `--disable-dynamic-vram`, `--disable-async-offload`).
- Entorno de referencia: torch 2.10.0+cu128, Triton 3.6.0, Diffusers `abc5e9bf`, OrbitQuant 0.19.1.
- Latencia y throughput: 115 s por generacion de 124 frames a 608x480 con 24 sigma points / 23 forwards en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-OrbitQuant-W4A4 (este) | 17,19B | no disponible | W4A4 (OrbitQuant) | minimax-h3-community-license-agreement | Hugging Face, ComfyUI |
| MiniMaxAI/MiniMax-H3 (base) | no disponible en la informacion | no disponible | BF16/FP32 | minimax-h3-community-license-agreement | Hugging Face |
| Otros modelos de video-audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La licencia `minimax-h3-community-license-agreement` no es una licencia open source estandar; es necesario revisar el texto de LICENSE antes de cualquier uso comercial.
- La cuantizacion W4A4 introduce perdida de precision frente al modelo base en BF16; el autor revisa artefactos de rejilla, ghosting y rotura de textura, pero no publica metricas objetivas (FVD, CLIP score, etc.).
- El ejemplo publicado se limita a 608x480 y 124 frames; no hay datos sobre resoluciones superiores ni duraciones mayores.
- El modelo esta fijado a una revision concreta del modelo base (`73372e6cf53e414edd3ab03e357717fb0602e758`); actualizaciones del base pueden no ser compatibles.
- El repositorio ocupa 104,1 GB, lo que exige almacenamiento considerable.
- El despliegue depende de un plugin de terceros (ComfyUI-OrbitQuant) y de una version concreta de OrbitQuant (0.19.1); versiones anteriores (0.9.2) ya no se publican y usan un layout mas lento.
- El autor advierte de que las flags de arranque de ComfyUI son necesarias para que el subproceso OrbitQuant controle su propio limite de allocator; ignorarlas puede provocar conflictos con DynamicVRAM y async-offload.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base en esta ficha.
- El modelo no es un LLM: no soporta tool calling ni razonamiento multi-paso, por lo que no debe usarse como sustituto de un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/MiniMax-H3-OrbitQuant-W4A4
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Revision del base fijada: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/73372e6cf53e414edd3ab03e357717fb0602e758
- Plugin ComfyUI-OrbitQuant: https://github.com/iamwavecut/ComfyUI-OrbitQuant
- Workflow de referencia de Comfy-Org: https://github.com/Comfy-Org/workflow_templates/blob/7653f1cdef1d92394b6ef9946018c0a8aa4136b8/templates/video_minimax_h3_t2v.json
- Workflow T2VA listo para importar: https://huggingface.co/WaveCut/MiniMax-H3-OrbitQuant-W4A4/blob/main/comfyui/workflows/MiniMax-H3-OrbitQuant-T2VA.json
- Ejemplo de video H.265 CRF 10: https://huggingface.co/WaveCut/MiniMax-H3-OrbitQuant-W4A4/resolve/main/comfyui/examples/hevc/comfyui-balanced-t2va-608x480-crf10.mp4
- Ejemplo de video H.264: https://huggingface.co/WaveCut/MiniMax-H3-OrbitQuant-W4A4/resolve/main/comfyui/examples/h264/comfyui-balanced-t2va-608x480.mp4
- Master CRF 1 yuv444p: https://huggingface.co/WaveCut/MiniMax-H3-OrbitQuant-W4A4/resolve/main/comfyui/examples/masters/comfyui-balanced-t2va-608x480-crf1.mp4
- Espectro de audio del ejemplo: https://huggingface.co/WaveCut/MiniMax-H3-OrbitQuant-W4A4/resolve/main/comfyui/examples/review/comfyui-balanced-audio-spectrum.png
