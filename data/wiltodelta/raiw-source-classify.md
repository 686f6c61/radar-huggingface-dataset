# wiltodelta/raiw-source-classify

## Resumen

`wiltodelta/raiw-source-classify` es un clasificador de imágenes orientado a la detección de contenido generado por IA y a la atribución del proveedor o familia de modelo que lo produjo. Lo desarrolla Victor Kuznetsov (wiltodelta) como parte del proyecto remove-ai-watermarks / raiw.cc, y se distribuye con licencia Apache-2.0. El modelo se construye como un fine-tuning de `OwensLab/commfor-model-384` y se expone mediante `transformers` con pipeline `image-classification`, además de un paquete Python/CLI (`raiw-source-classify`) que ejecuta inferencia en CPU con ONNX Runtime y NumPy.

El problema que resuelve es doble: por un lado, separar imágenes sintéticas de imágenes reales con una tasa de falsos positivos muy baja en trampas no-AI (fotos de cámara, capturas de interfaz, diagramas científicos y documentos escaneados); por otro, realizar clasificación open-set para atribuir, cuando la evidencia en píxeles es suficiente, un proveedor probable (OpenAI/GPT-Image/DALL-E, Google/Imagen, Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream, Grok) y en ocasiones una subfamilia de versión. Cuando no hay evidencia suficiente, el modelo se abstiene y devuelve `unknown`.

Es relevante ahora porque la proliferación de generadores de imagen hace necesario distinguir no solo "real vs. sintético", sino también el origen probable de una imagen en flujos de moderación, forense digital y verificación de contenido. El modelo declara métricas muy altas en detección nativa (ROC-AUC 0.9996, recall nativo 97,16 % en un test sellado de 4.421 padres) con un peso de solo 61,3 MB y ejecución en CPU en torno a 354 ms por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de imágenes basado en `OwensLab/commfor-model-384` (fine-tune); inferencia vía ONNX Runtime en CPU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye un bundle ONNX y un fichero `multi-provider-source-v12.npz`) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin salida textual multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (bundle `.npz` con el modelo ONNX incluido); también cargable con `transformers` usando el model ID |
| Tamaño del repo | 4,1 GB (repo completo en Hugging Face); peso de inferencia declarado: 61,3 MB |
| Pipeline | `image-classification` |
| Modelo base | `OwensLab/commfor-model-384` |
| Dataset asociado | `wiltodelta/ai-image-detector-false-positives-bench` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `OwensLab/commfor-model-384`, un clasificador de imágenes de la familia CommFor. La model card no detalla el número de parámetros, la composición exacta del dataset de entrenamiento ni el número de tokens o imágenes vistas. Sí indica que se entrenó con un dataset propio de trampas de falsos positivos (`wiltodelta/ai-image-detector-false-positives-bench`) y que el objetivo es una clasificación open-set con abstención: el modelo emite una puntuación de sinteticidad y, cuando la evidencia en píxeles es fuerte, una etiqueta de proveedor y opcionalmente una subfamilia de versión.

La innovación técnica destacable es el diseño de "pipeline de origen": las etiquetas describen pipelines completos de generación y exportación de píxeles, de modo que renderizador, geometría, codificación, post-procesado y estado de marca de agua pueden confundirse entre sí. El modelo no decodifica ni verifica marcas de agua criptográficas o invisibles (SynthID u otras); el campo `watermark_truth` se reporta como `unknown`. La inferencia se ejecuta con NumPy y ONNX Runtime en CPU, lo que permite despliegue sin GPU.

## Capacidades

- Detección binaria de imágenes generadas por IA frente a imágenes reales.
- Clasificación open-set de proveedor probable entre 10 familias: OpenAI (GPT-Image, DALL-E), Google (Imagen), Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream y Grok.
- Atribución de subfamilia de versión cuando la evidencia en píxeles es suficiente.
- Abstención explícita: devuelve `label: "unknown"` y `reason: "abstained"` cuando cruza el umbral de detección pero no puede nombrar proveedor o versión.
- Manejo de imágenes transcodificadas o redimensionadas: mantiene la puntuación de sinteticidad aunque el proveedor quede como `unknown`.
- Salida estructurada en JSON con campos como `synthetic_detected`, `label`, `version_subfamily` y `reason`.
- Ejecución en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de texto, audio o visión generativa: es un clasificador de imágenes.

## Casos de uso

