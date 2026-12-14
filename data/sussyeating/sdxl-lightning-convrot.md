# SUSSYEATING/SDXL-Lightning-ConvRot

## Resumen

SDXL-Lightning-ConvRot es un conjunto de checkpoints de SDXL-Lightning (variante de 4 pasos) cuantizados mediante la técnica ConvRot y empaquetados como archivos únicos para ComfyUI. Lo publica el usuario SUSSYEATING y deriva del modelo original ByteDance/SDXL-Lightning, un modelo de difusión texto-a-imagen basado en la arquitectura SDXL de Stability AI. El objetivo es reducir el peso del checkpoint manteniendo la fidelidad visual respecto al modelo FP16 de referencia, aprovechando los kernels nativos `comfy-kitchen` introducidos en ComfyUI.

El repositorio ofrece tres niveles de cuantización (INT8, INT6 y INT4) con tamaños de 4,72 GB, 4,31 GB y 3,77 GB respectivamente, frente a los 6,94 GB del FP16 original. Solo se cuantizan las capas lineales del UNet; las convoluciones, los codificadores de texto CLIP y el VAE permanecen en FP16. Esto permite cargar los checkpoints directamente con el nodo `Load Checkpoint` estándar de ComfyUI (versión 0.45.0 o superior) en una GPU CUDA.

La relevancia de esta ficha radica en que es una de las primeras publicaciones que aplica ConvRot a SDXL-Lightning para ComfyUI, con métricas de fidelidad publicadas (coseno, SSIM, PSNR) y comparativas visuales. Es útil para desarrolladores que necesitan ejecutar generación de imágenes en 4 pasos con menor huella de VRAM en GPUs de consumo, aceptando una degradación controlada según el nivel de cuantización elegido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (UNet + VAE + doble codificador CLIP), derivado de SDXL-Lightning |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (texto-a-imagen; el prompt se procesa con CLIP) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (archivo unico para ComfyUI) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SDXL: un UNet de difusión con atención cruzada sobre embeddings de texto, un VAE para codificar y decodificar latentes, y dos codificadores CLIP (uno de ellos OpenCLIP ViT-bigG). La variante Lightning de ByteDance está destilada para generar imágenes en 4 pasos en lugar de los 20-50 habituales, lo que reduce el coste de inferencia aproximadamente en un orden de magnitud. El checkpoint original se entrenó sobre el pipeline SDXL y se distribuye como archivo único FP16 de 6,94 GB.

La modificación introducida por SUSSYEATING es puramente de cuantización post-entrenamiento. ConvRot aplica rotaciones a las activaciones y pesos antes de la cuantización para reducir el error, y se materializa en tres formatos: INT8 tensor-wise, INT6 con pesos de 6 bits y activaciones de 8 bits, e INT4 asimétrico con pesos de 4 bits y activaciones de 8 bits. Las capas lineales pequeñas del UNet cuyas dimensiones no son compatibles con los kernels `w6a8`/`w4a8` se mantienen en INT8. No se ha realizado un reentrenamiento ni fine-tuning adicional; el modelo conserva el comportamiento del SDXL-Lightning de 4 pasos.

## Capacidades

- Generación de imágenes texto-a-imagen en 4 pasos de muestreo, con resolución nativa de 1024x1024 y compatibilidad con otras resoluciones SDXL.
- Carga directa en ComfyUI mediante el nodo `Load Checkpoint` estándar (requiere ComfyUI >= 0.45.0 y GPU CUDA con kernels `comfy-kitchen`).
- Tres niveles de cuantización seleccionables según el equilibrio deseado entre VRAM y fidelidad visual.
- Compatibilidad con el scheduler `sgm_uniform` empleado en las comparativas oficiales del autor.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de difusión, no un LLM.
- No dispone de modo thinking, visión, audio ni capacidades agénticas.
- Capacidades multilingües dependientes del codificador CLIP de SDXL; no se documentan idiomas específicos en la información disponible.

## Casos de uso

- Generación de imágenes en GPUs de consumo: el checkpoint INT4 (3,77 GB) permite ejecutar SDXL-Lightning en tarjetas con 8 GB de VRAM, donde el FP16 de 6,94 GB resulta ajustado o inviable junto con el VAE y los CLIP.
- Prototipado rápido en ComfyUI: al cargarse con el nodo estándar y generar en 4 pasos, sirve para iterar sobre prompts y flujos de trabajo sin necesidad de nodos personalizados ni instalaciones adicionales.
- Producción de imágenes por lotes con throughput alto: los 4 pasos de Lightning reducen el tiempo por imagen, y la cuantización INT8 mantiene una fidelidad cercana al FP16 (SSIM medio 0,956) para pipelines que priorizan volumen.
- Despliegue en servidores con múltiples instancias: el menor tamaño de los checkpoints INT6 e INT4 permite alojar varias copias del modelo en una sola GPU o repartirlas entre GPUs de gama media.
- Integración en flujos de trabajo existentes de SDXL: al mantener la estructura de archivo único y el espacio latente de SDXL, se puede sustituir el checkpoint FP16 por una versión cuantizada sin reescribir el grafo de ComfyUI.
- Evaluación comparativa de técnicas de cuantización: las métricas publicadas (coseno, SSIM, PSNR) y las comparativas visuales permiten medir el impacto de INT8/INT6/INT4 en tareas concretas antes de adoptar una cuantización en producción.
- Generación de imágenes en entornos con restricciones de memoria: el VAE y los CLIP en FP16 añaden un coste fijo, pero la reducción del UNet libera VRAM para otros componentes del pipeline (por ejemplo, upscalers o controlnets).

## Benchmarks y rendimiento

