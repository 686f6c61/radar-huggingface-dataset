# wiltodelta/raiw-source-classify

## Resumen

`wiltodelta/raiw-source-classify` es un clasificador de imágenes orientado a la detección de imágenes generadas por IA y a la atribución de su proveedor de origen. Lo desarrolla Victor Kuznetsov (wiltodelta) como parte de los proyectos remove-ai-watermarks y raiw.cc. Resuelve dos problemas: decidir si una imagen es sintética o no (detección binaria calibrada) y, cuando es posible, identificar la familia de proveedor y la versión de exportación (`openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`, más `unknown`).

El modelo parte de `OwensLab/commfor-model-384` y añade una rama de forense de píxeles de 512 dimensiones sin remuestreo, combinada con un ViT-S/16@384 en ONNX de doble rama para la atribución de versión (`version_subfamily`) y la detección binaria calibrada. Su propuesta diferencial es el despliegue en CPU: el paquete unificado pesa 61,34 MB, no requiere PyTorch (NumPy + ONNX Runtime), carga sin pickle (`allow_pickle=False`) y procesa una imagen en torno a 354 ms en CPU.

Es relevante ahora porque la atribución de origen de imágenes sintéticas se ha convertido en un requisito de moderación de contenido y verificación de procedencia, y la mayoría de detectores publicados o bien son no comerciales, o bien tienen tasas de falsos positivos altas sobre capturas de pantalla, diagramas y documentos escaneados. Este modelo declara 0,0 % de FPR sobre 200 trampas no-AI y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16@384 de doble rama en ONNX + rama de forense de píxeles de 512 dimensiones sin remuestreo |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el paquete unificado ocupa 61,34 MB) |
| Idiomas soportados | no disponible (entrada de imagen; etiquetas en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (paquete unificado sin pickle, `allow_pickle=False`) |

Otros datos del repositorio: tamaño del repo en Hugging Face 4,1 GB, pipeline `image-classification`, librería `transformers` con `custom_code`, modelo base `OwensLab/commfor-model-384`, 2.242 descargas y 2 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El clasificador se construye sobre `OwensLab/commfor-model-384` (ViT-S/16 a resolución 384) y opera en dos etapas. La primera etapa combina una rama de forense de píxeles de 512 dimensiones que no aplica remuestreo, pensada para conservar artefactos de generación y exportación, con un ViT-S/16@384 en ONNX de doble rama. La segunda etapa realiza la atribución de modelo/versión de exportación (`version_subfamily`) y la detección binaria calibrada de imagen sintética (`synthetic_detected`, `synthetic_probability`).

El autor indica que el modelo está diseñado para mantener el rendimiento bajo resize externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor, escenarios que degradan los detectores basados únicamente en marcas o metadatos. Las etiquetas describen pipelines completos de generación y exportación, de modo que renderizador, geometría, codificación, post-procesado y estado de marca de agua pueden estar confundidos entre sí. No se han publicado en la información disponible detalles sobre volumen de tokens, composición del dataset de entrenamiento ni si se empleó RLHF, DPO o ajuste supervisado concreto.

El modelo **no es un detector de SynthID**: no decodifica ni verifica cargas criptográficas o marcas de agua invisibles, y devuelve `watermark_truth="unknown"`. La etiqueta `unknown` no implica ausencia de SynthID, y una etiqueta de proveedor no demuestra su presencia.

## Capacidades

- Detección binaria de imagen generada por IA con probabilidad calibrada (`synthetic_probability`).
- Clasificación open-set de proveedor de origen en 10 familias (`openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`) más la clase `unknown`.
- Atribución de subfamilia de versión de exportación (`version_subfamily`), por ejemplo `openai:gpt_image_1_5`.
- Robustez declarada frente a resize externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor.
- Inferencia en CPU sin PyTorch, mediante NumPy y ONNX Runtime, con carga de pesos sin pickle.
- Paquete Python independiente (`raiw-source-classify`) instalable por pip.
- No realiza verificación de marcas de agua criptográficas ni de SynthID.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes sintéticas antes de publicación usando `synthetic_probability` como señal calibrada, con un FPR declarado del 0,0 % sobre 200 trampas no-AI (fotos de cámara, capturas de UI, diagramas científicos y documentos escaneados), lo que reduce el bloqueo erróneo de contenido legítimo.
- Atribución de procedencia en flujos de verificación de medios: asignar una familia de proveedor y una subfamilia de versión a imágenes recibidas por agencias o equipos de fact-checking, aceptando `unknown` cuando la imagen ha sido transcodificada o recomprimida.
- Forense de imagen en investigación periodística: clasificar lotes de imágenes de una fuente antes de su publicación, documentando la probabilidad sintética y la familia de proveedor como evidencia preliminar, sin asumir que la etiqueta de proveedor prueba la presencia de marca de agua.
- Integración en pipelines de CI/CD de moderación: el paquete ONNX en CPU (354 ms por imagen, 61,34 MB) permite ejecutar el clasificador en runners sin GPU y sin dependencia de PyTorch, con carga segura sin pickle.
- Detección en entornos con recursos limitados: despliegue en servidores CPU o dispositivos edge donde los detectores de 700-800 MB (Sumsub, Smaug) implican latencias de segundos a decenas de segundos por imagen.
- Análisis de contenido generado en redes sociales: evaluar imágenes recompresionadas o redimensionadas por la plataforma, escenario en el que el modelo declara 79,4 % de recall sobre 253 imágenes AI transcodificadas del benchmark abierto.
- Auditoría de datasets: etiquetar conjuntos de imágenes de entrenamiento para separar muestras nativas de IA, transcodificadas y no-AI, usando la clase `unknown` como categoría de revisión manual.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente en la información disponible):

