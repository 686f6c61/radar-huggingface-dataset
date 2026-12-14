# SUSSYEATING/SDXL-Base-1.0-ConvRot

## Resumen

SDXL Base 1.0 ConvRot es una familia de checkpoints cuantizados del modelo de difusion Stable Diffusion XL Base 1.0 de Stability AI, publicada por el usuario SUSSYEATING en Hugging Face. El modelo original es un modelo texto-a-imagen de tipo latent diffusion con arquitectura UNet de doble rama (text encoder dual con CLIP ViT-L y OpenCLIP ViT-bigG), disenado para generar imagenes de 1024x1024 pixeles. Esta publicacion no entrena un modelo nuevo, sino que aplica una tecnica de cuantizacion denominada ConvRot para reducir el peso de los pesos del UNet manteniendo los text encoders y el VAE en FP16.

La relevancia de esta ficha radica en que ofrece tres niveles de compresion (INT8, INT6 e INT4) empaquetados como archivos safetensors de un solo fichero (single-file) compatibles con ComfyUI nativo a partir de la version v0.45.0, sin necesidad de nodos adicionales. Esto permite ejecutar SDXL en GPUs con menos VRAM que la requerida por el checkpoint FP16 original (6,94 GB), manteniendo una calidad visual cercana al original segun las metricas reportadas por el autor.

