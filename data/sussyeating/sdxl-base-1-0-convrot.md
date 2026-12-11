# SUSSYEATING/SDXL-Base-1.0-ConvRot

## Resumen

SDXL Base 1.0 ConvRot es una coleccion de tres checkpoints cuantizados del modelo de difusion text-to-image stabilityai/stable-diffusion-xl-base-1.0, publicados por el usuario SUSSYEATING. El objetivo es reducir el peso en disco y la huella de memoria del UNet de SDXL manteniendo la fidelidad visual respecto al modelo original en FP16. Se ofrecen tres niveles de precision: INT8 completo, INT6 (W6A8) e INT4 (W4A8), todos generados con el esquema de cuantizacion ConvRot y empaquetados como archivos unicos (single-file) para su carga directa en ComfyUI.

La relevancia practica esta en que los tres checkpoints se cargan con el nodo `Load Checkpoint` nativo de ComfyUI (version 0.45.0 o superior) usando los kernels CUDA de `comfy-kitchen`, sin necesidad de nodos adicionales ni desempaquetado manual. Las capas Conv2d, los text encoders (CLIP-L y OpenCLIP-G) y el VAE permanecen en FP16, de modo que solo se cuantizan las capas lineales del UNet.

El repositorio ocupa 12,8 GB en total e incluye los tres archivos safetensors, imagenes comparativas y ficheros JSON con las metricas de evaluacion. La licencia es CreativeML Open RAIL++-M, heredada del modelo base de Stability AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion (latent diffusion) con text encoders CLIP-L y OpenCLIP-G, base SDXL 1.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; sin ventana de contexto definida) |
| Tipos de cuantizacion | INT8 completo, INT6 (W6A8) e INT4 (W4A8) sobre capas lineales del UNet; Conv2d, text encoders y VAE en FP16 |
| Idiomas soportados | no disponible (el prompt depende del text encoder CLIP de SDXL) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

Tamano de cada checkpoint frente a los 6,94 GB en FP16:

| Nivel de precision | Archivo | Tamano | Reduccion | Capas lineales cuantizadas |
|---|---|---|---|---|
| INT8 ConvRot | `sdxl-base-1.0-int8-convrot.safetensors` | 4,72 GB | -32,0 % | 739 / 739 en INT8 |
| INT6 ConvRot | `sdxl-base-1.0-int6-convrot.safetensors` | 4,31 GB | -37,8 % | 658 / 739 en INT6 (W6A8) + 81 en INT8 |
| INT4 ConvRot | `sdxl-base-1.0-int4-convrot.safetensors` | 3,77 GB | -45,6 % | 658 / 739 en INT4 (W4A8) + 81 en INT8 |

## Arquitectura y entrenamiento

El modelo base es SDXL 1.0, un modelo de difusion latente con un UNet como denoiser y dos text encoders (CLIP-L y OpenCLIP-G). Esta publicacion no reentrena el modelo: aplica cuantizacion post-entrenamiento con el esquema ConvRot sobre las capas lineales del UNet. Las capas convolucionales (Conv2d), los dos text encoders y el VAE se mantienen sin cuantizar en FP16.

En los niveles INT6 e INT4, 658 de las 739 capas lineales se cuantizan con kernels W6A8 o W4A8 respectivamente, mientras que 81 capas se dejan en INT8 porque los kernels `w6a8`/`w4a8` de `comfy-kitchen` exigen que la dimension `K` sea multiplo de 256. Esas 81 capas incluyen las de `K=640` y la clave `to_k` usada para la deteccion de arquitectura. El resultado se empaqueta como safetensors de archivo unico cargable directamente en ComfyUI.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 y otras resoluciones soportadas por SDXL.
- Tres niveles de precision intercambiables segun el equilibrio deseado entre calidad y tamano.
- Carga nativa en ComfyUI (nodo `Load Checkpoint`) sin nodos extra ni desempaquetado.
- Compatible con el ecosistema de SDXL (samplers, schedulers, LoRAs y pipelines habituales de ComfyUI), al conservar text encoders y VAE en FP16.
- Ejecucion con kernels CUDA nativos de `comfy-kitchen`.
- No incluye tool calling, agentes ni capacidades multimodales de entrada; es exclusivamente generacion de imagen a partir de texto.

## Casos de uso

