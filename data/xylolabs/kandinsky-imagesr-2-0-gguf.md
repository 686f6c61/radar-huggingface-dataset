# Xylolabs/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es la version cuantizada en formato GGUF del modelo de superresolucion de imagenes Kandinsky-ImageSR-2.0, desarrollado por KandinskyLab y empaquetado por Xylolabs. El modelo original es un bundle de Diffusers basado en un transformer DiT (Diffusion Transformer) que realiza mejora a resolucion nativa (x1) y reescalado x2 y x4, con condicionamiento de texto cero precalculado y modulacion visual para 26 pasos de tiempo. La version GGUF permite ejecutar el modelo en `kandinsky-image-sr` 1.1.3 o superior y en ComfyUI-GGUF con requisitos de VRAM muy reducidos.

El repositorio original BF16 ocupa 7,39 GiB solo el transformer; las cuantizaciones GGUF van desde 1,362 GB (Q2_K) hasta 4,244 GB (Q8_0), lo que permite desplegar el modelo en GPU de consumo. Xylolabs publica curvas de PSNR y MSE del bloque DiT frente a BF16 sobre 24 tiles reservados x2 y x4, con resultados que van de 25,57 dB en Q2_K a 45,41 dB en Q8_0. La licencia es MIT para el modelo y Apache-2.0 para el VAE de FLUX.1-schnell incluido.

Es relevante ahora porque ofrece una alternativa de superresolucion de alta fidelidad con pesos cuantizados de bajo peso y sin dependencias propietarias, util para pipelines de imagen en produccion y para flujos de ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para superresolucion, con bundle Diffusers y modulacion visual |
| Parametros totales | 3.958.950.976 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, sin contexto de texto) |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_S, Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible (no hay texto de entrada; condicionamiento zero-text) |
| Licencia | MIT (modelo); Apache-2.0 para el VAE FLUX.1-schnell |
| Formato de pesos | GGUF (tambien safetensors en el modelo base; MLX 4/6/8-bit, NVFP4 y Tensix en otros repos de Xylolabs) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) que opera como pipeline image-to-image para superresolucion. El transformer BF16 original ocupa 7,39 GiB e incorpora condicionamiento de texto cero precalculado y modulacion visual para 26 pasos de tiempo, de modo que no requiere un codificador de texto en tiempo de inferencia. El bundle de Diffusers incluye el VAE de FLUX.1-schnell (licencia Apache-2.0) para codificar y decodificar la imagen. Las cuantizaciones GGUF de Xylolabs aplican cuantizacion de bloques sobre el transformer DiT; la model card no detalla el esquema exacto de cuantizacion ni el proceso de calibracion.

No se dispone de informacion sobre el numero de tokens ni sobre la composicion del dataset de entrenamiento, ni sobre si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de difusion de imagen). La model card indica que la evaluacion frente a BF16 se realizo sobre 24 tiles reservados en factores x2 y x4, midiendo MSE y PSNR del DiT.

## Capacidades

- Superresolucion de imagenes con factores x1 (mejora a resolucion nativa), x2 y x4.
- Funcionamiento como pipeline image-to-image en Diffusers y en ComfyUI-GGUF.
- Parametro `creativity` en la API (`pipe(image, upscale_factor=2, creativity=4)`), que controla el grado de generacion durante el reescalado.
- Condicionamiento de texto cero precalculado: no necesita prompt de texto.
- Compatible con el mismo modelo en multiples formatos (GGUF, MLX 4/6/8-bit, NVFP4, Tensix) segun el hardware.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por ser un modelo de imagen.

## Casos de uso

- Restauracion de fotografia antigua o de baja resolucion: aplicar x2 o x4 con `Q5_K_M` (2,774 GB, 37,66 dB PSNR) sobre escaneos de 512 px para obtener copias de 1024 o 2048 px en un portatil con GPU de 6-8 GB.
- Mejora de miniaturas y assets en ComfyUI: usar el nodo Kandinsky ImageSR 2.0 dentro de un flujo de generacion para reescalar la salida de un modelo de difusion sin volver a muestrear.
- Pipeline de e-commerce: subir imagenes de producto de catalogo a x2 con `Q4_K_M` (2,283 GB, 33,41 dB) antes de publicarlas, manteniendo el coste de VRAM por debajo de 4 GB.
- Upscaling de fotogramas clave en produccion audiovisual: procesar frames individuales con factor x4 y refinado con `creativity` ajustable para limpiar artefactos de compresion.
- Integracion en servidores de inferencia economicos: servir el modelo Q3_K_M (2,042 GB, 31,89 dB) en una GPU consumer o en una instancia con poca VRAM para tareas por lotes.
- Generacion de fondos y texturas en alta resolucion: partir de una imagen pequena generada localmente y reescalar x4 con `Q8_0` (4,244 GB, 45,41 dB) cuando se requiere maxima fidelidad frente a BF16.
- Diagnostico y comparacion de cuantizaciones: usar las metricas PSNR/MSE publicadas para elegir el equilibrio tamano-calidad en un entorno de investigacion.

## Benchmarks y rendimiento

Evaluacion del DiT frente a BF16 sobre 24 tiles reservados en factores x2 y x4 (datos de la model card):

| GGUF | Tamano (GB) | DiT MSE (menor mejor) | PSNR (dB, mayor mejor) |
|---|---:|---:|---:|
| Xylolabs Q2_K | 1,362 | 0,178715 | 25,57 |
| Xylolabs Q3_K_S | 1,761 | 0,075855 | 28,90 |
| Xylolabs Q3_K_M | 2,042 | 0,029930 | 31,89 |
| Xylolabs IQ4_XS | 2,155 | 0,023113 | 32,93 |
| Xylolabs Q4_K_M | 2,283 | 0,020458 | 33,41 |
| Xylolabs Q5_K_M | 2,774 | 0,006372 | 37,66 |
| Xylolabs Q6_K | 3,296 | 0,002609 | 41,43 |
| Xylolabs Q8_0 | 4,244 | 0,001071 | 45,41 |

La model card menciona ademas que, en archivos de terceros de tamano equivalente, Abiray obtiene 24,59 dB con un archivo ~2 GB, frente a 31,89 dB de Xylolabs Q3_K_M; el detalle esta en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la ficha. El transformer en BF16 ocupa 7,39 GiB en disco; las cuantizaciones GGUF van de 1,362 GB (Q2_K) a 4,244 GB (Q8_0), a las que hay que sumar el VAE y los tensores de inferencia (no cuantificados en el repositorio GGUF).
- GPU recomendadas: no hay recomendacion oficial en la informacion disponible. Por tamano de pesos, las variantes Q2_K a Q4_K_M caben en GPU consumer de 6-8 GB (RTX 3060, RTX 4060, RTX 3070); Q5_K_M a Q8_0 requieren 8-12 GB (RTX 4070, RTX 4080, RTX 4090). Para lotes grandes o resoluciones altas se recomienda A100/H100.
- Compatibilidad con GPU consumer: si, el rango de cuantizacion permite ejecutar en GPU de 6 GB en adelante.
- Opciones de despliegue: `kandinsky-image-sr` 1.1.3 o superior (Python con CUDA, recomendado cu128), ComfyUI-GGUF y el nodo Kandinsky ImageSR 2.0 registrado en ComfyUI Manager. El codigo de ejemplo carga con `load_quantized_pipeline` en `torch.bfloat16`.
- Latencia y throughput: no disponibles. La model card no publica tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---:|---|---|---|---|
| Kandinsky-ImageSR-2.0-GGUF (este) | 3.958.950.976 | GGUF | 1,362-4,244 GB | MIT | PSNR 25,57-45,41 dB; soporta x1/x2/x4 |
| kandinskylab/Kandinsky-ImageSR-2.0 (BF16) | 3.958.950.976 | safetensors | 7,39 GiB (transformer) | MIT | Referencia BF16 |
| kandinskylab/Kandinsky-ImageSR-2.0-GGUF (Q8_0) | No disponible | GGUF | No disponible | MIT | Publicado por el autor original |
| Xylolabs/Kandinsky-ImageSR-2.0-MLX-4/6/8-bit | 3.958.950.976 | MLX | No disponible | MIT | Orientado a Apple Silicon |
| Xylolabs/Kandinsky-ImageSR-2.0-NVFP4 | 3.958.950.976 | NVFP4 | No disponible | MIT | Orientado a NVIDIA Blackwell |

No hay en la informacion disponible comparativas con otras familias de superresolucion (por ejemplo, modelos de upscaling de terceros) mas alla de la mencion a Abiray en `BENCHMARKS.md`.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un modelo de difusion sin condicionamiento de texto, puede introducir contenido generado no fiel al original dependiendo del valor de `creativity`.
- Riesgo de alucinacion: en superresolucion de difusion, el modelo puede inventar detalle en regiones ambiguas; el parametro `creativity` debe ajustarse segun el caso.
- Limitaciones de contexto o idioma: no aplica; no hay entrada de texto. No hay informacion sobre sesgos por idioma o por tipo de imagen.
- Restricciones de licencia: modelo MIT, uso comercial permitido; el VAE de FLUX.1-schnell incluido esta bajo Apache-2.0. Deben conservarse los avisos de `LICENSE` y `NOTICE`.
- El modelo base incluye el VAE de FLUX.1-schnell; el repositorio GGUF no lista explicitamente si el VAE esta cuantizado, por lo que el consumo real de VRAM es mayor que el tamano del archivo GGUF.
- La cuantizacion Q2_K presenta una degradacion notable (25,57 dB PSNR); se recomienda Q4_K_M o superior para produccion.
- No usar literalmente textos marcados como "verbatim" de la model card sin revisar su procedencia.
- Proyecto comunitario independiente de Tenstorrent; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.

## Enlaces

- Repositorio HF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- GGUF Q8_0 del autor original: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo HF: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-gguf/
- Variante Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Variantes MLX: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit , https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit , https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Kandinsky 6.0 Video Super-Resolution (demo): https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Modelo de video: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- GitHub de video SR: https://github.com/kandinskylab/kandinsky-video-sr
- Web de KandinskyLab: https://kandinskylab.ai/
- BENCHMARKS.md del repositorio: incluido en el repo (ruta relativa `./BENCHMARKS.md`)
