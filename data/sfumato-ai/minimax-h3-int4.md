# sfumato-ai/MiniMax-H3-INT4

## Resumen

MiniMax-H3-INT4 es una version cuantizada en 4 bits de los pesos oficiales de MiniMax-H3 y MiniMax-H3-Image, desarrollada por sfumato-ai para su runtime de inferencia `tela`. El paquete incluye checkpoints DiT en formato W4A8 de 11,8 GB para las variantes Ref2VA, FL2VA y MiniMax-H3-Image, ademas de un text encoder Qwen3-VL 32B comprimido de 27,14 GB (INT8) a 14,73 GB (W4A8). El objetivo es ejecutar generacion de video, video con audio y text-to-image de alta resolucion en GPUs CUDA de consumo, desde RTX 30-series (`sm_86`) hasta Blackwell (`sm_120`/`sm_121`).

La relevancia del modelo radica en la reduccion de requisitos de memoria: el render de una imagen de 16,82 MP con el checkpoint INT4 alcanza un pico de 13,0 GiB de VRAM en una RTX 4090, y el text encoder completo de 50 capas se codifica en 0,48-0,50 s con streaming desde RAM fijada en RTX 4090 y RTX 3090 respectivamente. La cuantizacion se calibra de forma nativa en C++ con heuristicos de trayectorias reales de denoising, combinando SmoothQuant, ramas low-rank SVDQuant de rango 32, GPTQ con rotacion Walsh-Hadamard y asignacion de orden de activacion por grupo.

El repo acumula 4.234.950 descargas y 83 likes, con un tamano total de 85,4 GB, y se distribuye bajo la licencia comunitaria minimax-h3-and-h3-image-community-licenses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con text encoder Qwen3-VL 32B de 50 capas; 200 capas lineales en el DiT |
| Parametros totales | No disponible (los checkpoints se distribuyen cuantizados; tamano de repo 85,4 GB) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (INT4 pesos, INT8 activaciones), GPTQ con rotacion Walsh-Hadamard, SVDQuant/HSVDQuant rango 32 en BF16, SmoothQuant; INT8 para embed_tokens y VAE video-dec; BF16 para bloques de vision; variante NVFP4 disponible en repo separado |
| Idiomas soportados | No disponibles |
| Licencia | minimax-h3-and-h3-image-community-licenses (licencia comunitaria) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo base MiniMax-H3 y de MiniMax-H3-Image. El backbone generativo es un Diffusion Transformer (DiT) con 200 capas lineales, acompañado de un text encoder multimodal Qwen3-VL 32B de 50 capas que procesa prompts de texto e imagenes de referencia. El pipeline cubre image-to-video, text-to-video, video con audio (Ref2VA, FL2VA) y text-to-image de alta resolucion.

La calibracion se realiza de forma nativa en C++ dentro de `tela`, sin dependencias de Python, capturando hessianos reales sobre trayectorias de denoising. Para Ref2VA v2 se emplean 64 clips estratificados del dataset `sfumato-ai/tela-calibration-suite`, acumulando 5,13 M de tokens de video y 122,6 k de tokens de audio por capa, con blending `--av-lambda 0.13` y `K=0` en 4 bits. Para FL2VA v2 se usan los mismos 64 clips con 4.694.193 tokens de video y 122.604 de audio por capa, `--av-lambda 0.16` y `K=0`. Para H3-Image v2 se calibra sobre 32 imagenes fijas, con 483.804 tokens espaciales por capa y `--av-lambda 0`. El procedimiento aplica SmoothQuant para migrar valores atipicos de activacion, una rama BF16 de rango 32 segun SVDQuant y HSVDQuant, y GPTQ con rotacion Walsh-Hadamard de 256 canales y `group_size=256`. El text encoder Qwen3-VL 32B usa GPTQ Full-Hessian con rotacion Walsh-Hadamard, rama SVDQuant rango 32 en BF16, `embed_tokens` en INT8 y bloques de vision en BF16.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) y de texto (text-to-video).
- Generacion conjunta de video y audio (audio-video generation), con variantes Ref2VA y FL2VA.
- Text-to-image de alta resolucion: el ejemplo oficial renderiza una imagen de 16,82 MP (3552x4736).
- Referencia multimodal mediante imagenes (`<Picture 1>`) y videos (`<Video 1>`), con intercambio de personajes (character swap) y transferencia de movimiento guiada por video.
- Condicionamiento por audio forzado (`--audio forced`).
- Soporte de LoRA: el ejemplo oficial carga `pika_h3_flex_ref2va_v1_bf16.safetensors` con peso 1.0 y modo `branch`.
- Codificacion multimodal de prompts con el text encoder Qwen3-VL 32B, incluyendo referencias visuales.
- Ejecucion en GPUs CUDA desde `sm_86` (RTX 30-series) y `sm_89` (RTX 40-series) hasta Blackwell `sm_120`/`sm_121`.
- Decodificacion de video con VAE cuantizado en INT8 (`--quant vae-video-dec=int8`) y VAE de imagen 2D seleccionable (`--image-vae auto`).

