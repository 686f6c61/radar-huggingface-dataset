# SUSSYEATING/Pony-Diffusion-V4-ConvRot

## Resumen

Pony Diffusion V4 ConvRot es un conjunto de checkpoints cuantizados en un solo archivo de **AstraliteHeart/pony-diffusion-v4**, un modelo de difusion text-to-image derivado de Stable Diffusion 1.5 y especializado en contenido antropomorfo y estilos de la comunidad pony. La cuantizacion, denominada ConvRot, comprime los pesos FP32 originales a INT8, INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`) manteniendo las capas Conv2d, el codificador de texto CLIP ViT-L/14 y el VAE en FP16.

El resultado son checkpoints de entre 1,75 GB y 1,87 GB (frente a los 2,13 GB en FP16 y 4,27 GB en FP32), cargables directamente en ComfyUI mediante el nodo nativo `Load Checkpoint` a partir de la version v0.45.0, sin nodos adicionales. Es relevante porque permite ejecutar el modelo base en GPUs de consumo con VRAM limitada (por ejemplo, una RTX 5070 de 12 GB) con perdidas de calidad controladas y medibles.

La ficha se centra en el paquete cuantizado publicado por SUSSYEATING; el modelo original subyacente es Pony Diffusion V4 de AstraliteHeart.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + CLIP ViT-L/14), derivada de Stable Diffusion 1.5 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; ventana de texto limitada por CLIP ViT-L/14) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (prompts en ingles segun uso habitual de SD 1.5) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

El modelo subyacente es Pony Diffusion V4, un fine-tuning de Stable Diffusion 1.5 con arquitectura de difusion latente estandar: un UNet que predice el ruido en el espacio latente, un VAE que codifica y decodifica imagenes, y un codificador de texto CLIP ViT-L/14. El paquete ConvRot no modifica la arquitectura, sino que cuantiza los pesos del UNet a precision reducida (INT8, INT6 o INT4) con una tecnica de rotacion de canales ("ConvRot") que busca preservar la calidad numerica tras la compresion. Las capas Conv2d, el codificador CLIP y el VAE permanecen en FP16.

No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO; el autor del paquete cuantizado no los incluye. La innovacion tecnica destacable es la cuantizacion ConvRot con kernels nativos `comfy-kitchen` integrados en ComfyUI, que permite cargar los checkpoints con el nodo estandar sin dependencias externas. Cada tier es estrictamente de un unico ancho de bits, sin capas de respaldo en INT8 mezcladas.

## Capacidades

- Generacion de imagenes text-to-image en resoluciones de 512x512, 768x768, 512x768 y 768x512.
- Soporte de etiquetas de calidad de Pony Diffusion V4 (`derpibooru_p_95`, `e621_p_95`, `gelbooru_p_95`) y etiquetas negativas (`derpibooru_p_low`).
- Funcionamiento con CLIP skip 2 (valor recomendado por defecto) y CLIP skip 1.
- Ejecucion nativa en ComfyUI mediante el nodo `Load Checkpoint` (ComfyUI >= v0.45.0) con kernels `comfy-kitchen`.
- Compatibilidad con flujos de image-to-image (I2I) segun los casos de evaluacion reportados.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni otras funciones propias de modelos de lenguaje.

## Casos de uso

- Generacion de ilustraciones para proyectos personales o de comunidad: el modelo produce imagenes a partir de prompts de texto en resoluciones de 512 y 768 px, adecuado para creadores que trabajan con estilos antropomorfos y de la comunidad pony.
- Despliegue en equipos con VRAM limitada: los checkpoints INT8, INT6 e INT4 ocupan entre 1,75 y 1,87 GB, lo que permite ejecutar el modelo en GPUs de consumo como una RTX 5070 de 12 GB, donde el autor reporta tiempos de 2,44 s/imagen en INT8.
- Integracion en flujos de ComfyUI existentes: al cargarse con el nodo `Load Checkpoint` estandar y requerir solo ComfyUI >= v0.45.0, se puede sustituir el checkpoint FP16 por una version cuantizada sin rehacer el grafo de nodos.
- Prototipado rapido de pipelines text-to-image: la reduccion de tamano del archivo (hasta un 59% respecto a FP32) acelera la descarga y la carga en memoria, util para iterar sobre prompts y parametros de muestreo.
- Evaluacion comparativa de cuantizacion: los informes de metricas incluidos (cosine, SSIM, PSNR, LPIPS) permiten a investigadores medir el impacto de la cuantizacion sobre la calidad de generacion en un modelo de difusion concreto.
- Generacion de variaciones con image-to-image: los casos de evaluacion incluyen I2I, por lo que el modelo puede usarse para transformar imagenes de referencia manteniendo el estilo del modelo base.

## Benchmarks y rendimiento

El autor publica metricas comparativas frente al modelo FP16 sin cuantizar (AstraliteHeart/pony-diffusion-v4) en 10 casos (512x512, 768x768, 512x768, 768x512, CLIP skip 2 y 1, I2I), medidas en una RTX 5070 de 12 GB:

| Tier | Cosine Mean / Min | SSIM Mean / Min | PSNR Mean / Min | LPIPS Mean / Max | Tiempo caliente/imagen |
|---|---|---|---|---|---|
| FP16 Baseline | ref | ref | ref | ref | 2,74 s |
| BF16 Reference | 0,98009 / 0,91175 | 0,88591 / 0,80291 | 27,93 / 21,05 dB | 0,0813 / 0,1455 | 2,89 s |
| INT8 ConvRot | 0,97677 / 0,88675 | 0,90821 / 0,80068 | 28,33 / 22,09 dB | 0,0677 / 0,1967 | 2,44 s |
| INT6 ConvRot | 0,98196 / 0,92442 | 0,86258 / 0,74224 | 25,41 / 18,80 dB | 0,1022 / 0,2300 | 3,79 s |
| INT4 ConvRot | 0,97468 / 0,92471 | 0,79915 / 0,68816 | 22,13 / 17,18 dB | 0,1629 / 0,2773 | 3,52 s |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas metricas de fidelidad frente al modelo original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los checkpoints pesan entre 1,75 GB (INT4) y 1,87 GB (INT8), y el autor los evalua en una GPU de 12 GB.
- GPU recomendadas: el autor reporta pruebas en una RTX 5070 de 12 GB; requiere una GPU CUDA por el uso de kernels `comfy-kitchen`.
- Caben en GPU de consumo: si, segun las pruebas del autor en una RTX 5070 de 12 GB.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo nativo `Load Checkpoint` y kernels `comfy-kitchen`; no se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusion).
- Latencia y throughput: el autor reporta tiempos de 2,44 s/imagen (INT8), 3,79 s/imagen (INT6) y 3,52 s/imagen (INT4), frente a 2,74 s/imagen del baseline FP16, en una RTX 5070 de 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pony Diffusion V4 ConvRot (este) | no disponible | no aplica | CreativeML Open RAIL-M | Hugging Face (checkpoints INT8/INT6/INT4) | Cuantizado, 1,75-1,87 GB |
| AstraliteHeart/pony-diffusion-v4 (FP16) | no disponible | no aplica | CreativeML Open RAIL-M | Hugging Face | Modelo base sin cuantizar, 2,13 GB en FP16 |
| Stable Diffusion 1.5 | no disponible | no aplica | CreativeML Open RAIL-M | Hugging Face | Arquitectura base de la que deriva Pony V4 |

No se dispone de datos de rendimiento comparativo con otros modelos cuantizados de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo esta especializado en contenido antropomorfo y de la comunidad pony, lo que puede introducir sesgos de dominio.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la generacion de imagenes puede no corresponder fielmente al prompt.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados; el uso tipico de SD 1.5 es con prompts en ingles.
- Restricciones de licencia: CreativeML Open RAIL-M impone restricciones de uso basadas en el anexo A de la licencia; toda redistribucion debe acompanar `LICENSE.md` y `NOTICE`.
- Caveat para produccion: requiere GPU CUDA y ComfyUI >= v0.45.0 con kernels `comfy-kitchen`; el INT4 muestra la mayor perdida de calidad (SSIM 0,79915, PSNR 22,13 dB) y el INT6 tiene el mayor tiempo por imagen (3,79 s), por lo que la eleccion de tier implica un compromiso calidad/velocidad/tamano.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de adopcion ni validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V4-ConvRot
- Modelo base: https://huggingface.co/AstraliteHeart/pony-diffusion-v4
- Licencia: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V4-ConvRot/blob/main/LICENSE.md
- NOTICE: https://huggingface.co/SUSSYEATING/Pony-Diffusion-V4-ConvRot/blob/main/NOTICE
