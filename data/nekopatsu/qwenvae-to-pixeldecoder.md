# NekoPatsu/QwenVAE-to-PixelDecoder

## Resumen

Qwen2D PiD (Pixel Decoder) es una familia de decodificadores de píxel neuronales en 2D desarrollada por el usuario NekoPatsu, publicada bajo el identificador `NekoPatsu/QwenVAE-to-PixelDecoder`. Su propósito es sustituir el VAE 3D pesado de Wan2.1 y Qwen-Image (242 MiB de pesos y unos 2,85 GB de VRAM en decodificación) por un decodificador puro 2D de apenas 48-49 MiB, compatible con cualquier modelo que comparta el espacio latente de 16 canales de Wan2.1 / Qwen-Image, como Anima 2B, Anima-2.9B, Anima Turbo, `real-dream-v5-anima`, Qwen-Image y el propio Wan2.1.

La arquitectura declarada es `qwen2d_pid`, un decodificador convolucional 2D con streaming de halo exacto L2-cache, normalización RMS fusionada en CUDA y doble backend autodetectado: `.safetensors` para PyTorch FP16 y `.engine` para TensorRT FP16. No requiere capturar características del DiT (feature tap), lo que simplifica la integración en pipelines de generación de imagen. Su relevancia actual radica en que reduce drásticamente el consumo de VRAM y el tiempo de decodificación en flujos de trabajo de ComfyUI y Forge-Neo, además de ofrecer decodificación directa a 2K sin upscaler externo.

