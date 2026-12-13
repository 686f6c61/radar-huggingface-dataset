# SUSSYEATING/SD-1.5-ConvRot

## Resumen

SD-1.5-ConvRot es una familia de checkpoints de Stable Diffusion 1.5 cuantizados con la técnica ConvRot, publicados por el usuario SUSSYEATING en Hugging Face. El modelo base es stable-diffusion-v1-5/stable-diffusion-v1-5, el conocido modelo de difusion texto-a-imagen de Stability AI, y esta version ofrece tres niveles de cuantizacion (INT8, INT6 e INT4) empaquetados como archivos unicos en formato safetensors para su uso directo en ComfyUI.

La propuesta principal es reducir el peso del checkpoint sin sacrificar en exceso la calidad visual. Frente a los 2,13 GB del FP16 original, los archivos cuantizados ocupan entre 1,75 GB (INT4) y 1,87 GB (INT8), es decir, una reduccion de entre el 12,5 % y el 18 %. Las capas Conv2d, el codificador de texto CLIP y el VAE se mantienen en FP16, de modo que la cuantizacion se aplica principalmente a los pesos de las capas lineales del UNet.

El modelo es relevante para quienes despliegan Stable Diffusion 1.5 en entornos con VRAM limitada o necesitan cargas mas rapidas desde disco, ya que se integra con el nodo nativo Load Checkpoint de ComfyUI (version 0.45.0 o superior) mediante los kernels comfy-kitchen, sin requerir nodos adicionales. La licencia es CreativeML Open RAIL-M, con las restricciones de uso que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet + VAE + CLIP text encoder (difusion latente, base Stable Diffusion 1.5) |
| Parametros totales | no disponible (modelo base SD 1.5, aproximadamente 860 M en UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen, sin ventana de contexto textual) |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (el prompt textual depende del tokenizador CLIP de SD 1.5, predominantemente ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file, diffusion-single-file) |
| Tamano de archivo | INT8: 1,87 GB; INT6: 1,82 GB; INT4: 1,75 GB (FP16 original: 2,13 GB) |
| Resolucion nativa | 512x512 (soporta variantes no cuadradas como 768x512 y 512x768) |
| Pasos de muestreo recomendados | 30 pasos, sampler euler, scheduler normal (segun la model card) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Stable Diffusion 1.5: un UNet de difusion latente que opera sobre representaciones comprimidas por un VAE, condicionado por un codificador de texto CLIP. No se ha reentrenado el modelo; la publicacion consiste en una cuantizacion post-entrenamiento (PTQ) de los pesos originales mediante la tecnica ConvRot, que aplica rotaciones a las matrices antes de cuantizar para reducir el error de redondeo.

La cuantizacion se aplica de forma estricta a un unico ancho de bit por archivo, sin capas de fallback mixtas en INT8. Las capas Conv2d, el encoder CLIP y el VAE permanecen en FP16 para preservar la calidad de las partes mas sensibles. No se dispone de informacion sobre el dataset de entrenamiento original mas alla de lo publico de SD 1.5, ni sobre procesos de RLHF o ajuste fino adicional en esta version.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) en resolucion 512x512 y variantes no cuadradas.
- Image-to-image (I2I) segun los casos de evaluacion reportados (dos casos de foto I2I en las metricas).
- Ejecucion nativa en ComfyUI mediante el nodo Load Checkpoint, sin nodos personalizados.
- Tres niveles de cuantizacion para ajustar el equilibrio entre calidad y huella de memoria.
- Compatibilidad con samplers y schedulers estandar de ComfyUI (euler, normal, entre otros).
- No soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento; es un modelo generativo de imagenes.

## Casos de uso

- Generacion de ilustraciones y concept art en estaciones de trabajo con GPU de gama media: el checkpoint INT8 ocupa 1,87 GB y permite cargar SD 1.5 en GPUs con 8 GB o menos de VRAM, liberando memoria para el VAE y el pipeline.
- Prototipado rapido de pipelines de difusion en ComfyUI: al ser un archivo unico que carga con el nodo nativo, se puede integrar en flujos de trabajo existentes sin instalar extensiones.
- Despliegue en entornos con almacenamiento limitado: el archivo INT4 de 1,75 GB reduce el espacio en disco y el tiempo de carga frente al FP16 de 2,13 GB.
- Evaluacion comparativa de tecnicas de cuantizacion: los informes de metricas incluidos (cosine, SSIM, PSNR, LPIPS) permiten reproducir y comparar el impacto de INT8, INT6 e INT4 en la calidad visual.
- Generacion de imagenes de referencia para documentacion tecnica o maquetas: con 30 pasos y sampler euler se obtienen resultados en torno a 2-3 segundos por imagen en una RTX 5070 de 12 GB, segun la model card.
- Pruebas de image-to-image en flujos de edicion fotografica ligera, aprovechando los casos I2I incluidos en la evaluacion del autor.

