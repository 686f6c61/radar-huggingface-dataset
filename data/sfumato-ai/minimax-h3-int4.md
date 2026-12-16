# sfumato-ai/MiniMax-H3-INT4

## Resumen

MiniMax-H3-INT4 es una version cuantizada a 4 bits de los pesos oficiales de MiniMax-H3 y MiniMax-H3-Image, publicada por el usuario sfumato-ai para su runtime `tela`. El paquete incluye checkpoints DiT de 11,8 GB para las variantes Ref2VA, FL2VA y MiniMax-H3-Image, ademas de un codificador de texto Qwen3-VL 32B comprimido a 14,73 GB. El objetivo es reducir el peso en disco y en memoria del modelo original manteniendo la fidelidad numerica respecto a la version INT8 de referencia.

La cuantizacion combina W4A8 (pesos de 4 bits, activaciones de 8 bits), SmoothQuant, una rama de bajo rango SVDQuant de rango 32 en BF16, rotacion Walsh-Hadamard y GPTQ con `group_size=256`. Los checkpoints estan calibrados con Hessians nativos capturados sobre trayectorias reales de denoising de MiniMax-H3. El resultado corre en GPUs CUDA desde la serie RTX 30 (`sm_86`) y RTX 40 (`sm_89`) hasta Blackwell (`sm_120`/`sm_121`).

Es relevante porque permite ejecutar generacion de video con audio (image-to-video, text-to-image y audio-video) en GPUs de consumo, con un pico medido de 13,0 GiB de VRAM en una RTX 4090 para una imagen de 16,82 MP. El repositorio acumula 1.823.349 descargas y 42 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con codificador de texto Qwen3-VL 32B de 50 capas y VAE de video/imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (INT4 en pesos, INT8 en activaciones), GPTQ, SVDQuant, HSVDQuant, SmoothQuant; INT8 para VAE de video y para `embed_tokens`; BF16 para la rama de bajo rango y los bloques de vision |
| Idiomas soportados | no disponibles |
| Licencia | minimax-h3-and-h3-image-community-licenses (`license: other`) |
| Formato de pesos | safetensors (checkpoints DiT de 11,8 GB y codificador de texto de 14,73 GB) |

## Arquitectura y entrenamiento

El modelo base MiniMax-H3 emplea una arquitectura de difusion con transformer (DiT) para generacion de video e imagen, acoplada a un codificador de texto Qwen3-VL 32B de 50 capas y a un VAE de video/imagen. Esta version cuantizada no reentrena el modelo: parte de los pesos oficiales de MiniMaxAI/MiniMax-H3 y MiniMaxAI/MiniMax-H3-Image y aplica una calibracion post-entrenamiento nativa en C++ dentro de `tela`, sin dependencias de Python.

El proceso de cuantizacion consta de cuatro etapas: captura de Hessians nativos sobre clips estratificados (5,13 M de tokens de video y 122,6 k de tokens de audio por capa para Ref2VA v2; 4.694.193 tokens de video y 122.604 de audio para FL2VA v2; 483.804 tokens espaciales para H3-Image v2), migracion de canales con SmoothQuant para acotar los valores atipicos de activacion en las 200 capas lineales del DiT, una rama BF16 de bajo rango SVDQuant de rango 32 que preserva las 32 direcciones singulares mas relevantes segun el Hessian, y GPTQ con rotacion Walsh-Hadamard de 256 elementos y `group_size=256`. El codificador de texto usa GPTQ con Hessian completo, rotacion Walsh-Hadamard, rama SVDQuant de rango 32 en BF16, `embed_tokens` en INT8 y bloques de vision en BF16.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) en las variantes Ref2VA y FL2VA.
- Generacion de video con audio sincronizado (audio-video generation).
- Generacion de imagen a partir de texto (text-to-image) mediante el checkpoint MiniMax-H3-Image.
- Referencias multimodales: el prompt puede referenciar imagenes (`<Picture 1>`) y videos (`<Video 1>`) para tareas de sustitucion de personaje o transferencia de estilo.
- Soporte de LoRA en tiempo de inferencia (por ejemplo, `pika_h3_flex_ref2va_v1_bf16.safetensors` con peso y rama configurables).
- Audio forzado (`--audio forced`) en generacion de video.
- Codificacion de texto y vision con Qwen3-VL 32B cuantizado a W4A8, con coseno de 0,999951 en las 50 capas frente al INT8 de referencia.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el pipeline declarado es `image-to-video`.

## Casos de uso

- Generacion de retratos de alta resolucion: con el checkpoint `minimax-h3-image-int4.safetensors` y el VAE 2D de Ostris se puede renderizar una imagen de 16,82 MP (3552x4736) con un pico de 13,0 GiB de VRAM en una RTX 4090, adecuado para produccion editorial o impresion.
- Sustitucion de personaje en video (character swap): la variante Ref2VA permite reemplazar la persona de un video de referencia por la de una imagen usando prompts con referencias `<Video 1>` y `<Picture 1>`, util en postproduccion y doblaje visual.
- Generacion de video con audio sincronizado: el modo `--audio forced` y los checkpoints Ref2VA/FL2VA permiten producir clips con pista de audio generada, aplicable a contenido corto para redes sociales.
- Prototipado en GPU de consumo: al correr en RTX 30/40 y Blackwell con checkpoints de 11,8 GB, es viable iterar prompts y semillas en estaciones de trabajo sin acceso a clusters.
- Integracion en pipelines de postproduccion: el runtime `tela` expone comandos CLI (`tela render`) con parametros de cuantizacion (`--quant dit=w4a8`, `--quant vae-video-dec=int8`, `--quant text=w4a8`) que se pueden orquestar desde scripts.
- Evaluacion de fine-tunes de la comunidad: el repositorio incluye builds W4A8 y NVFP4 para el fine-tune Singularity v1.3 en `sfumato-ai/MiniMax-H3-Singularity`, lo que permite comparar variantes con el mismo esquema de cuantizacion.
- Despliegue con codificador de texto comprimido: el Qwen3-VL 32B W4A8 de 14,73 GB reduce un 45,7% el espacio en disco y RAM frente al INT8 de 27,14 GB, con 0,48 s de codificacion en RTX 4090 y 0,50 s en RTX 3090, lo que facilita servir el pipeline completo en una sola GPU.

