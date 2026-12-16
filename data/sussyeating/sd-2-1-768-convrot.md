# SUSSYEATING/SD-2.1-768-ConvRot

## Resumen

SD-2.1-768-ConvRot es una familia de checkpoints de Stable Diffusion 2.1 768 (`v2-1_768-ema-pruned`, con prediccion v-prediction) cuantizados en INT8, INT6 e INT4 mediante la tecnica ConvRot, publicados por el usuario SUSSYEATING. El modelo resuelve el problema del peso y los requisitos de memoria de los pesos en FP32/FP16 del modelo original: reduce el tamano de los checkpoints de 2,61 GB (FP16) o 5,21 GB (FP32) hasta 2,18 GB en la variante INT4, manteniendo las capas Conv2d, el text encoder OpenCLIP ViT-H/14 y el VAE en FP16.

La relevancia practica esta en que los tres ficheros son single-file safetensors que se cargan directamente con el nodo `Load Checkpoint` de ComfyUI (version >= 0.45.0) con deteccion automatica de v-prediction y kernels nativos `comfy-kitchen`, sin nodos adicionales. Es un modelo de difusion texto-a-imagen para resolucion nativa 768x768, derivado de Stable Diffusion 2.1 de Stability AI y distribuido bajo licencia CreativeML Open RAIL++-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + text encoder OpenCLIP ViT-H/14 + VAE), v-prediction, cuantizacion ConvRot en capas convolucionales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; no se especifica longitud maxima) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, text encoder y VAE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors single-file (diffusion-single-file) |
| Resolucion nativa | 768x768 (tambien 960x640 / 640x960) |
| Tamano del repo | 6,8 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint `v2-1_768-ema-pruned` de Stable Diffusion 2.1 en v-prediction. La arquitectura base es la de Stable Diffusion 2.x: un UNet de difusion latente que opera sobre representaciones comprimidas del VAE, condicionado por un text encoder OpenCLIP ViT-H/14. No se ha entrenado un modelo nuevo; los pesos se derivan de los pesos FP32 originales y se cuantizan con ConvRot, una tecnica de rotacion aplicada a las capas convolucionales para reducir el error de cuantizacion.

Las variantes publicadas son estrictamente de un solo ancho de bits, sin capas de fallback mezcladas en INT8: INT8 tensorwise (2,31 GB, -11,4 % frente a FP16), INT6 w6a8_int8 (2,25 GB, -13,6 %) e INT4 asym_w4a8_int8 (2,18 GB, -16,4 %). Las capas Conv2d, el text encoder y el VAE permanecen en FP16, de modo que la cuantizacion afecta principalmente a los pesos convolucionales del UNet. No se documentan datos de entrenamiento adicionales, RLHF/DPO ni innovaciones fuera de la propia cuantizacion ConvRot.

## Capacidades

- Generacion de imagenes texto-a-imagen (text-to-image) a resolucion nativa 768x768 y relaciones de aspecto como 960x640 y 640x960.
- Image-to-image (I2I) con fotos, segun los casos de evaluacion del autor (2 casos photo I2I).
- Prediccion v-prediction con deteccion automatica en ComfyUI.
- Integracion directa en ComfyUI mediante el nodo `Load Checkpoint` (ComfyUI >= 0.45.0) con kernels `comfy-kitchen`.
- Ejecucion en GPU CUDA; requiere GPU con soporte de `comfy-kitchen`.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision de entrada ni modo thinking: es un modelo de difusion, no un LLM.
- Capacidades multilingues: no disponibles (no se documenta el idioma de los prompts).

## Casos de uso

- Generacion de ilustraciones y retratos en ComfyUI: el checkpoint se carga con `Load Checkpoint` y se usa con prompts a 768x768 en 30 pasos con sampler `euler` y scheduler `normal`, tal como documenta el autor en las comparativas visuales.
- Prototipado de pipelines de difusion en equipos con GPU de 12 GB: la variante INT8 ocupa 2,31 GB y permite ejecutar el modelo en tarjetas consumer como la RTX 5070 12 GB usada en la evaluacion del autor.
- Reduccion de huella de almacenamiento en despliegues con muchos checkpoints: INT4 ocupa 2,18 GB frente a 5,21 GB en FP32, lo que facilita mantener varias variantes en disco.
- Image-to-image para edicion fotografica: los casos de evaluacion incluyen 2 casos photo I2I, por lo que el modelo es apto para flujos de variacion de imagenes existentes.
- Generacion de imagenes de naturaleza, macro y escenas urbanas: las comparativas visuales del autor cubren retrato, naturaleza, macro, urbano y formato vertical 640x960.
- Evaluacion comparativa de cuantizacion: los ficheros de metricas JSON permiten reproducir la comparacion INT8/INT6/INT4 frente a FP16 y BF16 en un mismo conjunto de 10 casos.
- Despliegue en entornos ComfyUI existentes sin instalar nodos adicionales: al ser single-file safetensors, se integra en el arbol `ComfyUI/models/checkpoints/` sin cambios en el grafo.