- Prototipado en ComfyUI con recursos limitados: cargar el checkpoint INT4 (3,77 GB) permite iterar sobre prompts y estilos en GPUs con menos VRAM que las necesarias para el FP16 de 6,94 GB.
- Generacion de imagenes en produccion con restricciones de disco: el INT8 (4,72 GB) reduce el peso un 32 % manteniendo una fidelidad alta (SSIM medio 0,95612, PSNR 33,28 dB) y es una opcion razonable cuando el espacio de almacenamiento o el ancho de banda de carga importan.
- Despliegue en estaciones de trabajo consumer: los tres checkpoints caben en GPUs de consumo habituales para SDXL, lo que facilita montar entornos de generacion local sin hardware de datacenter.
- Comparacion de calidad entre niveles de cuantizacion: los ficheros de metricas y las imagenes comparativas del repositorio permiten decidir que nivel usar para un flujo concreto antes de fijarlo en produccion.
- Integracion en pipelines de generacion por lotes: al ser archivos unicos compatibles con ComfyUI, se pueden versionar y distribuir junto con los workflows, simplificando la reproducibilidad.
- Base para experimentacion con cuantizacion: sirve como referencia para medir el impacto de INT8/INT6/INT4 sobre SDXL en tareas visuales propias.

## Benchmarks y rendimiento

Evaluacion sobre 8 prompts a 1024x1024 en ComfyUI v0.45.3, comparada con el modelo sin cuantizar en FP16:

| Nivel | Cosine medio / min | SSIM medio / min | PSNR medio / min | Velocidad en caliente (s/imagen) |
|---|---|---|---|---|
| Referencia BF16 (vs FP16) | 0,99186 / 0,96847 | 0,94269 / 0,85051 | 32,20 / 26,31 dB | no disponible |
| INT8 ConvRot | 0,99459 / 0,98156 | 0,95612 / 0,89355 | 33,28 / 27,24 dB | 4,76 s |
| INT6 ConvRot | 0,99381 / 0,98645 | 0,95011 / 0,91579 | 32,19 / 28,54 dB | 5,32 s |
| INT4 ConvRot | 0,97411 / 0,96053 | 0,87257 / 0,82174 | 26,18 / 22,86 dB | 5,40 s |

Las comparaciones visuales del repositorio se generaron con 50 pasos, sampler `normal` y resolucion 1024x1024.

## Requisitos de hardware

- VRAM estimada: menor que la del SDXL FP16 (6,94 GB de pesos) gracias a la reduccion de tamano; no se publican cifras exactas de VRAM pico en la informacion disponible.
- GPU recomendadas: no se especifican en la model card; al tratarse de SDXL con kernels CUDA de `comfy-kitchen`, se requiere una GPU NVIDIA compatible con dichos kernels.
- Cabe en GPU de consumo: si, al ser checkpoints de 3,77 a 4,72 GB y estar pensados para ComfyUI.
- Opciones de despliegue: ComfyUI >= v0.45.0 con el nodo `Load Checkpoint` nativo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia: 4,76 s/imagen (INT8), 5,32 s/imagen (INT6) y 5,40 s/imagen (INT4) en caliente, segun la evaluacion del autor; no se especifica el hardware usado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL Base 1.0 ConvRot (esta ficha) | no disponible | no aplica | SSIM 0,87-0,96 segun nivel | Open RAIL++-M | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 (FP16) | no disponible | no aplica | referencia (SSIM 1,0) | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SDXL-Refiner-1.0-ConvRot | no disponible | no aplica | no disponible | Open RAIL++-M | Hugging Face |
| SUSSYEATING/SDXL-Turbo-ConvRot | no disponible | no aplica | no disponible | Stability AI Community License | Hugging Face |

No se dispone de datos de benchmarks de los repositorios hermanos en la informacion proporcionada.

## Limitaciones y advertencias

- El nivel INT4 degrada la fidelidad de forma notable frente a INT8 e INT6 (SSIM medio 0,87257 y PSNR 26,18 dB), por lo que conviene validar visualmente antes de usarlo en produccion.
- Los sesgos del modelo base SDXL 1.0 se heredan sin cambios; no se documentan mitigaciones adicionales.
- Riesgo de alucinacion visual y de artefactos propio de los modelos de difusion, potencialmente amplificado por la cuantizacion.
- No se documentan idiomas soportados ni limitaciones especificas de idioma; el comportamiento multilingue depende del text encoder de SDXL.
- Licencia CreativeML Open RAIL++-M: incluye restricciones de uso basadas en el anexo A; toda redistribucion debe acompanar `LICENSE.md` y `NOTICE`.
- Requiere ComfyUI >= v0.45.0 y kernels `comfy-kitchen`; no es un checkpoint generico para otros frameworks sin conversion.
- Las 81 capas en INT8 dentro de los archivos INT6/INT4 son una limitacion tecnica de los kernels (`K % 256 == 0`), no una eleccion de calidad.
- No se publican cifras de VRAM pico ni de hardware de referencia para las mediciones de velocidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Repositorio hermano SDXL Refiner ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Repositorio hermano SDXL Lightning ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Repositorio hermano SDXL Turbo ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Turbo-ConvRot
