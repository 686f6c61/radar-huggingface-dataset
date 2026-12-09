# Nickname4th/qwen-image-2.1-turbo-mlx-het-ane

## Resumen

Este repositorio no contiene un modelo de pesos nuevos, sino una receta de aceleración y una tarjeta de benchmarks para `mlx-het-turbo`, una herramienta de código abierto (Apache-2.0) orientada a la inferencia de modelos de texto-a-imagen sobre Apple Silicon. El repositorio se apoya en el checkpoint `OsaurusAI/Qwen-Image-2.1-Turbo-mflux-8bit`, un adaptador de 8 bits del modelo base `Qwen/Qwen-Image-2.1` de Qwen, y no redistribuye los pesos originales: los descubre automáticamente en el sistema de archivos del usuario (`models/`, `MLX_HET_TURBO_MODELS_DIR` o la caché de Hugging Face).

La propuesta técnica es la co-ejecución heterogénea entre la GPU Metal (a través de MLX) y el Neural Engine (ANE) de los chips Apple Silicon. Para ello reparte los tokens de las capas QKV y SwiGLU entre ambos motores mediante `IOSurface` y `mx.from_dlpack`, con un traspaso medido de 0,07 ms y sin necesidad de Xcode. Además, incorpora dos optimizaciones relevantes: el streaming del codificador de texto `Qwen3-VL` (~8B) desde NVMe con `madvise(MADV_SEQUENTIAL)`, liberando 8,8 GB de memoria unificada antes del denoising del DiT, y un VAE FP16 en formato NHWC con escalado radix-2 (`α = 2⁻⁵`) que evita el desbordamiento de activaciones a 1024×1024.

El interés actual del repositorio reside en que documenta aceleraciones de entre 2,43× y 9,97× frente a `mflux` sin modificar sobre un mismo equipo (M3 Max de 36 GB), con fidelidad verificada frente a FP32 (hasta 61,3 dB PSNR y 0,9998 SSIM en el VAE). Es, por tanto, material de referencia para quien quiera ejecutar Qwen-Image-2.1-Turbo en macOS con rendimiento competitivo y sin swap.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Receta de aceleración sobre un pipeline de difusión (DiT) con codificador de texto `Qwen3-VL` (~8B) y VAE `Qwen21VAE`; partición de cómputo entre Metal GPU (MLX) y ANE (CoreML INT8) |
| Parámetros totales | No disponible (el repositorio no redistribuye pesos; depende del checkpoint base `Qwen-Image-2.1-Turbo-mflux-8bit`) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de texto-a-imagen; no se documenta ventana de contexto) |
| Tipos de cuantización | Pesos base en 8 bits (mflux-8bit); partición ANE en INT8 con chunking en SRAM; VAE en FP16 (con escalado interno) y referencia FP32 para validación |
| Idiomas soportados | No disponibles (el pipeline es texto-a-imagen; el codificador `Qwen3-VL` es multilingüe, pero no se documenta el conjunto soportado) |
| Licencia | Apache-2.0 |
| Formato de pesos | No se redistribuyen pesos; el checkpoint base se consume en formato MLX/mflux de 8 bits. La receta exporta artefactos CoreML para ANE |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es una capa de ejecución y orquestación sobre `Qwen-Image-2.1-Turbo` (adaptador Turbo del modelo base `Qwen/Qwen-Image-2.1`), que a su vez es un modelo de difusión con transformer (DiT) para generación de imágenes condicionada por texto. La contribución técnica se concentra en tres mecanismos. Primero, la co-ejecución zero-copy entre Metal GPU y ANE: las 32 capas QKV y SwiGLU se reparten por tokens entre MLX y un modelo CoreML INT8 troceado en SRAM, comunicados vía `IOSurface` y `mx.from_dlpack` con un handoff de 0,07 ms; la compilación CoreML se hace con `MLModel.compileModel(at:)`, sin Xcode. Segundo, el streaming en solo lectura del codificador de texto `Qwen3-VL` (~8B) desde NVMe en 4 capas con `madvise(MADV_SEQUENTIAL)`, liberándolo antes del denoising del DiT para ahorrar 8,8 GB de memoria unificada y evitar swap. Tercero, un VAE puro NHWC en FP16 con escalado equivariante de escala `α = 2⁻⁵` aplicado antes de `up_blocks[3:]`, aprovechando que `RMSNorm(αx) ≡ RMSNorm(x)` para eliminar el desbordamiento de activaciones FP16 (>65.504) a 1024×1024, con 61,3 dB PSNR y 0,9998 SSIM frente a FP32.

