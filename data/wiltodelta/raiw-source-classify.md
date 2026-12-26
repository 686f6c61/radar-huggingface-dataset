# wiltodelta/raiw-source-classify

## Resumen

`wiltodelta/raiw-source-classify` es un clasificador de imágenes orientado a la detección de contenido generado por IA y a la atribución del proveedor que lo produjo. Lo desarrolla Victor Kuznetsov (wiltodelta) como parte del proyecto remove-ai-watermarks / raiw.cc, y se distribuye bajo licencia Apache-2.0. Resuelve un problema doble: por un lado, decidir si una imagen tiene evidencia de haber sido generada sintéticamente; por otro, identificar, cuando la evidencia en píxeles es lo bastante fuerte, la familia de proveedor (OpenAI/GPT-Image/DALL-E, Google/Imagen, Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream, Grok) e incluso la subfamilia de versión.

El modelo parte del backbone finetuneado `OwensLab/commfor-model-384` (tarea image-classification en transformers) y añade módulos Python personalizados para clasificación open-set, de modo que puede abstenerse y devolver `unknown` en lugar de forzar una etiqueta de proveedor. El paquete pesa 61,3 MB en pesos y el repositorio ocupa 4,1 GB, con inferencia pensada para ejecutarse en CPU mediante ONNX Runtime y NumPy dentro del paquete `raiw-source-classify` (pip/CLI), y también a través del pipeline de Transformers usando el ID del modelo.

Su relevancia actual está en que acompaña los resultados con un benchmark abierto y reproducible de 578 imágenes (200 trampas no-AI y 378 imágenes AI nativas y transcodificadas) y un test sellado de 4.421 padres, con una tasa de falsos positivos del 0 % sobre las 200 trampas no-AI y un ROC-AUC nativo de 0,9996. Es importante señalar que no es un detector de SynthID ni verifica marcas de agua criptográficas: trabaja únicamente sobre píxeles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de clasificación de imágenes derivada de `OwensLab/commfor-model-384` (backbone no especificado en detalle), con módulos `custom_code` de clasificación open-set y atribución de proveedor |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible; se ofrece un bundle ONNX para ejecución en CPU (`multi-provider-source-v12.npz`) |
| Idiomas soportados | no disponible (las etiquetas de salida son en inglés: nombres de proveedor, `unknown`, `abstained`, `feature_unavailable`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `multi-provider-source-v12.npz` (bundle con modelo ONNX incluido) y carga vía Transformers con archivos de configuración y módulos Python personalizados |

## Arquitectura y entrenamiento

La arquitectura es una red de clasificación de imágenes basada en el backbone `OwensLab/commfor-model-384`, sobre el que se construye un cabezal de clasificación abierto (`open-set-classification`) orientado a dos tareas simultáneas: detección binaria de imagen sintética y atribución multi-proveedor con nivel de subfamilia de versión. El modelo produce un campo `synthetic_detected`, una etiqueta `label` (proveedor o `unknown`), `version_subfamily`, y un campo `reason` que explica la abstención (`abstained`, `feature_unavailable`). Los pesos y la lógica de inferencia se encapsulan en un bundle `.npz` que contiene el modelo ONNX y puede ejecutarse en CPU con ONNX Runtime y NumPy.

No se han publicado en la información disponible el número de tokens, la composición del dataset de entrenamiento, ni detalles sobre etapas de RLHF o DPO (no aplicables a un modelo de clasificación). Sí se referencia el dataset `wiltodelta/ai-image-detector-false-positives-bench` y dos bancos de evaluación: el benchmark abierto `raiw-open-578` y un test sellado `raiw-locked-test` de 4.421 imágenes padre. El modelo está etiquetado como `finetune` de `OwensLab/commfor-model-384`.

## Capacidades

- Detección binaria de imágenes generadas por IA a partir de píxeles, con puntuación `synthetic_detected`.
- Atribución de proveedor multi-familia: OpenAI / GPT-Image / DALL-E, Google / Imagen, Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream, Grok, además de etiqueta `unknown`.
- Identificación opcional de la subfamilia de versión del modelo generador cuando la evidencia es suficiente.
- Clasificación open-set: el modelo puede abstenerse y devolver `unknown` con un motivo explícito (`abstained`, `feature_unavailable`).
- Ejecución en CPU sin GPU mediante ONNX Runtime y NumPy, pensada para escaneo de imágenes sueltas o de carpetas completas.
- Interfaz de paquete Python y CLI (`pip install raiw-source-classify`; `raiw-source-classify image.jpg --json`) con salida JSON estructurada.
- Inferencia offline: posibilidad de usar un bundle de pesos local mediante la variable de entorno `RAIW_SOURCE_CLASSIFY_WEIGHTS`.
- Integración con Transformers mediante `pipeline` usando el ID del modelo (requiere configuración y módulos Python personalizados).

## Casos de uso

- Moderación de contenido en plataformas: el detector permite marcar imágenes subidas por usuarios como probablemente generadas por IA con FPR del 0 % sobre las 200 trampas no-AI del benchmark (fotos de cámara, capturas de UI, diagramas científicos y documentos escaneados), reduciendo falsos positivos en contenido legítimo no-AI.
- Forense de imágenes y análisis periodístico: combinar el veredicto binario `synthetic_detected` con el campo de proveedor y la subfamilia de versión permite recabar indicios de origen antes de verificar credenciales de contenido firmadas por separado.
- Clasificación por lotes de archivos en archivos digitales o repositorios: la CLI puede escanear una carpeta completa en CPU, con ~354 ms por imagen en el benchmark del autor, lo que permite auditar colecciones sin infraestructura GPU.
- Redacción editorial y verificación previa a publicación: el modelo puede usarse en un paso previo a la publicación para señalar imágenes sospechosas y derivarlas a revisión humana cuando el resultado sea `unknown` o `abstained`.
- Pipelines de atribución de contenido en productos de IA: cuando la evidencia en píxeles es fuerte, la etiqueta de proveedor puede alimentar sistemas de trazabilidad de contenido o informes de auditoría.
- Integración en servicios de plataforma sin GPU: al ejecutarse en CPU con ONNX Runtime y ocupar 61,3 MB el bundle de pesos, encaja en microservicios o contenedores ligeros de despliegue.
- Evaluación comparativa de detectores: el modelo está integrado en el benchmark abierto de 20 modelos y su leaderboard, útil para investigadores que quieran reproducir comparativas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) en su model-index:

| Benchmark | Metrica | Valor | Verificado |
|---|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-AI + 378 AI) | Non-AI False Positive Rate (200 trampas) | 0,0 % | No |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % | No |
| Open 578-Image Multi-Regime AI Detector Benchmark | Overall AI Recall (378) | 84,9 % | No |
| Open 578-Image Multi-Regime AI Detector Benchmark | Native AI Recall (125) | 96,0 % | No |
| Open 578-Image Multi-Regime AI Detector Benchmark | Transcoded Arena AI Recall (253) | 79,4 % | No |
| Sealed Locked Test (4.421 padres) | ROC-AUC (Native) | 0,9996 | No |
| Sealed Locked Test (4.421 padres) | Native Synthetic Recall | 97,16 % | No |

Según la tabla comparativa del autor en la model card (20-detector benchmark), el modelo reporta 354 ms por imagen en CPU y 61,3 MB de pesos, frente a `s-gehring/detectra-openfake` (91,5 % de recall AI, pero licencia CC-BY-NC-4.0 no comercial y sin atribución de proveedor) y `OwensLab/commfor-model-384` (57,1 % de recall AI, licencia MIT, sin atribución de proveedor). La tabla de la model card se interrumpe en la tercera fila, por lo que no se dispone de más comparaciones completas.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para CPU con ONNX Runtime y NumPy; el benchmark del autor reporta ~354 ms por imagen.
- VRAM estimada: no aplica en el flujo principal, que es CPU-only; no se proporcionan estimaciones de VRAM en la información disponible.
- GPU recomendadas: no disponibles; el modelo no está presentado como orientado a GPU.
- Cabida en GPU consumer: no aplica al flujo principal documentado (CPU).
- Opciones de despliegue: paquete pip/CLI `raiw-source-classify`, ONNX Runtime en CPU, bundle offline `.npz` con `RAIW_SOURCE_CLASSIFY_WEIGHTS`, y pipeline de Transformers mediante el ID del modelo.
- Latencia y throughput estimados: 354 ms por imagen en CPU según el benchmark abierto del autor; el resto de las métricas de latencia y throughput no están disponibles.

## Comparativa con modelos similares

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR (200 trampas) | AI Recall (378) | Proveedor + version |
|---|---|---|---|---|---|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativo) | 10 familias + version |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |

Datos tomados de la tabla comparativa del autor en la model card; la tabla original está incompleta en la información disponible, por lo que no se dispone de más comparadores del benchmark de 20 detectores.

## Limitaciones y advertencias

- No es un detector de SynthID ni decodifica ni verifica cargas de marca de agua criptográficas o invisibles: el campo `watermark_truth` es `unknown`. Un resultado `unknown` no implica ausencia de SynthID, y una etiqueta de proveedor no prueba su presencia.
- La estimación procede únicamente de píxeles: no autentica metadatos ni prueba quién creó la imagen. Las afirmaciones de origen firmadas deben verificarse por separado con credenciales de contenido.
- Las etiquetas describen pipelines completos de generación y exportación, por lo que pueden estar confundidas por renderizador, geometría, codificación, postprocesado y estado de marca de agua. Una imagen reescalada puede seguir pareciendo sintética aunque el proveedor sea `unknown`.
- Un resultado negativo puede omitir imágenes de IA (falsos negativos); el recall global declarado es del 84,9 %, y baja al 79,4 % en imágenes AI transcodificadas.
- Riesgo de abstención: si `reason` es `feature_unavailable`, el clasificador no pudo evaluar la imagen.
- No se dispone de datos sobre sesgos demográficos o de otra índole, ni sobre idiomas soportados distintos de las etiquetas en inglés.
- Licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribución y notificación de cambios; consultar el texto exacto de la licencia.
- Los resultados de benchmark son declarados por el autor con `verified: false`, por lo que conviene tratarlos como no auditados de forma independiente.
- El repositorio ocupa 4,1 GB aunque el bundle de pesos sea de 61,3 MB; prever espacio para archivos auxiliares y para Transformers.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify
- Archivos del repositorio: https://huggingface.co/wiltodelta/raiw-source-classify/tree/main
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Liberación de pesos en GitHub: https://github.com/wiltodelta/raiw-source-classify/releases
- Repositorio `remove-ai-watermarks`: https://github.com/wiltodelta/remove-ai-watermarks
- Notebook de demostración: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Sitio del autor: https://wiltodelta.com/
- Proyecto raiw.cc: https://raiw.cc
- Paquete en PyPI: no disponible (referenciado por nombre en la model card: `raiw-source-classify`)