El repositorio incluye cuatro variantes principales (base 1x, refiner 1x, anime 2x y realista 2x), un modelo legacy V1, motores TensorRT precompilados para RTX 30/40/50 y plugins para SD WebUI Forge-Neo y ComfyUI. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen2d_pid` (decodificador convolucional 2D con streaming de halo L2-cache) |
| Parametros totales | no disponible (pesos de 48,29-49,15 MiB en FP16/BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de decodificación de imagen, no de texto) |
| Tipos de cuantizacion | FP16, BF16, FP32 (fallback automático); motores TensorRT FP16 |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch FP16/BF16) y `.engine` (TensorRT FP16, TensorRT 10.16) |

## Arquitectura y entrenamiento

El modelo es un decodificador de píxel 2D convolucional que opera sobre el espacio latente de 16 canales compartido por Wan2.1 y Qwen-Image. Incorpora streaming de halo exacto con caché L2 para fusionar las etapas 1/2 y 1/1, normalización RMS fusionada en CUDA (`F.rms_norm`) y un mecanismo de fallback automático a BF16 o FP32 cuando detecta salidas no finitas, cuando se activa `--vae-in-fp32` o en GPUs GTX 16xx. No necesita capturar características intermedias del DiT, a diferencia del modelo legacy V1 `anima_pid_basic.safetensors` (88,83 MiB), que sí requería un feature tap del DiT de Anima-2B.

Las variantes 2x (`anime2x` y `real2x`) emplean `PixelShuffle(2)` combinado con módulos de superresolución: `2x-AnimeSharpV4_RCAN` V2 para anime/2.5D y una combinación SSAA de `70% 4xNomosWebPhoto + 30% 4xPurePhoto` para fotorrealismo y CGI 3D. La variante `sharp` usa `1x-SuperScale_RPLKSR_S` V2 entrenado sobre un corpus limpio. Los detalles concretos del dataset de entrenamiento (número de tokens, composición, uso de RLHF/DPO) no están disponibles en la información proporcionada. Los motores TensorRT usan un perfil dinámico de 512×512 a 1280×1280 en espacio latente con un bucle ONNX de 16 pasos para la atención intermedia, lo que reduce el workspace temporal en aproximadamente 2,3 GB.

## Capacidades

- Decodificación de latentes 2D a píxeles en espacio de 16 canales (Wan2.1 / Qwen-Image / Anima).
- Decodificación directa a 2K nativa (2048×2048 y 1664×2432) en las variantes `anime2x` y `real2x`, sin upscaler externo.
- Refinado 1x con la variante `sharp` para mayor nitidez.
- Compatible con cualquier sampler, número de pasos, CFG y LoRA, sin necesidad de feature tap del DiT.
- Doble backend autodetectado: PyTorch FP16 (`.safetensors`) y TensorRT FP16 (`.engine`).
- Fallback automático a BF16/FP32 ante salidas no finitas o en GPUs GTX 16xx.
- Integración nativa con SD WebUI Forge-Neo (extensión `sd-forge-anima-pixel-decoder.zip`) y ComfyUI (nodos `ComfyUI-Anima-NoVAE-PixelDecoder-Beta.zip`).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Generación de imagen en ComfyUI sin VAE pesado: sustituir el nodo de decodificación VAE por `Qwen2D PiD / Anima Pixel Decode (Beta)` directamente tras el `KSampler`, reduciendo el pico de VRAM de 2,85 GB a 289 MB en 1K y a 524 MB en 2K.
- Despliegue en GPUs de gama media o consumer: el decodificador cabe en GPUs con poca VRAM gracias a su tamaño de 48-49 MiB y a un pico de 289 MB en 1K, permitiendo generar imágenes en equipos donde el VAE 3D de 242 MiB no cabría junto al modelo principal.
- Generación nativa a 2K en producción: con las variantes `anime2x` o `real2x` se obtiene una imagen de 2048×2048 en 342-345 ms en PyTorch FP16 o 161-169 ms en TensorRT, eliminando la necesidad de un upscaler externo en el pipeline.
- Flujos de trabajo de anime y 2.5D: la variante `anime2x` está optimizada para anime/2.5D con `2x-AnimeSharpV4_RCAN` V2, adecuada para pipelines de ilustración donde se requiere preservar tramas de semitonos y líneas finas.
- Flujos fotorrealistas y CGI 3D: la variante `real2x` con SSAA de `4xNomosWebPhoto` y `4xPurePhoto` está pensada para render fotorrealista y CGI, con métricas de 37,09 dB en DSLR1 y 35,93 dB en AnimaReal.
- Inferencia de baja latencia con TensorRT: los motores precompilados para RTX 30/40/50 con TensorRT 10.16 permiten decodificar 1K en 79-99 ms y 2K en 148-169 ms, adecuado para servicios de generación de imagen con requisitos de latencia estrictos.
- Integración en pipelines de CI/CD de generación de imagen: al ser un decodificador ligero y determinista con backend PyTorch o TensorRT, puede empaquetarse en contenedores para pruebas de regresión visual o generación por lotes.

## Benchmarks y rendimiento

| Metrica | qwen2d_fullpid (1x) | qwen2d_fullpid_sharp (1x) | qwen2d_fullpid_anime2x (2x) | qwen2d_fullpid_real2x (2x) |
|---|---|---|---|---|
| Tamano | 48,29 MiB | 48,94 MiB | 49,15 MiB | 49,15 MiB |
| PyTorch FP16 1K (tiempo / VRAM pico) | 135 ms / 289 MB | 172 ms / 289 MB | — | — |
| PyTorch FP16 2K (tiempo / VRAM pico) | — | — | 342 ms / 524 MB | 345 ms / 524 MB |
| TensorRT FP16 1K (tiempo) | 99 ms (local 84 ms) | 114 ms | — | — |
| TensorRT FP16 2K (tiempo) | — | — | 161 ms | 169 ms (local 148 ms) |
| Paridad FP16 vs FP32 | 70-74 dB | no disponible | no disponible | no disponible |
| Paridad vs 2D QwenVAE | 54,81 dB | no disponible | no disponible | no disponible |
| Metricas de calidad | — | Core12 46,35 dB / RealPhoto 49,88 dB | Core12 40,87 dB / Hard 39,47 dB / Bridal 41,89 dB | DSLR1 37,09 dB / AnimaReal 35,93 dB / Anima3DCG 34,31 dB |
| Paridad TensorRT vs PyTorch FP16 | 63,94 dB | 63,75 dB | 64,67 dB | 64,09 dB |

Motores TensorRT FP16 (RTX 30/40/50, TensorRT 10.16):

| Motor | Tamano | Escala | Workspace temporal 1K / 2K | Cuadrado 1024 / 2048 | Retrato 832×1216 / 1664×2432 |
|---|---|---|---|---|---|
| `qwen2d_fullpid_trt10.16_rtx30_50_fp16.engine` | 61,2 MiB | 1x | 960 MB | 88,2 ms | 86,6 ms |
| `qwen2d_fullpid_sharp_trt10.16_rtx30_50_fp16.engine` | 63,2 MiB | 1x | 1152 MB | 100,3 ms | 97,4 ms |
| `qwen2d_fullpid_anime2x_trt10.16_rtx30_50_fp16.engine` | 63,7 MiB | 2x | 2240 MB | 143,6 ms | 145,6 ms |
| `qwen2d_fullpid_real2x_trt10.16_rtx30_50_fp16.engine` | 64,0 MiB | 2x | 2240 MB | 151,2 ms | 150,7 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es de lenguaje. Las métricas disponibles son de reconstrucción/paridad de imagen (dB) y de latencia y VRAM.

## Requisitos de hardware

- VRAM estimada en inferencia: 289 MB de pico en 1K con PyTorch FP16; 524 MB de pico en 2K con las variantes 2x. En TensorRT, el workspace temporal es de 960-1152 MB en 1K y de 2240 MB en 2K, liberado inmediatamente tras la decodificación, dejando unos 60 MB residentes.
- GPUs recomendadas: RTX 30/40/50 para los motores TensorRT precompilados (`AMPERE_PLUS`, TensorRT 10.16). Cualquier GPU con soporte CUDA puede usar el backend PyTorch FP16.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~300 MB de VRAM libre en 1K y ~525 MB en 2K. En GTX 16xx se activa automáticamente el fallback a BF16/FP32.
- Opciones de despliegue: PyTorch FP16 mediante `.safetensors`, TensorRT FP16 mediante `.engine`, extensión SD WebUI Forge-Neo, nodos ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un decodificador de imagen).
- Latencia y throughput: 1K en 79-135 ms según backend y GPU; 2K en 148-345 ms. El throughput no se especifica en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Escala | VRAM pico 1K | Latencia 1K | Licencia |
|---|---|---|---|---|---|
| Qwen2D PiD (`qwen2d_fullpid`) | 48,29 MiB | 1x | 289 MB | 135 ms PyTorch / 99 ms TRT | Apache 2.0 |
| VAE 3D Wan/Qwen (referencia) | 242 MiB | 1x | ~2,85 GB | no disponible | no disponible |
| Legacy V2 (referencia del autor) | 71,4 MiB | 1x | no disponible | no disponible | no disponible |
| `anima_pid_basic` (legacy V1) | 88,83 MiB | 1x | 240 MB | ~10 ms | Apache 2.0 |

La comparativa se limita a las referencias incluidas en la model card. No se dispone de datos de otros decodificadores externos comparables.

## Limitaciones y advertencias

- Solo es compatible con modelos que compartan el espacio latente de 16 canales de Wan2.1 / Qwen-Image; no funciona con latentes de otros VAEs.
- No es un modelo de lenguaje ni de propósito general: no genera texto, no soporta tool calling ni agentes.
- Los motores TensorRT requieren `tensorrt==10.16.*` y GPUs RTX 30/40/50 (`AMPERE_PLUS`); en otras GPUs debe usarse el backend PyTorch.
- El modelo legacy V1 `anima_pid_basic.safetensors` requiere feature tap del DiT de Anima-2B y se mantiene solo por compatibilidad; no se recomienda para nuevos despliegues.
- Los archivos Lite INT8 fueron retirados; los plugins mantienen compatibilidad hacia atrás si se conservan localmente.
- La paridad de los motores TensorRT frente a PyTorch FP16 es de ~63-65 dB, inferior a la paridad FP16 vs FP32 del backend PyTorch (70-74 dB), por lo que puede haber diferencias menores en la salida.
- Los nodos de ComfyUI están marcados como Beta.
- No se dispone de información sobre sesgos, idiomas ni datos de entrenamiento del decodificador.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
- Modelo base Anima: https://huggingface.co/circlestone-labs/Anima
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
