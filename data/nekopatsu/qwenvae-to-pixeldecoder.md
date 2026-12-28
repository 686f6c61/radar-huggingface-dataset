# NekoPatsu/QwenVAE-to-PixelDecoder

## Resumen
QwenVAE-to-PixelDecoder es un conjunto de decodificadores de píxel 2D puros ("Pure-2D Pixel Decoder Suite", versión v6.0) publicado por NekoPatsu. No es un modelo generativo completo: sustituye al VAE 3D de Wan2.1/Qwen-Image (unos 242 MB y 2,85 GB de VRAM de decodificación) por redes convolucionales 2D ligeras de entre 24,8 y 61,5 MiB, capaces de decodificar latentes de 16 canales del espacio latente Wan2.1 / Qwen-Image sin necesitar el DiT ni sus características internas.

La familia incluye variantes 1x (base y refiner con nitidez) y 2x (smooth2x y anime2x, que generan directamente resoluciones de 2K sin upscaler externo), en dos niveles de tamaño: Full (hasta 61,49 MiB) y Lite (unos 25 MiB). Su relevancia ahora radica en que permite decodificar de forma autónoma y muy rápida (67-255 ms en una RTX 4070) latentes generados por modelos como Anima 2B, Qwen-Image, Krea-2 o Wan2.1 dentro de Forge-Neo y ComfyUI, con picos de VRAM de 270-751 MB frente a los 2,85 GB del VAE original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de píxel 2D puro (arch: qwen2d_pid), convolucional, sin componentes 3D ni atención |
| Parametros totales | No disponible en número de parámetros; tamaño de pesos entre 24,83 y 61,49 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; decodifica latentes de 16 canales) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en FP16 nativo de PyTorch (con fallback automático a BF16/FP32 en salida no finita) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16); repositorio etiquetado como librería tensorrt, tamaño total del repo 1,8 GB |

## Arquitectura y entrenamiento
La familia Qwen2D PiD es un decodificador puro 2D que reconstruye píxeles a partir del espacio latente de 16 canales compartido por Wan2.1 y Qwen-Image. No necesita acceder a características del DiT (zero DiT feature tap) y funciona con cualquier número de pasos de muestreo, sampler, CFG o LoRA. Las variantes 2x realizan superresolución integrada dentro del propio decodificador (decodificación directa a 2K). Las variantes Full se derivan de un refactor 2D del VAE de Wan2.1/Qwen; las Lite aplican destilación por canales exacta en 4 escalas y optimización de ancho de banda (v4_bwopt).

En cuanto al entrenamiento, la model card detalla: los modelos 2x de la familia Full usan datasets híbridos 3D:2D = 8:2 con proporción 1K:2K = 7:3 (3.000 imágenes más 500 muestras "N" ampliadas), con profesores de superresolución como remacri_extrasmoother y 2x-AnimeSharpV4_RCAN, ambos combinados con blur33 y anclaje de color al decodificador base. El refiner 1x sharp se destila del profesor 1x-SuperScale_RPLKSR_S en FP32. Las variantes anime2x se entrenan con un dataset multi-artista denominado curated-danbooru-2026 + niji. La model card menciona que hay un modelo real2x en entrenamiento basado en 4xNomos2_hq_drct-l.

## Capacidades
- Decodificación de latentes de 16 canales del espacio Wan2.1 / Qwen-Image a imágenes en píxeles.
- Compatibilidad total con modelos base Anima 2B, Anima-2.9B, Anima Turbo, Krea-2, Qwen-Image y Wan2.1.
- Decodificación directa a 2K (1664x2432 o 2048x2048) sin upscaler externo (variantes 2x).
- Variantes 1x base y refiner de nitidez (sharp_refine=2) para imágenes de 1K.
- Streaming horizontal por franjas con halo exacto L2 para decodification de 1/2 → 1/1 sin artefactos de costura (error de costura 0,000000).
- Integración como plugin en SD WebUI Forge-Neo (extensión zip) y ComfyUI, con reemplazo de VAE por lista desplegable.
- Compatibilidad drop-in con plugins existentes de Forge-Neo y ComfyUI; sustituye el VAE 3D de Wan/Qwen en pipelines txt2img.
- Fallback automático a BF16/FP32 en salida no finita o en GPUs GTX 16xx y opción --vae-in-fp32.
- No es un modelo de lenguaje: no realiza generación de texto, tool calling, agentes ni razonamiento multilingüe.

