# SUSSYEATING/SD-1.1-ConvRot

## Resumen

SD-1.1-ConvRot es una coleccion de checkpoints cuantizados de Stable Diffusion 1.1 (CompVis/stable-diffusion-v1-1) en formatos INT8, INT6 e INT4, publicados por el usuario SUSSYEATING. El objetivo es reducir el peso del modelo (de 2,13 GB en FP16 a 1,75-1,87 GB) manteniendo la fidelidad visual mediante una tecnica de cuantizacion denominada ConvRot, disenada para ejecutarse de forma nativa en ComfyUI a traves de los kernels de comfy-kitchen.

Se trata de un modelo de difusion texto-a-imagen de tipo single-file, orientado a usuarios de ComfyUI que necesitan checkpoints ligeros sin sacrificar calidad. Las capas Conv2d, el codificador de texto CLIP y el VAE se mantienen en FP16, mientras que las capas lineales se cuantizan a 8, 6 o 4 bits segun la variante.

La relevancia actual radica en la popularizacion de tecnicas de cuantizacion post-entrenamiento para modelos de difusion en GPUs de consumo, donde el ahorro de memoria y el rendimiento por imagen son factores criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (Stable Diffusion 1.1) con encoder CLIP y VAE |
| Parametros totales | No disponible (el modelo base SD 1.1 ronda los 860M en la U-Net) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | INT8 (int8_tensorwise), INT6 (w6a8_int8), INT4 (asym_w4a8_int8) |
| Idiomas soportados | No disponible (prompts en ingles por herencia de CLIP) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de CompVis/stable-diffusion-v1-1, que emplea una U-Net de difusion latente con encoder de texto CLIP y VAE. No se ha reentrenado el modelo: los pesos originales se han cuantizado mediante ConvRot, una tecnica que preserva las capas Conv2d, el CLIP y el VAE en FP16 y cuantiza las capas lineales a INT8, INT6 o INT4 segun la variante.

Cada tier es estrictamente de un unico ancho de bit, sin capas de respaldo en INT8 mezcladas. Los checkpoints se cargan directamente con el nodo `Load Checkpoint` de ComfyUI (>= v0.45.0) usando kernels nativos de comfy-kitchen, sin nodos adicionales. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre procesos de RLHF/DPO, ya que se trata de una derivada cuantizada del modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen (T2I) en resoluciones cuadradas y no cuadradas (512x512, 768x512, 512x768).
- Edicion imagen-a-imagen (I2I) con prompts de texto.
- Ejecucion nativa en ComfyUI mediante el nodo estandar `Load Checkpoint`.
- Tres niveles de cuantizacion seleccionables segun el equilibrio calidad/memoria deseado.
- Compatibilidad con el ecosistema de checkpoints single-file de Stable Diffusion 1.x.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del ingles de CLIP.

## Casos de uso

- Generacion de ilustraciones en equipos con GPU de consumo: los checkpoints INT8/INT6/INT4 reducen el peso a 1,75-1,87 GB frente a 2,13 GB en FP16, permitiendo cargar el modelo en GPUs con 8 GB o menos.
- Prototipado rapido de pipelines de generacion de imagenes en ComfyUI: al cargarse con el nodo estandar `Load Checkpoint`, se integra sin cambios en flujos existentes.
- Despliegue en entornos con VRAM limitada: la variante INT4 (1,75 GB) es adecuada para GPUs de gama media donde FP16 no cabe con comodidad.
- Evaluacion comparativa de tecnicas de cuantizacion: los ficheros de metricas (coseno, SSIM, PSNR, LPIPS) permiten analizar el impacto de cada tier frente a FP16 y BF16.
- Generacion de imagenes en produccion con requisitos de fidelidad alta: la variante INT8 mantiene SSIM medio de 0,98483 y PSNR medio de 35,23 dB frente a FP16, con un coste de tiempo de 1,76 s/imagen (frente a 1,68 s en FP16).
- Edicion imagen-a-imagen en flujos creativos: soporta casos I2I (dos de los diez casos evaluados por el autor) con calidad cercana al baseline en INT8.
- Experimentacion con formatos no cuadrados: se han validado resoluciones 768x512 y 512x768, utiles para banners y formatos verticales.

