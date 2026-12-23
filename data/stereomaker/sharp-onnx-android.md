# StereoMaker/SHARP-onnx-android

## Resumen

SHARP-onnx-android es una derivación no oficial del modelo SHARP de Apple, convertida a ONNX y cuantizada para ejecutar generación de escenas 3D Gaussian Splatting (3DGS) a partir de una sola fotografía íntegramente en un teléfono Android, usando únicamente CPU y alrededor de 2 GB de memoria. El autor, StereoMaker, publica el modelo como Model Derivative bajo la licencia Apple Machine Learning Research License (apple-amlr), lo que restringe su uso a fines de investigación y no comercial.

El pipeline consta de nueve etapas ONNX encadenadas (codificador de imagen ViT, troceado en 21 parches, codificador de parches ViT, decodificador de profundidad, decodificador de características gaussianas y cabeza de profundidad) que producen 1.179.648 gaussianas con posición, escala, rotación, color lineal y opacidad. La innovación práctica es la ingeniería de memoria: pesos MatMul cuantizados a 4 bits, ejecución secuencial por etapas, tiling opcional de la cabeza de profundidad y uso de `SharedMemory` en Android.

Es relevante porque demuestra que un modelo de image-to-3D de alta calidad puede ejecutarse en hardware móvil de gama media sin GPU dedicada, con tiempos medidos de entre 102 y 126 segundos por imagen en dispositivos como POCO X7 Pro, Pixel 8a o XREAL Beam Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de 9 etapas ONNX: ViT codificador de imagen, ViT codificador de parches, decodificador de profundidad y decodificador de características gaussianas (basado en apple/Sharp) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión image-to-3D; entrada fija 1536 × 1536) |
| Tipos de cuantizacion | MatMul en 4 bits (`MatMulNBits`, block size 32, simétrico, `accuracy_level=4`); convoluciones y resto de pesos en fp32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement), solo investigación, no comercial |
| Formato de pesos | ONNX (opset 18), empaquetado en `sharp_model_v4.zip` (585 MB) con `split.json` y 9 modelos de etapa |

## Arquitectura y entrenamiento

El modelo es una derivación cuantizada de apple/Sharp, partiendo de los ficheros fp32 de Cool2009/SHARP-onnx. La conversión de PyTorch a ONNX (opset 18) la realizó el autor de Cool2009/SHARP-onnx, y StereoMaker aplicó la cuantización de pesos MatMul a 4 bits y la división del grafo en nueve etapas ejecutables secuencialmente para reducir el pico de memoria. Las etapas son: `i0` (preparación del codificador de imagen), `i` (codificador de imagen ViT, salida `[1,1024,24,24]`), `a` (troceado en 21 parches de 384×384), `b` (codificador de parches ViT, alimentado en chunks de 7 parches), `m` (recomposición de parches), `d` (decodificador de profundidad), `d2` (decodificador de características gaussianas), `h` (cabeza de profundidad, opcionalmente en tiles de 128×128 con solape de 4 píxeles) y `e` (composición de gaussianas).

La salida son 1.179.648 gaussianas (dos capas de 768×768) con `mean_vectors`, `singular_values`, `quaternions` (sin normalizar), `colors` (RGB lineal) y `opacities`. El postprocesado (normalización de cuaterniones, transformación a espacio de cámara mediante `S = diag(width/(2·focal_px), height/(2·focal_px), 1)`, eigendescomposición de la covarianza y conversión a PLY 3DGS) se realiza fuera del grafo ONNX, en `run_sharp.py`. No se dispone de información sobre el dataset de entrenamiento original, número de tokens o técnicas de ajuste (RLHF/DPO no aplican a este tipo de modelo).

## Capacidades

- Generación de escenas 3D Gaussian Splatting (3DGS) a partir de una única fotografía (single-image-to-3D).
- Salida en formato PLY estándar de 3DGS (`x y z`, `f_dc_*`, `opacity`, `scale_*`, `rot_*`), con colores en sRGB y coordenadas de cámara (x derecha, y abajo, z adelante).
- Estimación implícita de profundidad y de características gaussianas por píxel.
- Ejecución íntegra en CPU de Android mediante ONNX Runtime (`com.microsoft.onnxruntime:onnxruntime-android` 1.32.0), sin necesidad de GPU.
- Soporte de tiling opcional en la etapa `h` para reducir memoria con resultado equivalente.
- Gestión de memoria mediante `SharedMemory` (API 27+) y ejecución en proceso separado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Escaneo 3D desde el móvil para investigación: capturar una foto con el teléfono y generar un PLY 3DGS en el propio dispositivo, útil para prototipos de realidad aumentada o visión por computador sin depender de servidores.
- Realidad aumentada y XR en dispositivos móviles: el modelo cabe en unos 2 GB de RAM y produce una escena gaussiana lista para renderizar en visores 3DGS, adecuado para gafas o visores con Android (por ejemplo, XREAL Beam Pro).
- Digitalización de objetos para catalogación: generar representaciones 3D de productos u objetos físicos a partir de una sola foto, con fines de investigación en patrimonio o docencia.
- Evaluación comparativa de modelos image-to-3D: al ser una versión cuantizada y por etapas, permite medir el impacto de la cuantización INT4 y del troceado de parches frente al modelo original apple/Sharp.
- Prototipado de pipelines de visión en Android: servir como referencia de integración de ONNX Runtime con `SharedMemory` y ejecución por etapas en aplicaciones nativas.
- Educación y demos offline: ejecutar generación 3DGS sin conexión ni GPU en un teléfono de gama media, con tiempos de 102–126 s por imagen, para demostraciones en aula o laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento son tiempos de ejecución y memoria pico medidos en Android con CPU y ONNX Runtime 1.32.0:

| Dispositivo | SoC | Tiempo | Memoria pico |
|---|---|---|---|
| POCO X7 Pro | Dimensity 8400 Ultra | ~102 s | ~1,9 GB |
| Pixel 8a | Tensor G3 | ~126 s | ~2,0 GB |
| XREAL Beam Pro (X4000) | Snapdragon 6 Gen 1 | ~124 s | ~2,1 GB |

Los tiempos son la suma de las etapas, sin carga de foto ni escritura del PLY, y varían con la temperatura del dispositivo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 1,9–2,1 GB de memoria pico en Android; se recomienda un dispositivo con 6 GB de RAM o más.
- GPU recomendadas: no se requiere GPU; el modelo está pensado para CPU. En pruebas, los execution providers WebGPU y NNAPI no aportaron aceleración (WebGPU además falló en algunas etapas).
- Cabe en GPU consumer: no aplica como requisito; para ejecución en escritorio puede usarse ONNX Runtime en CPU (probado en Windows con Python 3.12, onnxruntime 1.32.0, numpy 2.5.5 y Pillow 13.0.0).
- Opciones de despliegue: ONNX Runtime (CPU) en Android mediante `com.microsoft.onnxruntime:onnxruntime-android` 1.32.0, y ONNX Runtime en escritorio con `run_sharp.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- Latencia y throughput: ~102–126 s por imagen en los dispositivos medidos, una ejecución por dispositivo; el rendimiento depende de la temperatura.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StereoMaker/SHARP-onnx-android | ONNX INT4 por etapas, 9 grafos | no disponible | imagen 1536×1536 | apple-amlr (no comercial) | Hugging Face, repo 0,6 GB |
| apple/Sharp | Modelo original (PyTorch) | no disponible | imagen (single-image-to-3D) | apple-amlr | Hugging Face |
| Cool2009/SHARP-onnx | Conversión ONNX fp32 | no disponible | imagen (single-image-to-3D) | apple-amlr | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento de calidad entre estas variantes; la diferencia principal es el formato (PyTorch frente a ONNX fp32 frente a ONNX INT4 por etapas) y el objetivo de despliegue (servidor/escritorio frente a móvil Android).

## Limitaciones y advertencias

- Licencia apple-amlr: uso exclusivamente de investigación y no comercial; no se permite uso comercial sin autorización de Apple.
- Es una derivación no oficial (Model Derivative) y no está afiliada ni respaldada por Apple.
- La cuantización INT4 de los pesos MatMul puede degradar la calidad de la escena 3DGS frente al modelo fp32 original; no se han publicado métricas que cuantifiquen esa pérdida.
- El troceado de parches sin solape (21 parches) es una modificación respecto al modelo original que puede introducir artefactos en las fronteras de los parches.
- Requiere unos 2 GB de memoria pico y un dispositivo con 6 GB de RAM o más; los tensores grandes no caben en el heap de Java y deben gestionarse con `SharedMemory` (API 27+).
- El postprocesado (normalización de cuaterniones, transformación a espacio de cámara, conversión a PLY) no está incluido en el grafo ONNX y debe implementarse aparte.
- El rendimiento depende de la temperatura del dispositivo y no se acelera con WebGPU ni NNAPI en las pruebas realizadas.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Riesgo de alucinación geométrica inherente a la generación 3D desde una sola imagen: partes ocluidas se infieren y pueden no corresponder a la realidad.

## Enlaces

- Hugging Face: https://huggingface.co/StereoMaker/SHARP-onnx-android
- Modelo base: https://huggingface.co/apple/Sharp
- Conversión ONNX fp32 de referencia: https://huggingface.co/Cool2009/SHARP-onnx
- Artículo arXiv: https://arxiv.org/abs/2512.10685
