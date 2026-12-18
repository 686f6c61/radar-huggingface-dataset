# wiltodelta/ai-image-detector

## Resumen

`wiltodelta/ai-image-detector` es un clasificador de imágenes orientado a la detección de contenido generado por IA y a la atribución del proveedor o pipeline de origen. Lo desarrolla wiltodelta (Victor Kuznetsov) como parte del proyecto remove-ai-watermarks / raiw.cc, y se distribuye con licencia Apache-2.0 en un paquete unificado de unos 61,34 MB que funciona solo en CPU mediante ONNX Runtime, sin necesidad de PyTorch.

El modelo resuelve dos tareas complementarias: detección binaria calibrada de imágenes sintéticas (`synthetic_detected`, `synthetic_probability`) y clasificación open-set de 10 familias de proveedor (`openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`, más `unknown`), con atribución adicional de versión de modelo/exportación (`version_subfamily`). Está pensado para escenarios donde la imagen ha sufrido redimensionado, recompresión de redes sociales, inpainting localizado o transcodificación de contenedor.

Su relevancia actual radica en que ofrece atribución de proveedor y versión con licencia permisiva y ejecución en CPU a 354 ms por imagen, algo que la mayoría de detectores comparables no cubren (la mayoría solo devuelve una etiqueta binaria AI/no-AI). No es un detector de SynthID ni verifica marcas de agua criptográficas o invisibles: la etiqueta `unknown` no implica ausencia de SynthID.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: rama de forense de píxel sin remuestreo de 512 dimensiones + rama dual ONNX ViT-S/16@384 (modelo base OwensLab/commfor-model-384) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (pesos ONNX ya optimizados para CPU; el paquete completo pesa 61,34 MB) |
| Idiomas soportados | no disponible (modelo de visión, sin componente textual) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ejecución con ONNX Runtime en CPU; sin pickle, `allow_pickle=False`) |

## Arquitectura y entrenamiento

El modelo combina dos ramas. Por un lado, una rama de forense de píxel de 512 dimensiones que trabaja sobre la imagen sin remuestrear, capturando artefactos de generación y exportación. Por otro, una rama dual ONNX basada en ViT-S/16 a resolución 384, derivada por fine-tuning de `OwensLab/commfor-model-384`, que se encarga de la atribución de versión de modelo/exportación (`version_subfamily`) y de la detección binaria calibrada de imágenes sintéticas.

El entrenamiento y la evaluación se apoyan en el dataset `wiltodelta/ai-image-detector-false-positives-bench` y en un benchmark abierto de 578 imágenes (200 trampas no-AI y 378 imágenes AI nativas y transcodificadas), además de un test sellado de 4.421 imágenes padre. El diseño está orientado a robustez frente a redimensionado externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor. No se detallan en la información disponible el número de tokens, la composición exacta del dataset de entrenamiento ni si se emplearon técnicas de RLHF/DPO (no aplicables a un clasificador de imágenes).

## Capacidades

- Detección binaria calibrada de imágenes generadas por IA, con probabilidad (`synthetic_probability`) y etiqueta (`synthetic_detected`).
- Clasificación open-set de proveedor entre 10 familias: `openai`, `google`, `bytedance`, `flux`, `stable_diffusion`, `meta`, `midjourney`, `ideogram`, `firefly`, `xai`, más la clase `unknown`.
- Atribución de versión de modelo/exportación mediante `version_subfamily` (por ejemplo, `openai:gpt_image_1_5`).
- Robustez declarada frente a redimensionado externo, recompresión de redes sociales, inpainting localizado y transcodificación de contenedor.
- Ejecución en CPU con ONNX Runtime y NumPy, sin dependencia de PyTorch.
- Empaquetado seguro sin pickle (`allow_pickle=False`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes.
- No es un detector de SynthID ni verifica marcas de agua criptográficas o invisibles (`watermark_truth="unknown"`).

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes sintéticas antes de publicación usando la probabilidad calibrada `synthetic_probability`, con la ventaja de que el modelo corre en CPU a 354 ms por imagen y no requiere GPU dedicada.
- Atribución de origen en investigación de desinformación: identificar si una imagen procede de un proveedor concreto (`openai`, `google`, `midjourney`, etc.) y, cuando sea posible, de una versión de modelo concreta, para trazar la cadena de generación.
- Verificación en redacción y fact-checking: comprobar si una imagen viral es sintética y de qué pipeline proviene, teniendo en cuenta que la etiqueta `unknown` no descarta generación por IA (solo indica que el pipeline no se atribuye con confianza).
- Forense de imágenes en entornos con recursos limitados: el paquete de 61,34 MB y la ejecución solo en CPU permiten desplegarlo en servidores sin GPU o en pipelines de procesamiento por lotes.
- Detección en imágenes recomprimidas por redes sociales: el modelo está diseñado para mantener recall bajo recompresión y transcodificación, lo que lo hace adecuado para analizar imágenes descargadas de plataformas que recomprimen (recall del 79,4 % en el subconjunto transcodificado del benchmark).
- Integración en pipelines de moderación existentes: al exponerse como paquete Python (`raiw-source-classify`) con `SourceClassifier.from_pretrained`, se puede insertar en un servicio de clasificación existente sin cambiar el stack de inferencia a PyTorch.
- Auditoría de contenido generado en flujos internos: comprobar si las imágenes producidas por herramientas internas coinciden con el proveedor esperado mediante `version_subfamily`.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-AI + 378 AI) | Non-AI False Positive Rate (200 traps) | 0,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precision | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Overall AI Recall (378) | 84,9 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Native AI Recall (125) | 96,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Transcoded Arena AI Recall (253) | 79,4 % |
| Sealed Locked Test (4.421 parents) | ROC-AUC (Native) | 0,9996 |
| Sealed Locked Test (4.421 parents) | Native Synthetic Recall | 97,16 % |

