# wiltodelta/ai-image-detector

## Resumen

`wiltodelta/ai-image-detector` es un clasificador de imágenes desarrollado por Victor Kuznetsov (wiltodelta) dentro del proyecto remove-ai-watermarks (RAIW). Su tarea principal es la detección de imágenes generadas por IA y, cuando la evidencia en píxeles es suficientemente fuerte, la atribución del proveedor y en ocasiones de la versión del modelo generador. Se distribuye como modelo de clasificación de imágenes para la librería `transformers`, con pesos exportados también a ONNX para inferencia en CPU.

El modelo parte de `OwensLab/commfor-model-384` como base y se ha afinado para clasificación de fuente multi-proveedor en régimen abierto (open-set): etiquetas como `unknown` son válidas y frecuentes cuando el clasificador no puede identificar el proveedor. El repo ocupa 0,1 GB y la licencia es Apache-2.0, lo que permite uso comercial sin restricciones de atribución no comercial.

Su relevancia actual radica en que aborda un problema práctico de forense de imágenes: distinguir contenido sintético de fotografías reales, capturas de interfaz, diagramas científicos o documentos escaneados, con una tasa de falsos positivos declarada del 0 % sobre 200 trampas no-AI, y sin depender de marcas de agua criptográficas como SynthID.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de imágenes basado en `OwensLab/commfor-model-384` (no se detalla la arquitectura interna en la información disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión/clasificación) |
| Tipos de cuantización | Pesos en ONNX para CPU; no se detallan cuantizaciones adicionales |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX y bundle `.npz` (`multi-provider-source-v12.npz`), más configuración y módulos Python para `transformers` |
| Tamaño del repo | 0,1 GB |
| Pipeline | `image-classification` |
| Modelo base | `OwensLab/commfor-model-384` |
| Dataset asociado | `wiltodelta/ai-image-detector-false-positives-bench` |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes afinado a partir de `OwensLab/commfor-model-384`, un backbone de 384 píxeles de resolución de entrada. La información disponible no detalla el número de parámetros ni la arquitectura exacta del backbone (ViT, CNN u otra). El entrenamiento se orienta a clasificación multi-clase en régimen abierto, con etiquetas de proveedor (OpenAI/GPT-Image/DALL-E, Google/Imagen, Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream, Grok, entre otros) y una clase `unknown` para casos en los que la evidencia no permite atribuir fuente.

El autor publica un benchmark propio de falsos positivos (`wiltodelta/ai-image-detector-false-positives-bench`) y un benchmark abierto de 578 imágenes (200 trampas no-AI y 378 imágenes AI nativas y transcodificadas). No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, algo esperable en un clasificador de visión. La innovación destacable es la combinación de detección binaria (sintético/no sintético) con atribución de proveedor y versión, además de la exportación a ONNX para ejecución en CPU sin GPU.

## Capacidades

- Detección binaria de imágenes generadas por IA (`synthetic_detected`).
- Atribución de proveedor cuando la evidencia en píxeles es fuerte: familias OpenAI/GPT-Image/DALL-E, Google/Imagen, Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream y Grok.
- Atribución de versión o subfamilia en algunos casos (`version_subfamily`).
- Clasificación en régimen abierto: devuelve `unknown` cuando no puede atribuir proveedor, sin forzar una etiqueta.
- Distinción entre imágenes nativas y transcodificadas (recall distinto según régimen).
- Inferencia en CPU mediante ONNX Runtime y NumPy, sin requerir GPU.
- Salida estructurada en JSON con campos como `synthetic_detected`, `label`, `version_subfamily` y `reason`.
- Modo offline: permite fijar la ruta de los pesos con la variable de entorno `RAIW_SOURCE_CLASSIFY_WEIGHTS`.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador de imagen, no un modelo generativo.
- No decodifica ni verifica marcas de agua criptográficas o invisibles (no es un detector de SynthID).

## Casos de uso

