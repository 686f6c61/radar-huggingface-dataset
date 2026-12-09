# Nickname4th/z-image-turbo-mlx-het-ane

## Resumen

`Nickname4th/z-image-turbo-mlx-het-ane` es un repositorio de receta de aceleracion para Apple Silicon, no un modelo de pesos completo. Se construye sobre el modelo de difusion texto-a-imagen `Tongyi-MAI/Z-Image-Turbo` (en su variante cuantizada `mflux-community/z-image-turbo-mflux-q8`) y sobre el motor `mlx-het-turbo`, que co-scheduling el GPU Metal (via MLX) y la Neural Engine (via CoreML) de los chips Apple M-series. El autor, Nickname4th, publica aqui la configuracion, los benchmarks en vivo y los artefactos de compilacion ANE necesarios para ejecutar Z-Image-Turbo en Macs de 16 GB de RAM unificada sin swap.

El problema que resuelve es concreto: los Macs con memoria unificada limitada (16 GB) sufrian swap thrashing al ejecutar el pipeline de difusion completo con `mflux` estandar, lo que degradaba gravemente la latencia. Esta receta elimina ese cuello de botella mediante streaming de texto por NVMe en capas de solo lectura, co-ejecucion zero-copy entre GPU y ANE, y un VAE FP16 en formato NHWC con compilacion capturada. El resultado son aceleraciones de 2x a casi 7x frente al `mflux` sin modificar en el mismo host, con fidelidad medida en SSIM y PSNR.

