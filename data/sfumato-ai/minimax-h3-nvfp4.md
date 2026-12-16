# sfumato-ai/MiniMax-H3-NVFP4

## Resumen

MiniMax-H3-NVFP4 es una distribucion cuantizada en NVFP4 de los pesos DiT (Diffusion Transformer) de MiniMax-H3, un modelo de generacion de video y audio-video de MiniMaxAI. La cuantizacion la ha realizado Sfumato (sfumato-ai) para su runtime `tela`, y cubre las variantes `Ref2VA` (referencia a video y audio), `FL2VA` (primer/ultimo fotograma a video y audio) y MiniMax-H3-Image (texto a imagen). El repositorio pesa 189,8 GB y contiene los pesos precalibrados en 12,83 GB de NVFP4 nativo.

El modelo emplea cuantizacion de bloques de 16 elementos con valores `E2M1` y escalas `UE4M3`, una rama de bajo rango SVDQuant de rango 32 en BF16 y GPTQ con retroalimentacion de error de Cholesky y el metodo Four-Over-Six. Esta orientado exclusivamente a GPU Blackwell: `sm_120` (RTX 5090, RTX PRO 6000) y `sm_121` (DGX Spark GB10). En GPUs RTX 30/40 el autor recomienda usar la variante `sfumato-ai/MiniMax-H3-INT4`.

