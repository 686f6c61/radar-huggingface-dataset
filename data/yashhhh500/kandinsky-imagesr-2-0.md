# Yashhhh500/Kandinsky-ImageSR-2.0

## Resumen

Kandinsky ImageSR 2.0 es un modelo de superresolución de imágenes basado en difusión, desarrollado por KandinskyLab y publicado en Hugging Face bajo una réplica no oficial (Yashhhh500/Kandinsky-ImageSR-2.0). El modelo realiza mejora a resolución nativa (×1) y reescalado ×2 y ×4 mediante un transformer de difusión (DiT) en BF16 que incorpora acondicionamiento de texto cero precalculado y modulación visual para 26 pasos de tiempo. Está empaquetado como bundle de Diffusers con la clase `KandinskyImageSRPipeline`.

El modelo resuelve el problema del reescalado de imágenes con preservación de detalle y control creativo ajustable: el parámetro `creativity` (de 0 a 8, por defecto 4) permite modular cuánta información nueva genera el modelo frente a la fidelidad al original. Es relevante para flujos de trabajo de restauración fotográfica, upscaling de material gráfico y pipelines de generación de imágenes donde se necesita aumentar resolución sin perder coherencia visual.

El transformer ocupa 7,39 GiB en disco, el repositorio completo pesa 8,1 GB y los metadatos del Hub reportan 3.958.950.976 parámetros en los pesos. La licencia del transformer y del pipeline es MIT, mientras que el VAE incluido proviene de `black-forest-labs/FLUX.1-schnell` con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) con acondicionamiento de texto cero y modulacion visual precalculada |
| Parametros totales | 3.958.950.976 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de imagen) |
| Tipos de cuantizacion | BF16 (principal), GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT (transformer y pipeline); VAE con Apache-2.0 (FLUX.1-schnell) |
| Formato de pesos | safetensors (BF16); GGUF Q8_0; variantes INT8 y W4A8 |
| Tamano en disco | 7,39 GiB (transformer); 8,1 GB (repositorio) |
| Pasos de difusion | 26 timesteps |
| Factores de escala | ×1 (resolucion nativa), ×2, ×4 |

## Arquitectura y entrenamiento

El modelo emplea un transformer de difusion (DiT) en precision BF16 que integra acondicionamiento de texto cero precalculado y modulacion visual para 26 pasos de tiempo, lo que elimina la necesidad de un codificador de texto en tiempo de inferencia. El pipeline `KandinskyImageSRPipeline` gestiona el proceso de superresolucion con soporte para modulacion visual precalculada. El VAE decodificador proviene de FLUX.1-schnell (Apache-2.0).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla el proceso de entrenamiento mas alla de la arquitectura y el formato de despliegue. La innovacion tecnica destacable es la modulacion visual precalculada que permite compilar los bloques DiT y el decodificador VAE, logrando reducciones de latencia significativas (hasta un 50 % en ×1 y ×4 con FlashAttention-3).

## Capacidades

- Superresolucion de imagenes con factores ×1 (mejora a resolucion nativa), ×2 y ×4.
- Control de creatividad ajustable de 0 a 8 por escala, con nivel 4 por defecto.
- Procesamiento por tiles con solapamiento configurable (25 % en las mediciones de referencia).
- Acondicionamiento de texto cero integrado, sin necesidad de prompts textuales.
- Integracion con ComfyUI mediante nodo oficial (`kandinsky-imagesr`).
- Soporte de compilacion de bloques DiT y decodificador VAE para aceleracion.
- Compatibilidad con FlashAttention-3 en GPUs H100.
- Despliegue via Diffusers (`KandinskyImageSRPipeline`) y runtime especifico (`kandinsky-image-sr`).
- Variantes cuantizadas para entornos con restricciones de memoria (GGUF Q8_0, INT8, W4A8).

## Casos de uso

- Restauracion fotografica: el modelo puede mejorar imagenes de baja resolucion a resolucion nativa (×1) con el parametro `creativity` bajo (0.005–0.118) para preservar fidelidad al original, adecuado para archivos historicos y digitalizacion.
- Upscaling de material grafico para impresion: con factor ×4 y un `t` de 0.244, el modelo genera imagenes de hasta 8192 × 8192 a partir de entradas de 2048 × 2048, util para preparar assets de impresion de gran formato.
- Pipeline de generacion de imagenes en produccion: integrable en flujos de Diffusers o ComfyUI para aumentar la resolucion de salidas generadas por otros modelos antes de su publicacion.
- Mejora de capturas y renders en entornos 3D: el factor ×2 con `t` de 0.15 permite duplicar la resolucion de renders de baja calidad manteniendo coherencia visual.
- Preprocesamiento para modelos de vision: aumentar la resolucion de imagenes de entrada antes de pasarlas a detectores o clasificadores que se benefician de mas detalle.
- Despliegue en entornos con VRAM limitada: las variantes GGUF Q8_0, INT8 ConvRot y W4A8 ConvRot permiten ejecutar el modelo en GPUs consumer o en entornos con menos de 9,35 GiB de VRAM.
- Aceleracion en produccion con compilacion: los bloques DiT y el decodificador VAE compilados reducen el tiempo de inferencia a 0,172 s (×1), 1,46 s (×2) y 4,04 s (×4) en H100, adecuado para servicios de upscaling en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM, LPIPS) en la informacion disponible. Los unicos datos de rendimiento son tiempos de inferencia medidos en H100 80 GB con entrada de 1024 × 1024, solapamiento del 25 % y un tile por llamada, con `t = 0.025` en ×1 y creatividad 4 en ×2 y ×4:

| Escala | Eager | Compilado |
|---|---:|---:|
| ×1 | 0,327 s | 0,172 s |
| ×2 | 2,86 s | 1,46 s |
| ×4 | 7,96 s | 4,04 s |

La ejecucion compilada en ×4 alcanzo un pico de 9,35 GiB de VRAM en PyTorch. Para ×4 de 2048 × 2048 a 8192 × 8192, una ejecucion compilada en BF16 tardo 19,56 s en una H100 y 11,88 s en dos H100. Los tiempos excluyen la exportacion a PNG.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,35 GiB de pico en la ejecucion compilada ×4 en BF16; las variantes cuantizadas (GGUF Q8_0, INT8 ConvRot, W4A8 ConvRot) reducen este requisito.
- GPU recomendadas: H100 80 GB para maximo rendimiento (mediciones oficiales); A100 y GPUs con al menos 10-12 GiB de VRAM para BF16.
- Cabe en GPU consumer: si, en tarjetas con 12 GiB o mas de VRAM en BF16 (por ejemplo RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090); las variantes cuantizadas permiten bajar el requisito.
- Opciones de despliegue: Diffusers (`KandinskyImageSRPipeline`), runtime `kandinsky-image-sr`, ComfyUI (nodo `kandinsky-imagesr`), variantes GGUF para llama.cpp-style runtimes.
- Latencia y throughput: en H100, 0,172 s (×1), 1,46 s (×2) y 4,04 s (×4) con compilacion; 19,56 s para ×4 de 2048×2048 a 8192×8192 en una H100 y 11,88 s en dos H100.

## Comparativa con modelos similares

| Modelo | Parametros | Factores de escala | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Kandinsky ImageSR 2.0 | 3.958.950.976 | ×1, ×2, ×4 | MIT (VAE Apache-2.0) | safetensors, GGUF, INT8, W4A8 | Control de creatividad, compilacion, ComfyUI |
| FLUX.1-schnell (VAE base) | no disponible | no aplica | Apache-2.0 | safetensors | Modelo de generacion, no de SR |
| Alternativas de superresolucion | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables de superresolucion en la documentacion proporcionada. La comparativa con alternativas de la misma categoria no esta disponible.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo; al ser un modelo de imagen, puede amplificar sesgos presentes en los datos de entrenamiento (no documentados).
- Riesgo de alucinacion visual: el parametro `creativity` alto puede generar detalles inexistentes en la imagen original, especialmente en ×2 y ×4; para preservar fidelidad, usar valores bajos de `t` y creatividad.
- El acondicionamiento de texto es cero (sin prompts), por lo que no se puede guiar la superresolucion con instrucciones textuales.
- No se documentan limitaciones de idioma (no aplica) ni de contexto (no aplica).
- Restricciones de licencia: el transformer y el pipeline son MIT (uso comercial permitido); el VAE incluido es Apache-2.0 (FLUX.1-schnell), cuyos terminos deben respetarse.
- El repositorio es una replica no oficial (Yashhhh500/Kandinsky-ImageSR-2.0) con 0 descargas y 0 likes; el repositorio oficial es `kandinskylab/Kandinsky-ImageSR-2.0`, por lo que se recomienda verificar la integridad de los pesos antes de usarlo en produccion.
- Los tiempos de inferencia reportados corresponden a H100 80 GB; el rendimiento en GPUs consumer puede ser considerablemente mayor.
- No se han publicado metricas de calidad de imagen (PSNR, SSIM, LPIPS) que permitan validar la fidelidad del reescalado.

## Enlaces

- Repositorio Hugging Face (replica): https://huggingface.co/Yashhhh500/Kandinsky-ImageSR-2.0
- Repositorio oficial: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo
- Variante GGUF Q8_0: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF
- Variante INT8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot
- Variante W4A8 ConvRot: https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot
- Repositorio GitHub: https://github.com/kandinskylab/kandinsky-image-sr
- Guia de ComfyUI: https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui
- Nodo ComfyUI: https://registry.comfy.org/nodes/kandinsky-imagesr
- Web de KandinskyLab: https://kandinskylab.ai/
- Superresolucion de video (Kandinsky 6.0 VSR): https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers
- Demo VSR: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo
- GitHub VSR: https://github.com/kandinskylab/kandinsky-video-sr
