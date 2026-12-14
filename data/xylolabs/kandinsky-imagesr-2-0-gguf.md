# Xylolabs/Kandinsky-ImageSR-2.0-GGUF

## Resumen

Kandinsky-ImageSR-2.0-GGUF es una compilación cuantizada en formato GGUF del modelo de superresolución de imagen Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y empaquetado por Xylolabs. El modelo realiza tareas de mejora de resolución nativa (×1) y reescalado ×2 y ×4 sobre imágenes de entrada, empleando una arquitectura de transformer de difusión (DiT) con 26 pasos temporales precalculados y condicionamiento de texto cero junto con modulación visual.

El paquete de Xylolabs incluye múltiples niveles de cuantización que van desde Q8_0 (4,244 GB) hasta Q2_K (1,362 GB), lo que permite desplegar el modelo en hardware con distintos presupuestos de VRAM. El modelo base cuenta con aproximadamente 3.958 millones de parámetros y se distribuye bajo licencia MIT, lo que facilita su integración en flujos de producción comerciales.

La relevancia de esta versión radica en la disponibilidad de builds GGUF compatibles con ComfyUI-GGUF y con el paquete oficial `kandinsky-image-sr`, junto con métricas detalladas de calidad (PSNR, SSIM, LPIPS) por cada nivel de cuantización, lo que permite elegir el compromiso óptimo entre tamaño y fidelidad de reconstrucción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) con condicionamiento de texto cero y modulación visual, 26 pasos temporales |
| Parámetros totales | 3.958.950.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K (GGUF); el autor también publica MLX, NVFP4 y Tenstorrent-Tensix |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (también safetensors y diffusers en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusión (DiT) para superresolución de imagen que incorpora condicionamiento de texto cero precalculado y modulación visual para 26 pasos temporales. El transformer en BF16 ocupa 7,39 GiB en disco. La versión GGUF mantiene los 26 pasos temporales horneados (`x1`, `x2`, `x4`), de modo que la cuantización no elimina la capacidad de operar en los tres modos de escala.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que se trata de un modelo generativo de imagen y no de lenguaje. La innovación destacable de esta compilación es la aplicación de cuantización OBS/GPTQ sobre el transformer de difusión, con builds que van desde Q8_0 hasta Q2_K, preservando la estructura de pasos temporales y el condicionamiento precalculado.

## Capacidades

- Superresolución de imagen nativa a escala ×1 (mejora de detalle sin reescalado).
- Reescalado ×2 y ×4 de imágenes de entrada.
- Mejora de detalle y reducción de artefactos en imágenes de baja resolución.
- Integración con el paquete oficial `kandinsky-image-sr` (>= 1.1.3) y con ComfyUI-GGUF.
- Ejecución en CUDA con dtype bfloat16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de imagen).
- No dispone de modo thinking, visión general ni audio; su única tarea es la superresolución.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo aplica superresolución ×2 o ×4 para recuperar detalle en imágenes históricas o escaneos, con PSNR de 45,41 dB en Q8_0 según las métricas del autor.
- Mejora de imágenes médicas o de satélite: el reescalado ×2 permite aumentar la resolución espacial de capturas con detalle limitado, manteniendo SSIM de 0,99787 en Q8_0.
- Preparación de assets para impresión: el modo ×4 permite ampliar imágenes para impresión a mayor tamaño sin pérdida perceptible, con LPIPS de 0,00072 en Q8_0.
- Integración en pipelines de ComfyUI: el nodo ComfyUI-GGUF permite encadenar la superresolución con otros nodos de generación o postprocesado en flujos de trabajo gráficos.
- Optimización de imágenes para e-commerce: el reescalado ×2 mejora fotos de producto de baja resolución antes de publicarlas, con un coste de VRAM reducido usando Q4_K_M (2,283 GB).
- Despliegue en hardware con VRAM limitada: la variante Q2_K (1,362 GB) permite ejecutar superresolución en GPUs de consumo, aceptando un PSNR de 25,57 dB y SSIM de 0,86944.
- Procesado por lotes en servidores: la variante Q8_0 (4,244 GB) ofrece la máxima fidelidad (PSNR 45,41 dB) para pipelines de producción con GPUs de datacenter.

## Benchmarks y rendimiento

Métricas publicadas por el autor para los builds GGUF (frente al modelo base y otras variantes):