Métricas publicadas por el autor, medidas en una RTX PRO 6000 Blackwell de 96 GB con 8 prompts a 1024x1024 y comparadas contra el FP16 sin cuantizar (`sdxl_lightning_4step.safetensors`):

| Nivel | Coseno medio / mínimo | SSIM medio / mínimo | PSNR medio / mínimo | Tiempo por imagen (warm) |
|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | 0,15 s |
| BF16 (referencia) | 0,99348 / 0,97744 | 0,94868 / 0,90096 | 32,76 / 29,26 dB | 0,15 s |
| INT8 ConvRot | 0,99498 / 0,98800 | 0,95632 / 0,91929 | 33,38 / 27,99 dB | 0,39 s |
| INT6 ConvRot | 0,98989 / 0,95676 | 0,93520 / 0,84038 | 32,03 / 26,34 dB | 0,44 s |
| INT4 ConvRot | 0,96818 / 0,93316 | 0,85894 / 0,78216 | 25,44 / 22,99 dB | 0,43 s |

Observaciones: el INT8 iguala o supera ligeramente al BF16 en coseno y SSIM medios, probablemente por efecto de la rotación aplicada por ConvRot. El INT6 mantiene una degradación moderada, mientras que el INT4 muestra una caída clara de PSNR (25,44 dB frente a 32,76 dB del BF16) y de SSIM, lo que se traduce en artefactos visibles en las comparativas. El tiempo por imagen aumenta de 0,15 s a 0,39-0,44 s con la cuantización, un coste atribuible a las operaciones de de-cuantización de los kernels.

## Requisitos de hardware

- VRAM estimada: el UNet cuantizado ocupa entre 3,77 GB (INT4) y 4,72 GB (INT8); a ello hay que sumar el VAE y los dos CLIP en FP16, que en conjunto suponen varios GB adicionales. Como referencia, el checkpoint FP16 completo pesa 6,94 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en las mediciones del autor); cualquier GPU NVIDIA con soporte CUDA y drivers recientes para los kernels `comfy-kitchen`.
- GPU de consumo: el INT4 (3,77 GB) es la opción más viable para tarjetas de 8 GB; el INT8 (4,72 GB) requiere al menos 10-12 GB de VRAM considerando el resto del pipeline. No se documenta soporte para GPUs AMD o Apple Silicon.
- Opciones de despliegue: ComfyUI >= 0.45.0 con el nodo `Load Checkpoint` nativo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: 0,39 s por imagen en INT8, 0,44 s en INT6 y 0,43 s en INT4, medidos en una RTX PRO 6000 Blackwell a 1024x1024 con 4 pasos. En GPUs de consumo el tiempo será sustancialmente mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-Lightning-ConvRot INT8 | no disponible | no aplica | SSIM 0,956; PSNR 33,38 dB; 0,39 s/img | Open RAIL++-M | Hugging Face (este repo) |
| SDXL-Lightning FP16 (ByteDance) | no disponible | no aplica | Referencia; 0,15 s/img; 6,94 GB | Open RAIL++-M | Hugging Face |
| SDXL-Base-1.0-ConvRot (SUSSYEATING) | no disponible | no aplica | No disponible en la información proporcionada | Open RAIL++-M | Hugging Face (repo relacionado) |
| SDXL-Refiner-1.0-ConvRot (SUSSYEATING) | no disponible | no aplica | No disponible en la información proporcionada | Open RAIL++-M | Hugging Face (repo relacionado) |

No se dispone de datos de benchmarks de otras alternativas cuantizadas de SDXL en la información proporcionada, por lo que la comparativa se limita a las variantes del propio autor y al modelo base.

## Limitaciones y advertencias

- El INT4 presenta una degradación notable: PSNR medio de 25,44 dB frente a 32,76 dB del BF16 y SSIM mínimo de 0,782, con artefactos visibles en las comparativas publicadas. No es recomendable para producción que exija alta fidelidad.
- El INT6 pierde fidelidad de forma moderada (SSIM mínimo 0,840, PSNR mínimo 26,34 dB); aceptable para prototipado, pero conviene validar en el caso de uso concreto.
- La cuantización aumenta el tiempo por imagen de 0,15 s a 0,39-0,44 s en la GPU de referencia, por el coste de las operaciones de de-cuantización.
- Requiere ComfyUI >= 0.45.0, GPU CUDA y los kernels `comfy-kitchen`; no funciona en versiones anteriores ni en entornos sin CUDA.
- Las capas lineales pequeñas incompatibles con los kernels `w6a8`/`w4a8` permanecen en INT8, por lo que el ahorro real de memoria puede ser ligeramente inferior al teórico.
- Licencia Open RAIL++-M con restricciones de uso basadas en el anexo A: los usuarios deben cumplir las Use-Based Restrictions y redistribuir `LICENSE.md` y `NOTICE` con cualquier copia. El uso comercial está permitido sujeto a dichas restricciones.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo de difusión, el riesgo principal es la generación de contenido no deseado o sesgado según el prompt y los datos de entrenamiento de SDXL.
- No se especifican idiomas soportados; el comportamiento multilingüe depende del codificador CLIP de SDXL y no está validado en esta ficha.
- El repositorio tiene 0 likes y 336 descargas en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Modelo base: https://huggingface.co/ByteDance/SDXL-Lightning
- Repositorio relacionado SDXL-Base-1.0-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- Repositorio relacionado SDXL-Refiner-1.0-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Licencia (Open RAIL++-M): https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/LICENSE.md
- Aviso de atribución: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/NOTICE
- Métricas INT8: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/metrics/sdxl_lightning_int8.json
- Métricas INT6: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/metrics/sdxl_lightning_int6.json
- Métricas INT4: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot/blob/main/metrics/sdxl_lightning_int4.json
