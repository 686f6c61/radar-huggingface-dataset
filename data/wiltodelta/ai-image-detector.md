# wiltodelta/ai-image-detector

## Resumen
`wiltodelta/ai-image-detector` es un clasificador de imágenes basado en Transformers, desarrollado por Victor Kuznetsov (wiltodelta) y publicado bajo licencia Apache-2.0. Su tarea principal es detectar imágenes generadas por IA y, cuando la evidencia en píxeles es suficientemente fuerte, atribuir la imagen a uno de diez proveedores (OpenAI/GPT-Image/DALL-E, Google/Imagen, FLUX, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream, Grok, entre otros) e incluso a una versión concreta. Se presenta como un modelo de clasificación de conjunto abierto (*open-set*), pensado para forense de imágenes y detección de contenido sintético.

El modelo deriva por ajuste fino de `OwensLab/commfor-model-384` y se distribuye como pesos ONNX (unos 61,3 MB) que pueden ejecutarse en CPU mediante ONNX Runtime y NumPy, sin necesidad de GPU. El repositorio completo ocupa aproximadamente 0,1 GB. Es relevante ahora porque ofrece una alternativa ligera y de licencia permisiva para detectar imágenes sintéticas en pipelines de moderación y verificación, un campo dominado por detectores con licencias no comerciales o con menor cobertura de proveedores.

La información disponible no especifica el número de parámetros del modelo, la longitud de contexto ni los idiomas soportados; estos datos figuran como no disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de imágenes basado en Transformers, con módulos Python personalizados; pesos exportados a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuye un bundle ONNX, 61,3 MB, para inferencia en CPU) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (bundle `multi-provider-source-v12.npz` con el modelo ONNX); compatible con la carga mediante Transformers y módulos Python personalizados |

## Arquitectura y entrenamiento
No se dispone de detalles sobre la arquitectura interna más allá de que es un clasificador de imágenes basado en Transformers que hereda del modelo base `OwensLab/commfor-model-384` mediante ajuste fino. El pipeline declarado es `image-classification` y el modelo emplea módulos Python personalizados (`custom_code`) que Transformers debe cargar junto a la configuración; el archivo de pesos por sí solo no incluye esos archivos.

El modelo se entrena para clasificación de conjunto abierto, con etiquetas que describen pipelines completos de generación y exportación de píxeles (renderizador, geometría, codificación, posprocesado y estado de marcas de agua). Se menciona el uso del conjunto de datos `wiltodelta/ai-image-detector-false-positives-bench` para evaluar falsos positivos. No se detallan el número de tokens, la composición del dataset de entrenamiento ni si hubo RLHF o DPO; estos datos no están disponibles.

## Capacidades
- Detección de imágenes generadas por IA (puntuación sintética por imagen).
- Atribución a proveedor cuando la evidencia en píxeles es fuerte: OpenAI (GPT-Image, DALL-E), Google (Imagen), FLUX, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream y Grok.
- Atribución de versión o subfamilia de modelo en algunos casos.
- Clasificación de conjunto abierto: devuelve etiquetas como `unknown` con motivos de abstención (`abstained`, `feature_unavailable`) en lugar de forzar una atribución.
- Inferencia en CPU mediante ONNX Runtime y NumPy, apta para escaneo de carpetas o imágenes individuales.
- Interfaz de línea de comandos y paquete Python (`raiw-source-classify`) con salida en JSON.
- No es un detector de SynthID ni decodifica o verifica marcas de agua criptográficas o invisibles; el campo `watermark_truth` se reporta como `unknown`.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un clasificador de imágenes, no un modelo de lenguaje.

## Casos de uso
- Moderación de contenido en plataformas: el modelo puntúa cada imagen subida y marca como sintéticas aquellas que superan el umbral, con un coste de inferencia de unos 354 ms en CPU por imagen según la comparativa publicada.
- Forense de imágenes en redacciones y verificadores: permite comprobar si una fotografía recibida parece generada por IA y, cuando es posible, identificar el proveedor (por ejemplo, Midjourney o FLUX) para orientar la investigación.
- Escaneo masivo de carpetas en servidores sin GPU: el bundle ONNX de 61,3 MB se ejecuta localmente en CPU; permite procesar lotes de imágenes sin depender de servicios en la nube.
- Cumplimiento y auditoría de contenido generado: en organizaciones que exigen etiquetar contenido sintético, el detector puede actuar como primera capa para señalar imágenes que requieren revisión humana o verificación de credenciales de contenido.
- Clasificación de conjuntos de datos para investigación: investigadores que construyen corpus pueden usar el modelo para separar imágenes reales de sintéticas y estimar la proporción de contenido generado por distintos proveedores.
- Análisis de falsos positivos en sistemas de detección: el modelo se evaluó frente a 200 trampas no generadas por IA (fotos de cámara, capturas de interfaz, diagramas científicos y documentos escaneados) con una tasa de falsos positivos del 0 %, lo que lo hace adecuado como referencia en estudios de robustez.
- Integración en pipelines de moderación mediante CLI o Python: la salida JSON (`synthetic_detected`, `label`, `version_subfamily`, `reason`) permite automatizar decisiones o alertas en sistemas existentes.

