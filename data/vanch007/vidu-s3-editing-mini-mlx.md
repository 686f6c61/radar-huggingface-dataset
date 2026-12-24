# vanch007/Vidu-S3-Editing-Mini-mlx

## Resumen

Vidu S3 Editing Mini MLX es una conversión y cuantización del modelo de edición de vídeo Vidu S3 (variante Editing Mini, resolución 512p y 1080p) al formato nativo de Apple MLX para ejecución offline en Apple Silicon. Lo publica el perfil de Hugging Face `vanch007`, que también mantiene el CLI de inferencia `vidu-s3-mlx` y el port desde `shengshu-ai/Vidu-S3`. El modelo resuelve edición vídeo-a-vídeo guiada por prompt de texto e imágenes de referencia (sujeto y fondo), sin depender de servicios en la nube.

El repositorio agrupa los cinco componentes necesarios para el pipeline completo (backbone, refiner, text encoder, VAE de Wan2.2 y decoder LightVAE) con las modulaciones AdaLN precalculadas. El tamaño total del repo es de 17,6 GB, con pesos en `safetensors` en disposición MLX (`NDHWC`/`NHWC`), cuantizados en 4 y 8 bits afín (`group_size=64`). Es relevante ahora para desarrolladores que quieran evaluar edición de vídeo local en Mac con modelado temporal causal, sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT/vídeo transformer con cuantización MLX y difusión; componentes: backbone, refiner, text encoder T5Gemma encoder-only, VAE causal 3D y decoder LightVAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine (gs=64) en backbone y text encoder; 8-bit MLX affine (gs=64) en refiner; BF16 en VAE y LightVAE; FP32 en `upscaler.*` del refiner |
| Idiomas soportados | no disponible |
| Licencia | `vidu-s3-community-model-license` (con restricciones territoriales, de uso comercial y de redifusión; componentes de terceros con Apache 2.0 y Gemma Terms of Use) |
| Formato de pesos | `safetensors` en layout MLX (`NDHWC`/`NHWC`), librería `mlx` |

Desglose de componentes del repo (17,6 GB totales, ~16,3 GiB según la model card):

| Directorio | Origen | Format/precisión | Tamano |
|---|---|---|---|
| `editing_mini_backbone/` | `GensPI/Vidu-S3` | 4-bit MLX affine + AdaLN precalculado | ~5,0 GiB |
| `editing_refiner/` | `GensPI/Vidu-S3` | 8-bit MLX affine + AdaLN precalculado; `upscaler.*` FP32 | ~4,9 GiB |
| `text_encoder/` | `google/t5gemma-9b-9b-prefixlm-it` (encoder + tokenizer) | 4-bit MLX affine | ~6,1 GiB |
| `wan22_vae/` | `Wan-AI/Wan2.2-TI2V-5B` (`Wan2.2_VAE.pth` encoder) | BF16 NDHWC causal 3D encoder | ~286 MiB |
| `lightvae/` | `GensPI/Vidu-S3` (`decoder.safetensors` EMA student) | BF16 NDHWC, decoder streaming con poda del 75 % | ~67 MiB |

## Arquitectura y entrenamiento

La model card no documenta detalles de entrenamiento (tokens, dataset, RLHF/DPO). Lo que sí detalla son las transformaciones para la conversión a MLX: descompactado de checkpoints upstream INT8/W4A8, conversión de pesos PyTorch `Conv3d`/`Conv2d` (`O,I,...`) y parámetros `RMS_norm` de Wan2.2 al layout nativo de MLX (`NDHWC`/`NHWC`), cuantización afín 4-bit en backbone y text encoder y 8-bit en refiner, eliminación de pesos de Audio/Avatar no usados en los componentes de editing y extracción del slice encoder-only de `t5gemma-9b-9b-prefixlm-it`. Se precálculan las tensores de modulación AdaLN (`x_modulation`, `c_modulation`, `final_layer.scale`) y se eliminan `adamod` y `timestep_embed` (`precomputed_adaln: true`). El text encoder y tokenizer de T5Gemma están bajo Gemma Terms of Use y Gemma Prohibited Use Policy.

