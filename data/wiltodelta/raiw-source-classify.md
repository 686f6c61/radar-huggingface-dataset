# wiltodelta/raiw-source-classify

## Resumen

`raiw-source-classify` es un clasificador de imágenes desarrollado por Victor Kuznetsov (wiltodelta) que combina detección de imágenes generadas por IA con atribución de proveedor y, en algunos casos, de versión del modelo. Está pensado para ejecutarse en CPU, sin GPU, y se distribuye tanto como modelo de Hugging Face (pipeline `image-classification`) como en formato ONNX integrado en un paquete de Python con CLI (`raiw-source-classify`) y un bundle de pesos de 61,3 MB.

El modelo parte de `OwensLab/commfor-model-384` y añade una capa de clasificación multi-proveedor y un clasificador abierto de detección. Las etiquetas cubren familias como OpenAI (GPT-Image, DALL-E), Google (Imagen), Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream y Grok, además de una clase `unknown` cuando la evidencia de píxeles no es suficiente. Es relevante ahora porque propone un enfoque abierto y verificable de atribución de origen de imágenes con licencia Apache-2.0 y evaluación reproducible frente a un benchmark abierto de 578 imágenes.

El autor advierte explícitamente de que el modelo trabaja solo con evidencia de píxeles: no verifica metadatos, no es un detector de SynthID ni decodifica marcas de agua invisibles o criptográficas. La detección de IA y la atribución de proveedor pueden estar confundidas por el pipeline de renderizado, geometría, codificación, post-procesado y estado de marca de agua.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de clasificación de imágenes derivado de `OwensLab/commfor-model-384` con cabecera de clasificación multi-proveedor; código personalizado (`custom_code`) y exportación ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX y bundle `multi-provider-source-v12.npz` de 61,3 MB) |
| Idiomas soportados | no disponible (modelo multimodal de clasificación de imágenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, safetensors (repo de Transformers de 4,1 GB) y bundle `multi-provider-source-v12.npz` |

## Arquitectura y entrenamiento

El modelo se presenta como un clasificador de imágenes construido sobre `OwensLab/commfor-model-384`, un backbone de 384 píxeles de resolución, con módulos Python personalizados que Transformers carga a través de `custom_code`. La salida combina una puntuación de detección (`synthetic_detected`), una etiqueta de proveedor o `unknown`, una posible subfamilia de versión (`version_subfamily`) y un campo `reason` (por ejemplo, `abstained` o `feature_unavailable`). El autor lo describe como un clasificador de "source-pipeline": las etiquetas corresponden a pipelines completos de generación y exportación, no a modelos individuales.

No hay información detallada en la model card sobre número de tokens, composición del dataset de entrenamiento, uso de RLHF/DPO ni técnicas de decodificación especulativa o atención lineal. Sí se cita un dataset asociado, `wiltodelta/ai-image-detector-false-positives-bench`, y dos conjuntos de evaluación: el benchmark abierto de 578 imágenes (200 trampas no-AI + 378 imágenes AI nativas y transcodificadas) y un test sellado de 4.421 imágenes padre. La inferencia en CPU usa NumPy y ONNX Runtime.

## Capacidades

- Detección de imágenes generadas por IA a partir de píxeles, con umbrales de decisión sobre `synthetic_detected`.
- Atribución de proveedor: OpenAI (GPT-Image, DALL-E), Google (Imagen), Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream y Grok, con 10 familias más versión según el autor.
- Clasificación abierta: devuelve `unknown` cuando la evidencia de píxeles no permite nombrar proveedor o versión, y puede abstenerse (`reason: abstained`).
- Señal de detección independiente de la atribución: una imagen reescalada puede parecer sintética aunque el proveedor quede como `unknown`.
- Ejecución en CPU mediante ONNX Runtime y NumPy, tanto desde Python/CLI como en modo offline con el bundle de pesos.
- Integración con el pipeline `image-classification` de Transformers mediante el ID del modelo y sus módulos personalizados.
- Salida en JSON desde la CLI (`raiw-source-classify image.jpg --json`).
- No soporta autenticación de metadatos, verificación de Content Credentials, ni detección o decodificación de SynthID o marcas de agua invisibles (`watermark_truth="unknown"`).
- Capacidades multilingües, tool calling, agentes y razonamiento multi-paso: no disponibles (no aplican a este tipo de modelo).

## Casos de uso

- Moderación de contenido generado por IA en plataformas: clasificar imágenes subidas por usuarios para marcar posibles imágenes sintéticas y, cuando la evidencia sea fuerte, indicar el proveedor probable; la ejecución en CPU permite desplegarlo en servidores sin GPU.
- Flujos de verificación editorial y periodismo: análisis previo de imágenes recibidas de fuentes externas para señalar candidatas a revisión humana, teniendo en cuenta que la atribución es probabilística y no una prueba de autoría.
- Auditoría de dataset para entrenamiento: escaneo masivo de carpetas de imágenes para estimar la proporción de contenido sintético y su distribución por proveedor antes de usar el dataset en entrenamiento o evaluación.
- Sistemas de confianza y seguridad en marketplaces: filtrado de fotos de producto o perfiles falsos, aprovechando que el modelo mantiene un FPR del 0,0 % en las 200 trampas no-AI del benchmark abierto.
- Investigación en forense de imágenes: comparar resultados del modelo con otros detectores del leaderboard de 20 modelos para estudiar sesgos entre proveedores y regímenes de transcodificación.
- Pipelines de cumplimiento y etiquetado de contenido: combinar la puntuación de detección con la etiqueta de proveedor para generar informes JSON de procedencia estimada en flujos internos de revisión.
- Herramientas de escritorio offline: integrar el bundle `multi-provider-source-v12.npz` en aplicaciones sin conexión para revisar imágenes localmente con el CLI o la API de Python.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente; `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-AI + 378 AI) | Non-AI False Positive Rate (200 trampas) | 0,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Overall AI Recall (378) | 84,9 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Native AI Recall (125) | 96 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Transcoded Arena AI Recall (253) | 79,4 % |
| Sealed Locked Test (4.421 padres) | ROC-AUC (Native) | 0,9996 |
| Sealed Locked Test (4.421 padres) | Native Synthetic Recall | 97,16 % |

Comparación con otros detectores en el mismo benchmark abierto (según la tabla de la model card):

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR (200 trampas) | AI Recall (378) | Provider + version |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % native) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-I…` (entrada truncada en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible | No |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia está pensada para CPU con ONNX Runtime y NumPy.
- Bundle de pesos: 61,3 MB (`multi-provider-source-v12.npz`), frente a los 4,1 GB del repositorio completo de Transformers.
- Rendimiento en CPU reportado por el autor: aproximadamente 354 ms por imagen en el benchmark de 20 detectores.
- GPU recomendadas: no disponibles ni necesarias; cualquier CPU razonable es suficiente. No hay datos de latencia en GPU.
- Consumer GPU: no aplica (el modelo está optimizado para CPU).
- Opciones de despliegue: paquete PyPI `raiw-source-classify` (Python y CLI), ejecución offline con `RAIW_SOURCE_CLASSIFY_WEIGHTS`, pipeline de Transformers con el ID del modelo y módulos personalizados, y exportación ONNX.
- Latencia y throughput: 354 ms/imagen en CPU según la tabla del autor; no se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (benchmark abierto 578) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wiltodelta/raiw-source-classify` | no disponible | no aplica | FPR 0,0 %, recall 84,9 % (96 % native), atribución 10 familias + versión | Apache-2.0 | Hugging Face, PyPI, releases de GitHub |
| `s-gehring/detectra-openfake` | no disponible | no aplica | FPR 0,0 %, recall 91,5 %, sin atribución de proveedor | CC-BY-NC-4.0 (no comercial) | Hugging Face |
| `OwensLab/commfor-model-384` | no disponible | no aplica | FPR 0,0 %, recall 57,1 %, sin atribución de proveedor | MIT | Hugging Face |
| `abacusai/Smaug-AI-I…` | no disponible | no aplica | no disponible (entrada truncada en la model card) | no disponible | no disponible |

`raiw-source-classify` se diferencia de los detectores binarios por añadir atribución de proveedor y versión y por su licencia Apache-2.0, con un recall total inferior al de `detectra-openfake` pero con capacidad de atribución que este no ofrece.

## Limitaciones y advertencias

- No verifica metadatos ni Content Credentials; solo estima a partir de píxeles.
- No es un detector de SynthID ni decodifica marcas de agua invisibles o criptográficas; `watermark_truth="unknown"` y `unknown` no implica ausencia de SynthID.
- Las etiquetas confunden pipelines completos de generación y exportación: renderizado, geometría, codificación, post-procesado y estado de marca de agua pueden alterar la atribución.
- Un resultado negativo puede omitir imágenes generadas por IA (recall del 79,4 % en imágenes AI transcodificadas del benchmark abierto).
- Una imagen reescalada puede clasificarse como sintética aunque el proveedor quede como `unknown`.
- El clasificador puede abstenerse (`reason: abstained`) o fallar al evaluar (`reason: feature_unavailable`).
- Las métricas del model-index están marcadas como `verified: false`: son declaradas por el autor y no verificadas de forma independiente.
- Uso comercial permitido por la licencia Apache-2.0, pero el modelo base y el dataset asociado tienen sus propias licencias que conviene revisar.
- Sesgos conocidos y cobertura de idiomas: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify
- Archivos del repositorio en Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify/tree/main
- PyPI: https://pypi.org/project/raiw-source-classify/
- GitHub del modelo: https://github.com/wiltodelta/raiw-source-classify
- Releases de pesos: https://github.com/wiltodelta/raiw-source-classify/releases/latest
- Leaderboard interactivo de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Proyecto remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- raiw.cc: https://raiw.cc
- Autor: https://wiltodelta.com/
- Dataset asociado: https://huggingface.co/datasets/wiltodelta/ai-image-detector-false-positives-bench
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
