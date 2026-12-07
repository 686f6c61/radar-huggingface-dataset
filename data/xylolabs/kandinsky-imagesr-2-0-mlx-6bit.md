# Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-6bit es una cuantización de 6 bits del modelo de superresolución de imágenes Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y reempaquetado por Xylolabs para su ejecución nativa sobre Apple Silicon mediante el framework MLX. El modelo resuelve la tarea de mejora de resolución de imágenes (image-to-image), ofreciendo modos de escalado ×1 (enhancement a resolución nativa), ×2 y ×4 sobre una única arquitectura de difusión con transformer (DiT) y VAE FLUX.1 en formato NHWC.

La relevancia de esta variante concreta reside en su formato: emplea cuantización affine de grupo 64 (group_size=64) con un algoritmo Full-Hessian Block-OBS, lo que reduce el peso en disco a 3,261 GB frente a los 4,244 GB de la variante MLX-8bit y los 7,39 GiB del transformer BF16 original. Mantiene los 26 timesteps precalculados (baked) que soportan los tres factores de escala, de modo que no requiere el codificador de texto en inferencia.

El modelo está pensado para desarrolladores que trabajan en Macs con chip Apple (M-series) y quieren ejecutar superresolución de imágenes localmente sin depender de CUDA. La licencia MIT facilita su integración comercial, aunque el rendimiento medido cae respecto a las variantes de 8 bits y bfp8, con un PSNR de 40,38 dB frente a 45,35 dB de la variante MLX-8bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con VAE FLUX.1 en NHWC; bundle Diffusers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | MLX affine 6-bit, group_size=64, Full-Hessian Block-OBS |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto en inferencia) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repositorio de 3,4 GB |
| Tamano en disco | 3,261 GB (transformer cuantizado) |
| Factores de escala | ×1, ×2, ×4 |
| Timesteps precalculados | 26 (baked) |
| VAE incluido | FLUX.1 NHWC |
| Libreria | mlx |
| Pipeline | image-to-image (super-resolution) |

## Arquitectura y entrenamiento

El modelo base es un Diffusion Transformer (DiT) que opera como pipeline de superresolución image-to-image. La innovación principal del bundle es que incorpora 26 timesteps precalculados con condicionamiento de texto cero y modulación visual ya horneados en los pesos, de modo que en inferencia no se necesita un codificador de texto: el transformer recibe la imagen de entrada y el factor de escala, y genera la imagen de salida. El VAE es el de FLUX.1 en formato NHWC, incluido en el repositorio.

La variante MLX-6bit aplica cuantización post-entrenamiento con el algoritmo Full-Hessian Block-OBS sobre los pesos del transformer, con group_size=64. No se dispone de información sobre el dataset de entrenamiento original (número de tokens, composición, uso de RLHF o DPO), ya que la model card del autor no la detalla. El control de "creatividad" (rango 0–8, por defecto 4) ajusta el parámetro de tiempo `t` en cada escala: ×1 usa t=0.05 (rango 0,005–0,118), ×2 usa t=0.15 (rango 0,07–0,30) y ×4 usa t=0.244 (rango 0,17–0,38).

## Capacidades

- Superresolución de imágenes con factores ×1 (mejora a resolución nativa), ×2 y ×4.
- Modo enhancement a resolución nativa (×1) sin aumentar dimensiones, útil para restauración de detalle.
- Control de "creatividad" mediante el parámetro `t` para equilibrar fidelidad y generación de detalle.
- Procesamiento por tiles con solapamiento (la medición de referencia usa 25% de overlap y un tile por llamada).
- Ejecución nativa en Apple Silicon mediante MLX.
- No requiere codificador de texto en inferencia (condicionamiento cero horneado).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de imagen).
- Capacidades multilingües: no aplica.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución en un Mac: el modo ×1 con creatividad baja (t≈0,005–0,05) permite recuperar detalle sin alterar la estructura, ejecutándose localmente en Apple Silicon sin GPU dedicada.
- Escalado ×2 de imágenes para impresión o visualización en pantallas de alta densidad: el modo ×2 con t por defecto de 0,15 ofrece un equilibrio entre fidelidad y generación de detalle, adecuado para material gráfico de producción.
- Upscaling ×4 de assets de juegos o texturas: el modo ×4 (t=0,244) genera detalle plausible en imágenes de baja resolución, útil en pipelines de arte 2D ejecutados en estaciones Mac.
- Preprocesado en pipelines de visión por computador: aumentar la resolución de imágenes de entrada antes de tareas de detección o segmentación, aprovechando la licencia MIT para integrarlo en productos comerciales.
- Procesamiento por lotes en local para estudios de diseño: al ser un modelo de 3,261 GB en MLX, cabe en la memoria unificada de un Mac con 16 GB o más, permitiendo lotes sin coste de API.
- Mejora de frames individuales en flujos de vídeo: aunque el modelo es de imagen, puede aplicarse frame a frame con solapamiento de tiles; para vídeo dedicado el autor remite a Kandinsky 6.0 Video Super-Resolution.
- Prototipado e investigación en superresolución: la licencia MIT y el formato MLX facilitan experimentar con cuantización y comparar contra las variantes 8-bit y 4-bit del mismo autor.

