# SUSSYEATING/SD-2.1-768-ConvRot

## Resumen

SD-2.1-768-ConvRot es un conjunto de checkpoints cuantizados de Stable Diffusion 2.1 768 en predicción v (`v2-1_768-ema-pruned`), publicados por el usuario SUSSYEATING en Hugging Face. El modelo base, desarrollado por Stability AI y redistribuido por la comunidad sd2-community, es un modelo de difusión texto-a-imagen de 768×768 que resuelve la generación de imágenes fotorrealistas y artísticas a partir de descripciones en lenguaje natural.

La aportación de esta ficha es la cuantización ConvRot en tres niveles (INT8, INT6 y INT4) empaquetados en archivos safetensors de un solo archivo, listos para cargarse con el nodo `Load Checkpoint` de ComfyUI (>= v0.45.0) usando los kernels nativos `comfy-kitchen`. Los pesos se cuantizan a partir de los originales en FP32, manteniendo las capas Conv2d, el codificador de texto OpenCLIP ViT-H/14 y el VAE en FP16. El interés actual reside en que reduce el peso de los checkpoints entre un 11 % y un 16 % respecto a FP16 (y hasta un 58 % respecto a FP32) con una pérdida de calidad medible y acotada, lo que facilita su despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión latente (UNet + VAE + codificador de texto OpenCLIP ViT-H/14) |
| Parametros totales | No disponible (los checkpoints ocupan 2,18-2,31 GB en INT8/INT6/INT4) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; entrada por prompt de texto) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) con ConvRot; Conv2d, text encoder y VAE en FP16 |
| Idiomas soportados | No disponible (el prompt admite inglés por el tokenizador de OpenCLIP) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | Safetensors de archivo unico (diffusion-single-file), para ComfyUI |

Adicionalmente, el modelo base es `sd2-community/stable-diffusion-2-1` con `v2-1_768-ema-pruned` (v-prediction) y el repositorio pesa 6,8 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Stable Diffusion 2.1 768: una UNet de difusión latente en predicción v, un VAE para codificar y decodificar el espacio latente y un codificador de texto OpenCLIP ViT-H/14. El pipeline permite generar imágenes de 768×768 o resoluciones proporcionales como 640×960.

El entrenamiento original corresponde a Stability AI sobre el checkpoint `v2-1_768-ema-pruned`, que incorpora ajuste por EMA durante la fase de entrenamiento y emplea predicción v. Sobre ese checkpoint, el autor aplica cuantización ConvRot de los pesos UNet en tres precisiones (INT8, INT6 e INT4), sin mezclar bit-widths y manteniendo las capas Conv2d, el text encoder y el VAE en FP16. No se detal­lan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que se trata de una cuantización de un modelo de difusión ya preentrenado.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) en resolución nativa 768×768 y resoluciones proporcionales (por ejemplo, 640×960 y 960×640).
- Inferencia en ComfyUI directamente con el nodo `Load Checkpoint` (>= v0.45.0), sin nodos adicionales.
- Detección automática de v-prediction por parte de ComfyUI al cargar los checkpoints.
- Soporte de tres niveles de cuantización seleccionables según compromiso calidad/tamaño: INT8, INT6 e INT4.
- Uso en flujos de trabajo texto-imagen y también en casos de image-to-image (el autor evalúa dos casos I2I en su informe de métricas).
- Ejecución nativa con los kernels `comfy-kitchen` en GPU CUDA.
- No disponible: capacidad de tool calling, agentes, razonamiento multi-paso, audio o visión (no aplica a un modelo de difusión).

## Casos de uso

- Generación de ilustraciones y bocetos a partir de prompts en inglés: se puede usar el checkpoint INT8 con `euler`/`normal` y 30 pasos para obtener imágenes de 768×768 con la máxima fidelidad cercana al FP16 (coseno medio 0,9955 y SSIM medio 0,8824).
- Prototipado rápido de conceptos visuales en entornos sin GPU de gran memoria: la versión INT4 (2,18 GB) permite cargar el modelo en GPUs de 8 GB o incluso en placa con cuantización adicional, con pérdida de calidad mayor (PSNR medio 20,42 dB) pero suficiente para exploración.
- Integración en pipelines de ComfyUI en producción con la versión INT8 por su ahorro del 11,4 % frente a FP16 sin degradación apreciable (SSIM y PSNR muy cercanos al baseline BF16).
- Flujos image-to-image para retoques o variaciones de fotografía: el autor valida dos casos I2I en su informe de métricas a 768 px y los checkpoints admiten el nodo estándar de ComfyUI.
- Investigación reproducible sobre cuantización de modelos de difusión: los tres niveles con sus métricas JSON permiten comparar curvas de degradación (coseno, SSIM, PSNR, LPIPS) frente a FP16 y BF16 de referencia.
- Despliegue con restricciones de memoria en ComfyUI para estudios pequeños o estaciones de trabajo con GPU RTX 5070 de 12 GB, entorno donde el autor obtiene tiempos tibios por imagen de 3,72 s (INT8), 5,76 s (INT6) y 5,38 s (INT4).
- Creación de variantes estilísticas con prompts en inglés y pasos reducidos para generación de thumbnails o assets a 640×960/960×640, aprovechando que ComfyUI detecta automáticamente v-prediction.

