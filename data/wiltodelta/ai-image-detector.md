# wiltodelta/ai-image-detector

## Resumen

`wiltodelta/ai-image-detector` es un clasificador de imágenes desarrollado por Victor Kuznetsov (wiltodelta) que combina dos tareas: detección binaria de imágenes generadas por IA y clasificación open-set del pipeline de origen entre diez familias de proveedores (OpenAI, Google, ByteDance, Flux, Stable Diffusion, Meta, Midjourney, Ideogram, Firefly y xAI, más la clase `unknown`). Se distribuye como un paquete unificado de 61,38 MB, pensado para ejecutarse en CPU con ONNX Runtime y sin dependencia de PyTorch, bajo licencia Apache-2.0.

El modelo parte del backbone `OwensLab/commfor-model-384` y añade una rama de forense de píxeles a 512 dimensiones sin remuestreo, junto con una rama doble ONNX basada en ViT-S/16 a resolución 384 para atribución de versión de modelo/exportación y detección binaria calibrada. Está diseñado para mantener el rendimiento bajo reescalado externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor, escenarios donde los detectores habituales degradan su precisión.

Su relevancia actual radica en que ofrece atribución de proveedor y versión con licencia permisiva y huella reducida, algo poco común en detectores de imágenes sintéticas, muchos de los cuales usan licencias no comerciales o modelos de cientos de megabytes. No es un detector de SynthID ni verifica marcas de agua criptográficas o invisibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: rama de forense de píxeles (512-d, sin remuestreo) + rama doble ONNX ViT-S/16@384 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen) |
| Tipos de cuantizacion | no disponible (pesos ONNX, ejecución en CPU) |
| Idiomas soportados | no disponible (modelo de imagen, sin etiquetas de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (paquete unificado de 61,38 MB, pickle-free con `allow_pickle=False`) |

## Arquitectura y entrenamiento

El modelo combina dos ramas. La primera es una rama de forense de píxeles de 512 dimensiones que opera sin remuestreo, orientada a capturar artefactos de generación y exportación. La segunda es una rama doble ONNX basada en ViT-S/16 a 384 píxeles, construida sobre el backbone `OwensLab/commfor-model-384`, que produce dos cabeceras: una de atribución de versión (`version_subfamily`) para identificar familia y versión de modelo/exportación, y otra de detección binaria calibrada (`synthetic_detected`, `synthetic_probability`).

El autor declara que el entrenamiento busca robustez frente a reescalado externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor. No se han publicado en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de RLHF/DPO (no aplicables en clasificación de imagen). El paquete se distribuye sin pickle (`allow_pickle=False`) y con ejecución exclusiva en CPU mediante ONNX Runtime.

## Capacidades

- Detección binaria de imágenes generadas por IA con probabilidad calibrada (`synthetic_probability`).
- Clasificación open-set del pipeline de origen entre diez familias de proveedores: `openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`, más `unknown`.
- Atribución de versión (`version_subfamily`), por ejemplo `openai:gpt_image_1_5`.
- Robustez declarada frente a reescalado externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor.
- Ejecución en CPU con ONNX Runtime, sin PyTorch.
- Paquete Python independiente (`raiw-source-classify`) con `SourceClassifier.from_pretrained`.
- No realiza decodificación ni verificación de marcas de agua criptográficas o invisibles (no es un detector de SynthID; `watermark_truth="unknown"`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión descriptiva, tool calling ni agentes.

## Casos de uso

- Moderación de contenido en plataformas: el modelo permite filtrar imágenes sintéticas en pipelines de subida con un coste de CPU bajo (336 ms por imagen según el benchmark del autor), lo que facilita el despliegue sin GPU.
- Verificación de autenticidad en medios: redacciones y agencias pueden marcar imágenes candidatas a ser generadas por IA antes de publicación, usando la probabilidad calibrada y la etiqueta de proveedor como señal preliminar.
- Forense de imágenes y análisis de procedencia: la atribución de familia y versión (`version_subfamily`) permite agrupar imágenes por pipeline de origen en investigaciones de desinformación o auditorías de contenido.
- Detección en entornos con recursos limitados: al ejecutarse en CPU con ONNX Runtime y ocupar 61,38 MB, es adecuado para servidores sin GPU, contenedores ligeros o despliegues en el borde.
- Integración en flujos de trabajo de confianza y seguridad: puede alimentar sistemas de scoring de riesgo que combinen la probabilidad sintética con otras señales (metadatos, marcas de agua) para decisiones de revisión humana.
- Análisis de robustez en investigación: su evaluación declarada bajo reescalado, recompresión, inpainting y transcodificación lo hace útil como línea base en estudios comparativos de detectores.
- Clasificación de grandes lotes en pipelines de datos: la ejecución sin PyTorch y con un único paquete simplifica el despliegue en procesos batch de clasificación de imágenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-IA + 378 IA) | Non-AI False Positive Rate (200 trampas) | 0,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Overall AI Recall (378) | 86,2 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Native AI Recall (125) | 95,2 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Transcoded Arena AI Recall (253) | 81,8 % |
| Sealed Locked Test (4.421 parents) | ROC-AUC (Native) | 0,9996 |
| Sealed Locked Test (4.421 parents) | Native Synthetic Recall | 97,25 % |

Comparativa declarada por el autor en el benchmark abierto de 578 imágenes (20 detectores):

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR (200 trampas) | AI Recall (378) | Proveedor + versión |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,4 MB | 336 ms | 0,0 % | 86,2 % (95,2 % nativo) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-Image-Detector` | Apache-2.0 | 837 MB | 29.473 ms | 3,5 % | 85,2 % | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |
| `umm-maybe/AI-image-detector` | CC-BY-4.0 | 332 MB | 1.079 ms | 27,0 % | 14,0 % | No |

## Requisitos de hardware

- Inferencia en CPU: el autor declara ejecución exclusiva en CPU con ONNX Runtime, sin PyTorch; el benchmark reporta 336 ms por imagen.
- VRAM estimada: no aplica en el modo CPU declarado; no se han publicado requisitos de GPU.
- GPU recomendadas: no disponible (el modelo está diseñado para CPU).
- Cabe en GPU de consumo: no disponible; no se documenta despliegue en GPU.
- Opciones de despliegue: paquete Python `raiw-source-classify` (`SourceClassifier.from_pretrained`) y ejecución ONNX Runtime; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput: 336 ms por imagen en CPU según el benchmark del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR | AI Recall | Proveedor + versión |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/ai-image-detector` (`raiw-source-classify`) | Apache-2.0 | 61,4 MB | 336 ms | 0,0 % | 86,2 % | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-Image-Detector` | Apache-2.0 | 837 MB | 29.473 ms | 3,5 % | 85,2 % | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |
| `umm-maybe/AI-image-detector` | CC-BY-4.0 | 332 MB | 1.079 ms | 27,0 % | 14,0 % | No |

Frente a `detectra-openfake`, este modelo tiene menor recall global (86,2 % frente a 91,5 %) pero ofrece atribución de proveedor y versión y licencia Apache-2.0 en lugar de CC-BY-NC-4.0. Frente a su propio backbone `commfor-model-384`, mejora el recall de 57,1 % a 86,2 % manteniendo FPR 0,0 % y añadiendo atribución. Frente a `Smaug-AI-Image-Detector`, obtiene mejor FPR (0,0 % frente a 3,5 %), recall similar (86,2 % frente a 85,2 %) y un coste de CPU dos órdenes de magnitud menor (336 ms frente a 29.473 ms) con 61,4 MB frente a 837 MB.

## Limitaciones y advertencias

- No es un detector de SynthID ni decodifica o verifica marcas de agua criptográficas o invisibles; `watermark_truth="unknown"` y una etiqueta de proveedor no prueba la presencia de SynthID.
- Las etiquetas describen pipelines completos de generación y exportación de píxeles, por lo que renderizador, geometría, codificación, posprocesado y estado de marca de agua pueden confundirse.
- La clase `unknown` no implica ausencia de SynthID ni de proveedor identificable.
- El recall cae en imágenes transcodificadas (81,8 %) frente a nativas (95,2 %), lo que puede producir falsos negativos en contenido recomprimido o reescalado.
- Los resultados de benchmark están declarados por el autor y marcados como no verificados (`verified: false`).
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni tasas de alucinación (no aplica en clasificación, pero sí posibles errores de atribución).
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución.
- No se documentan idiomas soportados ni metadatos multilingües; el modelo opera sobre imágenes, no sobre texto.
- El paquete se distribuye sin pickle (`allow_pickle=False`), lo que reduce riesgos de deserialización, pero no se han publicado auditorías independientes de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/ai-image-detector
- Repositorio espejo: https://huggingface.co/wiltodelta/raiw-source-classify
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Sitio del autor: https://wiltodelta.com/
- Repositorio GitHub: https://github.com/wiltodelta/remove-ai-watermarks
- GitHub de pesos: https://github.com/wiltodelta/raiw-source-classify/releases/latest
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Paquete PyPI: https://pypi.org/project/raiw-source-classify/
- Proyecto raiw.cc: https://raiw.cc
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