## Benchmarks y rendimiento
Los resultados proceden del `model-index` declarado por el autor (sin verificación independiente):

| Conjunto de evaluación | Métrica | Valor |
|---|---|---|
| Open 578-Image Multi-Regime AI Detector Benchmark (200 trampas no-AI + 378 AI) | Tasa de falsos positivos en no-AI (200 trampas) | 0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Precisión | 100 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Recall global de AI (378) | 84,9 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Recall de AI nativa (125) | 96,0 % |
| Open 578-Image Multi-Regime AI Detector Benchmark | Recall de AI transcodificada de Arena (253) | 79,4 % |
| Sealed Locked Test (4.421 parents) | ROC-AUC (nativa) | 0,9996 |
| Sealed Locked Test | Recall sintético nativo | 97,16 % |

Comparativa de la tabla publicada por el autor en el benchmark abierto de 578 imágenes:

| Modelo | Licencia | Pesos | CPU ms | FPR no-AI (200 trampas) | Recall AI (378) | Proveedor + versión |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativa) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |
| `abacusai/Smaug-AI-I...` | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La entrada correspondiente a `abacusai/Smaug-AI-I...` aparece truncada en la información disponible y no se pueden extraer sus datos completos.

## Requisitos de hardware
- Inferencia en CPU: el modelo está optimizado para CPU mediante ONNX Runtime y NumPy, con unos 354 ms por imagen según la tabla del autor.
- VRAM estimada: no disponible; no requiere GPU según la documentación (ejecución en CPU).
- GPU recomendadas: no disponibles; no se documenta uso de GPU.
- ¿Cabe en GPU de consumo?: no aplica para la ruta principal (CPU); los pesos del bundle ONNX ocupan 61,3 MB.
- Opciones de despliegue: paquete Python y CLI `raiw-source-classify`; inferencia offline en CPU con el bundle `multi-provider-source-v12.npz`; carga mediante Transformers con módulos Python personalizados.
- Latencia y throughput estimados: 354 ms por imagen en CPU (dato del autor en la comparativa del benchmark de 578 imágenes).

## Comparativa con modelos similares

| Modelo | Licencia | Pesos | CPU ms | FPR no-AI | Recall AI (378) | Atribución de proveedor |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` (este modelo) | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativa) | Sí (10 familias + versión) |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |

`detectra-openfake` obtiene mayor recall de AI (91,5 % frente a 84,9 %) pero su licencia es no comercial. `commfor-model-384` es el modelo base de este detector, con licencia MIT y menor recall (57,1 %). Este modelo es el único de los tres que ofrece atribución de proveedor y versión.

## Limitaciones y advertencias
- El modelo estima a partir de píxeles: no autentica metadatos ni prueba quién creó la imagen; para verificar una afirmación de origen firmada hay que comprobar por separado las credenciales de contenido.
- No es un detector de SynthID ni decodifica o verifica marcas de agua criptográficas o invisibles; `unknown` no significa que SynthID esté ausente, y una etiqueta de proveedor no prueba que SynthID esté presente.
- Las etiquetas describen pipelines completos de generación y exportación de píxeles, por lo que renderizador, geometría, codificación, posprocesado y estado de marcas de agua pueden confundirse entre sí.
- Un resultado negativo puede pasar por alto imágenes generadas por IA; el recall global es del 84,9 % y cae al 79,4 % en imágenes AI transcodificadas.
- Si `reason` es `feature_unavailable`, el clasificador no pudo evaluar la imagen.
- Los resultados de los benchmarks declarados por el autor figuran como `verified: false`; no se dispone de verificación independiente.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y avisos correspondientes; el modelo base `OwensLab/commfor-model-384` se distribuye bajo MIT.
- El modelo requiere módulos Python personalizados al cargarse con Transformers; el archivo de pesos aislado no es suficiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wiltodelta/ai-image-detector
- Pesos (espejo en Hugging Face): https://huggingface.co/wiltodelta/raiw-source-classify/tree/main
- Repositorio GitHub y releases: https://github.com/wiltodelta/raiw-source-classify/releases
- Paquete en PyPI: https://pypi.org/project/raiw-source-classify/
- Leaderboard interactivo de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Demo en Google Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Proyecto remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- Sitio raiw.cc: https://raiw.cc
- Sitio del autor: https://wiltodelta.com/
- Dataset de benchmark de falsos positivos: https://huggingface.co/wiltodelta/ai-image-detector-false-positives-bench
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
