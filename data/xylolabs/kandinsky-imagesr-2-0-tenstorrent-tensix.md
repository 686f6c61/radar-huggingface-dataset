# Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix

## Resumen

Kandinsky-ImageSR-2.0-Tenstorrent-Tensix es una compilacion cuantizada del modelo de superresolucion de imagenes Kandinsky ImageSR 2.0 de KandinskyLab, adaptada por Xylolabs para la ejecucion en aceleradores Tenstorrent (Blackhole y Wormhole) mediante la pila TT-NN. El paquete incluye dos variantes de cuantizacion: bfloat8_b (`bfp8/`) y bfloat4_b (`bfp4/`), junto con el VAE AutoencoderKL de FLUX.1 empaquetado. El modelo resuelve tareas de mejora a resolucion nativa (x1) y de reescalado x2 y x4, y es relevante ahora porque permite desplegar un modelo de difusion de superresolucion en hardware Tenstorrent sin depender de GPU, con cifras de calidad y de consumo energetico medidas sobre un chip Blackhole p300c.

El modelo base emplea una arquitectura transformer (DiT) con acondicionamiento de texto vacio precalculado y modulacion visual para 26 pasos de tiempo. El transformer en BF16 ocupa 7,39 GiB en disco y el repositorio completo de la variante Tenstorrent ocupa 16,0 GB. La adaptacion prioriza la inferencia en tiles BFP8 y BFP4, y mantiene las tres escalas x1, x2 y x4 en ambas cuantizaciones.

El proyecto es comunitario e independiente: no esta afiliado ni respaldado por Tenstorrent Inc. Se publica bajo licencia MIT y se distribuye como libreria de Diffusers con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con modulacion visual y acondicionamiento de texto vacio precalculado para 26 pasos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de tokens de texto) |
| Tipos de cuantizacion | bfloat8_b (bfp8) y bfloat4_b (bfp4) para Tenstorrent TT-NN; el modelo base ofrece BF16, GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot |
| Idiomas soportados | no disponible (el modelo base usa acondicionamiento de texto vacio precalculado) |
| Licencia | MIT |
| Formato de pesos | safetensors (tile layout de TT-NN); pesos en carpetas `bfp8/` y `bfp4/` |
| Tamano | 4,260 GB (bfp8) y 2,293 GB (bfp4); repositorio completo de 16,0 GB |
| Escalas de superresolucion | x1, x2 y x4 |
| Hardware objetivo | Tenstorrent Blackhole y Wormhole (TT-NN 0.83.0) |
| Repositorio original | kandinskylab/Kandinsky-ImageSR-2.0 (transformer BF16 de 7,39 GiB) |

## Arquitectura y entrenamiento

El modelo base Kandinsky ImageSR 2.0 es un transformer de difusion (DiT) disenado para superresolucion de imagenes que soporta mejora a resolucion nativa (x1) y reescalado x2 y x4 en un mismo paquete. En lugar de condicionar con prompts textuales, el transformer utiliza una condicion de texto vacia precalculada y modulacion visual para 26 pasos de tiempo, lo que simplifica la inferencia y elimina la necesidad de un codificador de texto en produccion. El paquete incluye el codificador/decodificador autoenconder VAE AutoencoderKL de FLUX.1.

La variante Tenstorrent-Tensix, elaborada por Xylolabs, recompila los pesos del transformer a los formatos nativos de TT-NN: bfloat8_b y bfloat4_b con layout de tiles. El VAE de FLUX.1 se empaqueta con el modelo. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se usaron tecnicas de RLHF o DPO. Los datos de precision disponibles se refieren exclusivamente a la cuantizacion: bfp8 alcanza un cosine de 0,999790 y PSNR de 45,19 dB sobre la salida del modelo, mientras que bfp4 baja a cosine de 0,992907 y PSNR de 30,94 dB.

## Capacidades

