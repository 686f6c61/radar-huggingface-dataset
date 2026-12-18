# Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit

## Resumen

Kandinsky-ImageSR-2.0-MLX-6bit es una cuantizacion en 6 bits del modelo de superresolucion de imagenes Kandinsky-ImageSR-2.0, desarrollado originalmente por KandinskyLab y adaptado a MLX por Xylolabs para su ejecucion en Apple Silicon. El modelo resuelve el problema de mejora de resolucion nativa (factor x1) y escalado x2 y x4 de imagenes mediante un transformer de difusion (DiT) con 26 pasos de tiempo precalculados y un VAE FLUX.1 en formato NHWC.

La relevancia de esta version radica en que reduce el tamano en disco de 7,39 GiB (BF16 original) a 3,261 GB mediante cuantizacion affine de 6 bits con `group_size=64`, manteniendo un PSNR de 40,38 dB y un SSIM de 0,99340, lo que permite ejecutar el pipeline completo de superresolucion en equipos con memoria unificada de Apple Silicon sin depender de GPU NVIDIA. La licencia MIT facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con VAE FLUX.1 en formato NHWC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | MLX affine 6 bits con group_size=64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 3,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion (DiT) disenado para superresolucion de imagenes, con 26 pasos de tiempo precalculados que cubren los factores de escala x1, x2 y x4. Incluye un VAE FLUX.1 en formato NHWC y un modulo de modulacion visual precalculada, junto con condicionamiento de texto cero precomputado, lo que elimina la necesidad de un encoder de texto en inferencia. Esta version concreta cuantiza el transformer a 6 bits mediante cuantizacion affine de MLX con `group_size=64`, reduciendo el peso en disco respecto al BF16 original (7,39 GiB) hasta 3,261 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO en la informacion proporcionada. El modelo base fue entrenado por KandinskyLab; Xylolabs se encarga unicamente de la conversion y cuantizacion a MLX.

## Capacidades

- Superresolucion de imagenes con factores de escala x1 (mejora de resolucion nativa), x2 y x4.
- Control de "creatividad" mediante el parametro `t`, con rangos especificos por escala (x1: 0,005-0,118; x2: 0,07-0,30; x4: 0,17-0,38).
- Procesamiento por tiles con solapamiento configurable (por ejemplo, 25% de overlap) para imagenes de alta resolucion.
- Inferencia en Apple Silicon mediante MLX, con soporte nativo de cuantizacion affine.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de imagen a imagen.

## Casos de uso

- Restauracion de fotografias antiguas o de baja resolucion en flujos locales de Apple Silicon: el modelo puede escalar imagenes x2 o x4 con control de creatividad ajustable, ejecutandose integramente en memoria unificada sin GPU dedicada.
- Mejora de material grafico para impresion o publicacion web: con factor x4 y un valor de `t` bajo (0,17-0,20) se obtiene un escalado conservador que preserva detalles sin inventar texturas.
- Preprocesado de imagenes para pipelines de vision por computador: el modo x1 (mejora nativa) sirve para reducir ruido y artefactos de compresion antes de pasar la imagen a un modelo de deteccion o segmentacion.
- Integracion en flujos de trabajo de Diseno grafico en macOS: al estar en formato MLX y con licencia MIT, puede embeberse en aplicaciones nativas de edicion de imagen para escritorio.
- Escalado de miniaturas y capturas de pantalla en herramientas de documentacion: el bajo coste de memoria (3,4 GB en disco) permite cargar el modelo en portatiles con 16 GB de RAM unificada.
- Prototipado e investigacion en superresolucion: al disponer de variantes 4-bit, 6-bit y 8-bit con metricas publicadas (PSNR, SSIM, LPIPS), permite estudiar el compromiso entre calidad y tamano en hardware Apple.

## Benchmarks y rendimiento

| Build | Formato | Tamano (GB) | x1/x2/x4 | DiT MSE | Cosine | PSNR (dB) | SSIM | LPIPS |
|---|---|---:|---|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | MLX | 4,244 | si | 0,001108 | 0,999783 | 45,35 | 0,99780 | 0,00075 |
| Xylolabs MLX-6bit | MLX | 3,261 | si | 0,003217 | 0,999417 | 40,38 | 0,99340 | 0,00223 |
| Xylolabs MLX-4bit | MLX | 2,278 | si | 0,029251 | 0,994928 | 32,01 | 0,96225 | 0,01246 |

La model card del modelo base incluye tiempos de inferencia en H100 80 GB con entrada de 1024x1024, 25% de solapamiento y un tile por llamada: 0,327 s en modo eager y 0,17 s en modo compilado para x1. No se han publicado mediciones de latencia especificas para la version MLX en Apple Silicon en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 3,3 GB para los pesos en 6 bits; con overhead de inferencia y VAE, se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con MLX; el modelo base en BF16 esta pensado para GPU NVIDIA (H100, A100) con PyTorch.
- Cabe en GPU consumer: si, en cualquier Mac con chip de la serie M y 8 GB o mas de memoria unificada.
- Opciones de despliegue: MLX (libreria nativa), y para el modelo base: PyTorch con el runtime `kandinsky-image-sr`, ComfyUI mediante el nodo `kandinsky-imagesr`, y variantes GGUF, NVFP4 y Tenstorrent-Tensix.
- Latencia y throughput: no disponibles para la version MLX; en H100, 0,17 s (compilado) para x1 sobre 1024x1024.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky-ImageSR-2.0-MLX-6bit | no disponible | no aplica | PSNR 40,38 dB, SSIM 0,99340 | MIT | MLX, Apple Silicon |
| Kandinsky-ImageSR-2.0-MLX-8bit | no disponible | no aplica | PSNR 45,35 dB, SSIM 0,99780 | MIT | MLX, Apple Silicon |
| Kandinsky-ImageSR-2.0-MLX-4bit | no disponible | no aplica | PSNR 32,01 dB, SSIM 0,96225 | MIT | MLX, Apple Silicon |
| Kandinsky-ImageSR-2.0 (BF16) | no disponible | no aplica | no disponible en la informacion | MIT | PyTorch, ComfyUI, GGUF |

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una perdida medible de calidad frente a 8 bits: el PSNR baja de 45,35 a 40,38 dB y el LPIPS sube de 0,00075 a 0,00223.
- Al ser un modelo de difusion, existe riesgo de alucinacion visual: con valores altos de creatividad (`t`) puede inventar texturas o detalles inexistentes en la imagen original.
- El modelo esta disenado exclusivamente para superresolucion; no procesa texto ni otros dominios.
- La version MLX solo funciona en Apple Silicon; no es portable a CUDA sin reconvertir los pesos.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en dominios especificos (medico, satelital, etc.).
- La licencia MIT permite uso comercial sin restricciones, pero el usuario debe verificar el cumplimiento de la licencia del modelo base y del VAE FLUX.1 incluido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-6bit
- Modelo base: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Variante MLX-8bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-NVFP4
- Variante Tenstorrent-Tensix: https://huggingface.co/Xylolabs/Kandinsky-ImageSR-2.0-Tenstorrent-Tensix
- Web de KandinskyLab: https://kandinskylab.ai/
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Modelo de superresolucion de video relacionado: https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Repositorio de video SR: https://github.com/kandinskylab/kandinsky-video-sr