No se documentan en la información disponible detalles sobre el dataset de entrenamiento del modelo base, número de tokens, ni si hubo RLHF/DPO, ya que el repositorio es una receta de inferencia y no una tarjeta de entrenamiento. La innovación destacable es la planificación heterogénea GPU+ANE con decodificación SigmaTaylorSeer en modo rápido (4/8 pasos) y modo exacto (8/8 pasos sin pérdida).

## Capacidades

- Generación de imágenes texto-a-imagen a resoluciones de 512×512, 768×768 y 1024×1024.
- Ejecución acelerada en Apple Silicon mediante co-ejecución Metal GPU + Neural Engine (ANE).
- Streaming del codificador de texto `Qwen3-VL` (~8B) desde NVMe con liberación de memoria antes del denoising.
- Dos modos de inferencia: rápido (`4/8` SigmaTaylorSeer) y exacto (`8/8` zero-loss), con fidelidad medida frente a FP32.
- Exportación de artefactos CoreML para ANE con `mlx-het-turbo export-ane --model qwen21 --workers 4`.
- Calibración previa del entorno con `mlx-het-turbo calibrate`.
- Servidor local (`make serve`) y aplicación nativa SwiftUI para macOS (`make app`, release v0.4.0).
- Descubrimiento automático del checkpoint base en `models/`, `MLX_HET_TURBO_MODELS_DIR` o `~/.cache/huggingface/hub`.
- No se documentan capacidades de tool calling, agentes, audio ni thinking mode (no aplica a un pipeline texto-a-imagen).

## Casos de uso

- Generación de imágenes en local en Mac: un desarrollador con un M3 Max de 36 GB puede generar imágenes a 1024×1024 en 50,88 s en modo exacto (36,08 s en modo rápido), sin depender de servicios en la nube y con 0 swap.
- Prototipado rápido de assets visuales: el modo rápido a 512×512 (7,19 s) permite iterar sobre prompts y composiciones en bucles de diseño sin esperas largas.
- Integración en aplicaciones macOS nativas: la app SwiftUI incluida y el servidor local (`make serve`) permiten exponer la generación de imágenes a herramientas de escritorio o flujos internos.
- Investigación en co-ejecución GPU+ANE: el repositorio y el dataset de benchmarks (`Nickname4th/apple-silicon-het-benchmarks`) sirven para reproducir y extender experimentos de planificación heterogénea en Apple Silicon.
- Validación de fidelidad numérica: el VAE con escalado radix-2 y las métricas PSNR/SSIM frente a FP32 permiten auditar la pérdida de calidad de pipelines FP16 en producción.
- Despliegue en equipos con memoria unificada limitada: el streaming del codificador de texto libera 8,8 GB antes del denoising, lo que hace viable el pipeline en configuraciones de 36 GB sin swap thrashing.
- Benchmarking comparativo de runtimes: la tabla de latencias frente a `mflux` sin modificar facilita comparar alternativas de inferencia en el mismo hardware.

## Benchmarks y rendimiento

Resultados end-to-end en un M3 Max de 36 GB, comparados con `mflux` sin modificar en el mismo equipo:

| Resolución | Rápido (`4/8` SigmaTaylorSeer) | Exacto (`8/8` zero-loss) | `mflux` stock | RAM pico | Fidelidad (exacto) |
|---|---:|---:|---:|---:|---|
| 512×512 | 7,19 s (9,97×) | 13,83 s (5,18×) | 71,70 s | 15,94 GB (0 swap) | 39,65 dB / 0,9950 SSIM |
| 768×768 | 14,29 s (7,69×) | 24,37 s (4,51×) | 109,88 s | 17,41 GB (0 swap) | 41,75 dB / 0,9968 SSIM |
| 1024×1024 | 36,08 s (3,43×) | 50,88 s (2,43×) | 123,73 s | 19,47 GB (0 swap) | 37,79 dB / 0,9936 SSIM |

