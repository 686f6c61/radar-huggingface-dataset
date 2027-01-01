# SUSSYEATING/SD-2.0-Base-ConvRot

## Resumen

SD-2.0-Base-ConvRot es una recopilación de checkpoints de un solo archivo de Stable Diffusion 2.0 Base (`512-base-ema`) cuantizados con la técnica ConvRot en INT8, INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), publicada por el usuario SUSSYEATING. El objetivo es ofrecer versiones reducidas del modelo original para ejecución nativa en ComfyUI (`comfy-kitchen`) sin nodos adicionales, manteniendo las capas Conv2d, el codificador de texto OpenCLIP ViT-H/14 y el VAE en FP16.

El modelo base es un modelo de difusión texto-a-imagen de Stability AI con arquitectura U-Net latente y predicción epsilon, diseñado para generar imágenes de 512x512 píxeles. La cuantización ConvRot reduce el peso de los archivos a 2,31 GB (INT8), 2,25 GB (INT6) y 2,18 GB (INT4), frente a los 2,61 GB en FP16 y 5,21 GB en FP32 del original, lo que facilita su despliegue en GPU de consumo.

Es relevante ahora porque propone una alternativa de cuantización con formato de un solo archivo compatible con el nodo `Load Checkpoint` estándar de ComfyUI (a partir de v0.45.0), evitando la dependencia de nodos externos y ofreciendo métricas de fidelidad publicadas frente a la línea base FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusión latente con codificador de texto OpenCLIP ViT-H/14 y VAE (proceso de difusión texto-a-imagen) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; ventana de texto definida por OpenCLIP ViT-H/14) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); cambios ConvRot con capas Conv2d, text encoder y VAE en FP16 |
| Idiomas soportados | no disponible (el texto de prompts se procesa mediante OpenCLIP ViT-H/14) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors de un solo archivo (`diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de una cuantización del modelo `sd2-community/stable-diffusion-2-base` (checkpoint `512-base-ema`, predicción epsilon). La arquitectura subyacente es un modelo de difusión latente con U-Net, un codificador de texto OpenCLIP ViT-H/14 y un VAE. La cuantización ConvRot se aplica sobre los pesos en FP32 del modelo original y las capas Conv2d, el codificador de texto y el VAE se mantienen en FP16. Cada tier empaquetado es de un único ancho de bits, sin capas de respaldo mixtas INT8.

La model card no detalla el proceso de entrenamiento original (número de tokens, composición del dataset, técnicas de ajuste como RLHF/DPO), ni la metodología interna específica de ConvRot más allá de la nomenclatura de formatos (`int8_tensorwise`, `w6a8_int8`, `asym_w4a8_int8`). Se publican métricas de evaluación frente a la línea base FP16 en una RTX 5070 de 12 GB con 10 casos de prueba (6 T2I cuadrados, 2 T2I no cuadrados y 2 I2I de fotografía), junto con comparaciones visuales a 30 pasos con muestreador `euler` y scheduler `normal`.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en resolución 512x512 y formatos no cuadrados (por ejemplo, 512x768).
- Procesamiento de indicaciones textuales mediante el codificador OpenCLIP ViT-H/14.
- Ejecución directa en ComfyUI con el nodo `Load Checkpoint` estándar (ComfyUI >= v0.45.0) mediante kernels nativos `comfy-kitchen`.
- Tres niveles de cuantización con distintos balances de tamaño y fidelidad: INT8 (mayor fidelidad), INT6 (compromiso) e INT4 (menor tamaño).
- Compatible con flujos de trabajo texto-a-imagen proporcionados por el autor (por ejemplo, `sd_2_0_base_t2i.json`).
- Soporte de image-to-image y de resoluciones no cuadradas según los casos de evaluación publicados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni salidas de audio.

## Casos de uso

- Generación de imágenes en ComfyUI en equipos con GPU de consumo: los checkpoints de 2,18-2,31 GB permiten cargar el modelo con el nodo estándar sin nodos adicionales, reduciendo consumo de VRAM frente a la versión FP16/FP32.
- Prototipado rápido de flujos texto-a-imagen: el archivo único y la carga directa en ComfyUI simplifican la iteración sobre prompts de 512x512.
- Despliegue en entornos con VRAM limitada: la variante INT4 (2,18 GB) es adecuada cuando la prioridad es el tamaño del modelo por encima de la fidelidad.
- Evaluación de calidad de cuantización: los informes JSON de métricas (coseno, SSIM, PSNR, LPIPS) permiten comparar tiers y decidir el compromiso entre latencia y fidelidad para un flujo concreto.
- Generación de imágenes de formato vertical (512x768) según los casos no cuadrados evaluados por el autor.
- Flujos de image-to-image fotográfico moderados: los casos I2I de la evaluación muestran el comportamiento de cada tier en transformaciones sobre imagen de entrada.
- Integración en pipelines de generación de imágenes por lotes con GPUs de gama media, donde el ahorro de memoria permite ejecutar el modelo junto con otros componentes del grafo.

## Benchmarks y rendimiento

Métricas de fidelidad publicadas por el autor frente a FP16 no cuantizado (10 casos, RTX 5070 12 GB; 30 pasos, `euler` / `normal`):

| Tier | Coseno media / mín. | SSIM media / mín. | PSNR media / mín. (dB) | LPIPS media | Tiempo en caliente por imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,60 s |
| BF16 (referencia) | 0,99755 / 0,99196 | 0,93849 / 0,71857 | 31,57 / 19,67 | 0,0271 | 1,58 s |
| INT8 ConvRot | 0,99756 / 0,99330 | 0,95433 / 0,86891 | 31,30 / 21,63 | 0,0215 | 1,87 s |
| INT6 ConvRot | 0,99362 / 0,98282 | 0,89965 / 0,67593 | 26,95 / 18,56 | 0,0507 | 3,40 s |
| INT4 ConvRot | 0,98001 / 0,94080 | 0,72551 / 0,46872 | 20,05 / 14,72 | 0,1668 | 3,17 s |

Tamaños de archivo: INT8 2,31 GB (-11,4 % frente a FP16), INT6 2,25 GB (-13,6 %) e INT4 2,18 GB (-16,4 %). No se publican resultados de benchmarks estándar de imagen (FID, CLIP score) ni de modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los archivos de pesos ocupan 2,18-2,31 GB y requieren GPU con CUDA para los kernels `comfy-kitchen`.
- GPU recomendada: el autor evalúa en una RTX 5070 de 12 GB; no se especifican otras GPU compatibles.
- GPU de consumo: sí, cabe en GPU de consumo con al menos 12 GB según la evaluación publicada; no se confirma el comportamiento en GPU con menos VRAM.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo `Load Checkpoint` estándar y kernels `comfy-kitchen`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput: tiempos en caliente por imagen de 1,87 s (INT8), 3,40 s (INT6) y 3,17 s (INT4) en la RTX 5070 de 12 GB con los ajustes de evaluación; la línea base FP16 es de 1,60 s.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SD-2.0-Base-ConvRot (este) | Checkpoint cuantizado de SD 2.0 Base | 2,18-2,31 GB (INT4-INT8) | 512x512 (y formatos no cuadrados) | Coseno 0,980-0,998 frente a FP16 | Open RAIL++-M | Hugging Face (SUSSYEATING) |
| SD 2.0 Base (`sd2-community/stable-diffusion-2-base`) | Difusión original | 2,61 GB FP16 / 5,21 GB FP32 | 512x512 | Línea base de referencia | Open RAIL++-M | Hugging Face |
| SD 2.0 768 ConvRot (`SUSSYEATING/SD-2.0-768-ConvRot`) | Checkpoint cuantizado de SD 2.0 768 | no disponible | 768 (predicción v) | no disponible en la información proporcionada | Open RAIL++-M | Hugging Face |
| SD 2.1 Base ConvRot (`SUSSYEATING/SD-2.1-Base-ConvRot`) | Checkpoint cuantizado de SD 2.1 Base | no disponible | 512x512 | no disponible en la información proporcionada | Open RAIL++-M | Hugging Face |

No se publican comparativas con otros formatos de cuantización alternativos (por ejemplo, quantization de otros autores) ni con modelos de difusión de otras familias.

## Limitaciones y advertencias

- La cuantización introduce pérdida de fidelidad: en INT4 el SSIM medio baja a 0,72551 (mínimo 0,46872) y el PSNR medio a 20,05 dB, con LPIPS medio de 0,1668, lo que indica degradación visible en algunos casos.
- INT6 e INT4 aumentan el tiempo de inferencia respecto a FP16 e INT8 en la evaluación publicada (3,40 s y 3,17 s frente a 1,60 s y 1,87 s).
- Los kernels `comfy-kitchen` requieren GPU CUDA; no se documenta soporte para CPU ni para otras backends.
- Requiere ComfyUI >= v0.45.0 para la carga nativa; versiones anteriores no están soportadas según la model card.
- Licencia Open RAIL++-M: los usuarios y receptores posteriores quedan sujetos a las restricciones de uso por caso (Use-Based Restrictions) y deben redistribuir `LICENSE.md` y `NOTICE` junto con el modelo.
- Los checkpoints son derivados modificados del modelo original de Stability AI, Robin Rombach, Patrick Esser y colaboradores; las atribuciones deben mantenerse.
- La model card no documenta sesgos conocidos, idiomas soportados ni límites de ventana de texto; estas limitaciones quedan cubiertas por las del modelo base y no se detallan en la información disponible.
- Riesgo de alucinación visual y de artefactos generativos inherente a los modelos de difusión; no se publican métricas de seguridad o sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
- Modelo base: https://huggingface.co/sd2-community/stable-diffusion-2-base
- SD 2.0 768 ConvRot: https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
- SD 2.1 Base ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
- SD 2.1 768 ConvRot: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Licencia (en el repo): ./LICENSE.md
- Atribuciones (en el repo): ./NOTICE
- Métricas INT8: ./metrics/sd_v2_0_base_int8.json
- Métricas INT6: ./metrics/sd_v2_0_base_int6.json
- Métricas INT4: ./metrics/sd_v2_0_base_int4.json
- Flujo texto-a-imagen: ./workflows/sd_2_0_base_t2i.json
