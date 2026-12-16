# wiltodelta/raiw-source-classify

## Resumen

RAIW source-classify (identificador interno `multi-provider-source-v12`) es un clasificador de imágenes desarrollado por Victor Kuznetsov (wiltodelta) que combina detección binaria de imágenes generadas por IA con atribución de proveedor y versión de pipeline de generación. Se distribuye como un paquete unificado de 61,34 MB, pensado para ejecutarse en CPU (sin necesidad de GPU ni PyTorch), con licencia Apache-2.0 y sin dependencias de pickle (`allow_pickle=False`).

El modelo parte del backbone `OwensLab/commfor-model-384` y añade una rama de forense de píxeles a 512 dimensiones sin remuestreo, junto con una rama doble ONNX ViT-S/16 a 384 píxeles para la atribución de versión de modelo/exportación (`version_subfamily`) y la detección binaria calibrada. Está diseñado para mantener el rendimiento bajo resize externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor, escenarios habituales en los que los detectores de IA fallan.

Es relevante porque cubre una tarea poco común: no solo detecta si una imagen es sintética, sino que atribuye el proveedor entre 10 familias (OpenAI, Google, ByteDance, Flux, Stable Diffusion, Meta, Midjourney, Ideogram, Firefly, xAI) más la clase `unknown`. El autor publica además un benchmark abierto reproducible de 578 imágenes y un leaderboard con 20 detectores comparados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: rama de forense de píxeles (512-d, sin remuestreo) + ViT-S/16@384 ONNX de dos ramas para atribución y detección binaria |
| Parametros totales | no disponible (pesos unificados de 61,34 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imágenes) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX listo para CPU) |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecución con ONNX Runtime en CPU; sin PyTorch) |
| Modelo base | OwensLab/commfor-model-384 |
| Tamaño del repo | 4,1 GB |
| Pipeline | image-classification |
| Descargas / likes | 1.208 / 2 |

## Arquitectura y entrenamiento

La arquitectura es una combinación de dos ramas. Por un lado, una rama de forense de píxeles a 512 dimensiones que opera sobre la imagen sin remuestrear, capturando artefactos de pipeline de generación y exportación. Por otro, un ViT-S/16 a 384 píxeles en formato ONNX con dos cabezas: una para clasificación abierta de proveedor/versión (`version_subfamily`) y otra para detección binaria calibrada (`synthetic_detected`, `synthetic_probability`). El modelo base es `OwensLab/commfor-model-384`, sobre el que se hace fine-tuning.

El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se usaron técnicas de RLHF/DPO (no aplicables a un clasificador de imágenes). Sí se indica que el entrenamiento está orientado a robustez frente a resize foráneo, recompresión social, inpainting localizado y transcodificación de contenedor. El modelo se distribuye como paquete unificado sin pickle y con ejecución en CPU mediante ONNX Runtime.

## Capacidades

- Detección binaria de imágenes generadas por IA (`synthetic_detected`, `synthetic_probability` calibrada).
- Atribución de proveedor en clasificación abierta entre 10 familias: `openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`, más la clase `unknown`.
- Atribución de versión/subfamilia de pipeline (`version_subfamily`, por ejemplo `openai:gpt_image_1_5`).
- Robustez declarada frente a resize externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor.
- Ejecución en CPU con ONNX Runtime, sin requerir PyTorch.
- Paquete Python independiente (`pip install raiw-source-classify`) con API `SourceClassifier`.
- No es un detector de SynthID: no decodifica ni verifica marcas de agua criptográficas o invisibles (`watermark_truth="unknown"`).
- No procesa texto ni audio; no soporta tool calling ni agentes.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes sintéticas antes de publicación usando la detección binaria calibrada, con la ventaja de que el modelo corre en CPU (354 ms por imagen) y puede desplegarse en servidores sin GPU.
- Verificación de autenticidad en medios y fact-checking: comprobar si una imagen viral es generada por IA y, cuando sea posible, atribuir el proveedor (por ejemplo, distinguir `openai` de `midjourney`) para contextualizar la investigación.
- Forense de imágenes y peritaje: usar la rama de forense de píxeles y la atribución de versión (`version_subfamily`) para documentar el pipeline de generación y exportación de una imagen sospechosa.
- Detección de deepfakes y contenido sintético en flujos de confianza: integrar el clasificador en pipelines de KYC o verificación documental para marcar imágenes de identidad generadas o manipuladas.
- Análisis de datasets de entrenamiento: etiquetar automáticamente imágenes de un corpus para separar contenido real de sintético y, en su caso, identificar el proveedor de origen.
- Monitorización de abuso de APIs de generación: detectar en logs de contenido subido por usuarios imágenes producidas por proveedores concretos, útil para cumplimiento de políticas de plataforma.
- Investigación académica sobre detección de IA: el modelo forma parte de un benchmark abierto reproducible de 578 imágenes y un leaderboard de 20 detectores, por lo que sirve como línea base comparable en estudios de detección.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-IA + 378 IA) | Non-AI False Positive Rate (200 trampas) | 0,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Overall AI Recall (378) | 84,9 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Native AI Recall (125) | 96,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Transcoded Arena AI Recall (253) | 79,4 % |
| Sealed Locked Test (4.421 parents) | ROC-AUC (Native) | 0,9996 |
| Sealed Locked Test (4.421 parents) | Native Synthetic Recall | 97,16 % |