Fidelidad del VAE FP16 con escalado radix-2 frente a FP32: 61,3 dB PSNR y 0,9998 SSIM. Handoff GPU↔ANE medido en 0,07 ms. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- RAM unificada: pico medido de 15,94 GB a 512×512, 17,41 GB a 768×768 y 19,47 GB a 1024×1024, con 0 swap en un equipo de 36 GB.
- Hardware de referencia: Apple M3 Max de 36 GB. El blog del autor menciona también M4 y M5, pero no se aportan cifras concretas para esos chips en la información disponible.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; la receta está diseñada para Apple Silicon (Metal + ANE).
- ¿Cabe en GPU de consumo? No aplica en el sentido tradicional; el requisito es un Mac con memoria unificada suficiente (referencia: 36 GB).
- Despliegue: `mlx-het-turbo` (CLI), servidor local con `make serve`, app nativa SwiftUI con `make app` (release v0.4.0), y exportación CoreML para ANE con `mlx-het-turbo export-ane`.
- Dependencias: MLX, CoreML, `mflux`, y el checkpoint `OsaurusAI/Qwen-Image-2.1-Turbo-mflux-8bit` disponible localmente o en la caché de Hugging Face.
- Latencia y throughput: ver tabla de benchmarks; no se documenta throughput en imágenes por segundo más allá de las latencias por imagen indicadas.

## Comparativa con modelos similares

| Modelo / receta | Tipo | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlx-het-turbo` sobre Qwen-Image-2.1-Turbo (este repo) | Receta de aceleración GPU+ANE | Hasta 1024×1024 | 36,08 s (rápido) / 50,88 s (exacto) a 1024×1024 en M3 Max 36 GB | Apache-2.0 | Hugging Face + GitHub |
| `mflux` sin modificar (stock) | Runtime MLX para difusión | Hasta 1024×1024 | 123,73 s a 1024×1024 en el mismo equipo | No disponible en la información | Referencia comparativa del propio repo |
| Checkpoint base `OsaurusAI/Qwen-Image-2.1-Turbo-mflux-8bit` | Pesos cuantizados 8-bit | No disponible | No disponible de forma aislada | No disponible en la información | Hugging Face |
| Modelo base `Qwen/Qwen-Image-2.1` | Modelo de difusión texto-a-imagen | No disponible | No disponible | No disponible en la información | Hugging Face |

No se dispone de datos para comparar con otras familias de modelos texto-a-imagen (por ejemplo, Stable Diffusion o Flux) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no redistribuye pesos: requiere descargar y disponer del checkpoint `OsaurusAI/Qwen-Image-2.1-Turbo-mflux-8bit` de forma independiente, sujeto a su propia licencia.
- Diseñado exclusivamente para Apple Silicon (Metal + ANE); no es portable a GPU NVIDIA/AMD ni a CPU genérica sin reescritura.
- Los benchmarks se han medido en un único equipo de referencia (M3 Max de 36 GB); el rendimiento en M1, M2, M4 o M5 puede diferir y no se documenta.
- El modo rápido (`4/8` SigmaTaylorSeer) introduce pérdida respecto al modo exacto; la fidelidad reportada corresponde al modo exacto.
- El VAE FP16 con escalado radix-2 se valida frente a FP32 con PSNR/SSIM, pero no se documentan métricas de calidad perceptual de imagen (FID, CLIP score).
- No se documentan sesgos del modelo base ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación visual (artefactos, texto mal renderizado) inherente a los modelos de difusión; no cuantificado en la información disponible.
- Sin datos sobre idiomas soportados por el pipeline ni sobre rendimiento con prompts no ingleses.
- La licencia Apache-2.0 cubre la receta, pero el uso comercial del modelo base y del checkpoint depende de sus respectivas licencias, no detalladas aquí.
- El proyecto está en fase temprana (0 descargas, 0 likes en el momento de la consulta) y la versión de la app es v0.4.0; la estabilidad en producción no está avalada por un historial amplio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Nickname4th/qwen-image-2.1-turbo-mlx-het-ane
- Checkpoint base (8-bit): https://huggingface.co/OsaurusAI/Qwen-Image-2.1-Turbo-mflux-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- GitHub del proyecto: https://github.com/LiuTianjie/mlx-het-turbo
- Dataset de benchmarks: https://huggingface.co/datasets/Nickname4th/apple-silicon-het-benchmarks
- Blog técnico: https://huggingface.co/blog/Nickname4th/mlx-het-turbo-m3-max
- Informe técnico (PDF): https://doi.org/10.5281/zenodo.24894431
