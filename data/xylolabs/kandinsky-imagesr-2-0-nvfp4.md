# Xylolabs/Kandinsky-ImageSR-2.0-NVFP4

## Resumen

Kandinsky-ImageSR-2.0-NVFP4 es una compilación cuantizada en formato NVFP4 del modelo de superresolución de imagen Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y cuantizado por Xylolabs. El modelo resuelve el problema de mejora de resolución de imágenes en factores ×1 (mejora a resolución nativa), ×2 y ×4 mediante un transformer de difusión (DiT) que incorpora un VAE de FLUX.1 y 26 pasos temporales precalculados con condicionamiento de texto cero y modulación visual.

La relevancia de esta versión reside en la reducción del peso del transformer: el modelo base en BF16 ocupa 7,39 GiB en disco, mientras que esta compilación NVFP4 ocupa 2,278 GB, lo que facilita el despliegue en GPUs con menos VRAM manteniendo métricas de calidad cuantificadas (PSNR de 32,41 dB y SSIM de 0,96370 en la variante W4A16). El modelo cuenta con 2.238.631.576 parámetros según los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con VAE FLUX.1 y 26 pasos temporales precalculados |
| Parametros totales | 2.238.631.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (variantes W4A16 y W4A4); el modelo base ofrece BF16, GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot, MLX 8/6/4-bit y Tenstorrent-Tensix |
| Idiomas soportados | No disponible (modelo de imagen, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, NVFP4) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusión basada en transformer (DiT) para superresolución de imágenes. El transformer incluye condicionamiento de texto cero precalculado y modulación visual para 26 pasos temporales, lo que permite soportar los factores de escala ×1, ×2 y ×4 sin necesidad de condicionamiento textual en tiempo de inferencia. Incorpora un VAE de FLUX.1 empaquetado dentro del repositorio.

La cuantización NVFP4 se aplica mediante compressed-tensors y ModelOpt, con dos variantes documentadas: W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que la model card no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Superresolución de imágenes con factores de escala ×1 (mejora a resolución nativa), ×2 y ×4.
- Control de creatividad mediante el parámetro `creativity` (rango 0 a 8, valor por defecto 4) y el parámetro `t` con rangos específicos por escala: ×1 (0,005–0,118), ×2 (0,07–0,30) y ×4 (0,17–0,38).
- Procesamiento por mosaicos (tiling) con solapamiento configurable (25% en las mediciones de referencia).
- Integración con la librería diffusers mediante `KandinskyImageSRPipeline`.
- Compatibilidad con ComfyUI a través del nodo `kandinsky-imagesr`.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo, al ser un modelo exclusivamente de imagen.

## Casos de uso

- Restauración de fotografías antiguas o de baja resolución: el modelo permite escalar imágenes ×2 o ×4 con control de creatividad, ajustando el parámetro `t` para preservar fidelidad frente a detalle inventado.
- Mejora de imágenes para impresión: con factor ×4 y un `t` cercano al rango superior (0,38), se obtienen ampliaciones de alta resolución adecuadas para salida en papel.
- Preparación de datasets de visión por computador: el modo ×1 permite mejorar la calidad de imágenes de entrenamiento sin cambiar su resolución, útil para pipelines de datos.
- Integración en flujos de trabajo de ComfyUI: mediante el nodo oficial, los usuarios pueden insertar la superresolución como paso dentro de pipelines generativos más amplios.
- Procesamiento por lotes en producción: el formato NVFP4 reduce el peso a 2,278 GB, lo que permite desplegar el modelo en GPUs de consumo para tareas de mejora de imágenes a escala.
- Ampliación de miniaturas o capturas de pantalla: el factor ×2 con `t` por defecto (0,15) equilibra nitidez y fidelidad para imágenes de interfaz o productos.
- Mejora de imágenes médicas o satelitales de baja resolución: el modo ×1 con `t` bajo (0,005–0,118) minimiza la alteración de contenido, priorizando la fidelidad sobre la creatividad.

## Benchmarks y rendimiento

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | NVFP4 | 2,278 | si | 0,027288 | 0,995242 | 32,41 | 0,96370 | 0,01202 |
| Xylolabs NVFP4-W4A4 | NVFP4 | 2,278 | si | 0,089959 | 0,983936 | 28,18 | 0,91985 | 0,02588 |

La variante W4A16 presenta mejores métricas de calidad (PSNR 32,41 dB, SSIM 0,96370) que la W4A4 (PSNR 28,18 dB, SSIM 0,91985), a igual tamaño en disco. No se han publicado resultados de benchmarks comparativos frente a otros modelos de superresolución en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 2,4 GB y el transformer cuantizado 2,278 GB, por lo que se estima que cabe en GPUs con 6–8 GB de VRAM, aunque no se confirma en la model card.
- GPU recomendadas: H100 80 GB es la GPU utilizada en las mediciones de tiempo de inferencia del autor (mediana de tres ejecuciones en caliente con entrada de 1024 × 1024, 25% de solapamiento y un mosaico por llamada).
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el formato NVFP4 requiere soporte de hardware para FP4, por lo que no se garantiza su ejecución en GPUs consumer sin dicha capacidad.
- Opciones de despliegue: diffusers (`KandinskyImageSRPipeline`), ComfyUI (nodo `kandinsky-imagesr`), y variantes alternativas en GGUF, MLX y Tenstorrent-Tensix publicadas por el mismo autor.
- Latencia y throughput: no se proporcionan cifras concretas de tiempo de inferencia en la información disponible; solo se indica que las mediciones se realizaron en H100 80 GB con `t = 0,025` en ×1 y creatividad 4 en ×2 y ×4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-NVFP4 | 2.238.631.576 | No disponible | PSNR 32,41 dB (W4A16) | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0 (BF16) | No disponible | No disponible | No disponible | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-GGUF | No disponible | No disponible | No disponible | MIT | Hugging Face |
| Kandinsky-ImageSR-2.0-INT8-ConvRot | No disponible | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos de superresolución alternativos de otros autores en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinación: el parámetro `creativity` permite valores de 0 a 8; valores altos pueden introducir detalle inventado en la imagen ampliada, por lo que en aplicaciones de fidelidad crítica conviene usar valores bajos de `t` y `creativity`.
- Limitaciones de contexto o idioma: no aplica, al ser un modelo exclusivamente de imagen sin componente textual.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución.
- El formato NVFP4 requiere hardware compatible con FP4; no se garantiza su funcionamiento en GPUs sin soporte nativo para dicho formato.
- Las métricas de calidad de la variante W4A4 son notablemente inferiores a las de W4A16 (PSNR 28,18 dB frente a 32,41 dB), por lo que en producción se recomienda evaluar ambas variantes según los requisitos de calidad.
- No se dispone de información sobre el proceso de entrenamiento del modelo base, los datos utilizados ni posibles sesgos del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- GGUF Q8_0 del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- INT8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- W4A8 ConvRot del modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Guía de configuración de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Sitio web de KandinskyLab: https://kandinskylab.ai/
- Documentación de benchmarks: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4/blob/main/accuracy-by-size.csv
- Modelo de superresolución de vídeo relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo de superresolución de vídeo: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- Repositorio GitHub de superresolución de vídeo: https://github.com/kandinskylab/kandinsky-video-sr