| Benchmark | Metrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-AI + 378 AI) | Non-AI False Positive Rate (200 traps) | 0,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Overall AI Recall (378) | 84,9 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Native AI Recall (125) | 96,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Transcoded Arena AI Recall (253) | 79,4 % |
| Sealed Locked Test (4.421 padres) | ROC-AUC (Native) | 0,9996 |
| Sealed Locked Test (4.421 padres) | Native Synthetic Recall | 97,16 % |

Comparativa del propio autor en el benchmark abierto de 578 imágenes:

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR (200 traps) | AI Recall (378) | Provider + version |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativas) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-Image-Detector` | Apache-2.0 | 837 MB | 29.473 ms | 3,5 % | 85,2 % | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |
| `umm-maybe/AI-image-detector` | CC-BY-4.0 | 332 MB | 1.079 ms | 27,0 % | 14,0 % | No |

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el paquete unificado ocupa 61,34 MB y no requiere PyTorch (NumPy + ONNX Runtime).
- VRAM estimada: 0 GB en el modo CPU documentado; no se publican requisitos de GPU en la información disponible.
- GPU recomendadas: no disponible. El diseño declarado es CPU-only.
- Cabe en cualquier equipo consumer: no necesita GPU; el límite práctico es el tiempo de proceso por imagen (354 ms en el benchmark del autor).
- Opciones de despliegue: paquete Python `raiw-source-classify` (pip), ONNX Runtime, integración con `transformers` mediante `custom_code`, y los repositorios GitHub y Hugging Face del autor.
- Latencia y throughput: 354 ms por imagen en CPU según la tabla comparativa del autor; no se publica throughput agregado ni latencia en GPU.
- Tamaño del repo en Hugging Face: 4,1 GB (incluye artefactos adicionales al paquete de 61,34 MB).

## Comparativa con modelos similares

| Modelo | Licencia | Pesos | CPU ms | FPR no-AI | Recall AI | Atribución de proveedor |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-Image-Detector` | Apache-2.0 | 837 MB | 29.473 ms | 3,5 % | 85,2 % | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |
| `umm-maybe/AI-image-detector` | CC-BY-4.0 | 332 MB | 1.079 ms | 27,0 % | 14,0 % | No |

Diferencia clave: `detectra-openfake` tiene mayor recall (91,5 % frente a 84,9 %) pero licencia no comercial y no atribuye proveedor; `Smaug` y `Sumsub` tienen recalls comparables o superiores pero pesan más de 700 MB, tardan entre 2,5 y 29 segundos por imagen en CPU y presentan FPR de 3,5 % y 31,5 %. `raiw-source-classify` es el único de la tabla que combina licencia Apache-2.0, atribución de proveedor y versión, y FPR declarado del 0,0 %.

## Limitaciones y advertencias

- No es un detector de SynthID ni verifica cargas criptográficas o marcas de agua invisibles; `watermark_truth` es siempre `unknown`.
- Las etiquetas describen pipelines completos de generación y exportación, por lo que renderizador, geometría, codificación, post-procesado y estado de marca de agua pueden confundirse entre sí.
- `unknown` no significa que SynthID esté ausente; una etiqueta de proveedor no prueba que SynthID esté presente.
- El recall sobre imágenes AI transcodificadas (79,4 %) es notablemente inferior al de imágenes nativas (96,0 %); las imágenes recomprimidas o redimensionadas son el punto débil.
- Los benchmarks son declarados por el autor y figuran como no verificados (`verified: false`) en el model-index; el benchmark abierto de 578 imágenes es pequeño y reproducible, pero no es una evaluación independiente.
- Sesgos conocidos: no se documentan en la información disponible; el conjunto de trampas no-AI se limita a fotos de cámara, capturas de UI, diagramas científicos y documentos escaneados.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí riesgo de atribución errónea de proveedor cuando la imagen ha sufrido transformaciones.
- Restricciones de licencia: Apache-2.0 permite uso comercial; no se documentan restricciones adicionales en la información disponible.
- En producción, conviene tratar la etiqueta de proveedor como hipótesis y no como prueba forense concluyente, y combinar la probabilidad sintética con revisión humana en casos de `unknown`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify
- Espejo del detector: https://huggingface.co/wiltodelta/ai-image-detector
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Sitio del autor: https://wiltodelta.com/
- Repositorio remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- Proyecto raiw.cc: https://raiw.cc
- Paquete PyPI: https://pypi.org/project/raiw-source-classify/
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Notebook de demostración en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Releases de pesos en GitHub: https://github.com/wiltodelta/raiw-source-classify/releases/latest
- Dataset de falsos positivos: https://huggingface.co/datasets/wiltodelta/ai-image-detector-false-positives-bench
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