## Benchmarks y rendimiento

Metricas del autor sobre RTX 5070 12 GB, 10 casos nativos a 768 px (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos), comparadas contra FP16 sin cuantizar (`sd2-community/stable-diffusion-2-1`):

| Tier | Cosine mean / min | SSIM mean / min | PSNR mean / min | LPIPS mean | Tiempo caliente/imagen |
|---|---|---|---|---|---|
| FP16 Baseline | ref | ref | ref | ref | 3,80 s |
| BF16 Reference | 0,99373 / 0,97683 | 0,88018 / 0,71214 | 26,48 / 16,90 dB | 0,0621 | 3,87 s |
| INT8 ConvRot | 0,99550 / 0,99099 | 0,88237 / 0,71179 | 26,51 / 17,50 dB | 0,0593 | 3,72 s |
| INT6 ConvRot | 0,99336 / 0,98569 | 0,85845 / 0,67551 | 24,96 / 16,31 dB | 0,0760 | 5,76 s |
| INT4 ConvRot | 0,98209 / 0,96921 | 0,72524 / 0,39400 | 20,42 / 13,02 dB | 0,1753 | 5,38 s |

No se han publicado resultados de benchmarks estandar (FID, CLIP score) en la informacion disponible. Los datos anteriores son metricas de fidelidad frente al modelo FP16, no de calidad absoluta de generacion.

## Requisitos de hardware

- VRAM estimada: no se indica explicitamente; el autor evalua en una RTX 5070 de 12 GB con los tres tiers, por lo que 12 GB es suficiente para 768x768 en las tres variantes.
- GPU recomendadas: RTX 5070 12 GB (usada en la evaluacion); se requiere GPU CUDA compatible con `comfy-kitchen`.
- Cabe en GPU consumer: si, segun la evaluacion del autor en RTX 5070 12 GB.
- Opciones de despliegue: ComfyUI >= 0.45.0 con el nodo `Load Checkpoint` y kernels `comfy-kitchen`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: 3,72 s/imagen (INT8), 5,76 s/imagen (INT6) y 5,38 s/imagen (INT4) en caliente sobre RTX 5070 12 GB, frente a 3,80 s de la linea base FP16.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-2.1-768-ConvRot INT8 | Difusion cuantizada | 2,31 GB | 768x768 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| SD-2.1-768-ConvRot INT6 | Difusion cuantizada | 2,25 GB | 768x768 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| SD-2.1-768-ConvRot INT4 | Difusion cuantizada | 2,18 GB | 768x768 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| sd2-community/stable-diffusion-2-1 (FP16) | Difusion sin cuantizar | 2,61 GB | 768x768 | Open RAIL++-M | Hugging Face |
| SD-2.0-768-ConvRot | Difusion cuantizada | no disponible | 768x768 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| SD-2.1-Base-ConvRot | Difusion cuantizada | no disponible | 512x512 | Open RAIL++-M | Hugging Face (SUSSYEATING) |

La comparativa con modelos de otras familias (por ejemplo SDXL o Flux) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante INT4 degrada notablemente la fidelidad: SSIM medio 0,72524 (minimo 0,39400), PSNR medio 20,42 dB y LPIPS 0,1753, frente a SSIM 0,88237 y LPIPS 0,0593 en INT8.
- La variante INT6 es mas lenta que INT8 (5,76 s frente a 3,72 s por imagen) y tambien pierde fidelidad (PSNR 24,96 dB, LPIPS 0,0760).
- Requiere ComfyUI >= 0.45.0 y GPU CUDA con `comfy-kitchen`; no se documenta soporte para CPU, MPS ni otros backends.
- Licencia CreativeML Open RAIL++-M: incluye restricciones de uso basadas en el Anexo A; toda redistribucion debe acompanar `LICENSE.md` y `NOTICE`.
- El modelo base Stable Diffusion 2.1 tiene sesgos conocidos de generacion de imagenes y riesgo de contenido inapropiado; no se documentan mitigaciones especificas en esta ficha.
- No se documenta el idioma de los prompts ni el comportamiento multilingue.
- Los prompts y parametros de muestreo recomendados (30 pasos, `euler`/`normal`) son los usados en la evaluacion del autor; otros ajustes no estan validados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-1
- SD-2.0-Base-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- SD-2.0-768-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
- SD-2.1-Base-ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
- Licencia: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot/blob/main/NOTICE
