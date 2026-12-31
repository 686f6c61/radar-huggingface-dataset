# Xylolabs/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es la version cuantizada en formato GGUF del modelo de superresolucion de imagen Kandinsky ImageSR 2.0, desarrollado por KandinskyLab (kandinskylab) y empaquetada por Xylolabs. El modelo base es un pipeline de difusion de tipo DiT (Diffusion Transformer) orientado a mejora a resolucion nativa (x1) y reescalado x2 y x4 de imagenes, con un transformer BF16 de 7,39 GiB en disco e incluido en un bundle Diffusers con acondicionamiento de texto cero precalculado y modulacion visual para 26 pasos de tiempo.

El repositorio de Xylolabs publica cuantizaciones GGUF de distintos niveles (desde Q2_K de 1,362 GB hasta Q8_0 de 4,244 GB) que ejecutan en `kandinsky-image-sr` 1.1.3+ o en ComfyUI-GGUF, lo que permite desplegar el modelo en GPUs de consumo con memoria limitada. Segun los datos del autor, Q3_K_M (2,042 GB) alcanza 31,89 dB de PSNR y Q4_K_M (2,283 GB) llega a 33,41 dB frente a BF16, medidos sobre 24 tiles de prueba x2 y x4.

Su relevancia actual radica en que ofrece una via viable para integrar superresolucion de alta calidad en flujos locales y en ComfyUI sin necesidad de hardware de datacenter, con licencia MIT para el modelo y Apache-2.0 para el VAE FLUX.1-schnell. El modelo cuenta con 3.958.950.976 parametros de pesos completos segun los metadatos del Hub y un tamano de repositorio de 20,1 GB que agrupa todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE FLUX.1-schnell y acondicionamiento de texto cero precalculado; 26 pasos de tiempo |
| Parametros totales | 3.958.950.976 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de contexto textual) |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (variantes tambien en INT8 ConvRot, W4A8 ConvRot, MLX 8/6/4-bit y NVFP4 en otros repos) |
| Idiomas soportados | no disponible (modelo de imagen, sin condicionamiento textual multilingue) |
| Licencia | MIT (modelo); Apache-2.0 (VAE FLUX.1-schnell) |
| Formato de pesos | GGUF (tambien safetensors y diffusers en el modelo base) |

## Arquitectura y entrenamiento

Kandinsky ImageSR 2.0 es un modelo de difusion con backbone DiT disenado especificamente para superresolucion. El pipeline incluye un VAE basado en FLUX.1-schnell (Apache-2.0) y un transformer que incorpora acondicionamiento de texto cero precalculado junto con modulacion visual a lo largo de 26 pasos de tiempo discretos. El modelo base se distribuye como bundle Diffusers; la version GGUF de Xylolabs cuantiza el transformer DiT compartiendo el VAE del modelo base.

La innovacion principal es la capacidad de operar a resolucion nativa (x1) sin reescalado, ademas de soportar factores x2 y x4 en todos los archivos publicados, con un parametro `creativity` invocable en el pipeline (`upscale_factor=2, creativity=4`). El metodo de cuantizacion empleado por Xylolabs es GGUF estandar, evaluado con MSE del DiT y PSNR frente a BF16 sobre 24 tiles retenidos en tareas x2 y x4. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF/DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Superresolucion de imagenes con factores x1 (mejora a resolucion nativa), x2 y x4.
- Mejora de detalle y correccion de artefactos en imagenes de baja calidad mediante difusion, controlada por el parametro `creativity`.
- Flujo image-to-image: toma una imagen RGB y devuelve la version mejorada/reescalada.
- Integracion en ComfyUI a traves del nodo `kandinsky-imagesr` (instalable mediante `comfy node registry-install kandinsky-imagesr`).
- Ejecucion local en Python con la libreria `kandinsky-image-sr[gguf]` 1.1.3+ sobre GPU NVIDIA CUDA.
- Compatibilidad con pipelines Diffusers del modelo base `kandinskylab/Kandinsky-ImageSR-2.0`.
- No dispone de tool calling, agentes ni capacidades textuales por ser un modelo de imagen.

## Casos de uso

- Mejora de fotos antiguas o de baja resolucion para archivo y restauracion: el modelo aplica difusion con factor x2 o x4 y un parametro de creatividad ajustable para reconstruir detalle, manteniendo fidelidad estructural frente a BF16 con cuantizaciones Q5_K_M en adelante (37,66 dB PSNR).
- Preparacion de imagenes para impresion o publicacion: reescalado x4 de material web para impresion a mayor DPI, ejecutable en ComfyUI con el nodo oficial sin requerir GPUs de datacenter.
- Upscaling en pipelines de generacion de imagen: como etapa final despues de un modelo texto-imagen, permitiendo generar a baja resolucion y reescalar a resolucion de salida.
- Integracion en aplicaciones de edicion fotografica local: el formato GGUF con variantes desde 1,362 GB permite ejecutar en portatiles con GPU de consumo, ofreciendo privacidad al no enviar imagenes a la nube.
- Restauracion de capturas de videojuegos o screenshots de low-res en flujos de contenido: el acondicionamiento visual y los 26 pasos permiten preservar texturas sin sobre-suavizado.
- Evaluacion comparativa de cuantizaciones: el repositorio publica curvas PSNR y MSE por cuantizacion, util para elegir el equilibrar calidad frente a VRAM en despliegues concretos.
- Flujos de mejora masiva de datasets de imagen: con factor x1 el modelo puede aplicarse a resolucion nativa para limpiar ruido o compresion sin cambiar el tamano.

## Benchmarks y rendimiento

El autor publica MSE del DiT y PSNR frente a BF16 sobre 24 tiles retenidos en x2 y x4:

| GGUF | Tamano (GB) | DiT MSE (menor mejor) | PSNR (dB, mayor mejor) |
|---|---:|---:|---:|
| Xylolabs Q2_K | 1.362 | 0.178715 | 25.57 |
| Xylolabs Q3_K_S | 1.761 | 0.075855 | 28.90 |
| Xylolabs Q3_K_M | 2.042 | 0.029930 | 31.89 |
| Xylolabs IQ4_XS | 2.155 | 0.023113 | 32.93 |
| Xylolabs Q4_K_M | 2.283 | 0.020458 | 33.41 |
| Xylolabs Q5_K_M | 2.774 | 0.006372 | 37.66 |
| Xylolabs Q6_K | 3.296 | 0.002609 | 41.43 |
| Xylolabs Q8_0 | 4.244 | 0.001071 | 45.41 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, LPIPS, FID o comparativas con otros modelos de superresolucion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion, desde aproximadamente 2-3 GB para Q2_K (1,362 GB de pesos) hasta 5-6 GB para Q8_0 (4,244 GB de pesos), mas el overhead del VAE FLUX.1-schnell y los buffers de activaciones. Las cifras exactas no estan publicadas.
- GPU recomendadas: cualquier NVIDIA con CUDA 12.8 y memoria suficiente; el modelo base BF16 ocupa 7,39 GiB en disco y, segun la guia del autor, se ejecuta en Linux x86-64 con PyTorch CUDA 12.8.
- Cabe en GPU de consumo: si, las cuantizaciones Q2_K a Q5_K_M entran en GPUs como RTX 3060 12 GB, RTX 4070 o RTX 4090; Q8_0 es viable en tarjetas de 8-12 GB segun overhead del pipeline.
- Opciones de despliegue: `kandinsky-image-sr[gguf]` 1.1.3+ sobre Python, ComfyUI con ComfyUI-GGUF y el nodo oficial `kandinsky-imagesr`, y ejecucion directa del bundle Diffusers del modelo base. No se menciona soporte en vLLM, llama.cpp ni TGI (no aplica a un modelo de difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Dependencias: Python 3, entorno virtual, Git, PyTorch con indice cu128 y, para ComfyUI, el registro de nodos oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / factor | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Kandinsky-ImageSR-2.0-GGUF | 3.96B (pesos completos) | x1, x2, x4 | GGUF Q2_K a Q8_0 | MIT (modelo), Apache-2.0 (VAE) | Hugging Face, ComfyUI, `kandinsky-image-sr` |
| kandinskylab/Kandinsky-ImageSR-2.0 (base) | 3.96B | x1, x2, x4 | BF16 (7,39 GiB) | MIT | Hugging Face, demo en Spaces |
| kandinskylab/Kandinsky-ImageSR-2.0-GGUF (oficial) | 3.96B | x1, x2, x4 | GGUF Q8_0 | MIT | Hugging Face |
| Xylolabs Kandinsky-ImageSR-2.0-NVFP4 | 3.96B | x1, x2, x4 | NVFP4 | MIT | Hugging Face |
| Xylolabs Kandinsky-ImageSR-2.0-MLX (8/6/4-bit) | 3.96B | x1, x2, x4 | MLX | MIT | Hugging Face |
| Otras alternativas de superresolucion (p. ej. Real-ESRGAN, SwinIR) | no disponible | x2, x4 | no disponible | no disponible | no disponible |

Las comparativas con modelos de la misma categoria (superresolucion de imagen) no estan disponibles en la informacion proporcionada; las unicas alternativas documentadas son las variantes del mismo modelo base publicadas por Xylolabs y KandinskyLab.

## Limitaciones y advertencias

- Riesgo de alucinacion visual: por ser un modelo de difusion, el parametro `creativity` puede introducir detalle inventado o alterar contenido; conviene usarlo con valores bajos cuando se requiera fidelidad forense o documental.
- Calidad degradada a cuantizaciones bajas: Q2_K cae a 25,57 dB PSNR y Q3_K_S a 28,90 dB, con un MSE de 0,178715 y 0,075855 respectivamente, frente a Q8_0 con 45,41 dB; para produccion se recomienda Q4_K_M o superior.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el VAE heredado de FLUX.1-schnell puede arrastrar sesgos de su entrenamiento.
- Limitaciones de contexto o idioma: no aplica como modelo de texto; no hay condicionamiento textual por lenguaje.
- Licencia: MIT para el modelo, pero el VAE FLUX.1-schnell esta bajo Apache-2.0 (ver `NOTICE`) y debe mantenerse el aviso de atribucion correspondiente.
- Advertencia de marca: es un proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El repositorio tiene un tamano de 20,1 GB por las multiples variantes; descargar unicamente el archivo GGUF necesario.
- La cuantizacion GGUF requiere versiones concretas de las herramientas (`kandinsky-image-sr` 1.1.3+ o ComfyUI-GGUF); versiones anteriores pueden no cargar los archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-gguf/
- VARIANTE GGUF oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Variante Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Variantes MLX: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit, https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit, https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Demo oficial: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web de KandinskyLab: https://kandinskylab.ai/
- Video superresolucion relacionada: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo, https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers, https://github.com/kandinskylab/kandinsky-video-sr
- Metodologia de cuantizacion comparada: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF/blob/main/BENCHMARKS.md
