# NekoPatsu/QwenVAE-to-PixelDecoder

## Resumen

Qwen2D PiD (`v7.0`) es una familia de decodificadores de píxeles neuronales 2D puros desarrollada por NekoPatsu, empaquetada como sustituta ligera del VAE 3D de Wan2.1/Qwen-Image. Resuelve un cuello de botella concreto en pipelines de generación de imagen: el VAE original pesa 242 MB y consume unos 2,85 GB de VRAM durante la decodificación, mientras que estos decodificadores ocupan entre 24,8 y 61,5 MiB y piden entre 270 y 751 MB de VRAM en pico. La idea clave es que todos los modelos que comparten el espacio latente de 16 canales de Wan2.1/Qwen-Image (Anima 2B, Anima-2.9B, Anima Turbo, Krea-2, Qwen-Image y el propio Wan2.1) pueden decodificar con ellos sin tocar características del DiT.

La suite se organiza en dos escalones (Lite, alrededor de 25 MiB, y Full, hasta 61,5 MiB) y tres variantes por escalón: base 1×, refinador 1× (`sharp`) y decodificación directa 2× (`smooth2x`, `anime2x`, `real2x`). Es relevante ahora porque elimina la necesidad de un upscaler externo en cadena y reduce la latencia y la huella de memoria en flujos Forge-Neo y ComfyUI, con decodificación 2K nativa declarada por debajo de 260 ms en la variante Full.