## Benchmarks y rendimiento

| Metrica | Medido | Referencia / significado |
|---|---:|---|
| Tamano del checkpoint de texto | 14,73 GB | Frente a 27,14 GB en INT8; 45,7% menor en disco y RAM |
| Coseno de texto en 50 capas | 0,999951 | Coincidencia de estados ocultos frente al INT8 de 27,14 GB |
| Coseno de condicionamiento de vision | 0,997494 | Coincidencia multimodal con referencia de imagen frente al INT8 |
| PSNR end-to-end T2V | 31,88 dB | Cercania del video de salida a la codificacion de texto INT8; 0 NaN |
| Codificacion fijada en RTX 3090 | 0,50 s | Codificacion completa de 50 capas desde RAM fijada |
| Codificacion fijada en RTX 4090 | 0,48 s | Codificacion completa de 50 capas desde RAM fijada |
| Pico de VRAM en RTX 4090 | 13,0 GiB | Render de imagen fija de 16,82 MP con VAE 2D de Ostris |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las metricas anteriores son de fidelidad de cuantizacion y de rendimiento del pipeline.

## Requisitos de hardware

- VRAM estimada: 13,0 GiB de pico medidos en RTX 4090 para una imagen fija de 16,82 MP con el VAE 2D de Ostris. Para video no se documenta el pico exacto, pero los checkpoints DiT ocupan 11,8 GB y el codificador de texto 14,73 GB, por lo que se recomienda al menos 24 GB para cargar el pipeline completo.
- GPUs recomendadas: RTX 3090, RTX 4090, y GPUs Blackwell (`sm_120`/`sm_121`). Para FP4 nativo en Blackwell existe la variante `sfumato-ai/MiniMax-H3-NVFP4`.
- Compatibilidad: corre en GPUs CUDA desde la serie RTX 30 (`sm_86`) y RTX 40 (`sm_89`) hasta Blackwell. Cabe en GPUs de consumo de gama alta (RTX 3090/4090); no se documenta soporte en GPUs de menos de 16 GB.
- Opciones de despliegue: el runtime `tela` (repositorio `github.com/sfumato-ai/tela`) es el soportado oficialmente, con comandos `tela render` y parametros de cuantizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: codificacion del texto en 0,48 s (RTX 4090) y 0,50 s (RTX 3090). No se documentan latencias de denoising ni throughput de video.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-INT4 (este) | no disponible | no disponible | PSNR T2V 31,88 dB; coseno texto 0,999951 frente a INT8 | minimax-h3-and-h3-image-community-licenses | Hugging Face, runtime `tela` |
| MiniMax-H3 (base oficial) | no disponible | no disponible | Referencia de calidad completa | licencia comunitaria MiniMax-H3 | Hugging Face |
| MiniMax-H3-INT8 (base de comparacion) | no disponible | no disponible | Referencia de texto de 27,14 GB | licencia comunitaria MiniMax-H3 | Referenciado en la model card |
| MiniMax-H3-NVFP4 | no disponible | no disponible | FP4 nativo en Blackwell | licencia comunitaria MiniMax-H3 | `sfumato-ai/MiniMax-H3-NVFP4` |

No se dispone de datos de parametros, contexto ni benchmarks de modelos alternativos de generacion de video en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A8 introduce perdida numerica: el PSNR T2V frente al INT8 es de 31,88 dB y el coseno de condicionamiento de vision es de 0,997494, por debajo de la unidad; puede haber diferencias perceptibles en detalles finos.
- No se documentan sesgos conocidos ni el comportamiento del modelo en idiomas distintos del ingles; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion y artefactos en contenido generado no cuantificado en la model card; el modelo es generativo de video e imagen y no se ofrecen garantias de fidelidad semantica.
- La licencia es `minimax-h3-and-h3-image-community-licenses` (`license: other`), no una licencia permisiva estandar; es necesario revisar `LICENSE` antes de cualquier uso comercial.
- El repositorio ocupa 85,4 GB, por lo que la descarga y el almacenamiento requieren planificacion.
- El despliegue esta atado al runtime `tela`; no se documentan integraciones con otros motores de inferencia.
- Las calibraciones se realizaron sobre clips y stills especificos (`tela-calibration-suite`, 64 clips estratificados y 32 stills), por lo que el rendimiento fuera de esas distribuciones no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sfumato-ai/MiniMax-H3-INT4
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Modelo base MiniMax-H3-Image: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- MiniMax-H3-Image (Comfy-Org): https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Codificador de texto Qwen3-VL 32B Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Runtime `tela`: https://github.com/sfumato-ai/tela
- Variante NVFP4: https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4
- Fine-tune Singularity: https://huggingface.co/sfumato-ai/MiniMax-H3-Singularity
- Suite de calibracion: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
- Paper SVDQuant: https://arxiv.org/abs/2411.05007
- Paper HSVDQuant: https://arxiv.org/abs/2610.11315
- Paper GPTQ: https://arxiv.org/abs/2210.17323
