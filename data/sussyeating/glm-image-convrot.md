# SUSSYEATING/GLM-Image-ConvRot

## Resumen

GLM-Image ConvRot es un conjunto de checkpoints cuantizados en un solo archivo del modelo zai-org/GLM-Image, una arquitectura hibrida que combina un VLM autorregresivo de 9B parametros con un decodificador de difusion DiT de 7B parametros. El modelo original genera imagenes a partir de texto y permite edicion de imagenes, transferencia de estilo y consistencia multi-sujeto. Esta version, publicada por el usuario SUSSYEATING, aplica cuantizacion ConvRot a las capas lineales de ambos componentes (DiT y VLM/ViT) para su ejecucion en ComfyUI mediante el paquete comfy-kitchen.

La relevancia de esta ficha radica en que ofrece tres niveles de cuantizacion (INT8, INT6 y INT4) que reducen el peso combinado de los checkpoints desde 34,08 GB en BF16 hasta 11,10 GB en INT4, manteniendo metricas de fidelidad de reconstruccion y coherencia del VLM medidas contra la linea base sin cuantizar. El modelo se distribuye bajo licencia MIT, soporta los idiomas chino e ingles y esta pensado para despliegue en GPUs de consumo y profesionales con 8 a 96 GB de VRAM mediante streaming dinamico de pesos en ComfyUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: VLM autorregresivo (9B) + decodificador de difusion DiT (7B) |
| Parametros totales | 16B (9B VLM + 7B DiT) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | zh, en |
| Licencia | MIT |
| Formato de pesos | safetensors (single-file, para ComfyUI y diffusers) |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-Image emplea una arquitectura hibrida compuesta por un VLM autorregresivo de 9B parametros que actua como prior de generacion y un decodificador de difusion DiT de 7B parametros que sintetiza la imagen final. La cuantizacion ConvRot se aplica a las capas lineales de ambos componentes, mientras que los embeddings, las cabezas de salida, el codificador de tipografia ByT5 y el VAE se mantienen sin cuantizar (aproximadamente 1,68 GB de archivos de soporte que se descargan de zai-org/GLM-Image en la primera ejecucion).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion ConvRot, que permite reducir el tamano de los pesos entre un 46,9 % (INT8) y un 67,4 % (INT4) respecto a BF16, con soporte de ejecucion en comfy-kitchen y streaming dinamico de pesos en ComfyUI.

## Capacidades

- Generacion de texto a imagen (text-to-image) a resoluciones como 1024x1024 y 1280x768.
- Edicion de imagen a imagen (image-to-image), incluyendo cambios de escena y condiciones de iluminacion.
- Transferencia de estilo entre imagenes (por ejemplo, ilustracion a tinta y acuarela).
- Preservacion de identidad de sujetos de referencia en escenas nuevas.
- Consistencia multi-imagen y multi-sujeto.
- Generacion de tipografia y carteles con texto integrado (gracias al codificador ByT5).
- Generacion de infografias densas con multiples elementos textuales.
- Soporte bilingue chino e ingles.
- Modo de generacion solo con el prior autorregresivo (VLM) sin decodificador DiT.
- Integracion con ComfyUI mediante nodos dedicados para cada modalidad.
- Uso independiente con diffusers y comfy-kitchen mediante el script `glm_image_convrot.py`.

## Casos de uso

- Generacion de ilustraciones para publicaciones: el modelo produce imagenes de 1024x1024 con 50 pasos de DiT y guidance_scale de 1,5, adecuado para portadas, banners y contenido editorial que requiera coherencia entre texto e imagen.
- Creacion de carteles con tipografia integrada: el codificador ByT5 permite renderizar texto legible dentro de la imagen, util para carteles publicitarios y promocionales en chino o ingles.
- Edicion de imagenes en flujos de produccion: la modalidad image-to-image permite transformar una fotografia existente (por ejemplo, una cabana en hora dorada a un paisaje invernal) sin regenerar la composicion desde cero.
- Transferencia de estilo automatizada: el nodo de multi-sujeto y transferencia de estilo permite aplicar un estilo artistico de referencia a imagenes nuevas, util en pipelines de diseno grafico.
- Preservacion de identidad en retratos: el modelo mantiene los rasgos de un sujeto de referencia al insertarlo en escenas nuevas, aplicable a marketing personalizado y prototipado de productos.
- Generacion de infografias tecnicas: la capacidad de renderizar texto denso y estructurado permite crear infografias con multiples etiquetas y datos, aunque con las limitaciones propias de la cuantizacion INT4.
- Despliegue en GPUs de consumo: las variantes INT4 (11,10 GB combinados) e INT6 (15,10 GB) permiten ejecutar el modelo en GPUs con 8 a 24 GB de VRAM mediante el streaming dinamico de pesos de ComfyUI, facilitando prototipado local sin acceso a clusters.
- Investigacion en cuantizacion de modelos de difusion: los checkpoints y las metricas publicadas (PSNR, SSIM, top-1 del VLM) sirven como referencia reproducible para evaluar tecnicas de cuantizacion en arquitecturas hibridas VLM+DiT.

## Benchmarks y rendimiento

Evaluacion realizada en RTX PRO 6000 Blackwell de 96 GB, a 1024x1024 y 50 pasos de DiT, comparada contra la linea base BF16 de zai-org/GLM-Image:

| Tier | VRAM pico | Tiempo DiT | PSNR DiT-only (cabin / poster / watch) | SSIM DiT-only | VLM top-1 / KL |
|---|---|---|---|---|---|
| BF16 Baseline | 40,56 GB | 22,05 s | referencia | 1,0000 | 100,0 % / 0,0000 |
| INT8 ConvRot | 24,60 GB | 17,70 s | 45,92 / 43,44 / 40,26 dB | 0,9981 / 0,9970 / 0,9968 | 92,40 % / 0,0902 |
| INT6 ConvRot | 21,98 GB | 18,41 s | 40,76 / 38,25 / 35,98 dB | 0,9967 / 0,9927 / 0,9934 | 91,55 % / 0,0941 |
| INT4 ConvRot | 18,54 GB | 17,74 s | 32,41 / 28,56 / 29,46 dB | 0,9836 / 0,9607 / 0,9761 | 89,85 % / 0,1017 |

Los datos muestran que INT8 conserva una fidelidad de reconstruccion muy alta (PSNR superior a 40 dB en los tres casos) con una reduccion de VRAM pico del 39,3 % respecto a BF16. INT6 mantiene PSNR entre 35,98 y 40,76 dB, mientras que INT4 cae a 28,56-32,41 dB, con una degradacion perceptible en fidelidad aunque el VLM conserva un 89,85 % de top-1.

## Requisitos de hardware

- VRAM estimada para inferencia (medida en RTX PRO 6000 Blackwell 96 GB, 1024x1024, 50 pasos): BF16 40,56 GB; INT8 24,60 GB; INT6 21,98 GB; INT4 18,54 GB.
- Tamano combinado de checkpoints en disco: INT8 18,10 GB; INT6 15,10 GB; INT4 11,10 GB (mas ~1,68 GB de archivos de soporte).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para las metricas publicadas; GPUs con 24 GB o mas (RTX 4090, RTX 3090, A5000) para INT8; GPUs con 16-24 GB para INT6; GPUs con 12-16 GB para INT4.
- ComfyUI soporta streaming dinamico de pesos en GPUs de 8 a 96 GB, por lo que las variantes cuantizadas pueden ejecutarse en GPUs de consumo con menos VRAM que el pico medido, a costa de mayor latencia por transferencia de pesos.
- Opciones de despliegue: ComfyUI (>= v0.45.0) con el paquete de nodos ComfyUI-GLM-Image y comfy-kitchen; uso independiente con diffusers + comfy-kitchen mediante `glm_image_convrot.py`.
- Requisito de GPU CUDA con comfy-kitchen instalado.
- Latencia y throughput: tiempo de DiT medido de 17,70 s (INT8), 18,41 s (INT6) y 17,74 s (INT4) frente a 22,05 s en BF16, a 1024x1024 y 50 pasos. No se dispone de datos de throughput para otras resoluciones o GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-Image ConvRot (esta ficha) | 16B (9B VLM + 7B DiT) | no disponible | PSNR 28,56-45,92 dB segun tier; VLM top-1 89,85-92,40 % | MIT | Hugging Face, ComfyUI, diffusers |
| zai-org/GLM-Image (BF16) | 16B (9B VLM + 7B DiT) | no disponible | Referencia BF16 (PSNR ref, SSIM 1,0000, top-1 100 %) | MIT | Hugging Face |
| Otros modelos texto-a-imagen de difusion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base sin cuantizar, ya que la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La ventaja de esta version es la reduccion de tamano (hasta un 67,4 % en INT4) con perdida controlada de fidelidad, y la desventaja es la degradacion de PSNR en INT4 y la dependencia de comfy-kitchen para la ejecucion.

## Limitaciones y advertencias

- La cuantizacion INT4 reduce el PSNR DiT-only a 28,56-32,41 dB, lo que puede producir artefactos visibles en detalles finos, tipografia pequena y texturas complejas.
- El VLM cuantizado pierde entre un 7,6 % (INT8) y un 10,15 % (INT4) de top-1 respecto a BF16, lo que puede afectar a la fidelidad del prompt en generaciones complejas.
- El modelo solo soporta chino e ingles; no hay soporte declarado para castellano ni otros idiomas.
- No se dispone de informacion sobre sesgos del modelo base ni sobre tasas de alucinacion en la generacion de texto dentro de imagenes.
- La licencia MIT permite uso comercial, pero el modelo base zai-org/GLM-Image debe verificarse por separado para confirmar compatibilidad de licencias en produccion.
- Requiere GPU CUDA y el paquete comfy-kitchen; no hay soporte declarado para CPU ni para GPUs sin CUDA.
- Los archivos de soporte (~1,68 GB) se descargan de zai-org/GLM-Image en la primera ejecucion, lo que requiere conectividad y espacio adicional en disco.
- El streaming dinamico de pesos en GPUs de 8-16 GB reduce la VRAM pico pero incrementa la latencia; no se han publicado metricas de latencia para esos escenarios.
- No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/GLM-Image-ConvRot
- Modelo base: https://huggingface.co/zai-org/GLM-Image
- Repositorio del paquete de nodos ComfyUI: incluido en el repo como `ComfyUI-GLM-Image/`
- Script de uso independiente: `glm_image_convrot.py` en el repo
- Metricas de evaluacion: carpeta `metrics/` del repo (`glm_bf16.json`, `glm_int8.json`, `glm_int6.json`, `glm_int4.json`)
- Comparativas visuales: carpeta `comparisons/` del repo
