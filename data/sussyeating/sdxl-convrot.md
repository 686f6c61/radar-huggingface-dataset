# SUSSYEATING/SDXL-ConvRot

## Resumen

SDXL-ConvRot es una familia de checkpoints de un solo archivo del modelo de difusion Stable Diffusion XL Base 1.0, cuantizados por el usuario SUSSYEATING mediante la tecnica ConvRot. El modelo original, desarrollado por Stability AI, es un modelo text-to-image de arquitectura UNet con dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG) que genera imagenes de hasta 1024x1024 pixeles. Esta version cuantizada reduce el peso del checkpoint desde 6,94 GB en FP16 hasta 3,77 GB en la variante INT4, manteniendo las capas Conv2d, los text encoders CLIP y el VAE en FP16.

La relevancia de esta publicacion radica en que los checkpoints se cargan directamente en ComfyUI mediante el nodo nativo `Load Checkpoint` (a partir de ComfyUI v0.45.0) usando los kernels `comfy-kitchen`, sin necesidad de nodos adicionales ni de un servidor de inferencia especializado. Esto facilita el despliegue de SDXL en GPUs con VRAM limitada, a costa de un incremento en el tiempo de generacion por imagen (de 2,92 s en FP16 a entre 4,76 s y 5,40 s segun el nivel de cuantizacion, medido en una RTX PRO 6000 Blackwell).