- Moderación de contenido en plataformas: el modelo permite marcar imágenes potencialmente generadas por IA en pipelines de subida, con una tasa de falsos positivos declarada del 0 % sobre 200 trampas no-AI, lo que reduce el riesgo de bloquear fotografías reales, capturas de interfaz o documentos escaneados.
- Forense de imágenes y verificación editorial: un medio puede pasar imágenes recibidas por el clasificador para obtener un `synthetic_detected` y, si la evidencia es fuerte, una atribución de proveedor que oriente la investigación posterior.
- Atribución de fuente en investigación académica: el modelo devuelve familia de proveedor y a veces versión, útil para estudios sobre prevalencia de generadores concretos en un corpus.
- Detección en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime (354 ms por imagen según el benchmark del autor), es adecuado para servidores modestos o procesamiento por lotes de carpetas.
- Integración en pipelines de CI/CD de contenido: la CLI `raiw-source-classify image.jpg --json` permite incorporar la comprobación como paso automatizado antes de publicar material gráfico.
- Análisis de corpus de imágenes transcodificadas: el modelo distingue entre imágenes AI nativas (recall 96 %) y transcodificadas (recall 79,4 %), lo que permite calibrar umbrales según el régimen de compresión del corpus.
- Auditoría de datasets de entrenamiento: detectar imágenes sintéticas infiltradas en datasets de visión antes de usarlos para entrenar otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-AI + 378 AI) | Non-AI False Positive Rate (200 trampas) | 0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Overall AI Recall (378) | 84,9 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Native AI Recall (125) | 96 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Transcoded Arena AI Recall (253) | 79,4 % |
| Sealed Locked Test (4.421 parents) | ROC-AUC (Native) | 0,9996 |
| Sealed Locked Test (4.421 parents) | Native Synthetic Recall | 97,16 % |

Comparativa parcial publicada en la model card (20-detector open benchmark):

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR (200 trampas) | AI Recall (378) | Provider + version |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativas) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |

## Requisitos de hardware

- Inferencia en CPU: el modelo está pensado para ejecutarse en CPU con ONNX Runtime y NumPy; no requiere GPU.
- VRAM estimada: no disponible (el despliegue recomendado es en CPU).
- GPU recomendadas: no disponibles; el autor no publica requisitos de GPU porque el flujo principal es CPU.
- Cabe en hardware consumer: sí, al ejecutarse en CPU con un paquete de pesos de 61,3 MB (bundle `.npz` con ONNX incluido).
- Opciones de despliegue: paquete `raiw-source-classify` (CLI y Python), pipeline de `transformers` usando el ID del modelo, y ejecución offline con `RAIW_SOURCE_CLASSIFY_WEIGHTS`.
- Latencia estimada: 354 ms por imagen en CPU según el benchmark del autor; el throughput exacto no está disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Tamaño de pesos | Contexto / entrada | Rendimiento declarado | Atribución de proveedor |
|---|---|---|---|---|---|
| `wiltodelta/ai-image-detector` | Apache-2.0 | 61,3 MB (ONNX) | Imagen 384 px | FPR 0 %, recall AI 84,9 % (96 % nativas) | Sí, 10 familias + versión |
| `OwensLab/commfor-model-384` | MIT | 83 MB | Imagen 384 px | FPR 0 %, recall AI 57,1 % | No |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 | 29 MB | No disponible | FPR 0 %, recall AI 91,5 % | No |

La ventaja diferencial del modelo es la atribución de proveedor y versión, además de la licencia Apache-2.0 frente a la CC-BY-NC-4.0 de `detectra-openfake`. Su desventaja frente a `detectra-openfake` es el recall global (84,9 % frente a 91,5 %).

## Limitaciones y advertencias

- El modelo estima a partir de píxeles: no autentica metadatos ni prueba quién creó la imagen. Para verificar credenciales de contenido firmadas hay que usar mecanismos separados.
- No es un detector de SynthID y no decodifica ni verifica marcas de agua criptográficas o invisibles (`watermark_truth="unknown"`).
- Un resultado negativo puede pasar por alto imágenes generadas por IA.
- `unknown` no implica ausencia de SynthID, y una etiqueta de proveedor no prueba que SynthID esté presente.
- Las etiquetas describen pipelines completos de generación y exportación, por lo que renderizado, geometría, codificación, post-procesado y estado de marca de agua pueden confundirse.
- El recall cae en imágenes transcodificadas (79,4 %) frente a nativas (96 %).
- Si `reason` es `feature_unavailable`, el clasificador no pudo evaluar la imagen.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; conviene validarlos en el corpus propio antes de producción.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las atribuciones del modelo base `OwensLab/commfor-model-384` (MIT).
- No se documentan sesgos concretos ni cobertura de idiomas (no aplica a un clasificador de imagen, pero el campo figura como no disponible).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/ai-image-detector
- Pesos alternativos (raiw-source-classify): https://huggingface.co/wiltodelta/raiw-source-classify/tree/main
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Dataset de falsos positivos: https://huggingface.co/datasets/wiltodelta/ai-image-detector-false-positives-bench
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Autor: https://wiltodelta.com/
- Repositorio remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- Repositorio raiw-source-classify: https://github.com/wiltodelta/raiw-source-classify
- Releases de pesos: https://github.com/wiltodelta/raiw-source-classify/releases/latest
- Proyecto raiw.cc: https://raiw.cc
- Paquete PyPI: https://pypi.org/project/raiw-source-classify/
- Demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