- Moderación de contenido en plataformas: integrar el clasificador en el pipeline de subida para marcar imágenes potencialmente sintéticas antes de publicación, aprovechando la tasa de falsos positivos declarada del 0,0 % sobre 200 trampas no-AI para reducir revisiones manuales erróneas.
- Forense digital y verificación periodística: analizar una imagen sospechosa para obtener una puntuación de sinteticidad y una atribución probable de proveedor, como señal preliminar antes de una verificación más profunda de credenciales de contenido.
- Cumplimiento normativo y trazabilidad de contenido sintético: etiquetar automáticamente imágenes generadas por IA en repositorios corporativos o archivos, con salida JSON apta para registro de auditoría.
- Detección de deepfakes y contenido manipulado en flujos de RRSS: escanear carpetas completas con la CLI (`raiw-source-classify`) para priorizar casos que requieren revisión humana.
- Investigación sobre atribución de modelos generativos: usar las etiquetas de proveedor y subfamilia de versión para estudiar qué generadores dominan un corpus y cómo se distribuyen las imágenes transcodificadas.
- Despliegue en entornos sin GPU: ejecutar el clasificador en servidores CPU o en el borde gracias al bundle ONNX de 61,3 MB y a la inferencia con ONNX Runtime, con latencias declaradas en torno a 354 ms por imagen.
- Benchmarking y evaluación comparativa de detectores: el modelo forma parte de un leaderboard abierto de 20 detectores sobre un benchmark reproducible de 578 imágenes, útil para comparar alternativas en condiciones controladas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-AI + 378 AI) | Non-AI False Positive Rate (200 traps) | 0,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Overall AI Recall (378) | 84,9 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Native AI Recall (125) | 96,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Transcoded Arena AI Recall (253) | 79,4 % |
| Sealed Locked Test (4.421 parents) | ROC-AUC (Native) | 0,9996 |
| Sealed Locked Test (4.421 parents) | Native Synthetic Recall | 97,16 % |

La model card incluye además una tabla comparativa parcial del benchmark de 20 detectores, de la que se extraen estos datos para este modelo y algunos comparables:

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR (200 traps) | AI Recall (378) | Provider + version |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativo) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime y NumPy. El bundle de pesos ocupa 61,3 MB.
- GPU recomendadas: no disponibles ni necesarias; el despliegue declarado es CPU.
- Cabe en cualquier equipo consumer: sí, al ejecutarse en CPU; no requiere GPU dedicada.
- Opciones de despliegue: paquete Python/CLI `raiw-source-classify` (`pip install raiw-source-classify`), inferencia offline con `multi-provider-source-v12.npz` y variable `RAIW_SOURCE_CLASSIFY_WEIGHTS`, y carga con `transformers` usando el model ID (requiere los módulos Python personalizados del repo).
- Latencia y throughput estimados: 354 ms por imagen en CPU según la tabla comparativa del autor; el throughput depende del número de núcleos y del tamaño de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wiltodelta/raiw-source-classify` | no disponible | no aplica | FPR 0,0 %, recall AI 84,9 % (96,0 % nativo), ROC-AUC nativo 0,9996 | Apache-2.0 | Hugging Face + PyPI + GitHub Releases |
| `s-gehring/detectra-openfake` | no disponible | no aplica | FPR 0,0 %, recall AI 91,5 % | CC-BY-NC-4.0 (no comercial) | Hugging Face |
| `OwensLab/commfor-model-384` | no disponible | no aplica | FPR 0,0 %, recall AI 57,1 % | MIT | Hugging Face |
| `abacusai/Smaug-AI-I...` | no disponible | no aplica | datos truncados en la información disponible | no disponible | no disponible |

La diferencia clave frente a `detectra-openfake` es la licencia (Apache-2.0 frente a CC-BY-NC-4.0, que restringe el uso comercial) y la atribución de proveedor y versión, que `detectra-openfake` no ofrece. Frente a su modelo base `commfor-model-384`, el fine-tune mejora el recall de IA del 57,1 % al 84,9 % manteniendo FPR 0,0 %.

## Limitaciones y advertencias

- El modelo no es un detector de SynthID ni decodifica o verifica marcas de agua criptográficas o invisibles; `watermark_truth` se reporta como `unknown`. Un `unknown` no implica ausencia de SynthID, y una etiqueta de proveedor no prueba su presencia.
- La estimación procede únicamente de píxeles: no autentica metadatos ni prueba quién creó la imagen. Para confirmar un origen firmado hay que verificar las credenciales de contenido por separado.
- Las etiquetas describen pipelines completos de generación y exportación, por lo que renderizador, geometría, codificación, post-procesado y estado de marca de agua pueden confundirse entre sí.
- Un resultado negativo puede pasar por alto imágenes generadas por IA (falsos negativos); el recall global es del 84,9 % y baja al 79,4 % en imágenes transcodificadas.
- Si `reason` es `feature_unavailable`, el clasificador no pudo evaluar la imagen.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados en el `model-index`.
- No se dispone de información sobre sesgos, cobertura de idiomas (no aplica a un clasificador de imágenes) ni sobre el número de parámetros del modelo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `OwensLab/commfor-model-384` es MIT; conviene revisar las condiciones de ambos al redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify
- Pesos en Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify/tree/main
- PyPI: https://pypi.org/project/raiw-source-classify/
- GitHub Releases: https://github.com/wiltodelta/raiw-source-classify/releases
- Repositorio remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Sitio del autor: https://wiltodelta.com/
- Proyecto raiw.cc: https://raiw.cc
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Notebook de demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Dataset de falsos positivos: https://huggingface.co/datasets/wiltodelta/ai-image-detector-false-positives-bench
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