Se ofrecen tres niveles de cuantizacion: INT8 (4,72 GB), INT6 con formato `w6a8_int8` (4,31 GB) e INT4 con formato `asym_w4a8_int8` (3,77 GB). El autor publica tambien derivados equivalentes para SDXL Refiner 1.0 y SDXL Lightning, lo que permite construir pipelines completos con la misma tecnica de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet (difusion) con doble text encoder CLIP ViT-L + OpenCLIP ViT-bigG y VAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje; el texto de prompt se trunca a 77 tokens por encoder) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (el prompt admite texto libre; el modelo base se entreno principalmente con prompts en ingles) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file, `diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo base SDXL Base 1.0 es un modelo de difusion latente con una UNet de gran tamano, dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG) y un VAE. Genera imagenes a 1024x1024 pixeles y emplea un segundo modelo opcional (Refiner) para el refinado de detalle. La informacion disponible no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo original, mas alla de lo publicado por Stability AI en su model card.

La innovacion de esta publicacion es la cuantizacion ConvRot, que aplica rotaciones a las activaciones y pesos antes de cuantizar para reducir el error de redondeo. Segun las metricas del autor, INT8 ConvRot alcanza una similitud coseno media de 0,99459 y un PSNR medio de 33,28 dB frente al FP16, superando incluso a la referencia BF16 (coseno 0,99186, PSNR 32,20 dB). INT6 mantiene coseno 0,99381 y PSNR 32,19 dB, mientras que INT4 baja a coseno 0,97411 y PSNR 26,18 dB. Las capas lineales pequenas de la UNet cuyas dimensiones no soportan los kernels `w6a8`/`w4a8` permanecen en INT8.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 pixeles a partir de prompts en lenguaje natural.
- Control fino del proceso de muestreo (pasos, sampler, scheduler, CFG) desde ComfyUI.
- Integracion con el ecosistema ComfyUI: carga mediante el nodo nativo `Load Checkpoint` sin nodos extra.
- Compatibilidad con el pipeline SDXL completo, incluido el Refiner (via el repositorio hermano SDXL-Refiner-1.0-ConvRot).
- Compatibilidad con destilados de pocos pasos como SDXL Lightning (repositorio hermano SDXL-Lightning-ConvRot).
- Ejecucion en GPU CUDA con kernels `comfy-kitchen`; no se documenta soporte para CPU ni para otros backends.
- No dispone de tool calling, capacidades de agente, vision de entrada ni modo de razonamiento; es exclusivamente generativo de imagen.

## Casos de uso

- Generacion de ilustraciones para prototipado rapido: con el checkpoint INT8 se obtienen imagenes de calidad casi identica al FP16 (coseno 0,99459) en 4,76 s por imagen, adecuado para iterar sobre conceptos visuales en un equipo de diseno.
- Despliegue en GPUs de consumo con VRAM ajustada: el archivo INT4 de 3,77 GB permite cargar SDXL en tarjetas donde el checkpoint FP16 de 6,94 GB no cabe junto con el resto del pipeline, a cambio de una perdida de fidelidad medible (PSNR 26,18 dB).
- Generacion de assets para videojuegos y entornos 3D: el modelo produce variaciones controladas mediante prompt y semilla, util para crear texturas, iconos y conceptos de personajes en lotes.
- Creacion de contenido para marketing y redes sociales: el pipeline SDXL con Refiner permite generar imagenes finales de alta resolucion con detalle refinado, y la version cuantizada reduce el coste de almacenamiento de checkpoints en produccion.
- Investigacion sobre cuantizacion de modelos de difusion: los informes de metricas publicados (`metrics/sdxl_base_int8.json`, `int6`, `int4`) permiten reproducir y comparar el impacto de ConvRot frente a otras tecnicas de cuantizacion post-entrenamiento.
- Educacion y demostraciones en local: al cargarse con el nodo estandar de ComfyUI, sirve para ensenar pipelines de difusion sin depender de infraestructura en la nube.
- Generacion por lotes en entornos con almacenamiento limitado: los tres checkpoints ocupan entre un 32 % y un 46 % menos que el FP16, lo que reduce el coste de almacenar varias versiones del modelo en un registro de artefactos.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas en una RTX PRO 6000 Blackwell de 96 GB con 8 prompts a 1024x1024, comparadas contra el checkpoint FP16 sin cuantizar (`sd_xl_base_1.0.safetensors`):

| Nivel | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | Tiempo por imagen (warm) |
|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | 2,92 s |
| BF16 (referencia) | 0,99186 / 0,96847 | 0,94269 / 0,85051 | 32,20 / 26,31 dB | 2,90 s |
| INT8 ConvRot | 0,99459 / 0,98156 | 0,95612 / 0,89355 | 33,28 / 27,24 dB | 4,76 s |
| INT6 ConvRot | 0,99381 / 0,98645 | 0,95011 / 0,91579 | 32,19 / 28,54 dB | 5,32 s |
| INT4 ConvRot | 0,97411 / 0,96053 | 0,87257 / 0,82174 | 26,18 / 22,86 dB | 5,40 s |

No se han publicado resultados en benchmarks estandar de generacion de imagen (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint mas ligero ocupa 3,77 GB en disco (INT4); a ello hay que sumar el VAE y los text encoders en FP16 y la memoria de activaciones durante el muestreo, por lo que se recomienda un minimo practico de 8 GB de VRAM para INT4 y 10-12 GB para INT8.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en las mediciones del autor), A100, H100 y RTX 4090 para los tres niveles; RTX 3090, RTX 4080 y RTX 4070 Ti para INT8 e INT4.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para INT4 y 10-12 GB para INT8, siempre que el resto del pipeline quepa en memoria.
- Requisito de software: ComfyUI >= v0.45.0 con GPU CUDA y kernels `comfy-kitchen`; no se documenta soporte para CPU, ROCm ni Metal.
- Opciones de despliegue: ComfyUI mediante el nodo nativo `Load Checkpoint`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput: 4,76 s (INT8), 5,32 s (INT6) y 5,40 s (INT4) por imagen a 1024x1024 y 50 pasos en RTX PRO 6000 Blackwell, frente a 2,92 s del FP16. El throughput escala de forma aproximadamente lineal con el numero de pasos y el tamano del lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-ConvRot (este) | no disponible | 1024x1024 | INT8, INT6, INT4 | Open RAIL++-M | Hugging Face, ComfyUI nativo |
| stabilityai/stable-diffusion-xl-base-1.0 | no disponible | 1024x1024 | FP16 / BF16 | Open RAIL++-M | Hugging Face, diffusers, ComfyUI |
| SUSSYEATING/SDXL-Refiner-1.0-ConvRot | no disponible | 1024x1024 | INT8, INT6, INT4 | Open RAIL++-M | Hugging Face, ComfyUI |
| SUSSYEATING/SDXL-Lightning-ConvRot | no disponible | 1024x1024 | INT8, INT6, INT4 | Open RAIL++-M | Hugging Face, ComfyUI |

No se dispone de datos de benchmarks comparativos frente a otros modelos de difusion (SD 1.5, SD 3, Flux) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce una perdida de fidelidad notable: SSIM medio de 0,87257 y PSNR medio de 26,18 dB, con minimos de 0,82174 y 22,86 dB respectivamente; no es recomendable para produccion donde la fidelidad visual sea critica.
- El tiempo de generacion por imagen aumenta entre un 63 % y un 85 % respecto al FP16 (de 2,92 s a 4,76-5,40 s), lo que reduce el throughput en escenarios de generacion masiva.
- Requiere ComfyUI >= v0.45.0 y una GPU CUDA con kernels `comfy-kitchen`; no funciona con versiones anteriores ni con backends alternativos.
- El modelo base SDXL tiene sesgos conocidos en la representacion de personas, culturas y profesiones, heredados de sus datos de entrenamiento; la cuantizacion no corrige estos sesgos.
- Riesgo de alucinacion visual: el modelo puede generar anatomias incorrectas, texto ilegible y detalles incoherentes, especialmente en composiciones complejas.
- El prompt se trunca a 77 tokens por encoder; prompts largos pierden informacion.
- La licencia Open RAIL++-M impone restricciones de uso basadas en casos (Use-Based Restrictions de la Seccion III y el Anexo A) y obliga a propagar `LICENSE.md` y `NOTICE` en cualquier redistribucion, incluidos los derivados.
- El autor no publica informacion sobre el dataset de calibracion usado para la cuantizacion ni sobre el impacto en dominios especificos (retratos, texto en imagen, escenas complejas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Repositorio hermano SDXL Refiner ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Repositorio hermano SDXL Lightning ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Licencia CreativeML Open RAIL++-M: https://huggingface.co/SUSSYEATING/SDXL-ConvRot/blob/main/LICENSE.md
- Atribuciones y detalles de modificacion: https://huggingface.co/SUSSYEATING/SDXL-ConvRot/blob/main/NOTICE