El modelo base documentado es `GensPI/Vidu-S3` (rama `editing-mini`), con dependencias de Wan2.2-TI2V-5B para el VAE y de T5Gemma 9B/9B prefixlm-it para el encoder textual. No se documentan innovaciones de entrenamiento adicionales (RLHF, DPOS, decodificación especulativa, attention linear) en la model card.

## Capacidades

- Edición vídeo-a-vídeo (pipeline `video-to-video`) guiada por prompt de texto y por una o varias imágenes de referencia (sujeto y fondo).
- Generación de salidas en dos resoluciones: 512p (perfil rápido con `--skip-refiner`) y 1080p (pipeline completo con refiner), y control de duración (`--duration`, ejemplo de 5,0 s).
- Componente text encoder basado en T5Gemma (`google/t5gemma-9b-9b-prefixlm-it`), en modo encoder-only y cuantizado a 4 bits.
- VAE causal 3D (encoder de Wan2.2-TI2V-5B) y decoder streaming LightVAE con poda del 75 %, orientados a inferencia offline.
- Modo de bajo consumo opcional (`--keep-quantized`) para mantener el footprint de 4/8 bits en RAM durante la inferencia.
- Ejecución offline en Apple Silicon mediante el CLI `vidu-s3-mlx`.
- Soporte de tool calling, function calling, agentes, visión y audio: no disponible (no figura en la model card).

## Casos de uso

- Edición local de vídeo en Mac: sustituir el sujeto de un vídeo manteniendo el fondo, pasando `--video source.mp4 --reference-image subject.png --reference-image background.png --prompt-file prompt.txt`. Adecuado porque el pipeline está portado a MLX y preparado para Apple Silicon sin GPU dedicada.
- Prototipado rápido en 512p: usar `--skip-refiner` para vistas previas con la menor latencia medida (0,5 s de vídeo en 33,00 s en M3 Max), antes de lanzar el render final 1080p.
- Render final 1080p con refiner: pipeline completo con `editing_refiner` a 8 bits y `upscaler.*` en FP32; en M3 Max 128 GB se midió 0,5 s en 72,35 s.
- Pipelines privados y sin Internet: el repo agrupa los cinco componentes y el CLI admiten ejecución completamente offline, útil en entornos con restricciones de datos o sin acceso a APIs externas.
- Integración en herramientas de postproducción: el CLI acepta prompt en fichero y salida a ruta (`--output`), lo que permite encadenarlo desde scripts de un pipeline de vídeo existente en macOS.
- Evaluación comparativa de modelado temporal: el modelo permite medir ergonomía de inferencia local (por ejemplo, se documenta `pixel MAE = 0.000/255` frente a una baseline MLX preoptimización) y tiempos por chunk de backbone (3,35–4,81 s/chunk) y refiner (11,37–12,47 s/chunk).
- Casos con requisitos de bajo consumo de RAM: `--keep-quantized` mantiene un pico MLX de 6,70 GiB con refiner a 12,77–13,10 s/chunk, útil en equipos Apple Silicon con memoria unificada más limitada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad específicos de edición de vídeo. Los únicos datos numéricos proporcionados son de rendimiento y fidelidad de conversión en Apple M3 Max (128 GB):

| Metrica | Valor |
|---|---|
| Salida 512p de 0,5 s | 33,00 s |
| Salida 1080p de 0,5 s | 72,35 s |
| Fidelidad vs baseline MLX preoptimización | `pixel MAE = 0.000/255` |
| Backbone steady-state | 3,35–4,81 s/chunk |
| Refiner steady-state | 11,37–12,47 s/chunk |
| Refiner con `--keep-quantized` | 12,77–13,10 s/chunk, pico MLX 6,70 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, VBench, etc.) en la información disponible.

## Requisitos de hardware

