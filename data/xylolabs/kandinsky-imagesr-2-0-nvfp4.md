# Xylolabs/Kandinsky-ImageSR-2.0-NVFP4

## Resumen

Kandinsky-ImageSR-2.0-NVFP4 es una version cuantizada en NVFP4 (4 bits en pesos) del modelo de superresolucion de imagen Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y empaquetado por Xylolabs. El modelo resuelve tareas de mejora de resolucion nativa (x1) y escalado x2 y x4 sobre imagenes de entrada, empleando un transformer DiT (Diffusion Transformer) con 26 pasos de tiempo precalculados y un VAE FLUX.1 incluido en el paquete. El repositorio ocupa 2,4 GB y los metadatos del Hub indican 2.238.631.576 parametros de pesos completos.

La relevancia de esta variante radica en la reduccion de huella de memoria y almacenamiento frente al transformer BF16 original (7,39 GiB en disco), manteniendo metricas de reconstruccion competitivas: PSNR de 32,41 dB y SSIM de 0,96370 en la configuracion NVFP4-W4A16, y 28,18 dB y 0,91985 en NVFP4-W4A4. Esta pensada para despliegues con GPUs NVIDIA que soporten el formato NVFP4, y se distribuye como pipeline de Diffusers con la etiqueta `image-to-image`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con VAE FLUX.1 incluido; 26 pasos de tiempo precalculados |
| Parametros totales | 2.238.631.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4); el modelo base ofrece BF16, GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors), libreria diffusers |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del transformer de difusion Kandinsky-ImageSR-2.0, que opera como pipeline de imagen a imagen para superresolucion. El transformer incorpora 26 pasos de tiempo precalculados con condicionamiento de texto cero y modulacion visual, lo que permite ejecutar x1, x2 y x4 sin necesidad de un codificador de texto en tiempo de inferencia. El paquete incluye el VAE de FLUX.1 para codificar y decodificar imagenes.

La cuantizacion NVFP4 se aplica sobre los pesos del transformer mediante el formato compressed-tensors de ModelOpt. Se publican dos configuraciones: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Superresolucion de imagen con factores x1 (mejora a resolucion nativa), x2 y x4.
- Control de "creatividad" mediante el parametro `creativity` (rango 0 a 8, valor por defecto 4) y el parametro `t` por escala.
- Procesamiento por tiles con solapamiento configurable (por ejemplo, 25% de overlap) para imagenes de gran tamano.
- Integracion con ComfyUI mediante el nodo oficial `kandinsky-imagesr`.
- Ejecucion en pipeline de Diffusers (`KandinskyImageSRPipeline`).
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues, al ser un modelo exclusivamente de imagen.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion: el modelo permite escalar x2 o x4 con control de creatividad para equilibrar fidelidad y detalle sintetizado, util en digitalizacion de archivos.
- Mejora de imagenes para impresion: con x4 sobre entradas de 1024x1024 se obtienen salidas de 4096x4096, adecuadas para artes graficas o carteleria.
- Preprocesado en pipelines de vision por computador: aumentar la resolucion de imagenes antes de pasarlas a detectores o clasificadores que rinden mejor con mas pixeles.
- Integracion en flujos de trabajo de ComfyUI: el nodo oficial permite encadenar la superresolucion con otros nodos de generacion o edicion de imagen sin salir del entorno.
- Procesamiento por tiles de imagenes muy grandes: el soporte de tiles con solapamiento permite tratar imagenes de alta resolucion sin exceder la VRAM disponible.
- Despliegue en entornos con VRAM limitada: la version NVFP4 reduce el peso en disco a 2,4 GB frente a los 7,39 GiB del BF16, facilitando su ejecucion en GPUs de gama media con soporte NVFP4.
- Mejora de fotogramas en pipelines de video: aunque existe un modelo especifico de video super-resolution (Kandinsky 6.0 VSR), esta variante puede aplicarse fotograma a fotograma en flujos sencillos.

## Benchmarks y rendimiento

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | NVFP4 | 2,278 | si | 0,027288 | 0,995242 | 32,41 | 0,96370 | 0,01202 |
| Xylolabs NVFP4-W4A4 | NVFP4 | 2,278 | si | 0,089959 | 0,983936 | 28,18 | 0,91985 | 0,02588 |

Tiempos de inferencia en H100 80 GB con entrada de 1024x1024, 25% de solapamiento y un tile por llamada (t = 0,025 en x1, creatividad 4 en x2 y x4):

| Escala | Eager | Compilado |
|---|---:|---:|
| x1 | 0,327 s | 0,172 s |
| x2 | 2,86 s | 1,46 s |
| x4 | 7,96 s | 4,04 s |

La columna compilada usa bloques DiT compilados, decodificador VAE compilado y FlashAttention-3. Los tiempos excluyen la exportacion a PNG.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB en disco; con activaciones y buffers de inferencia se estima un uso de VRAM superior, aunque no se publica una cifra exacta.
- GPU recomendadas: NVIDIA H100 (se publican tiempos medidos en H100 80 GB); se requiere una GPU con soporte de NVFP4 para aprovechar la cuantizacion.
- Cabe en GPU de consumo: no disponible; la compatibilidad con GPUs consumer depende del soporte de NVFP4 en la generacion de GPU empleada.
- Opciones de despliegue: pipeline de Diffusers (`KandinskyImageSRPipeline`), nodo de ComfyUI (`kandinsky-imagesr`), y variantes alternativas del modelo base en GGUF, MLX (8/6/4 bits) y Tenstorrent-Tensix.
- Latencia y throughput: en H100, 0,172 s (x1), 1,46 s (x2) y 4,04 s (x4) en modo compilado para una imagen de 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-NVFP4 (W4A16) | 2.238.631.576 | No aplica | PSNR 32,41 dB, SSIM 0,96370 | MIT | Hugging Face, 2,4 GB |
| Kandinsky-ImageSR-2.0 (BF16 base) | 2.238.631.576 | No aplica | No disponible en la informacion | MIT | Hugging Face, 7,39 GiB |
| Kandinsky-ImageSR-2.0-GGUF Q8_0 | No disponible | No aplica | No disponible | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-INT8-ConvRot | No disponible | No aplica | No disponible | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-W4A8-ConvRot | No disponible | No aplica | No disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo las metricas de las dos variantes NVFP4 de Xylolabs.

## Limitaciones y advertencias

- El modelo esta orientado exclusivamente a imagen; no procesa texto ni ofrece capacidades de razonamiento o generacion textual.
- La cuantizacion NVFP4 introduce perdida de calidad medible: W4A4 degrada el PSNR de 32,41 a 28,18 dB y el SSIM de 0,96370 a 0,91985 respecto a W4A16.
- La inferencia con NVFP4 requiere hardware NVIDIA compatible con este formato; no se garantiza su funcionamiento en GPUs sin soporte.
- El parametro `creativity` puede introducir detalle sintetizado no presente en la imagen original; en aplicaciones forenses o de documentacion conviene usar valores bajos.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni evaluacion en dominios especificos (medico, satelital, etc.).
- La licencia MIT permite uso comercial, pero el VAE FLUX.1 incluido puede tener condiciones adicionales que no se detallan en la model card.
- El modelo tiene 53 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Demo oficial: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web de KandinskyLab: https://kandinskylab.ai/
- Modelo de video super-resolution relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de video super-resolution: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub de video super-resolution: https://github.com/kandinskylab/kandinsky-video-sr