- Superresolucion de imagenes con factores x1 (mejora a resolucion nativa), x2 y x4.
- Salida en resoluciones que llegan a 1024 x 1024 en los benchmarks publicados (y 512 x 512 como tamano de referencia).
- Flujo de imagen a imagen (image-to-image) mediante `KandinskyImageSRPipeline` de Diffusers.
- Ejecucion en hardware Tenstorrent Blackhole y Wormhole mediante TT-NN, sin GPU.
- Compatibilidad con ComfyUI mediante el nodo `kandinsky-imagesr` (referido al modelo base).
- No dispone de capacidades de generacion de texto, codigo, vision por understanding ni tool calling: es un modelo especializado exclusivamente en restauracion y reescalado de imagen.

## Casos de uso

- Restauracion de archivo fotografico: aplicar x2 o x4 sobre digitalizaciones de baja resolucion en un servidor con un chip Blackhole p300c, aprovechando el PSNR de 45,19 dB en bfp8 y el bajo consumo medido (5,5 J por imagen a 512 x 512).
- Pipeline de e-commerce: reescalar imagenes de producto a 1024 x 1024 de forma uniforme y determinista, con 0,59 s por imagen en Blackhole bfp8, antes de subirlas al catalogo.
- Previsualizacion de alta resolucion en edicion grafica: integrar el modelo como nodo de ComfyUI para reescalar bocetos o tenderos intermedios dentro de flujos de trabajo de diseno.
- Aumento de calidad en supervisoria y videovigilancia: mejorar fotogramas clave de baja resolucion en local, sin GPU, con una latencia de 103 ms en 512 x 512 (bfp8, paso unico de DiT) y medicion de energia de 5,5 a 7,3 J.
- Investigacion en cuantizacion y hardware specjalizado: comparar bfp8 frente a bfp4 en condiciones reales (PSNR 45,19 vs. 30,94 dB) para calibrar el compromiso entre calidad, tamano (4,260 vs. 2,293 GB) y potencia en un chip Tenstorrent.
- Despliegue en entornos de bajo presupuesto energetico: un nodo de superresolucion en el borde con un Blackhole p300c operando a 53,5 W (512 x 512, bfp8) o 121,9 W (1024 x 1024, bfp8), frente a una GPU convencional.
- Prototipado en entornos limitados de memoria: la variante bfp4 (2,293 GB) permite cargar el modelo en un chip Tenstorrent con menos 3 GB de memoria dedicados, a costa de perder 14,25 dB de PSNR respecto a bfp8.

## Benchmarks y rendimiento

Precision de las cuantizaciones frente al modelo base:

| Carpeta | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8/` | 4,260 | si | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| `bfp4/` | 2,293 | si | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |

Rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, paso unico de DiT, `tensix-runner` del 2026-12-19, `ttnn 0.83.0`):

| Carpeta | Carga (s) | Resolucion | Mediana en caliente (s) | Potencia (W) | Energia (J/img) | Comprobacion de salida |
|---|---:|---|---:|---:|---:|---|
| `bfp8/` | 13,5 | 512 x 512 | 0,103 | 53,5 | 5,5 | finita |
| `bfp8/` | 13,5 | 1024 x 1024 | 0,590 | 121,9 | 71,9 | finita |
| `bfp4/` | 15,3 | 512 x 512 | 0,103 | 70,5 | 7,3 | finita |
| `bfp4/` | 15,3 | 1024 x 1024 | 0,573 | 105,0 | 60,2 | finita |

No se han publicado otros resultados de benchmarks (como MMLU, HumanEval o GSM8K) en la informacion disponible, ya que el modelo no es de texto.

## Requisitos de hardware

- Hardware objetivo: chip Tenstorrent Blackhole p300c o Wormhole; las mediciones publicadas corresponden a un Blackhole p300c (TT-QuietBox 2).
- VRAM: no hablemos de VRAM, pero el modelo requiere memoria del chip Tenstorrent en la que cargar 4,260 GB (bfp8) o 2,293 GB (bfp4) de pesos; el paquete completo del repositorio ocupa 16,0 GB en disco.
- Tiempo de carga medido: 13,5 s en bfp8 y 15,3 s en bfp4 (ambas resoluciones).
- No cabe en GPU de consumo (no es un modelo CUDA): no hay soporte publicado para RTX, A100, H100, etc. en esta variante.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior que llame a TT-NN 0.83.0; para GPU, las variantes del modelo base (GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot) o las conversiones MLX y NVFP4 de Xylolabs.
- Latencia: 0,103 s (512 x 512) y 0,590 s (1024 x 1024) en bfp8; 0,103 s y 0,573 s en bfp4 (mediana en caliente, paso unico de DiT).
- Consumo: 53,5 W y 121,9 W en bfp8; 70,5 W y 105,0 W en bfp4, respectivamente a 512 y 1024.
- Encargia por imagen: 5,5 J (bfp8, 512), 71,9 J (bfp8, 1024), 7,3 J (bfp4, 512) y 60,2 J (bfp4, 1024).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Escalas | PSNR | Licencia | Sustrato | Disponibilidad |
|---|---|---|---:|---:|---|---|---|
| Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix | DiT cuantizado BFP8/BFP4 | 4,260 GB / 2,293 GB | x1, x2, x4 | 45,19 / 30,94 dB | MIT | Tenstorrent Blackhole/Wormhole | Publico en HF |
| kandinskylab/Kandinsky-ImageSR-2.0 | DiT BF16 | 7,39 GiB | x1, x2, x4 | referencia | MIT | GPU / Diffusers / ComfyUI | Publico en HF |
| Xylolabs/Kandinsky-ImageSR-2.0-GGUF | GGUF (Q8_0 y otras) | no disponible | x1, x2, x4 | no disponible | MIT | CPU, GPU | Publico en HF |
| Xylolabs/Kandinsky-ImageSR-2.0-NVFP4 | NVFP4 | no disponible | x1, x2, x4 | no disponible | MIT | NVIDIA (NVFP4) | Publico en HF |
| Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit / 6bit / 4bit | MLX 8/6/4 bits | no disponible | x1, x2, x4 | no disponible | MIT | Apple Silicon | Publico en HF |
| kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot / W4A8-ConvRot | INT8 / W4A8 | no disponible | x1, x2, x4 | no disponible | MIT | GPU | Publico en HF |

No se dispone en la informacion proporcionada de cifras comparativas de modelos de superresolucion que no pertenezcan a la familia Kandinsky, como modelos de Real-ESRGAN, SwinIR o similares, por lo que no se incluyen.

## Limitaciones y advertencias

- Exactitud: bfp4 reduce la fidelidad drastica respecto a bfp8 (PSNR 30,94 vs. 45,19 dB, SSIM 0,95289 vs. 0,99772, LPIPS 0,01575 vs. 0,00077); para produccion de imagen suele ser preferible bfp8 pese a duplicar el tamano (4,260 vs. 2,293 GB).
- Sesgos: la model card no documenta sesgos del modelo base ni de la cuantizacion; el modelo se entrenó sobre datos de imagen no descritos.
- Alucinacion de detalle: al ser un modelo de difusion para superresolucion, puede inventar texturas o detalles no presentes en la imagen original, especialmente en bfp4 y en ampliaciones x4.
- Contexto: no aplica a tokens de texto; el acondicionamiento es visual y de texto vacio precalculado. No se documenta limite maximo de resolucion de entrada, aunque los benchmarks datos solo cubren 512 x 512 y 1024 x 1024.
- Consumo alto en 1024 x 1024: 71,9 J por imagen en bfp8 (121,9 W en pico medido), relevanto si se despliega en flotas grandes.
- Licencia MIT: permitida la reutilizacion comercial segun la etiqueta del repositorio, pero la model card no reproduce el texto completo de la licencia ni detalles de atribucion del VAE FLUX.1 AutoencoderKL empaquetado; conviene revisar las condiciones del VAE en el repositorio original antes de un uso comercial.
- Proyecto comunitario: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; la calidad de ejecucion depende de `tensix-runner` v0.2.0 o superior y TT-NN 0.83.0.
- Sin soporte de idiomas ni de texto: no es un modelo de lenguaje y no puede usarse para tareas de texto, codigo o agentes.
- No hay informacion publicada sobre la precision de entrada/salida mas alla de las metricas tabuladas; la comprobacion de salida se limita a que los valores sean finitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante NVFP4 de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Variante MLX 8-bit de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6-bit de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4-bit de Xylolabs: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Tabla de benchmarks: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix/blob/main/accuracy-by-size.csv
- Runner Tenstorrent de Xylolabs: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub de Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GGUF Q8_0 del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo de ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
