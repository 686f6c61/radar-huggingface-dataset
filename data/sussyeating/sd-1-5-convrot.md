# SUSSYEATING/SD-1.5-ConvRot

## Resumen

SD-1.5-ConvRot es una coleccion de checkpoints cuantizados de Stable Diffusion 1.5 en un unico archivo safetensors, publicados por el usuario SUSSYEATING, que aplican una tecnica de cuantizacion denominada ConvRot sobre los pesos del modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5`. Se ofrecen tres niveles de precision: INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), todos con capas Conv2d, el codificador de texto CLIP y el VAE mantenidos en FP16.

El objetivo es reducir el peso en disco y la huella de memoria del modelo clasico de generacion texto-a-imagen sin depender de nodos adicionales: los archivos se cargan directamente con el nodo `Load Checkpoint` nativo de ComfyUI (version v0.45.0 o superior) mediante los kernels de `comfy-kitchen`. La reduccion de tamano va del 12,5% (INT8, 1,87 GB) al 18,0% (INT4, 1,75 GB) respecto al FP16 de 2,13 GB.

Es relevante porque permite ejecutar SD 1.5 con menos VRAM y disco en GPUs de consumo manteniendo, segun las metricas del autor, una alta fidelidad perceptual en INT8 y una degradacion controlada en INT6 e INT4. El modelo conserva la licencia CreativeML Open RAIL-M del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion model (UNet + CLIP text encoder + VAE), cuantizacion ConvRot sobre SD 1.5 |
| Parametros totales | No disponible (modelo base SD 1.5, aproximadamente 860M en UNet; cifra exacta no indicada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto-a-imagen; sin ventana de contexto textual) |
| Tipos de cuantizacion | INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`), INT4 (`asym_w4a8_int8`) |
| Idiomas soportados | No disponible (el prompt se procesa via CLIP, principalmente ingles) |
| Licencia | CreativeML Open RAIL-M |
| Formato de pesos | Safetensors (single-file, `diffusion-single-file`) |

## Arquitectura y entrenamiento

El modelo es una derivacion cuantizada de Stable Diffusion 1.5, un modelo de difusion latente compuesto por un UNet, un codificador de texto CLIP y un VAE. La innovacion principal es la cuantizacion ConvRot aplicada a los pesos del UNet, con las capas Conv2d, el codificador CLIP y el VAE preservados en FP16 para limitar la perdida de calidad. Cada tier empaquetado es de un unico ancho de bits, sin capas de respaldo INT8 mezcladas.

No se proporciona informacion sobre el proceso de entrenamiento (el modelo base SD 1.5 fue entrenado sobre un dataset de imagenes con prompts, pero la model card no detalla tokens, composicion del dataset ni tecnicas de ajuste como RLHF/DPO, que no aplican a este tipo de modelo). Tampoco se detalla el algoritmo interno de ConvRot mas alla de los identificadores de cuantizacion (`int8_tensorwise`, `w6a8_int8`, `asym_w4a8_int8`).

## Capacidades

- Generacion de imagenes texto-a-imagen (T2I) a resoluciones cuadradas y no cuadradas (512x512, 768x512, 512x768).
- Generacion imagen-a-imagen (I2I), segun las pruebas del autor (incluye 2 casos de I2I fotografico).
- Carga directa en ComfyUI mediante el nodo `Load Checkpoint` nativo (v0.45.0+) con kernels `comfy-kitchen`.
- Compatibilidad con el ecosistema Stable Diffusion 1.5 (checkpoints, LoRAs, prompts y workflows existentes).
- Ejecucion en GPU CUDA; requiere GPU CUDA con `comfy-kitchen`.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no aplica a un modelo de difusion).

## Casos de uso

- Generacion de ilustraciones y arte conceptual en local: el checkpoint INT8 (1,87 GB) permite producir imagenes 512x512 en GPUs de consumo con una fidelidad casi identica al FP16 (coseno medio 0,99677), adecuado para artistas que trabajan sin conexion.
- Prototipado rapido de workflows en ComfyUI: al cargar con el nodo nativo `Load Checkpoint`, se integra en pipelines existentes de SD 1.5 sin nodos extra, lo que acelera la iteracion de prompts y estilos.
- Despliegue en equipos con VRAM limitada: el tier INT4 (1,75 GB) reduce la huella de memoria y disco, util en portatiles o GPUs de gama media que no pueden cargar el FP16 completo.
- Generacion de variaciones imagen-a-imagen: los casos I2I evaluados por el autor demuestran que el modelo mantiene coherencia estructural (SSIM, LPIPS) para tareas de img2img, como retoque o reinterpretacion de fotos.
- Creacion de bancos de imagenes para investigacion: la reduccion de tamano facilita almacenar y distribuir checkpoints en entornos de investigacion con cuotas de disco.
- Produccion de contenido para redes o mockups: con resoluciones no cuadradas (768x512, 512x768) el modelo cubre formatos panoramicos y verticales sin recortes.
- Evaluacion comparativa de cuantizacion: los informes de metricas incluidos (coseno, SSIM, PSNR, LPIPS) sirven como referencia para estudiar el impacto de INT8/INT6/INT4 en modelos de difusion.