## Casos de uso

- Generacion de retratos en alta resolucion: render de imagenes de 16,82 MP a partir de una imagen de referencia y un prompt, con pico de 13,0 GiB de VRAM en RTX 4090, adecuado para flujos de produccion fotografica asistida por IA en estaciones de trabajo de gama consumer.
- Intercambio de personajes en video: sustitucion del sujeto de un video guia (`<Video 1>`) por el personaje de una imagen de referencia (`<Picture 1>`) conservando audio, util para doblaje, publicidad o postproduccion con presupuesto de VRAM reducido.
- Animacion de imagenes fijas (image-to-video): conversion de retratos o ilustraciones en clips con movimiento controlado mediante la variante Ref2VA o FL2VA, con pesos de 11,8 GB aptos para GPUs de 24 GB.
- Generacion de video con audio sincronizado: la variante Ref2VA produce video y audio conjuntamente (el calibrado registra 122,6 k tokens de audio por capa), aplicable a clips promocionales, avatares hablantes o contenido para redes.
- Prototipado rapido de pipelines generativos en `tela`: el text encoder de 14,73 GB se codifica en 0,48 s en RTX 4090 y 0,50 s en RTX 3090 con streaming desde RAM fijada, lo que permite iterar prompts y referencias sin recargar el modelo en VRAM.
- Integracion en pipelines de investigacion sobre cuantizacion: los checkpoints W4A8 con GPTQ, SVDQuant y SmoothQuant sirven como referencia reproducible para estudiar degradacion de calidad (coseno de 0.999951 en el text encoder y PSNR de 31,88 dB en T2V) frente a INT8.
- Despliegue en equipos con RTX 30-series: al soportar `sm_86` y `sm_89`, el modelo permite generar video en GPUs de generaciones anteriores donde las alternativas en BF16 o FP4 no son viables.

## Benchmarks y rendimiento

| Metrica | Medido | Referencia / significado |
|---|---|---|
| Tamano del checkpoint del text encoder | 14,73 GB | Frente a 27,14 GB en INT8; 45,7 % menos en disco y RAM |
| Coseno de texto (50 capas) | 0,999951 | Coincidencia de estados ocultos frente al encoder INT8 de 27,14 GB |
| Coseno de condicionamiento visual | 0,997494 | Coincidencia multimodal con imagen de referencia frente al encoder INT8 |
| PSNR end-to-end en T2V | 31,88 dB | Cercania del video generado a la codificacion de texto INT8, con 0 NaN |
| Codificacion fijada en RTX 3090 | 0,50 s | Codificacion completa de 50 capas con streaming desde RAM de host fijada |
| Codificacion fijada en RTX 4090 | 0,48 s | Codificacion completa de 50 capas con streaming desde RAM de host fijada |
| Pico de VRAM en render de imagen 16,82 MP | 13,0 GiB | Medido en RTX 4090 con checkpoint `minimax-h3-image-int4.safetensors` |