Su relevancia actual radica en que reduce el peso de los pesos DiT a 12,83 GB permitiendo inferencia de video e imagen de alta resolucion (hasta 16,82 MP en imagen) en hardware Blackwell de consumo, con 7,3-8,2 s de DiT y 14,3 GiB de VRAM en el ejemplo de render de imagen documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de MiniMax-H3, con cuantizacion NVFP4 de bloques de 16 elementos (`E2M1` + `UE4M3`) y rama SVDQuant de rango 32 en BF16 |
| Parametros totales | no disponible (los pesos DiT cuantizados ocupan 12,83 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 nativo (`dit=nvfp4`), activaciones MXFP8 de 8 bits (`dit=nvfp4a8`), decodificador de VAE de video en INT8 (`vae-video-dec=int8`); el autor referencia tambien INT4 para RTX 30/40 |
| Idiomas soportados | no disponible |
| Licencia | `minimax-h3-and-h3-image-community-licenses` (licencia `other` del repositorio) |
| Formato de pesos | safetensors (`dit/minimax-h3-ref2va-nvfp4.safetensors`, `dit/minimax-h3-fl2va-nvfp4.safetensors`, `dit/minimax-h3-image-nvfp4.safetensors`) |

## Arquitectura y entrenamiento

Los pesos originales pertenecen a MiniMax-H3, un modelo de difusion con arquitectura DiT para generacion de video con audio y para generacion de imagen. Sfumato no reentrena el modelo: aplica un pipeline de cuantizacion post-entrenamiento calibrado nativamente en C++ y CUDA dentro de `tela`, sin dependencias de Python. El layout NVFP4 de Blackwell usa valores `E2M1` escalados cada 16 elementos por una escala `UE4M3` sin signo de 8 bits, mas una escala por tensor FP32 `weight_scale_2`.

El proceso de calibracion combina cuatro tecnicas. Primero, una busqueda SmoothQuant + AWQ invariante a escala que normaliza RMS de activaciones y pesos por su media geometrica y elige candidatos que minimizan el error FP4 conjunto, fusionando la `smooth_scale` por canal en los kernels de normalizacion y cuantizacion de `tela`. Segundo, una rama SVDQuant de rango 32 en BF16 que absorbe las 32 direcciones singulares dominantes ponderadas por Hessian antes del redondeo a 4 bits. Tercero, GPTQ con retroalimentacion de error de Cholesky y Four-Over-Six por bloque de 16 elementos, usando el esquema `hessian_nvfp4_schur_r32_v2`.

La calibracion se realizo con Hessians nativos capturados sobre el conjunto `sfumato-ai/tela-calibration-suite`: para `Ref2VA` v2, 64 clips estratificados con 5,13 M de tokens de video y 122,6 k de audio por capa; para `FL2VA` v2, 64 clips con 4.694.193 tokens de video y 122.604 de audio por capa en las 200 capas lineales; para `H3-Image` v2, 32 imagenes fijas con 483.804 tokens por capa. En los dos primeros casos se aplico un trace-blend con `--av-lambda 0.35` y `K=0`; en imagen, `--av-lambda 0` y `K=0`.

## Capacidades

- Generacion de video a partir de referencias (`Ref2VA`): sustituye o incorpora personas y elementos de imagenes de referencia en un video.
- Generacion de video a partir de primer y ultimo fotograma (`FL2VA`).
- Generacion de audio y video conjunto, con opcion de audio forzado (`--audio forced`).
- Generacion de imagen texto-a-imagen de alta resolucion (ejemplo documentado de 3552x4736, 16,82 MP).
- Edicion de video con reemplazo de sujeto mediante referencias combinadas de imagen y video.
- Soporte de LoRAs en modo rama (`--lora ...:1.0:branch`), incluido el LoRA `pika_h3_flex_ref2va_v1_bf16.safetensors`.
- Ejecucion en dos niveles de precision de activaciones sobre el mismo checkpoint: `dit=nvfp4` (FP4) y `dit=nvfp4a8` (activaciones MXFP8 de 8 bits).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; el modelo es generativo multimodal de imagen y video, no un LLM conversacional.

## Casos de uso

- Produccion de retratos fotorrealistas de alta resolucion: con `minimax-h3-image-nvfp4.safetensors` y una imagen de referencia de 640x768 se generan stills de hasta 3552x4736 (16,82 MP) en 7,3-8,2 s de DiT con 14,3 GiB de VRAM, adecuado para impresion o material de campana.
- Reemplazo de sujeto en video: usando `Ref2VA` con una hoja de personaje (`--ref sheet.png:0.92mp`) y un video guia, se sustituye la persona del video por la del personaje, con audio forzado si se necesita conservar la pista original.
- Prototipado de video con primer y ultimo fotograma: `FL2VA` permite interpolar o animar entre dos imagenes fijas, util para storyboards y animaticos en preproduccion.
- Generacion de video con audio sincronizado: las variantes `Ref2VA` y `FL2VA` producen video y audio conjuntamente, lo que sirve para clips cortos con locucion o ambiente sin postproduccion de audio.
- Edicion de video en flujos de VFX: la combinacion de referencias de imagen y video con LoRAs de rama permite aplicar estilos o identidades concretas sobre metraje existente.
- Render local en estaciones Blackwell: al ser un build NVFP4 de 12,83 GB, se puede desplegar en RTX 5090 o RTX PRO 6000 para iterar sin depender de la nube, y en DGX Spark GB10 (`sm_121`) para entornos de desarrollo compactos.
- Integracion en pipelines de Comfy-Org: el repositorio declara compatibilidad con `MiniMax-H3-Image` de Comfy-Org, por lo que puede usarse como nodo de generacion de imagen dentro de flujos de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento documentados son de inferencia en el ejemplo de quickstart: 7,3-8,2 s de DiT y 14,3 GiB de VRAM para un still de 16,82 MP en Blackwell con `dit=nvfp4`.

## Requisitos de hardware

- VRAM estimada: 14,3 GiB en el ejemplo documentado de render de imagen de 16,82 MP con `dit=nvfp4`; el peso DiT cuantizado ocupa 12,83 GB.
- GPU obligatorias: Blackwell exclusivamente, `sm_120` (RTX 5090, RTX PRO 6000) y `sm_121` (DGX Spark GB10). En RTX 30/40 el autor indica usar `sfumato-ai/MiniMax-H3-INT4`.
- Cabe en GPU de consumo: si, en RTX 5090 (sm_120) segun el ejemplo de quickstart con 14,3 GiB de VRAM.
- Despliegue: runtime `tela` (repositorio `github.com/sfumato-ai/tela`), con subcomandos `tela render` y `tela quantize`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Descarga: `huggingface-cli download sfumato-ai/MiniMax-H3-NVFP4` de los tres safetensors DiT a `~/.tela/models/diffusion_models/`.
- Latencia y throughput: 7,3-8,2 s de DiT para imagen de 16,82 MP en Blackwell; no hay datos de throughput para video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfumato-ai/MiniMax-H3-NVFP4 | no disponible (DiT 12,83 GB en NVFP4) | no disponible | 7,3-8,2 s DiT y 14,3 GiB VRAM en still de 16,82 MP (Blackwell) | minimax-h3-and-h3-image-community-licenses | Hugging Face, solo Blackwell sm_120/sm_121 |
| sfumato-ai/MiniMax-H3-INT4 | no disponible | no disponible | no disponible | no disponible | Hugging Face, orientado a RTX 30/40 |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | minimax-h3-and-h3-image-community-licenses | Hugging Face, pesos oficiales sin cuantizar |
| sfumato-ai/MiniMax-H3-Singularity | no disponible | no disponible | no disponible | no disponible | Hugging Face, builds NVFP4 y W4A8 para el fine-tune Singularity v1.3 |

## Limitaciones y advertencias

- Restriccion de hardware severa: solo funciona en Blackwell `sm_120` y `sm_121`; en RTX 30/40 hay que usar la variante INT4.
- Licencia `other` con nombre `minimax-h3-and-h3-image-community-licenses`: hay que revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Al ser una cuantizacion de 4 bits con rama de bajo rango, existe perdida de fidelidad respecto a los pesos oficiales; el autor ofrece `dit=nvfp4a8` con activaciones MXFP8 de 8 bits para mayor fidelidad sobre el mismo checkpoint.
- El repositorio pesa 189,8 GB aunque los pesos DiT NVFP4 ocupen 12,83 GB, por lo que el espacio en disco para la descarga completa es considerable.
- No se documentan sesgos, idiomas soportados ni evaluaciones de alucinacion para este build.
- La calibracion depende de un conjunto concreto (`tela-calibration-suite`) y de hiperparametros fijos (`--av-lambda 0.35`, `K=0`); cambios en el dominio de uso pueden degradar la calidad respecto a la calibracion.
- El modelo es generativo de imagen y video, no un LLM: no tiene soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- MiniMax-H3-Image (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Variante INT4 para RTX 30/40: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Fine-tune Singularity con builds NVFP4 y W4A8: https://huggingface.co/sfumato-ai/MiniMax-H3-Singularity
- Runtime tela: https://github.com/sfumato-ai/tela
- Conjunto de calibracion: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
- SmoothQuant (arXiv:2211.10438): https://arxiv.org/abs/2211.10438
- AWQ (arXiv:2306.00978): https://arxiv.org/abs/2306.00978
- SVDQuant (arXiv:2411.05007): https://arxiv.org/abs/2411.05007
- HSVDQuant (arXiv:2610.11315): https://arxiv.org/abs/2610.11315
- Four Over Six (arXiv:2512.02010): https://arxiv.org/abs/2512.02010
- GPTQ (arXiv:2210.17323): https://arxiv.org/abs/2210.17323