Es relevante ahora porque demuestra que es viable generar imagenes de 1024x1024 en un MacBook Air fanless de 16 GB en torno a 22 segundos, y en un M3 Max en 22,52 segundos, sin redistribuir pesos base y con licencia Apache-2.0. El repositorio no contiene los pesos del modelo generativo: el usuario debe disponer previamente del checkpoint `mflux-community/z-image-turbo-mflux-q8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de difusion (DiT) Z-Image-Turbo; receta de aceleracion heterogenea Metal GPU + CoreML ANE |
| Parametros totales | no disponible (no se redistribuyen pesos; el componente de texto es Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; el text encoder es Qwen3-4B) |
| Tipos de cuantizacion | INT8 en ANE (SRAM-chunked), FP16 en GPU Metal y VAE |
| Idiomas soportados | no disponible (prompts en lenguaje natural; el text encoder Qwen3-4B es multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (no redistribuye pesos; consume checkpoint mflux q8) y CoreML (MIL/NNv7 compilado localmente) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: es una receta de inferencia y un banco de benchmarks. El modelo generativo subyacente es Z-Image-Turbo de Tongyi-MAI, un transformer de difusion (DiT) para texto-a-imagen. El text encoder es Qwen3-4B, que en esta receta se transmite por streaming desde NVMe en bloques de 4 capas mediante `madvise(MADV_SEQUENTIAL)`, liberando memoria antes de la fase de denoising del DiT. Esto elimina el swap thrashing en maquinas de 16 GB: se reportan 0 swapouts frente a 1,24 millones con `mflux` estandar a 768x768 en un M4 Mac mini de 16 GB.

La innovacion tecnica principal es la co-ejecucion zero-copy entre GPU Metal (via MLX) y la Neural Engine de 16 nucleos (via CoreML). Se particionan concurrentemente los tokens de QKV y de la FFN SwiGLU entre ambos aceleradores usando `IOSurface` y `mx.from_dlpack`, con un handoff medido de 0,07 ms. La compilacion CoreML se realiza localmente con `MLModel.compileModel(at:)` sin requerir Xcode. El enrutamiento es automatico: M4/M5 usan CoreML 9 MIL (15,6-16,5 TFLOPS) y M1-M3 usan NNv7 (8,73 TFLOPS). Ademas, el VAE se implementa en FP16 puro NHWC con `@mx.compile` capturado en closure, reduciendo el decode a 0,19-2,12 s y eliminando el overhead de tracing por paso.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones de 512x512, 768x768 y 1024x1024.
- Ejecucion en Apple Silicon con particionado automatico GPU Metal + Neural Engine.
- Streaming de text encoder (Qwen3-4B) por capas desde NVMe para entornos con memoria unificada limitada.
- Compilacion local de modelos CoreML sin Xcode.
- Enrutamiento automatico por generacion de chip (M4/M5 a CoreML 9 MIL; M1-M3 a NNv7).
- Interfaz de linea de comandos (`calibrate`, `export-ane`, `serve-zimage`) y aplicacion nativa SwiftUI para macOS.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un pipeline de generacion de imagen.

## Casos de uso

- Generacion de imagenes en MacBook Air fanless: un M5 de 16 GB genera 512x512 en 6,49 s y 1024x1024 en 21,80 s, adecuado para prototipado creativo en portatil sin ventilador.
- Automatizacion de assets en estudios pequenos con Mac mini: el M4 de 16 GB produce 768x768 en 16,66 s con 0 swapouts, lo que permite lotes de imagenes sin degradar el sistema.
- Servicio local de texto-a-imagen: `make serve-zimage` levanta un endpoint en la propia maquina, util para equipos que no quieren enviar prompts a la nube.
- Investigacion en aceleracion heterogenea: el repositorio sirve como referencia reproducible para particionar cargas entre GPU y ANE con MLX y CoreML.
- Evaluacion de fidelidad de pipelines acelerados: los datos de SSIM (0,932-0,977) y PSNR (27,4-33,2 dB) permiten comparar variantes de aceleracion frente al baseline.
- Despliegue en estaciones de trabajo M3 Max de 36 GB: 1024x1024 en 22,52 s con 0 swapouts, apto para generacion interactiva de mayor volumen.
- Docencia y formacion: la receta y el dataset de benchmarks permiten ilustrar co-scheduling de aceleradores en hardware de consumo.

## Benchmarks y rendimiento

Tiempos end-to-end medidos en el mismo host, comparando la receta (`mlx-het-turbo`) con `mflux` estandar sin modificar:

| Host | 512x512 | 768x768 | 1024x1024 | Fidelidad y memoria |
|---|---:|---:|---:|---|
| M5 MacBook Air (16 GB, 8c NAX, fanless) | 6,49 s (3,05x vs 19,80 s) | 10,22 s (2,95x vs 30,15 s) | 21,80 s (2,04x vs 44,37 s; 25,12 s back-to-back) | 28,3-31,2 dB / 0,945-0,972 SSIM; 8,53-12,50 GB pico |
| M4 Mac mini (16 GB, 10c GPU) | 8,52 s (2,89x vs 24,90 s) | 16,66 s (3,47x vs 58,40 s) | 32,70 s (6,92 s/paso) | 27,4-28,0 dB / 0,932-0,945 SSIM; 0 swapouts (vs 1,24M stock a 768²) |
| M3 Max (36 GB, 30c GPU) | 6,21 s (3,30x vs 20,46 s) | 11,90 s (3,66x vs 43,63 s) | 22,52 s (3,36x vs 75,57 s) | 31,9-33,2 dB / 0,975-0,977 SSIM; 0 swapouts |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 16 GB es el minimo practico validado (M4 Mac mini y M5 MacBook Air), con pico de 8,53-12,50 GB. M3 Max validado con 36 GB.
- Chips soportados: M1-M3 (ruta CoreML NNv7, 8,73 TFLOPS) y M4/M5 (CoreML 9 MIL, 15,6-16,5 TFLOPS).
- Almacenamiento: se requiere NVMe con el checkpoint `mflux-community/z-image-turbo-mflux-q8` accesible en `models/`, `MLX_HET_TURBO_MODELS_DIR` o `~/.cache/huggingface/hub`.
- No requiere GPU dedicada NVIDIA ni CUDA; el despliegue es exclusivamente macOS con MLX y CoreML.
- Opciones de despliegue: CLI `mlx-het-turbo` (`calibrate`, `export-ane`, `serve-zimage`), aplicacion nativa SwiftUI (`make app`, zip de release v0.4.0) y servidor local via `make serve-zimage`.
- Latencia: desde 6,21 s (512x512 en M3 Max) hasta 32,70 s (1024x1024 en M4 de 16 GB). Throughput no documentado en imagenes por segundo.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: es un pipeline de difusion especifico de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| z-image-turbo-mlx-het-ane | Receta de aceleracion (difusion) | no disponible (base Z-Image-Turbo + Qwen3-4B) | no disponible | 6,49-32,70 s segun host y resolucion | Apache-2.0 | Hugging Face + GitHub |
| mflux-community/z-image-turbo-mflux-q8 | Pipeline MLX cuantizado q8 | no disponible | no disponible | Baseline: 19,80-75,57 s en los mismos hosts | no disponible en la informacion | Hugging Face |
| mflux (estandar) | Runtime MLX para difusion | no disponible | no disponible | Baseline sin aceleracion; swap thrashing en 16 GB | no disponible en la informacion | GitHub |

No se dispone de datos de otros modelos de difusion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No redistribuye pesos: el repositorio solo contiene la receta y los artefactos de compilacion; sin el checkpoint base no funciona.
- Exclusivo de Apple Silicon y macOS: no hay soporte para CUDA, ROCm ni CPU generica.
- Los tiempos dependen fuertemente del chip y de la memoria unificada; en 16 GB el margen es estrecho (pico de hasta 12,50 GB).
- La fidelidad no es identica al baseline: SSIM entre 0,932 y 0,977 y PSNR entre 27,4 y 33,2 dB implican diferencias perceptibles en algunos casos.
- Requiere compilar modelos CoreML localmente (`export-ane`), lo que anade un paso de preparacion y consume tiempo y disco.
- Riesgo de alucinacion visual inherente al modelo de difusion base: no se documentan mitigaciones en esta receta.
- Sesgos del modelo base Z-Image-Turbo y del text encoder Qwen3-4B no evaluados en la informacion disponible.
- Sin datos de benchmarks de calidad de imagen (FID, CLIP) ni de throughput sostenido en lotes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario no contrastados.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/Nickname4th/z-image-turbo-mlx-het-ane
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Checkpoint MLX cuantizado: https://huggingface.co/mflux-community/z-image-turbo-mflux-q8
- Repositorio del motor mlx-het-turbo: https://github.com/LiuTianjie/mlx-het-turbo
- Dataset de benchmarks: https://huggingface.co/datasets/Nickname4th/apple-silicon-het-benchmarks
- Blog tecnico: https://huggingface.co/blog/Nickname4th/mlx-het-turbo-m3-max
- Informe tecnico (DOI): https://doi.org/10.5281/zenodo.24894431