## Benchmarks y rendimiento

Metricas del autor medidas en una RTX 5070 de 12 GB sobre 10 casos (6 T2I cuadrados, 2 T2I no cuadrados, 2 I2I fotograficos), comparadas con FP16 sin cuantizar (`v1-5-pruned-emaonly`):

| Tier | Coseno medio / minimo | SSIM medio / minimo | PSNR medio / minimo | LPIPS medio | Tiempo en caliente por imagen |
|---|---|---|---|---|---|
| FP16 (referencia) | ref | ref | ref | ref | 1,71 s |
| BF16 (referencia) | 0,99203 / 0,94569 | 0,90432 / 0,73946 | 27,85 / 19,32 dB | 0,0629 | 1,70 s |
| INT8 ConvRot | 0,99677 / 0,98331 | 0,94144 / 0,84314 | 29,89 / 20,69 dB | 0,0323 | 1,68 s |
| INT6 ConvRot | 0,99448 / 0,98438 | 0,87074 / 0,64944 | 25,11 / 16,02 dB | 0,0738 | 2,80 s |
| INT4 ConvRot | 0,98090 / 0,94559 | 0,74307 / 0,55958 | 20,16 / 15,43 dB | 0,1557 | 2,62 s |

No se han publicado resultados de benchmarks estandar (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor evalua en una RTX 5070 de 12 GB. Los checkpoints ocupan entre 1,75 GB (INT4) y 1,87 GB (INT8) en disco, por lo que la VRAM necesaria es sustancialmente menor que el FP16 de 2,13 GB.
- GPU recomendadas: cualquier GPU CUDA compatible con `comfy-kitchen`; el autor usa una RTX 5070 de 12 GB.
- Cabe en GPU de consumo: si, segun el caso de prueba en RTX 5070; no se especifican minimos exactos para GPUs inferiores.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo `Load Checkpoint` nativo y kernels `comfy-kitchen`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: 1,68 s/imagen (INT8), 2,80 s/imagen (INT6) y 2,62 s/imagen (INT4) en caliente sobre RTX 5070, frente a 1,71 s/imagen del FP16.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-1.5-ConvRot INT8 | 1,87 GB (checkpoint) | No aplica | Coseno 0,99677 vs FP16 | CreativeML Open RAIL-M | Hugging Face (108 descargas) |
| Stable Diffusion 1.5 FP16 (base) | 2,13 GB | No aplica | Referencia | CreativeML Open RAIL-M | Hugging Face |
| SD-1.4-ConvRot | No disponible | No aplica | No disponible | CreativeML Open RAIL-M | Hugging Face (repo hermano) |
| SD-1.3-ConvRot | No disponible | No aplica | No disponible | CreativeML Open RAIL-M | Hugging Face (repo hermano) |

## Limitaciones y advertencias

- La cuantizacion INT6 e INT4 degrada la calidad perceptual de forma apreciable: LPIPS medio sube a 0,0738 (INT6) y 0,1557 (INT4) frente a 0,0323 en INT8, y SSIM minimo cae a 0,55958 en INT4.
- El modelo hereda los sesgos y riesgos de alucinacion visual del SD 1.5 original; no se documentan mitigaciones adicionales.
- El soporte de idiomas no esta documentado; CLIP de SD 1.5 esta orientado principalmente a ingles, por lo que prompts en otros idiomas pueden rendir peor.
- Licencia CreativeML Open RAIL-M: impone restricciones de uso basadas en el uso (Use-Based Restrictions) y obliga a propagar `LICENSE.md` y `NOTICE` en cualquier redistribucion.
- Requiere ComfyUI >= v0.45.0 y una GPU CUDA con `comfy-kitchen`; no funciona en entornos sin esos kernels ni en CPU segun la informacion disponible.
- El repositorio tiene muy poca traccion (108 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validacion independiente de las metricas del autor.
- No se proporcionan datos sobre parametros totales exactos ni sobre el algoritmo ConvRot mas alla de los identificadores de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorios hermanos: https://huggingface.co/SUSSYEATING/SD-1.4-ConvRot , https://huggingface.co/SUSSYEATING/SD-1.3-ConvRot , https://huggingface.co/SUSSYEATING/SD-1.2-ConvRot , https://huggingface.co/SUSSYEATING/SD-1.1-ConvRot
- Licencia: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/LICENSE.md
- Aviso de atribucion: https://huggingface.co/SUSSYEATING/SD-1.5-ConvRot/blob/main/NOTICE
