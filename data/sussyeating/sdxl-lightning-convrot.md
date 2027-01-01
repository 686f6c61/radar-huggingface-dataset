# SUSSYEATING/SDXL-Lightning-ConvRot

## Resumen

SDXL-Lightning-ConvRot es un conjunto de checkpoints cuantizados de un solo archivo derivados de ByteDance/SDXL-Lightning (variante de 4 pasos), publicados por el usuario SUSSYEATING. El modelo resuelve un problema de eficiencia en despliegue local: reduce el peso de los pesos de 6,94 GB en FP16 a entre 3,77 GB y 4,72 GB aplicando cuantizacion ConvRot sobre las capas lineales del UNet, manteniendo Conv2d, los codificadores de texto CLIP y el VAE en FP16.

La relevancia practica es directa: permite ejecutar generacion texto-a-imagen de SDXL con destilacion de 4 pasos en GPUs de consumo, cargando los archivos directamente con el nodo Load Checkpoint de ComfyUI (>= v0.45.0) sin nodos adicionales. Se ofrecen tres niveles de cuantizacion (INT8, INT6 `w6a8_int8` e INT4 `asym_w4a8_int8`), con metricas publicadas frente al baseline FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet difusor (SDXL) con destilacion de pasos (Lightning 4-step); cuantizacion ConvRot en capas lineales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | `int8_tensorwise`, `w6a8_int8` (INT6), `asym_w4a8_int8` (INT4) |
| Idiomas soportados | no disponible |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (checkpoint de un solo archivo para ComfyUI) |

## Arquitectura y entrenamiento

El modelo parte de ByteDance/SDXL-Lightning en su variante de 4 pasos, un modelo de difusion SDXL destilado para generar imagenes en pocos pasos (`sgm_uniform`, 1024x1024). Sobre ese punto de partida se aplica cuantizacion ConvRot a las capas lineales del UNet, con tres niveles: INT8 tensorwise (`int8_tensorwise`), INT6 `w6a8_int8` e INT4 `asym_w4a8_int8`. Las capas Conv2d, los codificadores CLIP y el VAE se mantienen en FP16 para preservar la calidad de reconstruccion.

Las capas lineales pequenas del UNet cuyas dimensiones no son compatibles con los kernels `w6a8`/`w4a8` permanecen en INT8. Los kernels de ejecucion provienen de `comfy-kitchen`. No se dispone de detalles sobre el procedimiento exacto de calibracion ConvRot, el dataset de calibracion ni sobre reentrenamiento adicional mas alla de la cuantizacion.

## Capacidades

- Generacion texto-a-imagen en 1024x1024 con 4 pasos de muestreo (esquema `sgm_uniform`).
- Carga directa en ComfyUI mediante el nodo nativo Load Checkpoint (ComfyUI >= v0.45.0), sin nodos adicionales.
- Ejecucion con kernels CUDA `comfy-kitchen`.
- Compatibilidad con flujos estandar de SDXL (CLIP dual y VAE FP16).
- No dispone de capacidades de lenguaje natural, codigo, tool calling, agentes ni vision mas alla de la generacion de imagenes.
- No dispone de modo de razonamiento ni soporte multilingue documentado.

## Casos de uso

- Generacion de imagenes en GPUs de consumo: gracias a los archivos de 3,77-4,72 GB, el modelo cabe en GPUs consumer (por ejemplo, 8 GB en adelante) para produccion de ilustraciones a 1024x1024 en 4 pasos.
- Prototipado rapido en ComfyUI: los checkpoints se cargan con el nodo Load Checkpoint estandar, lo que simplifica flujos de trabajo existentes de SDXL-Lightning.
- Historias de usuario con memoria de VRAM limitada: los tiers INT8, INT6 e INT4 permiten seleccionar el equilibrio calidad-espacio segun la VRAM disponible.
- Pipelines batch de generacion de assets: la reduccion de pasos (4) y el menor peso facilitan generar lotes de imagenes con latencias por imagen de ~0,39-0,44 s segun lo reportado (RTX PRO 6000 Blackwell 96 GB).
- Integracion en aplicaciones de escritorio con ComfyUI: el formato single-file evita dependencias adicionales y facilita la distribucion del modelo.
- Evaluacion de cuantizacion en produccion: los tiers publicados con metricas (coseno, SSIM, PSNR) permiten decidir entre INT8 (mejor fidelidad), INT6 (equilibrio) e INT4 (menor peso).

## Benchmarks y rendimiento

Metricas publicadas por el autor frente a FP16 sin cuantizar (`sdxl_lightning_4step.safetensors`), 8 prompts x 1024x1024 en RTX PRO 6000 Blackwell 96 GB:

| Tier | Coseno medio / min | SSIM medio / min | PSNR medio / min | Tiempo por imagen (warm) |
|---|---|---|---|---|
| FP16 baseline | referencia | referencia | referencia | 0,15 s |
| BF16 referencia | 0,99348 / 0,97744 | 0,94868 / 0,90096 | 32,76 / 29,26 dB | 0,15 s |
| INT8 ConvRot | 0,99498 / 0,98800 | 0,95632 / 0,91929 | 33,38 / 27,99 dB | 0,39 s |
| INT6 ConvRot | 0,98989 / 0,95676 | 0,93520 / 0,84038 | 32,03 / 26,34 dB | 0,44 s |
| INT4 ConvRot | 0,96818 / 0,93316 | 0,85894 / 0,78216 | 25,44 / 22,99 dB | 0,43 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso del checkpoint oscila entre 3,77 GB (INT4) y 4,72 GB (INT8), a lo que se suman activaciones, CLIP y VAE en FP16.
- GPU recomendada: CUDA GPU con soporte de `comfy-kitchen`; el autor reporta pruebas en RTX PRO 6000 Blackwell 96 GB.
- Cabe en GPU consumer: si, en principio en GPUs con al menos 8 GB de VRAM, aunque los requisitos reales dependen de la configuracion de ComfyUI y de la resolucion de generacion.
- Opciones de despliegue: ComfyUI (nodo Load Checkpoint, version >= v0.45.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI al tratarse de un modelo de difusion.
- Latencia reportada: ~0,39 s (INT8), ~0,44 s (INT6) y ~0,43 s (INT4) por imagen en RTX PRO 6000 Blackwell 96 GB, frente a 0,15 s del baseline FP16.

## Comparativa con modelos similares

| Modelo | Peso | Contexto/Resolucion | Licencia | Notas |
|---|---|---|---|---|
| SDXL-Lightning-ConvRot INT8 | 4,72 GB (-32,0 %) | 1024x1024, 4 pasos | Open RAIL++-M | Cuantizado, ComfyUI nativo |
| SDXL-Lightning-ConvRot INT6 | 4,31 GB (-37,8 %) | 1024x1024, 4 pasos | Open RAIL++-M | Cuantizado, ComfyUI nativo |
| SDXL-Lightning-ConvRot INT4 | 3,77 GB (-45,6 %) | 1024x1024, 4 pasos | Open RAIL++-M | Cuantizado, ComfyUI nativo |
| ByteDance/SDXL-Lightning (FP16) | 6,94 GB | 1024x1024, 4 pasos | Open RAIL++-M | Baseline sin cuantizar |
| SDXL-Base-1.0-ConvRot y SDXL-Refiner-1.0-ConvRot | no disponible | no disponible | Open RAIL++-M | Repositorios relacionados del mismo autor |

## Limitaciones y advertencias

- La cuantizacion INT4 introduce degradacion notable de calidad frente a INT8 (SSIM medio 0,85894 y PSNR medio 25,44 dB), por lo que conviene usarlo solo cuando la VRAM sea la restriccion principal.
- Los kernels `comfy-kitchen` requieren CUDA y ComfyUI >= v0.45.0; no se documenta soporte en otros runtimes.
- Licencia Open RAIL++-M con restricciones de uso basadas en clausulas (Use-Based Restrictions) y obligacion de propagar LICENSE.md y NOTICE en redistribuciones.
- No hay informacion sobre sesgos, idiomas de prompts soportados ni evaluacion con conjuntos de prompts diversos; las metricas provienen de 8 prompts.
- El autor no documenta el proceso de calibracion ConvRot ni el conjunto de calibracion, lo que dificulta reproducir los resultados.
- No se proporcionan tiempos ni requisitos de memoria para otras GPUs (RTX 4090, A100, etc.).
- Modelo derivado de terceros (ByteDance y Stability AI); es necesario revisar las atribuciones en NOTICE antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Modelo base: https://huggingface.co/ByteDance/SDXL-Lightning
- Repositorio relacionado SDXL-Base-1.0-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Base-1.0-ConvRot
- Repositorio relacionado SDXL-Refiner-1.0-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Licencia: LICENSE.md en el repositorio (CreativeML Open RAIL++-M)
- Notices: NOTICE en el repositorio
- Metricas: metrics/sdxl_lightning_int8.json, metrics/sdxl_lightning_int6.json, metrics/sdxl_lightning_int4.json
- Workflow: workflows/sdxl_lightning_4step_t2i.json y workflows/sdxl_lightning_4step_t2i.png
