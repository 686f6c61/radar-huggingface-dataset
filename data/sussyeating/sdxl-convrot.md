# SUSSYEATING/SDXL-ConvRot

## Resumen

SDXL-ConvRot es una familia de checkpoints cuantizados en un solo archivo (formato safetensors) del modelo de difusion Stability AI SDXL Base 1.0, publicados por el usuario SUSSYEATING. El autor aplica una tecnica de cuantizacion denominada ConvRot para reducir el peso de los pesos del UNet en tres niveles: INT8, INT6 (esquema w6a8) e INT4 (esquema asimetrico w4a8). Las capas Conv2d, los codificadores CLIP y el VAE se mantienen en FP16.

El modelo resuelve el problema del elevado coste de memoria de SDXL (6,94 GB en FP16) para generacion texto-a-imagen en 1024x1024, ofreciendo archivos de 4,72 GB (-32 %), 4,31 GB (-37,8 %) y 3,77 GB (-45,6 %) que se cargan directamente en ComfyUI mediante el nodo nativo `Load Checkpoint` sin nodos adicionales.

La relevancia actual reside en la adopcion de los kernels nativos `comfy-kitchen` en ComfyUI (>= v0.45.0) y en las metricas publicadas frente al modelo original: INT8 ConvRot obtiene un SSIM medio de 0,95612 y PSNR medio de 33,28 dB, con un tiempo por imagen de 4,76 s en una RTX PRO 6000 Blackwell de 96 GB, frente a 2,92 s del baseline FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (U-Net) de SDXL Base 1.0, cuantizada con ConvRot |
| Parametros totales | no disponible (peso FP16 de referencia: 6,94 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (generacion texto-a-imagen; resolucion 1024x1024) |
| Tipos de cuantizacion | INT8 tensorwise, INT6 (w6a8_int8), INT4 (asym_w4a8_int8); Conv2d, CLIP y VAE en FP16 |
| Idiomas soportados | no disponible (no se documentan idiomas para los prompts) |
| Licencia | CreativeML Open RAIL++-M (openrail++) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

El modelo subyacente es Stable Diffusion XL Base 1.0 de Stability AI, una arquitectura de difusion latente en la que un U-Net denoisa ruido en un espacio latente condicionado por dos codificadores de texto (CLIP) y decodificado por un VAE. SDXL Base opera de forma nativa a 1024x1024.

Sobre ese modelo no se ha entrenado de nuevo: los checkpoints de este repositorio son derivados cuantizados. La cuantizacion ConvRot se aplica a las capas lineales del UNet con tres esquemas (INT8 tensorwise, w6a8 e INT4 asimetrico w4a8), mientras que Conv2d, los codificadores CLIP y el VAE se conservan en FP16. Las capas lineales pequenas del UNet cuyas dimensiones no son compatibles con los kernels w6a8/w4a8 permanecen en INT8. Los kernels cuantizados se ejecutan de forma nativa en ComfyUI mediante `comfy-kitchen` (requiere ComfyUI >= v0.45.0 y GPU CUDA). No se documenta reentrenamiento, ajuste fino con RLHF/DPO ni cambios en los datos de entrenamiento originales de SDXL.

## Capacidades

- Generacion texto-a-imagen en resolucion 1024x1024 con el modelo base SDXL.
- Carga directa en ComfyUI mediante `Load Checkpoint` (stock, sin nodos adicionales) desde ComfyUI >= v0.45.0.
- Ejecucion con kernels nativos `comfy-kitchen` en GPU CUDA, sin dependencias adicionales.
- Tres niveles de compresion para adaptar el modelo a distintos presupuestos de VRAM.
- Flujo texto-a-imagen con workflows JSON/PNG incluidos en el repositorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Generacion de imagenes en ComfyUI con VRAM limitada: el checkpoint INT4 (-45,6 %, 3,77 GB) permite cargar SDXL Base en GPU de consumo donde el archivo FP16 de 6,94 GB resulta marginal, manteniendo la misma API de `Load Checkpoint`.
- Pipelines de produccion de contenido artistico a 1024x1024: el tier INT8 conserva SSIM medio 0,95612 y PSNR 33,28 dB respecto al FP16, suficientes para generar ilustraciones o fondos sin reentrenar.
- Despliegue en memoria intermedia de GPU (p. ej. 16-24 GB): el tier INT6 (4,31 GB) reduce huella de pesos mientras mantiene SSIM medio 0,95011 y PSNR 32,19 dB, util cuando existen otros modelos o servidores compitiendo por VRAM.
- Prototipado rapido de workflows texto-a-imagen en investigacion: los JSON de ComfyUI incluidos permiten reproducir el flujo t2i directamente y comparar tiers INT8/INT6/INT4 con los informes JSON de metricas.
- Evaluacion de cuantizacion de modelos de difusion: las metricas publicadas (coseno, SSIM, PSNR, tiempos en RTX PRO 6000) sirven como referencia para validar la degradacion de la cuantizacion a lo largo de 50 pasos.
- Integracion en aplicaciones de generacion de imagen bajo demanda: al ser archivos single-file safetensors con el nodo estandar de ComfyUI, se pueden servir desde un backend ComfyUI y consumir via su API HTTP.

## Benchmarks y rendimiento

Evaluacion publicada por el autor en RTX PRO 6000 Blackwell 96 GB, 50 pasos, sampler `normal`, 8 prompts x 1024x1024, comparada con FP16 (sd_xl_base_1.0.safetensors):

| Tier | Coseno medio / min | SSIM medio / min | PSNR medio / min | Tiempo/imagen (caliente) | Tamano |
|---|---|---|---|---|---|
| FP16 baseline | ref | ref | ref | 2,92 s | 6,94 GB |
| BF16 referencia | 0,99186 / 0,96847 | 0,94269 / 0,85051 | 32,20 / 26,31 dB | 2,90 s | no disponible |
| INT8 ConvRot | 0,99459 / 0,98156 | 0,95612 / 0,89355 | 33,28 / 27,24 dB | 4,76 s | 4,72 GB (-32,0 %) |
| INT6 ConvRot | 0,99381 / 0,98645 | 0,95011 / 0,91579 | 32,19 / 28,54 dB | 5,32 s | 4,31 GB (-37,8 %) |
| INT4 ConvRot | 0,97411 / 0,96053 | 0,87257 / 0,82174 | 26,18 / 22,86 dB | 5,40 s | 3,77 GB (-45,6 %) |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar (FID, CLIP score) ni comparaciones con otros modelos de difusion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita; el tamano de pesos es 4,72 GB (INT8), 4,31 GB (INT6) y 3,77 GB (INT4), a lo que hay que sumar activaciones, CLIP y VAE en FP16 y el overhead de ComfyUI.
- GPU recomendadas: el autor mide en RTX PRO 6000 Blackwell 96 GB. No se indican GPU especificas recomendadas.
- Compatibilidad consumer: no se declara explicitamente; por el tamano de los checkpoints (3,77-4,72 GB) son compatibles con GPU consumer de 12-24 GB como RTX 4090, si bien los tiempos publicados provienen de una GPU profesional.
- Requisito de plataforma: GPU CUDA (los kernels `comfy-kitchen` requieren CUDA).
- Opciones de despliegue: ComfyUI >= v0.45.0 con kernels nativos `comfy-kitchen`. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros runners; el formato es single-file safetensors para `Load Checkpoint`, no GGUF.
- Latencia y throughput: 4,76 s/imagen (INT8), 5,32 s/imagen (INT6) y 5,40 s/imagen (INT4) en RTX PRO 6000 Blackwell a 50 pasos y 1024x1024, frente a 2,92 s del baseline FP16 (mediciones en caliente).

## Comparativa con modelos similares

| Modelo | Base | Cuantizacion | Tamano | Licencia | Estado |
|---|---|---|---|---|---|
| SDXL-ConvRot (este) | SDXL Base 1.0 | INT8 / INT6 / INT4 ConvRot | 3,77-4,72 GB | Open RAIL++-M | publico en HF |
| SDXL Refiner 1.0 ConvRot (SUSSYEATING) | SDXL Refiner 1.0 | ConvRot | no disponible | Open RAIL++-M | publico en HF |
| SDXL Lightning ConvRot (SUSSYEATING) | SDXL Lightning | ConvRot | no disponible | Open RAIL++-M | publico en HF |
| Stability AI SDXL Base 1.0 (original) | — | FP16 | 6,94 GB | Open RAIL++-M | publico en HF |

No se dispone de datos comparativos de rendimiento frente a las variantes Lightning o Refiner en ConvRot.

## Limitaciones y advertencias

- Degradacion notable en INT4: PSNR medio 26,18 dB y SSIM medio 0,87257 frente a 33,28 dB y 0,95612 de INT8; el INT4 es adecuado solo si prima la reduccion de VRAM sobre la fidelidad.
- La cuantizacion solo se aplica a capas lineales del UNet; Conv2d, CLIP y VAE siguen en FP16, por lo que el ahorro total no es proporcional al bit-width nominal.
- Requiere ComfyUI >= v0.45.0 y GPU CUDA con kernels `comfy-kitchen`; no hay soporte documentado para otros runners, CPU o GPU no CUDA.
- Licencia CreativeML Open RAIL++-M: restricciones de uso basadas en uso (Use-Based Restrictions, Seccion III parrafo 5 y Attachment A) que los usuarios y redistribuidores deben cumplir y transmitir junto con LICENSE.md y NOTICE.
- Riesgo de alucinacion visual (artefactos, anatomia incorrecta, sesgos de entrenamiento) inherente a SDXL Base 1.0; no se documentan mitigaciones adicionales.
- Idiomas soportados no documentados; el comportamiento multilingue de los prompts depende de los codificadores CLIP originales de SDXL.
- El repositorio ocupa 12,8 GB porque agrupa los tres tiers; descargar un solo archivo reduce el espacio necesario a 3,77-4,72 GB.
- Datos de rendimiento medidos con 8 prompts y un solo modelo de GPU (RTX PRO 6000 Blackwell); no se garantiza que el tiempo por imagen sea representativo en otros equipos ni se indican pruebas de robustez a distintos seeds.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SUSSYEATING/SDXL-ConvRot
- Modelo base SDXL Base 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Repositorio relacionado SDXL-Refiner-1.0-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Refiner-1.0-ConvRot
- Repositorio relacionado SDXL-Lightning-ConvRot: https://huggingface.co/SUSSYEATING/SDXL-Lightning-ConvRot
- Licencia Open RAIL++-M: incluida en el repositorio (`LICENSE.md`)
- Informes de metricas: `metrics/sdxl_base_int8.json`, `metrics/sdxl_base_int6.json`, `metrics/sdxl_base_int4.json`
- Workflows ComfyUI: `workflows/sdxl_base_1_0_t2i.json` y `workflows/sdxl_base_1_0_t2i.png`