## Benchmarks y rendimiento

Metricas reportadas en la model card, medidas en una RTX 5070 de 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos), comparadas con FP16 sin cuantizar (v1-5-pruned-emaonly):

| Nivel | Cosine media / min | SSIM media / min | PSNR media / min | LPIPS media | Tiempo caliente por imagen |
|---|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | referencia | 1,66 s |
| BF16 referencia | 0,99128 / 0,93939 | 0,90409 / 0,73873 | 27,40 / 19,41 dB | 0,0630 | 1,63 s |
| INT8 ConvRot | 0,99595 / 0,98426 | 0,92336 / 0,72793 | 28,51 / 17,21 dB | 0,0459 | 2,03 s |
| INT6 ConvRot | 0,99451 / 0,98483 | 0,87067 / 0,64944 | 24,96 / 16,02 dB | 0,0730 | 3,11 s |
| INT4 ConvRot | 0,97927 / 0,94530 | 0,73010 / 0,44391 | 19,57 / 14,17 dB | 0,1662 | 3,05 s |

El nivel INT8 mantiene una similitud muy alta con el FP16 (cosine media 0,996, LPIPS 0,046) con un coste de latencia moderado (2,03 s frente a 1,66 s). El INT6 y el INT4 degradan progresivamente la fidelidad estructural (SSIM media 0,87 y 0,73) y aumentan el LPIPS, por lo que su uso es mas adecuado cuando prima el ahorro de memoria sobre la calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los archivos pesan entre 1,75 GB y 1,87 GB, por lo que en FP16 para activaciones y VAE se recomienda al menos 6-8 GB de VRAM.
- GPU recomendadas: la model card verifica el funcionamiento en una RTX 5070 de 12 GB con CUDA; cualquier GPU NVIDIA con soporte CUDA y comfy-kitchen deberia ser compatible.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060, 4060, 4070, 5070, entre otras).
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo nativo Load Checkpoint y kernels comfy-kitchen; no se mencionan otros backends (vLLM, llama.cpp, Ollama, TGI no aplican a difusion).
- Latencia y throughput: aproximadamente 2,03 s por imagen en INT8, 3,11 s en INT6 y 3,05 s en INT4 a 30 pasos con euler/normal en RTX 5070; el baseline FP16 tarda 1,66 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.5-ConvRot (este) | ~860 M (UNet) | 512x512 | INT8 / INT6 / INT4 | CreativeML Open RAIL-M | Hugging Face, single-file |
| stable-diffusion-v1-5 (FP16) | ~860 M (UNet) | 512x512 | FP16 | CreativeML Open RAIL-M | Hugging Face |
| SD 1.5 con cuantizacion estandar (p. ej. INT8 generico) | ~860 M (UNet) | 512x512 | INT8 | CreativeML Open RAIL-M | Hugging Face |
| SDXL | ~2,6 B (UNet) | 1024x1024 | FP16 / FP8 | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras implementaciones de cuantizacion de SD 1.5 en la informacion proporcionada; la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- La cuantizacion INT4 degrada notablemente la calidad (SSIM media 0,73, LPIPS 0,166), con artefactos y perdida de detalle en comparacion con FP16.
- El modelo base SD 1.5 tiene sesgos conocidos en la generacion de personas y escenas, derivados de sus datos de entrenamiento; esta version no los corrige.
- Riesgo de alucinacion visual: el modelo puede generar elementos incongruentes o anatomia incorrecta, especialmente en configuraciones de baja precision.
- El tokenizador CLIP de SD 1.5 esta orientado al ingles; el rendimiento con prompts en otros idiomas es limitado y no se documenta soporte multilingue.
- La licencia CreativeML Open RAIL-M impone restricciones de uso basadas en el caso de uso (Use-Based Restrictions) y obliga a propagar la licencia y el aviso NOTICE en cualquier redistribucion.
- Requiere ComfyUI >= v0.45.0 y una GPU CUDA con kernels comfy-kitchen; no es compatible con otros backends sin conversion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Licencia CreativeML Open RAIL-M: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/NOTICE
- Informe de metricas INT8: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/metrics/sd_v1_5_int8.json
- Informe de metricas INT6: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/metrics/sd_v1_5_int6.json
- Informe de metricas INT4: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/metrics/sd_v1_5_int4.json