El repositorio está etiquetado como `tensorrt` y contiene pesos en `safetensors`, licencia Apache 2.0 y un tamaño total de 1,9 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decodificador de píxeles 2D puro (`arch: qwen2d_pid`), con streaming horizontal por tiras y halos exactos en caché L2; decodificador 2D de un solo fotograma que refactoriza el VAE de Wan2.1/Qwen-Image sin componentes 3D |
| Parámetros totales | No disponible (el autor solo publica tamaños en MiB de fichero y `d=96, r=1` en la variante Lite) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantización | FP16 nativo en PyTorch; fallback automático a BF16/FP32 si la salida es no finita o con `--vae-in-fp32`; no se documentan cuantizaciones GGUF o INT8 |
| Idiomas soportados | No disponibles (modelo de imagen; la model card está en inglés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (repo etiquetado con librería `tensorrt`) |

Tamaños por variante:

| Fichero | Escala | Tamaño | VRAM pico (832×1216 / 1024×1024) |
|---|---|---|---|
| `qwen2d_fullpid.safetensors` | 1× | 48,29 MiB | 291 MB |
| `qwen2d_fullpid_sharp.safetensors` | 1× refino | 48,92 MiB | 295 MB |
| `qwen2d_fullpid_smooth2x.safetensors` | 2× | 61,49 MiB | 728 MB |
| `qwen2d_fullpid_anime2x.safetensors` | 2× | 61,49 MiB | 728 MB |
| `qwen2d_fullpid_real2x.safetensors` | 2× | 61,49 MiB | 728 MB |
| `qwen2d_litepid.safetensors` | 1× | 24,83 MiB | 270 MB |
| `qwen2d_litepid_sharp.safetensors` | 1× refino | 25,47 MiB | 270 MB |
| `qwen2d_litepid_smooth2x.safetensors` | 2× | 25,76 MiB | 623 MB |
| `qwen2d_litepid_anime2x.safetensors` | 2× | 25,76 MiB | 623 MB |
| `qwen2d_litepid_real2x.safetensors` | 2× | 25,76 MiB | 623 MB |

## Arquitectura y entrenamiento

El modelo es un decodificador neuronal 2D puro que reconstruye píxeles a partir de latentes de 16 canales. El autor lo describe como un refactor 2D de un solo fotograma del VAE 3D de Wan2.1/Qwen-Image, por lo que no requiere acceder a características internas del DiT (`zero DiT feature tap`). La implementación en inferencia usa un streaming horizontal por tiras con fusionado `1/2 → 1/1` y halos exactos en caché L2, lo que según el autor da un error de costura de `0.000000`, y aplica `F.rms_norm` bajo CUDA. Las variantes Lite se describen como "Pure-FP16 Lite Base" con `d=96, r=1`, por lo que el grosor de la red es sensiblemente menor que en la suite Full.

El entrenamiento combina destilación por canales a cuatro escalas y destilación de profesores de superresolución. Las variantes Full de 1× declaran una paridad de 52,89 dB (PNG de 8 bits) frente a WanVAE y una coincidencia FP16 frente a FP32 de entre 70 y 78 dB. El refinador `sharp` se entrena contra `1x-SuperScale_RPLKSR_S` como profesor en FP32, con `+500N` de datos no vistos a 1K y 2K. Las variantes 2× de la suite Full usan una mezcla `v5_hybrid2k` con proporciones declaradas 3D:2D = 8:2 (o 9:1 en `anime2x`) y 1K:2K = 7:3, con `3.000 + 500N × 2` muestras; los profesores son `remacri_extrasmoother` para `smooth2x`, `2x-AnimeSharpV4_RCAN` para `anime2x` y `4xNomos2_hq_drct-l` con `s4x=0.20` para `real2x`, todos con `blur33`. Las variantes Lite 2× se obtienen por destilación (`v4_bwopt`) desde las Full correspondientes. El conjunto de datos de la rama anime se cita como `curated-danbooru-2026 + niji`. No se documenta entrenamiento con RLHF/DPO, ni el número total de muestras de imagen para las variantes 1×.

## Capacidades

- Decodificación de latentes a píxeles en un solo paso para modelos con espacio latente de 16 canales de Wan2.1/Qwen-Image.
- Compatibilidad declarada con cualquier sampler, número de pasos, CFG y LoRA, además de con Anima 2B, Anima-2.9B, Anima Turbo, Krea-2, Qwen-Image y Wan2.1.
- Decodificación directa 2K (`1664×2432` y `2048×2048`) en las variantes 2× sin upscaler externo.
- Refinado 1× de detalle (`sharp_refine=2`) en las variantes `sharp`.
- Especialización por dominio: `smooth2x` para imagen general y supresión de artefactos de piel tipo "snakeskin", `anime2x` para arte 2D, 3D estilizado, 2.5D y cel shading, `real2x` para imagen realista.
- Calibración de color anclada al decodificador base (`ColorMAE` declarado entre 0,058 y 0,442 sobre 255 según variante).
- Integración en Forge-Neo y ComfyUI con `txt2img` extremo a extremo.
- Streaming por tiras con memoria acotada, útil para resoluciones grandes.
- No se declaran capacidades de texto, tool calling, agentes ni visión: es exclusivamente un decodificador de imagen.

## Casos de uso

- Sustitución del VAE en pipelines `txt2img`: decodificar el latente con `qwen2d_litepid` reduce la huella de memoria de generación en varios órdenes de magnitud frente a los 2,85 GB del VAE 3D, lo que permite entrenar lotes mayores o liberar VRAM en tarjetas de gama media.
- Generación directa en 2K sin upscaler: con `fullpid_smooth2x` o `anime2x` se obtiene `1664×2432` en 243-255 ms y 728 MB de pico, eliminando la etapa de reescalado post-proceso y la pérdida de coherencia que introduce.
- Flujos de anime y cel shading: `anime2x` está entrenado con datos de danbooru y niji y con profesor especializado en restauración de 1 canal; se usaría como decodificador final en pipelines de ilustración.
- Retrato fotorrealista y cosplay: `real2x` declara 49,91 dB en retrato 2K nativo y 46,70 dB en RealCosplay, por lo que encaja en flujos de fotografía generada donde las texturas de piel son críticas.
- Alta velocidad con calidad suficiente (`anime2x`/`real2x`) en `Lite`: 104-110 ms por 2K a 25,76 MiB y 623 MB de VRAM, adecuado para prototipado interactivo en ComfyUI o Forge-Neo.
- Despliegue en GPUs de gama media o GPUs con menos de 8 GB: las variantes Lite 1× (24,83 MiB, 270 MB pico) permiten decodificar 1K en tarjetas donde el VAE original no cabe holgadamente junto al DiT.
- Reducción de latencia extremo a extremo: el autor reporta `13,3-14,6 s` por `txt2img` completo (Anima BaseV10, 20 pasos, 832×1216, incluso saliendo a 2K) frente a `17,2 s` con WanVAE 1×, lo que se traduce en ahorro directo por imagen en producción.

## Benchmarks y rendimiento

Métricas de reconstrucción y latencia declaradas por el autor (no publicadas en benchmarks estándar como MMLU o HumanEval, no aplicables a un decodificador de imagen):

| Modelo | PSNR sobre bicúbico | ColorMAE (/255) | PSNR extra | Latencia 1K FP16 | Latencia 2K FP16 |
|---|---|---|---|---|---|
| `fullpid_smooth2x` | 46,71 dB (+10,00) | 0,260 | Retrato 3D 48,17 dB | 242,7-255,0 ms | 242,7-255,0 ms |
| `fullpid_anime2x` | 42,28 dB (+9,16) | 0,064 | — | 242,5-254,7 ms | 242,5-254,7 ms |
| `fullpid_real2x` | 42,75 dB (+7,65) | 0,058 | Retrato 2K 49,91 dB; RealCosplay 46,70 dB | 242,5-254,7 ms | 242,5-254,7 ms |
| `fullpid_sharp` | — | — | 46,551 dB (refinado 1×) | 150,6-157,6 ms | — |
| `fullpid` (base 1×) | — | — | 52,89 dB vs WanVAE (PNG 8 bits); 70-78 dB FP16 vs FP32 | 119,6-125,5 ms | — |
| `litepid_smooth2x` | 37,30 dB (+2,99) | 0,442 | — | 104,2-109,5 ms | 104,2-109,5 ms |
| `litepid_anime2x` | 34,12 dB (+2,83) | 0,360 | — | 104,2-109,5 ms | 104,2-109,5 ms |
| `litepid_real2x` | 35,16 dB (+2,43) | 0,351 | Retrato 2K 42,95 dB | 104,2-109,5 ms | 104,2-109,5 ms |
| `litepid` (base 1×) | — | — | Anime 40,80 dB; poros de piel 51,15 dB; error de costura 0,000000 | 67,4-71,1 ms | — |

Datos de proceso extremo a extremo: `txt2img` en Forge-Neo con `anima_baseV10`, 20 pasos y `832×1216` en `13,3-14,6 s` (incluyendo salida directa a `1664×2432`) frente a `17,2 s` con WanVAE 1×.

## Requisitos de hardware

- VRAM pico de inferencia: 270-295 MB para las variantes Lite 1× y Full 1×, y 623-751 MB para las variantes 2× (Lite y Full respectivamente).
- Comparativa de referencia: el VAE 3D de Wan/Qwen declara 2,85 GB de VRAM en decodificación, es decir, entre 4 y 10 veces más que esta suite.
- GPUs recomendadas: las variantes Lite y 1× caben con holgura en cualquier GPU consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070). Las variantes Full 2× (728 MB pico) son viables en RTX 4090 y en GPUs de datacenter (A100, H100) sin restricción de memoria, siempre que el DiT del modelo base acompañe.
- Compatibilidad específica: se documenta fallback automático a BF16/FP32 en GPUs GTX 16xx y cuando la salida es no finita, por lo que funciona en Turing sin tensor cores de FP16.
- Opciones de despliegue: Forge-Neo y ComfyUI (integración nativa declarada), PyTorch FP16 sin dependencias adicionales, con etiqueta de librería `tensorrt` en el repositorio.
- Latencia: 67-71 ms en 1K para la variante Lite base (832×1216 y 1024×1024); 104-110 ms para las Lite 2×; 120-126 ms para la Full 1×; 243-255 ms para las Full 2× a 2K nativo.
- Throughput: no disponible de forma explícita (solo latencias por imagen).

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / resolución | Rendimiento declarado | Licencia |
|---|---|---|---|---|---|
| Qwen2D PiD v7.0 (este) | Decodificador 2D puro, destilado | 24,8-61,5 MiB | 1K y 2K nativo | 34-48 dB PSNR, 67-255 ms | Apache 2.0 |
| VAE 3D de Wan2.1 / Qwen-Image | VAE 3D convolucional | 242 MB (2,85 GB VRAM pico) | 1K nativo | Referencia de paridad: 52,89 dB a 8 bits frente a `fullpid` | Apache 2.0 (según el proyecto Qwen-Image) |
| Bicúbico (upscaler clásico) | Interpolación no aprendida | — | Cualquiera | Base de comparación: hasta 10,00 dB por debajo de `fullpid_smooth2x` | Libre |
| `1x-SuperScale_RPLKSR_S` | Refinador 1× por superresolución | No disponible | 1× | Profesor del refinador `sharp` (46,551 dB) | No disponible |
| `remacri_extrasmoother`, `2x-AnimeSharpV4_RCAN`, `4xNomos2_hq_drct-l` | Upscalers 2×/4× externos | No disponibles | 2×/4× | Profesores de las variantes 2× | No disponibles |