## Casos de uso
- Integración en Forge-Neo como decodificador rápido: sustituir el VAE WanVAE en pipelines de txt2img con Anima, Krea-2 o Qwen-Image y reducir el tiempo end-to-end de 17,2 s a 13,3-14,6 s en 832x1216 con 20 pasos y 2K de salida.
- Decodificación dentro de ComfyUI: usar los safetensors como nodo de decodificación de latentes de 16 canales para modelos Wan2.1 o Qwen-Image sin cargar el VAE 3D completo.
- Generación de imágenes 2K sin upscaler: las variantes smooth2x y anime2x producen directamente salidas 2K (1664x2432 / 2048x2048) con 728 MB de VRAM pico, evitando pipelines de upscaling adicionales.
- Ahorro de memoria en GPUs consumer: con 270-291 MB de VRAM pico en 1K, es viable ejecutar decodificación en GPUs de 8 GB o incluso menos, manteniendo el resto del pipeline en la misma tarjeta.
- Producción anime/ilustración: la variante anime2x con 42,28 dB PSNR (+9,16 dB sobre bicúbico) y ColorMAE de 0,064/255 está orientada a pipelines de 2D, cel-shaded y 2.5D donde el color exacto importa.
- Pipeline de batch en servidor con limitación de VRAM: la decodificación rápida (67-71 ms en Lite 1K) permite procesar lotes grandes en RTX 4070 una vez generados los latentes.
- Refinado de imágenes 1K: la variante sharp (sharp_refine=2) sirve para afinar salidas 1K procedentes de Anima/Qwen-Image, consiguiendo 46,55 dB con detalles más nítidos.
- Experimentación con nuevos modelos del espacio latente Wan2.1/Qwen involucrando LoRA y samplers distintos, ya que el decodificador es independiente de los pasos y de la configuración de muestreo.

## Benchmarks y rendimiento
| Comparativa (RTX 4070, FP16) | 832x1216 / 1024 ms | VRAM pico |
|---|---|---|
| Lite Base 1x | 67,4 / 71,1 | 270 MB |
| Lite Sharp 1x | 96,5 / 101,0 | 270 MB |
| Lite smooth2x / anime2x (2K) | 104,2 / 109,5 | 623 MB |
| Full Base 1x | 119,6 / 125,5 | 291 MB |
| Full Sharp 1x | 150,6 / 157,6 | 295 MB |
| Full smooth2x / anime2x (2K) | 242,7 / 255,0 | 728 MB |
| WanVAE estándar 1x (Forge-Neo txt2img total) | 17,2 s end-to-end | 2,85 GB decode |

| Modelo | PSNR | ColorMAE | Notas |
|---|---|---|---|
| Full Base 1x | 52,89 dB (paridad PNG 8-bit vs WanVAE) | No disponible | Refactor 2D exacto |
| Full Sharp 1x | 46,551 dB | No disponible | Maestro 1x-SuperScale_RPLKSR_S |
| Full smooth2x | 46,71 dB (+10,00 dB vs bicúbico) | 0,260/255 | Retrato 3D: 48,17 dB |
| Full anime2x | 42,28 dB (+9,16 dB vs bicúbico) | 0,064/255 | Especialista 2D |
| Lite smooth2x | 37,30 dB (+2,99 dB) | 0,442/255 | Destilado |
| Lite anime2x | 34,12 dB (+2,83 dB) | 0,360/255 | Destilado |
| WanVAE (referencia) | No disponible | No disponible | 2,85 GB VRAM decode |