El repositorio tiene 12,8 GB de tamano total (incluye los tres checkpoints y material de comparacion), 396 descargas y 0 likes en el momento de la consulta. La licencia es CreativeML Open RAIL++-M, la misma del modelo base, con las restricciones de uso que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent diffusion, UNet de doble rama con text encoders CLIP ViT-L + OpenCLIP ViT-bigG (base: Stable Diffusion XL Base 1.0); UNet cuantizado con ConvRot, text encoders y VAE en FP16 |
| Parametros totales | No disponible (el modelo base SDXL Base 1.0 tiene aproximadamente 3.500 millones de parametros en el UNet, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; la longitud de prompt efectiva depende del tokenizador CLIP, 77 tokens por encoder, no confirmado en la informacion) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | No disponible (el prompt se procesa via CLIP, predominantemente ingles; no se especifica en la model card) |
| Licencia | CreativeML Open RAIL++-M |
| Formato de pesos | safetensors (single-file, `diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `stabilityai/stable-diffusion-xl-base-1.0`, que emplea una arquitectura de difusion latente con un UNet compuesto por bloques residuales y de atencion cruzada, dos text encoders (CLIP ViT-L/14 y OpenCLIP ViT-bigG/14) y un VAE para codificar y decodificar imagenes en el espacio latente. SDXL Base 1.0 opera a 1024x1024 pixeles y fue entrenado por Stability AI con un dataset multimillonario de pares imagen-texto, aunque los detalles exactos del entrenamiento original no se recogen en la model card proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion ConvRot aplicada al UNet: los pesos de las capas lineales del UNet se comprimen a INT8, INT6 o INT4 segun el tier, mientras que las capas Conv2d, los text encoders CLIP y el VAE se mantienen en FP16. Las capas lineales pequenas del UNet cuyas dimensiones no son compatibles con los kernels `w6a8`/`w4a8` permanecen en INT8. Los checkpoints se cargan directamente mediante el nodo `Load Checkpoint` de ComfyUI (>= v0.45.0) usando kernels nativos `comfy-kitchen` sobre GPU CUDA. No se menciona en la informacion disponible ningun proceso de RLHF, DPO ni fine-tuning adicional sobre el modelo base; se trata exclusivamente de una transformacion de pesos.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024x1024 pixeles, heredadas del modelo base SDXL Base 1.0.
- Tres niveles de compresion seleccionables segun el equilibrio calidad/VRAM deseado (INT8, INT6, INT4).
- Carga nativa en ComfyUI mediante el nodo `Load Checkpoint` estandar, sin nodos personalizados.
- Compatibilidad con el ecosistema de ComfyUI: LoRAs, ControlNet y otros nodos que operen sobre checkpoints SDXL single-file (la compatibilidad exacta con LoRAs no se detalla en la model card).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de difusion, no un modelo de lenguaje.
- No se documentan capacidades multilingues especificas; el prompt se procesa con los text encoders CLIP del modelo base.

## Casos de uso

- Generacion de imagenes en GPUs de gama media: el checkpoint INT4 (3,77 GB) permite ejecutar SDXL en tarjetas con 6-8 GB de VRAM donde el FP16 original (6,94 GB) no cabria junto con el VAE y los text encoders.
- Prototipado rapido en ComfyUI: al cargarse con el nodo estandar `Load Checkpoint`, se integra en flujos de trabajo existentes sin reconfigurar nodos ni instalar extensiones.
- Despliegue en entornos con VRAM limitada o multiples instancias por GPU: el tier INT8 (4,72 GB) reduce el uso de memoria un 32% respecto a FP16, permitiendo co-ubicar el modelo con otros procesos.
- Iteracion de prompts y semillas en produccion de arte conceptual: el tier INT6 (4,31 GB) ofrece un compromiso entre fidelidad (SSIM medio 0,95011) y ahorro de memoria (-37,8%).
- Evaluacion comparativa de tecnicas de cuantizacion: los informes de metricas incluidos (`metrics/sdxl_base_int*.json`) permiten reproducir la comparacion coseno/SSIM/PSNR frente al baseline FP16.
- Generacion de imagenes de referencia para pipelines de difusion con Refiner o Lightning: el autor publica repositorios hermanos (`SDXL-Refiner-1.0-ConvRot` y `SDXL-Lightning-ConvRot`) con la misma tecnica, lo que facilita montar un pipeline completo cuantizado.
- Pruebas de calidad visual en investigacion: las imagenes de comparacion incluidas (50 pasos, sampler `normal`, 1024x1024) sirven como referencia para estudios de degradacion por cuantizacion.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre RTX PRO 6000 Blackwell 96 GB, 8 prompts x 1024x1024, comparadas contra el checkpoint FP16 sin cuantizar (`sd_xl_base_1.0.safetensors`):

| Tier | Cosine media / min | SSIM media / min | PSNR media / min | Tiempo caliente por imagen |
|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | 2,92 s |
| BF16 referencia | 0,99186 / 0,96847 | 0,94269 / 0,85051 | 32,20 / 26,31 dB | 2,90 s |
| INT8 ConvRot | 0,99459 / 0,98156 | 0,95612 / 0,89355 | 33,28 / 27,24 dB | 4,76 s |
| INT6 ConvRot | 0,99381 / 0,98645 | 0,95011 / 0,91579 | 32,19 / 28,54 dB | 5,32 s |
| INT4 ConvRot | 0,97411 / 0,96053 | 0,87257 / 0,82174 | 26,18 / 22,86 dB | 5,40 s |

No se han publicado resultados de benchmarks estandar de generacion de imagenes (FID, CLIP score) en la informacion disponible. Los tiempos indicados corresponden a hardware de gama profesional (RTX PRO 6000 Blackwell) y no son extrapolables directamente a GPUs de consumo.

## Requisitos de hardware

- VRAM estimada: el tier INT4 (3,77 GB de pesos) es el mas ligero; el INT6 (4,31 GB) y el INT8 (4,72 GB) requieren algo mas. A estos pesos hay que sumar el VAE y los text encoders en FP16, por lo que la VRAM total de inferencia es superior al tamano del fichero.
- GPU recomendadas: el autor reporta mediciones en RTX PRO 6000 Blackwell de 96 GB. Para GPUs de consumo, el tier INT4 es el candidato para tarjetas de 8 GB; el INT8 e INT6 encajan mejor en tarjetas de 12 GB o mas.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4070/4080/4090, aunque el autor no publica pruebas en estas tarjetas. No confirmado para GPUs de 6 GB.
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels `comfy-kitchen` y GPU CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput: 4,76 s/imagen (INT8), 5,32 s/imagen (INT6) y 5,40 s/imagen (INT4) en RTX PRO 6000 Blackwell a 50 pasos y 1024x1024, frente a 2,92 s del FP16. La cuantizacion reduce el uso de memoria pero incrementa el tiempo por imagen en este hardware.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL Base 1.0 ConvRot INT8 (este) | 4,72 GB (UNet cuantizado INT8, resto FP16) | No aplica | SSIM 0,95612 / PSNR 33,28 dB vs FP16 | Open RAIL++-M | Hugging Face, ComfyUI nativo |
| SDXL Base 1.0 ConvRot INT4 (este) | 3,77 GB | No aplica | SSIM 0,87257 / PSNR 26,18 dB vs FP16 | Open RAIL++-M | Hugging Face, ComfyUI nativo |
| stabilityai/stable-diffusion-xl-base-1.0 (FP16) | 6,94 GB | No aplica | Referencia | Open RAIL++-M | Hugging Face, diffusers, ComfyUI |
| SUSSYEATING/SDXL-Refiner-1.0-ConvRot | No disponible | No aplica | No disponible | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SDXL-Lightning-ConvRot | No disponible | No aplica | No disponible | Open RAIL++-M | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras tecnicas de cuantizacion de SDXL (por ejemplo, fp8 o GGUF) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion de calidad: el tier INT4 baja a SSIM medio 0,87257 y PSNR 26,18 dB, con minimos de 0,82174 y 22,86 dB, lo que puede producir artefactos visibles en algunas imagenes.
- El tier INT8, pese a reportar metricas medias ligeramente superiores al BF16 de referencia en coseno y SSIM, no garantiza mejor calidad real; las diferencias pueden deberse al ruido de medicion sobre 8 prompts.
- El tiempo de inferencia aumenta respecto a FP16 (de 2,92 s a 4,76-5,40 s por imagen en el hardware de prueba), por lo que la cuantizacion no acelera la generacion, solo reduce memoria.
- Requiere ComfyUI >= v0.45.0 y GPU CUDA con kernels `comfy-kitchen`; no se documenta soporte para otras plataformas (diffusers, A1111, macOS/MPS).
- La licencia CreativeML Open RAIL++-M impone restricciones de uso basadas en el anexo A del acuerdo: no se permite el uso para vigilancia masiva, discriminacion, generacion de contenido ilegal ni otras categorias restringidas, y debe propagarse la licencia y el aviso NOTICE en cualquier redistribucion.
- No se documentan sesgos especificos de esta cuantizacion, pero hereda los sesgos conocidos del modelo base SDXL en cuanto a representacion demografica y cultural.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar contenido incoherente, anatomia incorrecta o texto ilegible en las imagenes.
- El autor del repositorio es un usuario individual (SUSSYEATING), no Stability AI; la reproducibilidad de las metricas depende de los scripts y datos no incluidos en la model card.
- No hay informacion sobre el numero de pasos de calibracion de la cuantizacion ConvRot ni sobre el impacto en prompts fuera de la distribucion de evaluacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Repositorio hermano Refiner: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Repositorio hermano Lightning: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Licencia Open RAIL++-M (referencia en el repo): https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot/blob/main/LICENSE.md
- Aviso de atribuciones: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot/blob/main/NOTICE
- Metricas INT8: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot/blob/main/metrics/sdxl_base_int8.json
- Metricas INT6: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot/blob/main/metrics/sdxl_base_int6.json
- Metricas INT4: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot/blob/main/metrics/sdxl_base_int4.json
