# Xylolabs/Kandinsky-ImageSR-2.0-NVFP4

## Resumen

Kandinsky-ImageSR-2.0-NVFP4 es una version cuantizada en NVFP4 del modelo de superresolucion de imagen kandinskylab/Kandinsky-ImageSR-2.0, publicada por Xylolabs. Se trata de un modelo de difusion de tipo transformer (DiT) para image-to-image que realiza mejora a resolucion nativa (x1) y escalado x2 y x4, con un VAE de FLUX.1 incluido en el paquete. El problema que resuelve es el de la ampliacion y reconstruccion de detalle de imagenes con calidad fotografica, manteniendo un coste de memoria contenido mediante cuantizacion de 4 bits NVFP4.

El modelo original en BF16 ocupa 7,39 GiB en disco; esta build NVFP4 reduce el repo a 2,4 GB con 2.238.631.576 parametros almacenados en formato `compressed-tensors`, con 26 timesteps precalculados para los factores x1, x2 y x4. Es relevante ahora porque permite ejecutar superresolucion de alta calidad en GPUs con menos VRAM (hasta 6,9 GB medidos en un H200 procesando cuatro imagenes de unos 320 x 208 píxeles), y porque el ecosistema de cuantizacion de modelos de imagen esta empezando a adoptar NVFP4 y `compressed-tensors` en lugar de formatos propietarios.