No se han publicado resultados de benchmarks de tareas generativas (MMLU, HumanEval, etc.) en la información disponible; los datos son de fidelidad de reconstrucción (PSNR, ColorMAE) y latencia/VRAM.

## Requisitos de hardware
- VRAM estimada: 270-295 MB para variantes 1x en 1K; 623-751 MB para variantes 2x en 2K; frente a 2,85 GB del VAE 3D de Wan/Qwen.
- GPU recomendadas: RTX 4070 (mediciones oficiales), cualquier GPU NVIDIA con CUDA; el fallback BF16/FP32 es automático y se recomienda FP32 en GTX 16xx.
- Cabe holgadamente en GPUs consumer de 8 GB o 6 GB; es viable en GPUs con 4 GB de VRAM si el resto del pipeline está descargado.
- Opciones de despliegue: plugin Forge-Neo (sd-forge-qwen-pixel-decoder.zip), ComfyUI, PyTorch FP16 nativo (sin dependencias extra), integración en librería tensorrt (según metadatos del repo).
- Latencia y throughput: 67-255 ms en RTX 4070 según variante; pipeline completo Forge-Neo txt2img 832x1216/20 pasos en 13,3-14,6 s incluso saliendo a 2K.

## Comparativa con modelos similares
| Modelo | Tamaño / VRAM decode | Resolución nativa | Ejecución | Licencia |
|---|---|---|---|---|
| Qwen2D PiD v6.0 (este) | 24,83-61,49 MiB / 270-751 MB | 1x y 2x (hasta 2K) | Forge-Neo, ComfyUI, PyTorch FP16 | Apache-2.0 |
| Wan2.1 / Qwen-Image VAE 3D | 242 MB / 2,85 GB | 1x | Wan/Qwen oficial | Según modelo base (Apache-2.0) |
| Bicúbico | — | 1x (hasta 2x) | Cualquiera | — |
| remacri_extrasmoother / 2x-AnimeSharpV4_RCAN (upscalers) | No disponible | 2x post-decoding | Upstream separado | Según autor |

No se dispone de otros decodificadores 2D comparables publicados con la misma interfaz (latentes Wan2.1/Qwen-Image de 16 canales).

## Limitaciones y advertencias
- No es un modelo de lenguaje ni de generación: no genera imágenes por sí solo, solo decodifica latentes del espacio Wan2.1/Qwen-Image; no admite prompts, texto ni tool calling.
- Sesgos: no se documentan sesgos demográficos; dependen del modelo generador upstream.
- Alucinación: no aplica al decodificador como tal; los artefactos de color (ColorMAE hasta 0,442/255 en Lite smooth2x) pueden ser visibles en comparación con el VAE 3D.
- Resolución: las variantes 1x son para 1K; las 2x para 2K; no se documenta comportamiento fuera de esas resoluciones.
- Requisitos de compatibilidad: solo funciona con latentes de 16 canales del espacio Wan2.1/Qwen-Image; no es válido para SDXL, Flux u otros espacios latentes.
- Efectos adversos documentados en Lite: menores PSNR (34-37 dB en 2x) frente a Full (42-47 dB); si la fidelidad es crítica, elegir la suite Full.
- Licencia Apache-2.0: permite uso comercial, pero deben cumplirse las licencias de los modelos base sobre cuyos latentes se usa (Anima, Qwen-Image, Wan2.1).
- Repositorio muy reciente (diciembre de 2026) y con 0 descargas; el modelo real2x está aún en entrenamiento y no disponible.
- La etiqueta de librería "tensorrt" y un tamaño de repo de 1,8 GB frente a pesos de menos de 62 MiB sugieren que el repo contiene múltiples archivos, plugins y documentación; conviene verificar la integridad antes de desplegar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
