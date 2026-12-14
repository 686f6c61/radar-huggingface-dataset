# SUSSYEATING/SD-1.2-ConvRot

## Resumen

SD-1.2-ConvRot es un conjunto de checkpoints cuantizados del modelo de difusion texto-a-imagen CompVis/stable-diffusion-v1-2, publicado por el usuario SUSSYEATING en Hugging Face. El modelo aplica una tecnica de cuantizacion denominada ConvRot en tres niveles de precision: INT8, INT6 (w6a8_int8) e INT4 (asym_w4a8_int8), manteniendo las capas Conv2d, el codificador de texto CLIP y el VAE en FP16. El objetivo es reducir el peso de los pesos del modelo manteniendo la calidad visual, con ficheros de entre 1,75 GB y 1,87 GB frente a los 2,13 GB del checkpoint FP16 original.

El modelo esta pensado para ejecutarse de forma nativa en ComfyUI (a partir de la version v0.45.0) mediante el nodo `Load Checkpoint` y los kernels de `comfy-kitchen`, sin requerir nodos adicionales. Es relevante para usuarios que necesitan desplegar Stable Diffusion 1.2 en GPUs con VRAM limitada o reducir el tiempo de carga y el espacio en disco, a costa de una degradacion controlada y medida de la calidad de generacion.

La arquitectura subyacente es la de Stable Diffusion 1.2 (UNet con bloques de atencion y convolucion, mas un codificador de texto CLIP y un VAE), cuantizada en los pesos del UNet. No se dispone de datos sobre el numero de parametros totales ni sobre la longitud de contexto, ya que no aplica en el sentido habitual de los modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.2 (UNet + CLIP text encoder + VAE), cuantizacion ConvRot en UNet |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (prompts en texto; el modelo base usa CLIP) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de CompVis/stable-diffusion-v1-2, un modelo de difusion latente con arquitectura UNet. La cuantizacion ConvRot se aplica a las capas del UNet en tres niveles: INT8, INT6 y INT4, mientras que las capas Conv2d, el codificador de texto CLIP y el VAE se mantienen en FP16. Cada tier empaquetado es estrictamente de un unico ancho de bits, sin capas de respaldo INT8 mezcladas.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ni sobre innovaciones tecnicas adicionales mas alla de la propia cuantizacion ConvRot. El modelo base Stable Diffusion 1.2 fue desarrollado por CompVis y colaboradores; esta ficha se limita a la version cuantizada publicada por SUSSYEATING.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante difusion latente.
- Generacion en resoluciones cuadradas y no cuadradas (se muestran comparativas en 768x512 y 512x768).
- Soporte de image-to-image (I2I), segun las metricas de evaluacion que incluyen casos de foto I2I.
- Ejecucion nativa en ComfyUI mediante el nodo `Load Checkpoint` (ComfyUI >= v0.45.0) con kernels `comfy-kitchen`.
- Tres niveles de precision seleccionables (INT8, INT6, INT4) para equilibrar calidad y uso de memoria.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas.

## Casos de uso

- Generacion de imagenes en GPUs con VRAM limitada: los checkpoints INT8, INT6 e INT4 reducen el peso a 1,87 GB, 1,82 GB y 1,75 GB respectivamente, lo que permite cargar el modelo en GPUs de gama media (se evaluo en una RTX 5070 de 12 GB) con menor huella de memoria que el FP16 original.
- Despliegue en ComfyUI sin nodos adicionales: el modelo se carga directamente con el nodo `Load Checkpoint` en ComfyUI >= v0.45.0, lo que simplifica flujos de trabajo existentes y evita dependencias extra.
- Prototipado rapido de pipelines texto-a-imagen: al reducir el tamano del fichero y el tiempo de carga, es adecuado para iterar en cuadernos de pruebas y demos locales.
- Generacion de imagenes en entornos con almacenamiento restringido: los ficheros de 1,75-1,87 GB frente a 2,13 GB (FP16) o 4,27 GB (FP32) reducen el espacio en disco en un 12,5%-18,0% respecto a FP16.
- Image-to-image con control de calidad: el tier INT8 mantiene metricas cercanas al FP16 (SSIM medio 0,96393, LPIPS medio 0,0175) y es adecuado para tareas I2I donde se prioriza la fidelidad.
- Evaluacion comparativa de tecnicas de cuantizacion: los informes de metricas incluidos (coseno, SSIM, PSNR, LPIPS) permiten analizar el compromiso calidad/memoria entre INT8, INT6 e INT4 en un caso real.

## Benchmarks y rendimiento