Comparativa publicada por el autor en el mismo benchmark abierto de 578 imágenes:

| Modelo | Licencia | Pesos | CPU ms | FPR no-IA (200 trampas) | Recall IA (378) | Proveedor + versión |
|---|---|---:|---:|---:|---:|---|
| wiltodelta/raiw-source-classify | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativo) | 10 familias + versión |
| s-gehring/detectra-openfake | CC-BY-NC-4.0 | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| OwensLab/commfor-model-384 | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| abacusai/Smaug-AI-Image-Detector | Apache-2.0 | 837 MB | 29.473 ms | 3,5 % | 85,2 % | No |
| Sumsub/Sumsub-ffs-synthetic-2.0 | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |
| umm-maybe/AI-image-detector | CC-BY-4.0 | 332 MB | 1.079 ms | 27,0 % | 14,0 % | No |

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse íntegramente en CPU con ONNX Runtime; el autor reporta 354 ms por imagen en su entorno de benchmark.
- VRAM: no aplica en el modo de despliegue previsto (CPU). No se proporcionan requisitos de VRAM para ejecución en GPU.
- GPU recomendadas: no disponible; el modelo no está pensado para GPU y no se documentan configuraciones con aceleración.
- Cabe en cualquier equipo consumer: sí, al ejecutarse en CPU con un paquete de 61,34 MB (el repo completo ocupa 4,1 GB).
- Opciones de despliegue: paquete Python `raiw-source-classify` con ONNX Runtime CPU; también disponible vía `transformers` (pipeline `image-classification`) y como pesos en GitHub Releases. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes de este tipo).
- Latencia: 354 ms por imagen en CPU según el benchmark del autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamaño | Contexto | Rendimiento (Recall IA / FPR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wiltodelta/raiw-source-classify | 61,3 MB (ONNX CPU) | no aplica | 84,9 % / 0,0 % (con atribución de proveedor) | Apache-2.0 | Hugging Face + PyPI + GitHub |
| s-gehring/detectra-openfake | 29 MB | no aplica | 91,5 % / 0,0 % | CC-BY-NC-4.0 (no comercial) | Hugging Face |
| OwensLab/commfor-model-384 | 83 MB | no aplica | 57,1 % / 0,0 % | MIT | Hugging Face |
| abacusai/Smaug-AI-Image-Detector | 837 MB | no aplica | 85,2 % / 3,5 % | Apache-2.0 | Hugging Face |
| Sumsub/Sumsub-ffs-synthetic-2.0 | 758 MB | no aplica | 89,7 % / 31,5 % | CC-BY-SA-3.0 | Hugging Face |

La ventaja diferencial de RAIW source-classify frente a los competidores es la atribución de proveedor y versión, que ninguno de los modelos comparados ofrece. Su principal desventaja es un recall global algo inferior al de `detectra-openfake` (84,9 % frente a 91,5 %), aunque este último tiene licencia no comercial.

## Limitaciones y advertencias

- No es un detector de SynthID: no decodifica ni verifica marcas de agua criptográficas o invisibles. `watermark_truth="unknown"` no implica ausencia de SynthID, y una etiqueta de proveedor no prueba su presencia.
- Las etiquetas describen pipelines completos de generación y exportación de píxeles, por lo que renderizador, geometría, codificación, post-procesado y estado de marca de agua pueden confundirse entre sí.
- El recall baja de forma apreciable en imágenes transcodificadas (79,4 % frente a 96,0 % en nativas), por lo que en contenido recomprimido o redimensionado externamente la detección es menos fiable.
- El recall global declarado (84,9 %) es inferior al de algunos competidores como `detectra-openfake` (91,5 %) o `Sumsub-ffs-synthetic-2.0` (89,7 %), aunque estos tienen licencias más restrictivas o tasas de falsos positivos mucho mayores.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- La clase `unknown` agrupa imágenes sintéticas cuyo proveedor no se identifica; no debe interpretarse como evidencia de que la imagen no sea generada por IA.
- No se documentan sesgos específicos, cobertura de idiomas ni comportamiento fuera de los dominios del benchmark; no hay información sobre robustez frente a ataques adversariales.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre la precisión en dominios no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify
- Espejo del modelo: https://huggingface.co/wiltodelta/ai-image-detector
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Repositorio GitHub: https://github.com/wiltodelta/raiw-source-classify
- Repositorio relacionado (remove-ai-watermarks): https://github.com/wiltodelta/remove-ai-watermarks
- Sitio del proyecto: https://raiw.cc
- Paquete PyPI: https://pypi.org/project/raiw-source-classify/
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