## Benchmarks y rendimiento

El autor publica métricas a 768 px nativos sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotográficos) medidas en una RTX 5070 de 12 GB frente a FP16 sin cuantizar (`sd2-community/stable-diffusion-2-1`):

| Nivel | Coseno medio / min | SSIM medio / min | PSNR medio / min (dB) | LPIPS medio | Tiempo tibio/imagen |
|---|---|---|---|---|---|
| FP16 (baseline) | ref | ref | ref | ref | 3,80 s |
| BF16 (referencia) | 0,99373 / 0,97683 | 0,88018 / 0,71214 | 26,48 / 16,90 | 0,0621 | 3,87 s |
| INT8 ConvRot | 0,99550 / 0,99099 | 0,88237 / 0,71179 | 26,51 / 17,50 | 0,0593 | 3,72 s |
| INT6 ConvRot | 0,99336 / 0,98569 | 0,85845 / 0,67551 | 24,96 / 16,31 | 0,0760 | 5,76 s |
| INT4 ConvRot | 0,98209 / 0,96921 | 0,72524 / 0,39400 | 20,42 / 13,02 | 0,1753 | 5,38 s |

No se han publicado resultados de benchmarks estándar de la comunidad (FID, CLIP score u otros) en la información disponible; las métricas anteriores son métricas de similitud respecto a FP16.

## Requisitos de hardware

- VRAM estimada: los checkpoints ocupan entre 2,18 GB (INT4) y 2,31 GB (INT8) en disco; la inferencia completa con UNet + text encoder + VAE en FP16 y activaciones requiere) aproximadamente entre 6 y 10 GB de VRAM según resolución y batch (no se detalla en la información disponible).
- GPU recomendadas por nivel según el autor: INT8 corre en RTX 5070 de 12 GB a 3,72 s/imagen; INT6 y INT4 en la misma GPU a 5,76 s y 5,38 s respectivamente. No se aportan datos para A100, H100 u otras GPU profesionales.
- Cabe en consumer GPU: sí, la serie RTX 40/50 con al menos 8-12 GB; el autor valida en RTX 5070 12 GB.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels `comfy-kitchen` y GPU CUDA (requisito explícito); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión de este formato).
- Latencia: 3,72 s/imagen (INT8), 5,76 s (INT6) y 5,38 s (INT4) a 768 px, 30 pasos, scheduler `euler`/`normal` en RTX 5070 12 GB. No se reporta throughput en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolución nativa | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-2.1-768-ConvRot (este) | No disponible; 2,18-2,31 GB en disco | 768×768 | Safetensors single-file (INT8/INT6/INT4) | CreativeML Open RAIL++-M | Hugging Face, ComfyUI |
| `sd2-community/stable-diffusion-2-1` | No disponible; ~2,61 GB FP16 | 768×768 | Safetensors (FP16) | CreativeML Open RAIL++-M | Hugging Face |
| SD 2.1 768 FP32 upstream | No disponible; ~5,21 GB FP32 | 768×768 | Safetensors (FP32) | CreativeML Open RAIL++-M | Hugging Face |
| SD-2.1-512-ConvRot (mismo autor) | No disponible | 512×512 (v-prediction, ε-prediction según variante) | Safetensors single-file cuantizado | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de comparativa con otros esquemas de cuantización (por ejemplo, otros modelos cuantizados de SD 2.1) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 degrada apreciablemente la calidad: SSIM medio 0,7252 y LPIPS 0,1753 frente a 0,8824 y 0,0593 en INT8, lo que puede ser insuficiente para producción.
- El modelo base SD 2.1 presenta los sesgos conocidos de los modelos de difusión entrenados con datos web, con riesgo de reproducir estereotipos y sesgos demográficos.
- Riesgo de alucinación visual: prompts ambiguos pueden generar detalles no solicitados; no hay mecanismo de grounding.
- El prompt está optimizado para inglés por el tokenizador de OpenCLIP; el rendimiento en otros idiomas no está garantizado ni documentado.
- Requiere ComfyUI >= v0.45.0 y GPU CUDA con kernels `comfy-kitchen`; no se garantiza funcionamiento en otras plataformas o pipelines.
- La licencia CreativeML Open RAIL++-M impone restricciones de uso basadas en el uso (Section III, Paragraph 5 y Attachment A), y cualquier redistribución debe incluir `LICENSE.md` y `NOTICE`.
- No se detallan requisitos exactos de VRAM ni objetivos de calidad cuantitativos para producción; las métricas provienen de 10 casos de evaluación del autor, no de un benchmark estándar.
- El repositorio tiene 284 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Modelo base (comunidad): https://huggingface.co/sd2-community/stable-diffusion-2-1
- Modelos relacionados del mismo autor:
  - https://huggingface.co/SUSSYEATING/SD-2.0-Base-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-2.0-768-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-2.1-Base-ConvRot
  - https://huggingface.co/SUSSYEATING/SD-2.1-768-ConvRot
- Archivos de metricas y comparativas citados en la model card: `./metrics/sd_v2_1_768_int8.json`, `./metrics/sd_v2_1_768_int6.json`, `./metrics/sd_v2_1_768_int4.json`, `./comparisons/` y `./workflows/` (incluidos en el repositorio)
- Licencia: `./LICENSE.md` y `./NOTICE` dentro del repositorio