No se han publicado resultados de benchmarks de calidad generativa (FID, VBench, MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,0 GiB de pico para el render de una imagen de 16,82 MP en RTX 4090 con el checkpoint INT4 y VAE de imagen 2D (Ostris). Los checkpoints DiT ocupan 11,8 GB cada uno; el text encoder ocupa 14,73 GB y se ejecuta con streaming desde RAM fijada, por lo que no requiere residir completo en VRAM.
- GPUs recomendadas: RTX 4090 (`sm_89`) y RTX 3090 (`sm_86`) para ejecucion de consumo; Blackwell `sm_120`/`sm_121` soportado para INT4, y variante NVFP4 separada (`sfumato-ai/MiniMax-H3-NVFP4`) para FP4 nativo en Blackwell.
- Compatibilidad con GPUs consumer: si, desde RTX 30-series (`sm_86`) en adelante, segun la model card. El ejemplo oficial de render completo cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: runtime `tela` (https://github.com/sfumato-ai/tela) como via oficial; los pesos se distribuyen en safetensors y se cargan con `huggingface-cli download` a `~/.tela/models/diffusion_models/` y `~/.tela/models/text_encoders/`. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: codificacion del text encoder en 0,48 s (RTX 4090) y 0,50 s (RTX 3090). Latencia de render de imagen o video no disponible.

## Comparativa con modelos similares

| Modelo | Tamano del checkpoint | Cuantizacion | Hardware minimo | Licencia comunitaria | Disponibilidad |
|---|---|---|---|---|---|
| sfumato-ai/MiniMax-H3-INT4 | DiT 11,8 GB; text encoder 14,73 GB | W4A8, GPTQ, SVDQuant, SmoothQuant | RTX 30-series (`sm_86`) en adelante | minimax-h3-and-h3-image-community-licenses | Repo publico, 4.234.950 descargas |
| sfumato-ai/MiniMax-H3-NVFP4 | No disponible | NVFP4 | Blackwell (`sm_120`/`sm_121`) | minimax-h3-and-h3-image-community-licenses | Repo publico de sfumato-ai |
| sfumato-ai/MiniMax-H3-Singularity | No disponible | W4A8 y NVFP4 | No disponible | minimax-h3-and-h3-image-community-licenses | Repo publico; pesos para el fine-tune Singularity v1.3 |
| MiniMaxAI/MiniMax-H3 (base) | No disponible | Pesos oficiales sin cuantizar | Superior al checkpoint INT4 (no disponible) | minimax-h3-and-h3-image-community-licenses | Repo oficial |
| MiniMaxAI/MiniMax-H3-Image (base) | No disponible | Pesos oficiales sin cuantizar | No disponible | minimax-h3-and-h3-image-community-licenses | Repo oficial |

No se dispone de datos de rendimiento generativo que permitan comparar calidad numericamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo generativo de imagen y video, cabe esperar sesgos sociodemograficos heredados de los datos de entrenamiento del modelo base, no documentados aqui.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo genera contenido visual, por lo que pueden aparecer artefactos y contenido no fiel al prompt.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados figuran como no disponibles. El text encoder Qwen3-VL 32B puede degradarse tras la cuantizacion; el coseno medido frente a INT8 es de 0,999951 en texto y 0,997494 en condicionamiento visual, no frente al modelo en BF16.
- Restricciones de licencia: la licencia es comunitaria (minimax-h3-and-h3-image-community-licenses), no open source estandar; conviene revisar el archivo LICENSE antes de cualquier uso comercial en produccion.
- Uso en produccion: la ejecucion depende del runtime `tela` (C++), no de frameworks habituales como PyTorch, vLLM o diffusers; el flujo de `huggingface-cli download` + `mv` a rutas fijas (`~/.tela/models/`) es especifico de ese runtime.
- El render de imagen de 16,82 MP consume 13,0 GiB de VRAM en RTX 4090, lo que deja margen reducido en GPUs de 16 GB o con tareas concurrentes.
- Las GPUs anteriores a RTX 30-series (`sm_86`) no estan soportadas segun la model card.
- Los checkpoints NVFP4 requieren Blackwell; en otras arquitecturas hay que usar la variante INT4.
- El repo ocupa 85,4 GB en disco, muy por encima del tamano de un solo checkpoint DiT, por lo que la descarga completa puede ser costosa en almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- MiniMax-H3-Image (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Variante NVFP4: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Fine-tune Singularity v1.3: https://huggingface.co/sfumato-ai/MiniMax-H3-Singularity
- Dataset de calibracion: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
- Runtime tela: https://github.com/sfumato-ai/tela
- Qwen3-VL 32B Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper de referencia (arXiv 2210.17323): https://arxiv.org/abs/2210.17323