| Build | Formato | Tamaño (GB) | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | GGUF | 4,244 | 0,001071 | 0,999790 | 45,41 | 0,99787 | 0,00072 |
| Q6_K | GGUF | 3,296 | 0,002609 | 0,999520 | 41,43 | 0,99460 | 0,00184 |
| Q5_K_M | GGUF | 2,774 | 0,006372 | 0,998858 | 37,66 | 0,98777 | 0,00419 |
| Q4_K_M | GGUF | 2,283 | 0,020458 | 0,996404 | 33,41 | 0,97082 | 0,00973 |
| IQ4_XS | GGUF | 2,155 | 0,023113 | 0,995979 | 32,93 | 0,96778 | 0,01054 |
| Q3_K_M | GGUF | 2,042 | 0,029930 | 0,994782 | 31,89 | 0,96122 | 0,01256 |
| Q3_K_S | GGUF | 1,761 | 0,075855 | 0,986832 | 28,90 | 0,92965 | 0,02370 |
| Q2_K | GGUF | 1,362 | 0,178715 | 0,967963 | 25,57 | 0,86944 | 0,04541 |

Para comparación, el build Tensix-bfp8 del mismo autor alcanza PSNR 45,19 dB y SSIM 0,99772, y el MLX-8bit logra PSNR 45,35 dB y SSIM 0,99780. Las comparaciones completas con checkpoints de la comunidad (kandinskylab, Abiray, realrebelai, vanch007, typealias) están en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,3 GB para Q8_0, 3,3 GB para Q6_K, 2,8 GB para Q5_K_M, 2,3 GB para Q4_K_M, 2,2 GB para IQ4_XS, 2,0 GB para Q3_K_M, 1,8 GB para Q3_K_S y 1,4 GB para Q2_K (más overhead de activaciones y del pipeline).
- GPU recomendadas: A100, H100 o RTX 4090 para Q8_0 y Q6_K; RTX 3090, RTX 4080 o RTX 4070 para Q4_K_M e IQ4_XS; GPUs de consumo con 4-6 GB de VRAM para Q3_K_S y Q2_K.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs con 6 GB o más de VRAM; Q2_K podría ejecutarse en GPUs con 4 GB.
- Opciones de despliegue: paquete oficial `kandinsky-image-sr` (>= 1.1.3), ComfyUI-GGUF, y el nodo ComfyUI `kandinsky-imagesr`. No se mencionan vLLM, llama.cpp ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño (GB) | PSNR (dB) | SSIM | Licencia |
|---|---|---:|---:|---:|---|
| Kandinsky-ImageSR-2.0-GGUF Q8_0 | GGUF | 4,244 | 45,41 | 0,99787 | MIT |
| Kandinsky-ImageSR-2.0-Tenstorrent-Tensix bfp8 | Tenstorrent-Tensix | 4,260 | 45,19 | 0,99772 | MIT |
| Kandinsky-ImageSR-2.0-MLX-8bit | MLX | 4,244 | 45,35 | 0,99780 | MIT |
| Kandinsky-ImageSR-2.0-NVFP4-W4A16 | NVFP4 | 2,278 | 32,41 | 0,96370 | MIT |
| Kandinsky-ImageSR-2.0-MLX-4bit | MLX | 2,278 | 32,01 | 0,96225 | MIT |

No se dispone de datos de benchmarks frente a modelos de superresolución de otros autores (como Real-ESRGAN o SwinIR) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización agresiva degrada la calidad: Q2_K baja a PSNR 25,57 dB y SSIM 0,86944, con LPIPS de 0,04541, lo que puede introducir artefactos visibles.
- El modelo está especializado exclusivamente en superresolución de imagen; no genera texto, código ni mantiene conversaciones.
- No se dispone de información sobre sesgos del dataset de entrenamiento ni sobre el origen de las imágenes empleadas.
- Riesgo de alucinación visual: en niveles de cuantización bajos, el modelo puede inventar detalle no presente en la imagen original.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los checkpoints de la comunidad citados.
- No se detallan limitaciones de idioma porque el modelo no procesa texto de entrada.
- Para producción, se recomienda usar Q8_0 o Q6_K si la VRAM lo permite, y validar la calidad con métricas propias antes de desplegar variantes Q3 o Q2.

## Enlaces

- [Hugging Face: Xylolabs/Kandinsky-ImageSR-2.0-GGUF](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF)
- [Modelo base: kandinskylab/Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)
- [Demo en Hugging Face Spaces](https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo)
- [GGUF Q8_0 oficial](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF)
- [INT8 ConvRot](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot)
- [W4A8 ConvRot](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot)
- [Nodo ComfyUI](https://registry.comfy.org/nodes/kandinsky-imagesr)
- [GitHub kandinsky-image-sr](https://github.com/kandinskylab/kandinsky-image-sr)
- [KandinskyLab](https://kandinskylab.ai/)
- [Kandinsky 6.0 Video Super-Resolution (demo)](https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo)
- [Kandinsky 6.0 VSR (modelo)](https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers)
- [GitHub kandinsky-video-sr](https://github.com/kandinskylab/kandinsky-video-sr)
- [Xylolabs Tensix-bfp8](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix)
- [Xylolabs MLX-8bit](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit)
- [Xylolabs MLX-6bit](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit)
- [Xylolabs MLX-4bit](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit)
- [Xylolabs NVFP4](https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4)