## Benchmarks y rendimiento

Datos publicados por Xylolabs en la model card (medidos sobre el conjunto de evaluación del autor; condiciones en BENCHMARKS.md):

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs Tensix-bfp8 | Tenstorrent-Tensix | 4,260 | si | 0,001086 | 0,999790 | 45,19 | 0,99772 | 0,00077 |
| Xylolabs MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Xylolabs MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Xylolabs Tensix-bfp4 | Tenstorrent-Tensix | 2,293 | si | 0,040476 | 0,992907 | 30,94 | 0,95289 | 0,01575 |
| Xylolabs MLX-4bit | MLX | 2,278 | si | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |

Tiempos de inferencia del modelo base BF16 en H100 80 GB (mediana de tres ejecuciones calentadas, entrada 1024×1024, 25% de solapamiento, un tile por llamada): no se proporciona la cifra completa en la información disponible, solo el inicio de la medición (t=0,025 en ×1).

## Requisitos de hardware

- VRAM/memoria: el transformer cuantizado ocupa 3,261 GB en disco; en memoria unificada de Apple Silicon se recomienda al menos 8 GB libres para el modelo más el VAE y los buffers de tiles.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX. No está pensado para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada suficiente; no aplica a GPUs NVIDIA/AMD en este formato.
- Opciones de despliegue: MLX (librería nativa), descarga vía `huggingface_hub.snapshot_download`. El modelo base dispone de runtime PyTorch (`kandinsky-image-sr`), ComfyUI y variantes GGUF/INT8, pero esta build MLX-6bit está orientada a MLX.
- Latencia y throughput: no disponible para esta variante MLX; el autor solo publica tiempos del BF16 en H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR (dB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX-6bit (este) | no disponible | no aplica | 40,38 | MIT | MLX / Apple Silicon |
| Xylolabs MLX-8bit | no disponible | no aplica | 45,35 | MIT | MLX / Apple Silicon |
| Xylolabs MLX-4bit | no disponible | no aplica | 32,01 | MIT | MLX / Apple Silicon |
| Kandinsky-ImageSR-2.0 BF16 (base) | no disponible | no aplica | no disponible (transformer 7,39 GiB) | MIT | Diffusers / ComfyUI / GGUF |

La comparativa relevante es interna a la familia Xylolabs: la variante 6-bit ocupa un 23% menos que la 8-bit (3,261 vs 4,244 GB) a costa de 4,97 dB de PSNR y un aumento de LPIPS de 0,00075 a 0,00223. Frente a la 4-bit, la 6-bit gana 8,37 dB de PSNR con solo 0,983 GB más. No se dispone de comparación con modelos de superresolución de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits degrada la calidad respecto a 8-bit y bfp8: PSNR de 40,38 dB frente a 45,35 dB, con LPIPS casi triplicado (0,00223 vs 0,00075).
- El modelo es de imagen: no procesa texto, audio ni código, y no soporta tool calling ni agentes.
- El condicionamiento de texto está horneado a cero; no es posible guiar la generación con prompts.
- No se dispone de información sobre sesgos del dataset de entrenamiento original.
- Riesgo de alucinación visual: el modo ×4 con creatividad alta (t hasta 0,38) puede inventar detalle no presente en la imagen original.
- El procesamiento por tiles puede producir costuras visibles si el solapamiento es insuficiente.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base y del VAE FLUX.1 incluido.
- Esta build está limitada a MLX y Apple Silicon; no es portable a CUDA sin reconversión.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del rendimiento.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- GGUF Q8_0 del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- GitHub del modelo base: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web de KandinskyLab: https://kandinskylab.ai/
- Vídeo super-resolution relacionado: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo y https://github.com/kandinskylab/kandinsky-video-sr