No hay disponibles datos comparativos frente a otros decodificadores tipo TAESD o similares en la información proporcionada.

## Limitaciones y advertencias

- El modelo está acoplado al espacio latente de 16 canales de Wan2.1/Qwen-Image; no sirve para otros latentes (por ejemplo, SDXL o Flux) sin reentrenamiento.
- El repositorio registra 0 descargas y 3 likes, con fecha de creación el 2026-12-15, y está etiquetado como `tensorrt` aunque el uso descrito es PyTorch FP16; conviene verificar la ruta de ejecución antes de integrarlo.
- La model card está parcialmente truncada en la información disponible (la descripción de la variante `real2x` Lite y las secciones finales quedan cortadas), por lo que hay afirmaciones de calidad sin tabla de resultados completa.
- Los valores de PSNR y `ColorMAE` son métricas declaradas por el autor, calculadas sobre conjuntos internos (incluidos `curated-danbooru-2026` y `+500N` de datos no vistos); no hay evaluación independiente ni benchmarks de terceros.
- Las variantes Lite tienen una penalización notable de fidelidad (por ejemplo, `litepid_anime2x` está 8,16 dB por debajo de `fullpid_anime2x`); no son intercambiables si el criterio principal es calidad.
- Riesgo de sesgo estético: los profesores de superresolución (`remacri_extrasmoother`, `2x-AnimeSharpV4_RCAN`, `curated-danbooru-2026`) imprimen su estilo de reconstrucción y los sesgos de sus datasets de origen.
- Dependencia de `blur33` y de proporciones de mezcla 3D:2D declaradas: los resultados pueden degradarse con estilos fuera de la distribución de entrenamiento (ilustración no anime, arte abstracto, fotografía de producto).
- No se documentan requisitos de precisión numérica más allá del fallback a FP32/BF16, ni comportamientos en latentes obtenidos con LoRA fuertes o schedulers no probados.
- Licencia Apache 2.0: permite uso comercial y modificación siempre que se conserve el aviso de licencia; no hay restricciones adicionales declaradas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
- Modelo base Qwen-Image: https://huggingface.co/Qwen/Qwen-Image
- Modelo base Anima (circlestone-labs/Anima): https://huggingface.co/circlestone-labs/Anima
- README en chino del repositorio: `./README_zh.md` (referenciado en la model card; la URL pública de este fichero no está disponible en la información proporcionada)
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
