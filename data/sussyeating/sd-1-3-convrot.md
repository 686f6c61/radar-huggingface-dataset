# SUSSYEATING/SD-1.3-ConvRot

## Resumen

SD-1.3-ConvRot es una familia de checkpoints cuantizados de Stable Diffusion 1.3 empaquetados en un único archivo safetensors para su uso directo en ComfyUI. Lo publica el usuario SUSSYEATING y deriva del modelo original CompVis/stable-diffusion-v1-3, un modelo de difusión texto-a-imagen de tipo U-Net con codificador de texto CLIP y VAE, con una resolución nativa de 512x512 píxeles. La particularidad es el método de cuantización ConvRot, que reduce el peso de los pesos del U-Net a INT8, INT6 o INT4 manteniendo las capas Conv2d, el codificador CLIP y el VAE en FP16.

El problema que resuelve es el coste de memoria y almacenamiento: el checkpoint FP16 original ocupa 2,13 GB y esta versión INT8 baja a 1,87 GB, INT6 a 1,82 GB e INT4 a 1,75 GB, es decir, entre un 12,5 % y un 18 % menos que FP16 y hasta un 59 % menos que FP32. A diferencia de otras cuantizaciones mixtas, cada tier es estrictamente de un solo ancho de bits, sin capas de fallback INT8, lo que simplifica el despliegue y el razonamiento sobre el rendimiento.

Es relevante para quienes ejecutan SD 1.x en GPUs de consumo y quieren reducir huella de VRAM sin salir del ecosistema ComfyUI estándar: los archivos se cargan con el nodo `Load Checkpoint` nativo desde ComfyUI v0.45.0 en adelante, usando los kernels `comfy-kitchen` y requiriendo una GPU CUDA. No es un modelo nuevo ni un fine-tune: es una versión comprimida del SD 1.3 original, con las mismas capacidades generativas y las mismas limitaciones de la arquitectura original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion latente (U-Net + CLIP text encoder + VAE), base Stable Diffusion 1.3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; el prompt se trunca a los 77 tokens de CLIP) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (el prompt de texto se procesa con CLIP, predominantemente ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file, `diffusion-single-file`) |
| Resolucion nativa | 512x512 (soporta relaciones no cuadradas, p. ej. 768x512 y 512x768) |
| Tamano de archivo | INT8: 1,87 GB; INT6: 1,82 GB; INT4: 1,75 GB (FP16 ref.: 2,13 GB; FP32 ref.: 4,27 GB) |
| Modelo base | CompVis/stable-diffusion-v1-3 |
| Requisito de runtime | ComfyUI >= v0.45.0 con kernels `comfy-kitchen` y GPU CUDA |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Stable Diffusion 1.3: un modelo de difusión latente con un U-Net que opera en el espacio latente de un VAE, condicionado por un codificador de texto CLIP. El pipeline es texto-a-imagen y también admite image-to-image (la evaluación incluye dos casos de foto I2I). No se ha reentrenado ni afinado el modelo: la model card describe únicamente el proceso de cuantización sobre los pesos originales de CompVis.

La innovación técnica está en el esquema ConvRot de cuantización. Se ofrecen tres tiers estrictamente de un solo ancho de bits: INT8 tensorwise, INT6 con activaciones INT8 (`w6a8_int8`) e INT4 asimétrico con activaciones INT8 (`asym_w4a8_int8`). Las capas Conv2d, el codificador CLIP y el VAE se mantienen en FP16 para preservar calidad en las partes sensibles. No hay capas de fallback INT8 mezcladas dentro de cada tier. Los archivos se cargan mediante kernels nativos `comfy-kitchen` en ComfyUI, sin nodos adicionales. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF, ya que este repositorio solo redistribuye pesos cuantizados.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución 512x512 y relaciones no cuadradas (768x512, 512x768).
- Image-to-image (I2I) sobre fotos, según los casos de evaluación reportados.
- Tres niveles de compresión intercambiables (INT8, INT6, INT4) con distinto equilibrio calidad/tamaño.
- Carga directa en ComfyUI con el nodo `Load Checkpoint` nativo, sin nodos personalizados.
- Compatibilidad con el ecosistema de prompts, samplers y schedulers de ComfyUI (la evaluación usa `euler` / `normal` con 30 pasos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imágenes, no un LLM.
- Capacidades multilingües: no disponibles; el condicionamiento depende de CLIP, orientado a inglés.
- No dispone de modo thinking, visión de entrada (salvo I2I) ni audio.

## Casos de uso

- Generación de ilustraciones y concept art en estaciones de trabajo con GPU de consumo: el tier INT8 ocupa 1,87 GB y permite cargar el checkpoint en GPUs con 8-12 GB de VRAM dejando margen para el resto del pipeline.
- Prototipado rápido de pipelines de difusión en ComfyUI: al ser single-file y cargarse con el nodo nativo, sirve para validar flujos de trabajo sin instalar nodos extra.
- Despliegue en entornos con almacenamiento limitado: el tier INT4 (1,75 GB) reduce el peso en disco un 59 % frente a FP32, útil para contenedores o imágenes de disco pequeñas.
- Edición de fotos mediante image-to-image: los casos I2I de la evaluación demuestran que el modelo mantiene estructura en tareas de img2img con las métricas reportadas.
- Generación de imágenes de fondo y assets para aplicaciones: la resolución 512x512 y las variantes no cuadradas permiten generar banners y thumbnails directamente.
- Comparación de calidad entre niveles de cuantización en investigación: los tres tiers con métricas públicas (cosine, SSIM, PSNR, LPIPS) permiten estudiar el impacto de la cuantización en la calidad visual.
- Pruebas de regresión de kernels CUDA: al requerir `comfy-kitchen` y ComfyUI >= v0.45.0, sirve para validar la ruta de ejecución cuantizada en INT8/INT6/INT4.

## Benchmarks y rendimiento

Métricas reportadas por el autor sobre una RTX 5070 de 12 GB, con 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I), comparadas contra FP16 sin cuantizar de CompVis/stable-diffusion-v1-3:

| Tier | Cosine media / mín. | SSIM media / mín. | PSNR media / mín. | LPIPS media | Tiempo/imagen (warm) |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,68 s |
| BF16 (referencia) | 0,99270 / 0,97241 | 0,89129 / 0,62018 | 28,55 / 16,01 dB | 0,0719 | 1,68 s |
| INT8 ConvRot | 0,99752 / 0,99479 | 0,94517 / 0,87631 | 29,54 / 21,00 dB | 0,0281 | 1,70 s |
| INT6 ConvRot | 0,99396 / 0,97953 | 0,87635 / 0,72448 | 25,01 / 16,87 dB | 0,0678 | 2,76 s |
| INT4 ConvRot | 0,98472 / 0,96177 | 0,74584 / 0,55696 | 19,67 / 14,48 dB | 0,1509 | 2,80 s |

Observaciones: el tier INT8 supera al BF16 de referencia en todas las métricas de similitud y mantiene prácticamente el mismo tiempo por imagen (1,70 s frente a 1,68 s). INT6 e INT4 degradan la calidad de forma apreciable (LPIPS 0,0678 y 0,1509 respectivamente) y además son más lentos (2,76 s y 2,80 s), probablemente por las rutas de decuantización. No se han publicado resultados de benchmarks estándar tipo FID, CLIP score o MMLU en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa entre 1,75 GB y 1,87 GB, por lo que cabe holgadamente en GPUs de 8 GB o más dejando espacio para latents y el resto del pipeline.
- GPU recomendadas: el autor ha validado en una RTX 5070 de 12 GB; se requiere GPU CUDA para los kernels `comfy-kitchen`.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs NVIDIA modernas con 8 GB o más (RTX 3060/4060/4070/4080/4090, RTX 5070, etc.), siempre que el runtime CUDA sea compatible.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo `Load Checkpoint` nativo y kernels `comfy-kitchen`. No se reporta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a difusión).
- Latencia y throughput: 1,68 s/imagen en FP16, 1,70 s en INT8, 2,76 s en INT6 y 2,80 s en INT4, medidos en RTX 5070 con 30 pasos, sampler `euler` y scheduler `normal`.
- No se especifica requisito de disco adicional más allá del tamaño del archivo (1,75-1,87 GB).

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.3-ConvRot (este) | SD 1.3 cuantizado INT8/INT6/INT4 | 1,75-1,87 GB | 512x512 | CreativeML Open RAIL-M | Hugging Face (single-file, ComfyUI) |
| CompVis/stable-diffusion-v1-3 | SD 1.3 original FP16/FP32 | 2,13 GB (FP16) / 4,27 GB (FP32) | 512x512 | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.4-ConvRot | SD 1.4 cuantizado ConvRot | no disponible | 512x512 | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.5-ConvRot | SD 1.5 cuantizado ConvRot | no disponible | 512x512 | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de rendimiento (FID, CLIP score) de los modelos comparables en la información proporcionada, por lo que la comparación se limita a tamaño, resolución, licencia y disponibilidad. Las versiones SD-1.4 y SD-1.5 ConvRot del mismo autor son las alternativas más directas si se busca una base más moderna dentro de la familia SD 1.x.

## Limitaciones y advertencias

- No es un modelo nuevo: hereda todas las limitaciones de Stable Diffusion 1.3, incluida la resolución nativa de 512x512 y el truncamiento del prompt a 77 tokens de CLIP.
- El tier INT4 muestra una degradación notable de calidad (SSIM media 0,74584, LPIPS 0,1509) y es más lento que INT8; no se recomienda para producción donde la fidelidad visual sea crítica.
- INT6 e INT4 son más lentos que INT8 en la medición del autor (2,76-2,80 s frente a 1,70 s), lo que reduce el atractivo del ahorro de tamaño en términos de latencia.
- Riesgo de sesgos y alucinaciones visuales: el modelo base SD 1.3 tiene sesgos conocidos en la representación de personas y culturas, y puede generar contenido incoherente o anatómicamente incorrecto. Este repositorio no corrige esos sesgos.
- Restricciones de licencia: CreativeML Open RAIL-M incluye restricciones de uso (Use-Based Restrictions, sección III y Attachment A). Cualquier redistribución debe incluir `LICENSE.md` y `NOTICE`.
- Requiere ComfyUI >= v0.45.0 y GPU CUDA con kernels `comfy-kitchen`; no funciona en CPU ni en versiones antiguas de ComfyUI sin esos kernels.
- Idiomas: no se declaran idiomas soportados; el condicionamiento vía CLIP está orientado al inglés, por lo que prompts en otros idiomas pueden degradar la calidad.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de las métricas reportadas por el autor.
- Fecha de creación del repositorio: 2026-12-13 (según metadatos de Hugging Face).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-3
- SD-1.4-ConvRot (mismo autor): https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
- SD-1.5-ConvRot (mismo autor): https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Licencia CreativeML Open RAIL-M (referencia): https://huggingface.co/spaces/CompVis/stable-diffusion-license
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
