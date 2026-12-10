# wiltodelta/raiw-source-classify

## Resumen

RAIW source-pipeline classifier (variante `multi-provider-source-v10`) es un modelo de clasificación de imágenes desarrollado por wiltodelta dentro del proyecto `remove-ai-watermarks`. Su función es atribuir la procedencia de una imagen a una de diez familias de proveedores de generación con IA (OpenAI, Google, ByteDance, Flux, Stable Diffusion, Meta, Midjourney, Ideogram, Firefly y xAI) más una clase `unknown`, y adicionalmente estimar la versión o pipeline de exportación, junto con una detección binaria calibrada de contenido sintético.

El modelo no es un transformer generativo ni un detector de marcas de agua criptográficas: es un clasificador de visión ligero (67 MB) distribuido en formato ONNX que se ejecuta exclusivamente en CPU y sin dependencia de PyTorch ni de serialización con pickle (`allow_pickle=False`). Está diseñado para resistir transformaciones habituales en producción como redimensionado externo, recompresión por redes sociales, inpainting localizado y transcodificación de contenedor.

Su relevancia actual radica en que aborda dos problemas prácticos de la forensia de imágenes: la atribución de proveedor (no solo "es IA o no") y la clasificación en régimen open-set, donde el modelo puede abstenerse y devolver `unknown` en lugar de forzar una etiqueta. Con 814 descargas y licencia Apache-2.0, se posiciona como una alternativa ligera y comercialmente permisiva frente a detectores más pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de visión multimodal, pesos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen) |
| Tipos de cuantizacion | no disponible (bundle ONNX de 67 MB, ejecución CPU) |
| Idiomas soportados | no aplica (clasificación de imagen, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX + bundle `.npz` (`multi-provider-source-v10.npz`), sin pickle |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red (capas, tipo de backbone ni resolución de entrada). Se describe como un clasificador "multimodal" de pipeline de píxeles que opera sobre un bundle de pesos unificado de 67 MB en ONNX, con inferencia CPU-only y sin necesidad de PyTorch. El modelo produce tres salidas: una etiqueta de familia de proveedor (10 familias más `unknown`), una atribución de versión de modelo/exportación (`version_subfamily`) y una detección binaria calibrada (`synthetic_detected`, `synthetic_probability`).

El entrenamiento se orienta explícitamente a robustez frente a transformaciones de post-proceso: redimensionado foráneo, recompresión social, inpainting localizado y transcodificación de contenedor. La clasificación es de tipo open-set, de modo que el modelo puede abstenerse y devolver `unknown` cuando la imagen no encaja con las familias conocidas. No se especifican en la información disponible el número de imágenes de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF/DPO (no aplicables a un clasificador de este tipo).

## Capacidades

- Clasificación de familia de proveedor de generación de imagen entre diez familias (`openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`) más `unknown`.
- Atribución de versión o subfamilia de modelo/exportación (`version_subfamily`), por ejemplo `openai:gpt_image_1_5`.
- Detección binaria calibrada de contenido sintético (`synthetic_detected`, `synthetic_probability`).
- Clasificación open-set con abstención explícita mediante la etiqueta `unknown`.
- Robustez declarada frente a redimensionado externo, recompresión por redes sociales, inpainting localizado y transcodificación de contenedor.
- Ejecución CPU-only sin PyTorch, con API Python (`SourceClassifier`), CLI (`raiw-source-classify`) y microservicio HTTP en Docker.
- No soporta tool calling, agentes ni generación de texto; no es un detector de SynthID ni verifica marcas de agua criptográficas.

## Casos de uso

- Moderación y trazabilidad de contenido en plataformas: integrar el clasificador en el pipeline de subida para etiquetar imágenes según proveedor de origen y detectar contenido sintético, aprovechando su bajo coste (67 MB, 372 ms en CPU) y su licencia Apache-2.0.
- Verificación periodística y fact-checking: atribuir una imagen a una familia de generación concreta y consultar la probabilidad de contenido sintético antes de publicar, usando la abstención `unknown` como señal de incertidumbre.
- Forensia digital y análisis de evidencia: clasificar lotes de imágenes incautadas o recopiladas para priorizar el análisis manual según proveedor y versión de exportación.
- Microservicio HTTP en producción políglota: desplegar el contenedor Docker (`ghcr.io/wiltodelta/raiw-source-classify`) y consumirlo desde Go, Node, Rust o Java mediante `POST /classify`, sin dependencias de Python en el cliente.
- Automatización de flujos de trabajo (n8n, CI/CD): invocar el CLI `raiw-source-classify image.jpg --json` dentro de pipelines para auditar repositorios de imágenes o assets de marketing.
- Investigación sobre detección de IA: usar el benchmark abierto de 578 imágenes y el leaderboard de 20 detectores para comparar metodologías, dado que el modelo forma parte de un ecosistema reproducible.
- Integración en herramientas de eliminación de marcas de agua: el paquete `remove-ai-watermarks[source-classify]` expone `raiw.classify_source("image.jpg")` para combinar la atribución de origen con el resto del pipeline.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el benchmark abierto de 578 imágenes (200 trampas no-IA + 378 imágenes IA nativas y transcodificadas):

| Modelo | Licencia | Pesos | CPU ms | FPR no-IA (200 trampas) | Recall IA (378) | Proveedor + version |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 67 MB | 372 ms | 0.0% | 82.8% (93.6% nativas) | 10 familias + version |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 | 29 MB | 305 ms | 0.0% | 91.5% | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0.0% | 57.1% | No |
| `abacusai/Smaug-AI-Image-Detector` | Apache-2.0 | 837 MB | 29.473 ms | 3.5% | 85.2% | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31.5% | 89.7% | No |
| `umm-maybe/AI-image-detector` | CC-BY-4.0 | 332 MB | 1.079 ms | 27.0% | 14.0% | No |

## Requisitos de hardware

- Inferencia exclusivamente en CPU: no requiere GPU ni VRAM dedicada.
- Bundle de pesos de 67 MB; el repositorio completo ocupa 4,0 GB (incluye artefactos adicionales).
- Latencia medida en el benchmark: 372 ms por imagen en CPU.
- Despliegue mediante paquete Python (`pip install raiw-source-classify`), CLI, microservicio Docker (`ghcr.io/wiltodelta/raiw-source-classify:latest`) o `uv run` con los scripts `infer.py` y `benchmark.py`.
- Sin dependencia de PyTorch, vLLM, llama.cpp ni TGI; el runtime es ONNX Runtime en CPU.
- Throughput estimado: aproximadamente 2,7 imágenes por segundo por núcleo de CPU en las condiciones del benchmark (no confirmado para otros entornos).

## Comparativa con modelos similares

| Modelo | Parametros/pesos | Contexto | Rendimiento (recall IA / FPR) | Licencia | Atribucion proveedor |
|---|---|---|---|---|---|
| `wiltodelta/raiw-source-classify` | 67 MB | no aplica | 82,8% / 0,0% | Apache-2.0 | Si (10 familias + version) |
| `s-gehring/detectra-openfake` | 29 MB | no aplica | 91,5% / 0,0% | CC-BY-NC-4.0 | No |
| `OwensLab/commfor-model-384` | 83 MB | no aplica | 57,1% / 0,0% | MIT | No |
| `abacusai/Smaug-AI-Image-Detector` | 837 MB | no aplica | 85,2% / 3,5% | Apache-2.0 | No |

La ventaja diferencial del modelo de wiltodelta es la atribución de proveedor y versión, junto con la licencia Apache-2.0 que permite uso comercial. Su recall es inferior al de `detectra-openfake`, pero este último no ofrece atribución y su licencia es no comercial.

## Limitaciones y advertencias

- No es un detector de SynthID ni decodifica marcas de agua criptográficas o invisibles; `watermark_truth="unknown"` por diseño.
- Las etiquetas describen pipelines completos de generación y exportación de píxeles, por lo que renderizador, geometría, codificación, post-proceso y estado de marca de agua pueden confundirse entre sí.
- La etiqueta `unknown` no implica ausencia de SynthID, y una etiqueta de proveedor no prueba la presencia de SynthID.
- Recall IA del 82,8% (93,6% en imágenes nativas): puede haber falsos negativos, especialmente en imágenes transcodificadas.
- Sesgos específicos no documentados en la información disponible.
- Riesgo de alucinación no aplicable (es un clasificador, no un generador), pero sí de clasificación errónea en imágenes fuera de distribución.
- Licencia Apache-2.0 permite uso comercial; verificar las condiciones de los pesos publicados en GitHub Releases y Hugging Face.
- Sin soporte de idiomas ni texto; limitado a clasificación de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify
- Repositorio GitHub: https://github.com/wiltodelta/raiw-source-classify
- Releases de pesos (GitHub): https://github.com/wiltodelta/raiw-source-classify/releases/latest
- Paquete PyPI: https://pypi.org/project/raiw-source-classify/
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Proyecto `remove-ai-watermarks`: https://github.com/wiltodelta/remove-ai-watermarks
- Imagen Docker: ghcr.io/wiltodelta/raiw-source-classify:latest
- Space de Remove AI Watermarks: https://huggingface.co/spaces/wiltodelta/remove-ai-watermarks