- Chip y memoria: Apple Silicon. Las mediciones de referencia se hicieron en un Apple M3 Max con 128 GB de memoria unificada.
- Memoria total: repositorio de 17,6 GB (~16,3 GiB según la model card). En modo `--keep-quantized` el pico MLX del refiner se reduce a 6,70 GiB.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el repositorio está orientado a Apple Silicon vía MLX y no documenta uso en CUDA.
- Despliegue: CLI propio `vidu-s3-mlx` (instalable con `git clone`, `pip install -e .`), descarga con `hf download` y ejecución offline mediante `vidu-s3-mlx edit`. Otros motores (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput medidos: 0,5 s de 512p en 33,00 s; 0,5 s de 1080p en 72,35 s; backbone 3,35–4,81 s/chunk; refiner 11,37–12,47 s/chunk (12,77–13,10 s/chunk en modo `--keep-quantized`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Vidu S3 Editing Mini MLX (`vanch007/Vidu-S3-Editing-Mini-mlx`) | Persona/vídeo-to-vídeo transformer cuantizado MLX | no disponible (repo 17,6 GB) | no disponible | Medido en M3 Max 128 GB: 512p 0,5 s en 33,00 s; 1080p 0,5 s en 72,35 s | `vidu-s3-community-model-license` | Hugging Face + CLI `vidu-s3-mlx` |
| Vidu S3 (`GensPI/Vidu-S3`) | Modelo base upstream de editing | no disponible | no disponible | no disponible | licencia upstream | Hugging Face |
| Wan2.2-TI2V-5B | Modelo de difusión de vídeo a imagen y texto | nombre de modelo con 5B (no confirmado en la información proporcionada) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| T5Gemma 9B/9B prefixlm-it | Modelo de lenguaje | 9B/9B (nombre de modelo) | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

Nota: no hay comparación de rendimiento entre modelos publicada; las cifras de Wan2.2 y T5Gemma son solo referencias a los componentes base.

## Limitaciones y advertencias

- Licencia con restricciones: `vidu-s3-community-model-license` incluye territorios excluidos/territorios aplicables, requisitos de atribución ("This product is based on Vidu S3."), umbrales de ingresos comerciales y política de uso aceptable (Exhibit A). Revisar `LICENSE`, `NOTICE` y `THIRD_PARTY_NOTICES.md` antes de usarlo en producción o redistribuirlo.
- Componentes de terceros con licencias propias: Wan2.2 VAE/LightVAE bajo Apache 2.0 y T5Gemma text encoder/tokenizer bajo Gemma Terms of Use y Gemma Prohibited Use Policy.
- Plataforma: solo Apple Silicon/MLX; no hay datos ni soporte documentado para CUDA o GPUs dedicadas.
- Rendimiento por chunk elevado (refiner 11,37–12,47 s/chunk), con impacto en tiempos de render en producciones largas.
- Calidad de edición, sesgos, riesgo de alucinación y fidelidad temporal: no disponible; no se han publicado evaluaciones cualitativas ni benchmarks en la información facilitada.
- Idiomas soportados: no disponible. Aunque el text encoder es T5Gemma it, la model card no especifica idiomas de prompts admitidos.
- Detalles de entrenamiento (datos, tokens, RLHF/DPO) no disponibles en la información proporcionada.
- Dependencia de versión del CLI `vidu-s3-mlx` y del pipeline de conversión: los pesos llevan AdaLN precalculado (`precomputed_adaln: true`) y pueden no cargar en implementaciones que esperen `adamod`/`timestep_embed`.
- Repositorio con muy poca adopción (0 descargas y 0 likes en el momento de la consulta), lo que reduce la evidencia comunitaria de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Vidu-S3-Editing-Mini-mlx
- Repositorio del CLI de inferencia: https://github.com/vanch007/vidu-s3-mlx
- Repositorio upstream de Vidu S3: https://github.com/shengshu-ai/Vidu-S3
- Modelo base GensPI/Vidu-S3: https://huggingface.co/GensPI/Vidu-S3
- Componente VAE Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Text encoder T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Términos de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- Perfil del autor en X: https://x.com/vanchYe