Evaluacion realizada en una RTX 5070 de 12 GB con 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I de foto), comparada frente al FP16 sin cuantizar de CompVis/stable-diffusion-v1-2:

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio | Tiempo por imagen (warm) |
|---|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | referencia | 1,91 s |
| BF16 referencia | 0,99767 / 0,99495 | 0,94878 / 0,84262 | 30,24 / 22,28 dB | 0,0270 | 1,95 s |
| INT8 ConvRot | 0,99765 / 0,98910 | 0,96393 / 0,93201 | 30,58 / 23,04 dB | 0,0175 | 2,12 s |
| INT6 ConvRot | 0,99713 / 0,99457 | 0,92286 / 0,79549 | 27,09 / 17,11 dB | 0,0356 | 3,42 s |
| INT4 ConvRot | 0,98390 / 0,96555 | 0,75713 / 0,57614 | 20,20 / 15,22 dB | 0,1418 | 3,28 s |

Los datos muestran que INT8 mantiene una calidad muy cercana al FP16 (incluso con SSIM y PSNR medios ligeramente superiores en esta evaluacion), mientras que INT6 e INT4 presentan una degradacion progresiva, especialmente marcada en INT4 (SSIM medio 0,75713 y LPIPS medio 0,1418). Los tiempos por imagen son superiores en los tiers cuantizados (2,12 s en INT8, 3,42 s en INT6, 3,28 s en INT4) frente a 1,91 s del FP16.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una cifra explicita; el modelo se evaluo en una GPU de 12 GB (RTX 5070). El peso de los ficheros es de 1,75-1,87 GB, por lo que la VRAM necesaria sera mayor por las activaciones y el VAE/CLIP en FP16.
- GPU recomendadas: no se especifican modelos concretos; la evaluacion se realizo en una RTX 5070 de 12 GB. Se requiere una GPU CUDA con soporte de `comfy-kitchen`.
- Cabe en GPU de consumo: si, segun la evaluacion en RTX 5070 de 12 GB; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo `Load Checkpoint` y kernels `comfy-kitchen` (requiere GPU CUDA). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 1,91 s por imagen en FP16, 2,12 s en INT8, 3,42 s en INT6 y 3,28 s en INT4 (medidos en RTX 5070, 30 pasos, muestreador `euler`/`normal`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.2-ConvRot (este) | no disponible | no disponible | Metricas frente a FP16: SSIM 0,964 (INT8), 0,923 (INT6), 0,757 (INT4) | CreativeML Open RAIL-M | Hugging Face, single-file safetensors para ComfyUI |
| CompVis/stable-diffusion-v1-2 (FP16) | no disponible | no disponible | Referencia (baseline) | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.5-ConvRot | no disponible | no disponible | no disponible | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.4-ConvRot | no disponible | no disponible | no disponible | CreativeML Open RAIL-M | Hugging Face |
| SUSSYEATING/SD-1.3-ConvRot | no disponible | no disponible | no disponible | CreativeML Open RAIL-M | Hugging Face |

No se dispone de datos de rendimiento de los modelos SD-1.3/1.4/1.5-ConvRot en la informacion proporcionada; se listan como repositorios relacionados del mismo autor con la misma licencia.

## Limitaciones y advertencias

- Degradacion de calidad en cuantizaciones agresivas: INT4 presenta una caida notable (SSIM medio 0,75713, LPIPS medio 0,1418), por lo que no es recomendable para produccion donde se exija fidelidad alta.
- Mayor latencia en tiers cuantizados: los tiempos por imagen (2,12-3,42 s) son superiores al FP16 (1,91 s) en la evaluacion realizada.
- Requisitos de ejecucion: necesita ComfyUI >= v0.45.0, GPU CUDA y kernels `comfy-kitchen`; no se indica compatibilidad con otros backends.
- Licencia CreativeML Open RAIL-M: impone restricciones de uso basadas en el uso (Use-Based Restrictions) y obliga a propagar la licencia y el fichero NOTICE en cualquier redistribucion.
- Modelo base antiguo: Stable Diffusion 1.2 es una generacion anterior de modelos de difusion, con limitaciones propias en calidad y resolucion frente a modelos mas recientes.
- Riesgo de sesgos y alucinacion visual: no se proporcionan datos especificos sobre sesgos del modelo base ni sobre tasas de error; el modelo base puede reflejar sesgos de sus datos de entrenamiento.
- Idiomas soportados: no disponible; el modelo base utiliza CLIP, por lo que el rendimiento con prompts en idiomas distintos del ingles no esta documentado.
- No se dispone de informacion sobre parametros totales, contexto ni detalles de entrenamiento, lo que limita la evaluacion tecnica completa.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot
- Modelo base: https://huggingface.co/CompVis/stable-diffusion-v1-2
- Repositorio relacionado SD-1.5-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Repositorio relacionado SD-1.4-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot
- Repositorio relacionado SD-1.3-ConvRot: https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot
- Licencia (en el repositorio): ./LICENSE.md
- Atribuciones (en el repositorio): ./NOTICE
- Informes de metricas (en el repositorio): ./metrics/sd_v1_2_int8.json, ./metrics/sd_v1_2_int6.json, ./metrics/sd_v1_2_int4.json