La build incluye un cargador propio (`kandinsky_nvfp4_loader`) porque diffusers todavia no lee el formato `compressed-tensors` NVFP4. Licencia MIT, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para superresolucion, con VAE de FLUX.1 incluido |
| Parametros totales | 2.238.631.576 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | NVFP4 (compressed-tensors), con esquemas W4A16 y W4A4; variantes GGUF, MLX 8/6/4-bit e INT8/W4A8 ConvRot publicadas aparte |
| Idiomas soportados | no disponible (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion (DiT) para mejora de imagen y escalado x1/x2/x4, con un VAE de FLUX.1 empaquetado y 26 timesteps precalculados con condicionamiento de texto cero y modulacion visual. El transformer original en BF16 tiene 7,39 GiB en disco; esta build cuantiza los pesos a NVFP4 manteniendo los pesos empaquetados en memoria de GPU y realizando la computa de cada capa en BF16 (W4A16) o en 4 bits (W4A4). Los detalles de entrenamiento (datos, tokens, proceso de difusion, posible RLHF) no estan disponibles en la informacion proporcionada.

La innovacion destacable de esta build es el uso de `compressed-tensors` NVFP4 con 26 timesteps horneados en el modelo y un cargador especifico (`kandinsky_nvfp4_loader`) que permite usar el modelo con diffusers aunque el formato no sea nativamente soportado.

## Capacidades

- Superresolucion de imagen con factor de escala x2 y x4.
- Mejora a resolucion nativa (x1), es decir, refinamiento sin ampliacion.
- Entrada y salida de imagen individual o por lotes.
- Soporte de distintos factores de escala configurables en el pipeline.
- Compatibilidad con ComfyUI mediante el nodo `kandinsky-imagesr`.
- Integracion con diffusers mediante el cargador incluido en el repositorio.
- No disponible: generacion de texto, razonamiento, codigo, tool calling, agentes, vision por comprension, audio.

## Casos de uso

- Restauracion de fotos antiguas o de baja resolucion: el modelo permite escalar x2 o x4 manteniendo detalle y textura, adecuado para digitalizacion de archivo fotografico donde la resolucion original es insuficiente.
- Preparacion de imagenes para impresion o carteleria: partiendo de miniaturas o capturas de baja resolucion se pueden obtener activos de mayor tamano para impresion o pantallas de alta densidad.
- Upscaling de activos en pipelines de generacion: combinar un modelo de generacion texto-imagen con esta superresolucion para obtener salidas de mayor resolucion que las que el generador produce por defecto.
- Mejora de imagenes de producto en comercio electronico: normalizar capturas de proveedores a una resolucion uniforme de catalogo sin perder detalle en bordes, logos o texturas.
- Integracion en ComfyUI para flujos de postprocesado: el nodo `kandinsky-imagesr` permite insertar el modelo como paso final en grafos de generacion o edicion de imagen.
- Procesado por lotes en servidores con VRAM limitada: con NVFP4 W4A16 el modelo cabe en GPUs modestas y permite ampliar varias imagenes pequenas en un mismo presupuesto de memoria (6,9 GB medidos en H200 para cuatro imagenes de unos 320 x 208).
- Analitica de imagen aerea o de satelite de baja resolucion: mejora x2/x4 para clasificacion o deteccion posterior cuando la resolucion original es insuficiente.

## Benchmarks y rendimiento

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | NVFP4 | 2.278 | si | 0.027288 | 0.995242 | 32.41 | 0.96370 | 0.01202 |
| Xylolabs NVFP4-W4A4 | NVFP4 | 2.278 | si | 0.089959 | 0.983936 | 28.18 | 0.91985 | 0.02588 |

La variante W4A16 conserva mejor la calidad (PSNR 32,41 dB, SSIM 0,9637) que W4A4 (PSNR 28,18 dB), con el mismo tamano de repo. No se han publicado resultados comparativos con otros modelos de superresolucion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: hasta 6,9 GB durante la ampliacion x2 de cuatro imagenes de unos 320 x 208 en un H200; el uso en GPUs consumer no esta medido en la informacion disponible.
- GPU recomendadas: H200 (medicion oficial); no se especifican A100, H100 ni RTX 4090, aunque por presupuesto de memoria deberian ser compatibles.
- Cabe en GPU consumer: probablemente en RTX 4090, RTX 3090 o superiores; no confirmado en la informacion disponible.
- Opciones de despliegue: diffusers con el cargador `kandinsky_nvfp4_loader` incluido en el repo, ComfyUI mediante el nodo `kandinsky-imagesr`, y variantes GGUF/MLX publicadas para otros runtimes; vLLM, llama.cpp y TGI no son aplicables a un modelo de difusion de imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Kandinsky-ImageSR-2.0-NVFP4 | 2.238.631.576 | no disponible | compressed-tensors NVFP4 | MIT | Hugging Face, ComfyUI, diffusers |
| kandinskylab Kandinsky-ImageSR-2.0 (BF16) | no disponible | no disponible | safetensors BF16 | MIT | Hugging Face, demo, ComfyUI |
| Xylolabs Kandinsky-ImageSR-2.0-GGUF | no disponible | no disponible | GGUF | MIT | Hugging Face |
| Xylolabs Kandinsky-ImageSR-2.0-MLX-8bit | no disponible | no disponible | MLX | MIT | Hugging Face |

Comparacion directa con modelos de superresolucion de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo de difusion, puede generar detalle plausible pero inexistente en la imagen de entrada, especialmente en ampliaciones x4.
- Limitaciones de contexto o idioma: no aplica (modelo de imagen); no se especifican restricciones de resolucion de entrada o salida.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribucion; el modelo base tambien es MIT.
- Caveat de produccion: diffusers no lee el formato `compressed-tensors` NVFP4 directamente; es imprescindible usar el cargador `kandinsky_nvfp4_loader` del repositorio o un runtime compatible con `compressed-tensors`.
- Caveat de produccion: la variante W4A4 pierde calidad (PSNR 28,18 dB frente a 32,41 dB de W4A16); para produccion se recomienda W4A16.
- Caveat de produccion: el VAE de FLUX.1 viene incluido; verificar sus propios terminos de uso antes de redistribuir.
- Caveat de produccion: el repo es un proyecto comunitario independiente de Xylolabs, no afiliado a Tenstorrent ni a kandinskylab.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/kandinsky-imagesr-2.0-nvfp4/
- Repositorio de codigo de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de Kandinsky ImageSR: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Modelo GGUF de kandinskylab: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Modelo INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Modelo W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Sitio de KandinskyLab: https://kandinskylab.ai/
- Benchmarks: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4/blob/main/BENCHMARKS.md
- Precision por tamano: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4/blob/main/accuracy-by-size.csv
- Video superresolucion Kandinsky 6.0: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de video superresolucion: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio de video SR: https://github.com/kandinskylab/kandinsky-video-sr