Rendimiento en CPU declarado en la tabla comparativa de la model card: 354 ms por imagen, 61,3 MB de pesos.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecución solo en CPU con ONNX Runtime.
- GPU recomendadas: no aplica (CPU-only). No se documentan requisitos de GPU.
- Cabe en cualquier equipo consumer: el paquete completo pesa 61,34 MB y funciona en CPU.
- Opciones de despliegue: paquete Python `raiw-source-classify` (`pip install raiw-source-classify`), o uso directo con ONNX Runtime y NumPy (sin PyTorch). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: 354 ms por imagen en CPU según la model card. No se documenta throughput agregado ni latencia en GPU.

## Comparativa con modelos similares

Datos de la tabla comparativa de la model card (benchmark abierto de 578 imágenes):

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR (200 traps) | AI Recall (378) | Provider + version |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativo) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-Image-Detector` | Apache-2.0 | 837 MB | 29.473 ms | 3,5 % | 85,2 % | No |
| `Sumsub/Sumsub-ffs-synthetic-2.0` | CC-BY-SA-3.0 | 758 MB | 2.537 ms | 31,5 % | 89,7 % | No |
| `umm-maybe/AI-image-detector` | CC-BY-4.0 | 332 MB | 1.079 ms | 27,0 % | 14,0 % | No |

La ventaja diferencial de `wiltodelta/ai-image-detector` frente a los comparables es la atribución de proveedor y versión, junto con una licencia permisiva (Apache-2.0) y ejecución en CPU. En recall bruto, `s-gehring/detectra-openfake` (91,5 %) y `Sumsub/Sumsub-ffs-synthetic-2.0` (89,7 %) superan al modelo, pero el primero tiene licencia no comercial y el segundo una tasa de falsos positivos del 31,5 % frente al 0,0 % de este.

## Limitaciones y advertencias

- No es un detector de SynthID: no decodifica ni verifica marcas de agua criptográficas o invisibles. `watermark_truth="unknown"` no significa que SynthID esté ausente, y una etiqueta de proveedor no prueba que SynthID esté presente.
- Las etiquetas describen pipelines completos de generación y exportación de píxeles, por lo que renderer, geometría, codificación, post-procesado y estado de marca de agua pueden confundirse entre sí.
- La clase `unknown` no implica que la imagen no sea sintética: solo indica que el pipeline no se atribuye con confianza.
- El recall cae al 79,4 % en el subconjunto transcodificado del benchmark (frente al 96,0 % en imágenes nativas), por lo que la detección es menos fiable tras recompresión o transcodificación.
- Los resultados de benchmark están declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente publicada en la información disponible.
- Licencia Apache-2.0, permisiva para uso comercial, pero sin garantías explícitas sobre sesgos ni sobre el rendimiento fuera de la distribución del benchmark.
- No se documentan sesgos conocidos ni composición detallada del dataset de entrenamiento en la información disponible.
- Al ser un clasificador de imágenes, no tiene capacidades de texto, tool calling ni agentes; no debe esperarse comportamiento multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/ai-image-detector
- Mirror del paquete: https://huggingface.co/wiltodelta/raiw-source-classify
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Sitio del autor: https://wiltodelta.com/
- Repositorio remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- Repositorio raiw-source-classify: https://github.com/wiltodelta/raiw-source-classify
- Sitio raiw.cc: https://raiw.cc
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Paquete PyPI: https://pypi.org/project/raiw-source-classify/
- Notebook demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Dataset de falsos positivos: https://huggingface.co/datasets/wiltodelta/ai-image-detector-false-positives-bench
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