## Benchmarks y rendimiento

Evaluacion del autor sobre RTX 5070 12 GB, 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I), 30 pasos, sampler `euler` / `normal`, frente a FP16 de CompVis/stable-diffusion-v1-1:

| Tier | Coseno medio / min | SSIM medio / min | PSNR medio / min | LPIPS medio | Tiempo/imagen |
|---|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | referencia | 1,68 s |
| BF16 referencia | 0,99635 / 0,98665 | 0,96482 / 0,86396 | 33,60 / 23,74 dB | 0,0175 | 1,67 s |
| INT8 ConvRot | 0,99916 / 0,99781 | 0,98483 / 0,96963 | 35,23 / 28,59 dB | 0,0068 | 1,76 s |
| INT6 ConvRot | 0,99132 / 0,93987 | 0,91340 / 0,51769 | 29,23 / 16,14 dB | 0,0533 | 2,80 s |
| INT4 ConvRot | 0,98424 / 0,95985 | 0,82505 / 0,67388 | 22,88 / 18,30 dB | 0,0964 | 2,68 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso de los checkpoints es de 1,75 GB (INT4), 1,82 GB (INT6) y 1,87 GB (INT8), a lo que se suma el overhead de CLIP, VAE y activaciones.
- GPU recomendadas: el autor ha medido sobre una RTX 5070 de 12 GB; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en RTX 5070 12 GB; el tamano reducido sugiere compatibilidad con GPUs de 8 GB, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels nativos de comfy-kitchen y GPU CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: 1,76 s/imagen (INT8), 2,80 s/imagen (INT6), 2,68 s/imagen (INT4) y 1,68 s/imagen (FP16) en RTX 5070 12 GB, 30 pasos, `euler` / `normal`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.1-ConvRot (este) | No disponible (base SD 1.1) | No aplica | SSIM 0,98483 (INT8) frente a FP16 | CreativeML Open RAIL-M | Hugging Face, single-file ComfyUI |
| SUSSYEATING/SD-1.5-ConvRot | No disponible | No aplica | No disponible en la informacion | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.4-ConvRot | No disponible | No aplica | No disponible en la informacion | CreativeML Open RAIL-M | Hugging Face |
| CompVis/stable-diffusion-v1-1 (FP16) | No disponible | No aplica | Baseline de referencia | CreativeML Open RAIL-M | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: heredados de Stable Diffusion 1.1 y de su dataset de entrenamiento; no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente o artefactos, especialmente en las variantes INT6 e INT4 (SSIM minimo de 0,51769 y 0,67388 respectivamente).
- Limitaciones de idioma: los prompts estan orientados a ingles por el encoder CLIP; no se declaran idiomas soportados.
- Restricciones de licencia: CreativeML Open RAIL-M impone restricciones de uso basadas en el Anexo A; cualquier redistribucion debe acompanar `LICENSE.md` y `NOTICE`.
- Caveat de produccion: requiere ComfyUI >= v0.45.0 y GPU CUDA con comfy-kitchen; no funciona en entornos sin esos kernels.
- El tier INT6 presenta un SSIM minimo notablemente bajo (0,51769) y un tiempo por imagen superior al INT8 (2,80 s frente a 1,76 s), por lo que su relacion calidad/rendimiento es peor que la del INT8 en los datos publicados.
- No se han publicado datos de rendimiento en GPUs distintas de la RTX 5070 12 GB.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-1
- Repositorio relacionado SD-1.5-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Repositorio relacionado SD-1.4-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
- Repositorio relacionado SD-1.3-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
- Repositorio relacionado SD-1.2-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot
