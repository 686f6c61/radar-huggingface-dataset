# sheniz/vigora-photo-origin

## Resumen

Vigora photo origin es un clasificador de imágenes binario desarrollado por el usuario sheniz para el sistema Vigora, una plataforma de gestión de reportes de emergencia. Su función concreta es distinguir fotografías tomadas con cámara real de imágenes generadas por inteligencia artificial, actuando exclusivamente como una pista orientativa para el operador del servicio de emergencias 112. El modelo no rechaza reportes de forma automática: solo aporta una señal adicional al operador humano.

Técnicamente se trata de un fine-tune completo del modelo Ateeqq/ai-vs-human-image-detector, que a su vez se basa en la arquitectura SigLIP (Sigmoid Loss for Language Image Pre-training). El modelo resultante tiene 92.885.762 parámetros y un tamaño de repositorio de 0,4 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en hardware modesto. Se distribuye en formato safetensors y es compatible con la librería transformers mediante el pipeline de image-classification.

La relevancia de este modelo radica en su enfoque de entrenamiento cuidadoso: se eliminaron duplicados exactos y cercanos, se normalizó el preprocesado de todas las imágenes (RGB JPEG, lado mayor máximo de 1024 px, calidad JPEG aleatoria entre 80 y 95, sin metadatos) para evitar que el modelo aprendiera atajos basados en formato o metadatos, y se reservó un generador completo (DALL·E 3) exclusivamente para el conjunto de test, midiendo así la generalización ante generadores no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (vision transformer con sigmoid loss), fine-tune completo con nueva cabeza de dos clases |
| Parametros totales | 92.885.762 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, bg (etiquetas de clase en inglés y búlgaro) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ateeqq/ai-vs-human-image-detector, un detector de imágenes AI basado en SigLIP, y se le añade una nueva cabeza de clasificación de dos clases (`real` / `ai`). El fine-tune se realizó sobre el modelo completo (no solo la cabeza) durante 4 épocas, con learning rate 5e-05 y batch size 32, seleccionando la mejor época según macro F1 en validación.

El conjunto de entrenamiento consta de 2400 imágenes de entrenamiento, 300 de validación y 450 de test, con duplicados exactos y cercanos eliminados. Las fuentes son exclusivamente datasets abiertos: julienlucas/midjourney-dalle-sd-nanobananapro-dataset (750 reales, 750 falsas), HPAI-BSC/SuSy-Dataset (750 COCO reales, 150 DALL·E 3, 750 DiffusionDB). Todas las imágenes de `susy_dalle3` se reservaron exclusivamente para test, de modo que el modelo se evalúa sobre un generador que nunca vio durante el entrenamiento. El preprocesado uniforme (RGB JPEG, lado mayor ≤ 1024 px, calidad JPEG aleatoria 80-95, sin metadatos) impide que el modelo discrimine por artefactos de formato.

## Capacidades

- Clasificación binaria de imágenes en dos clases: `real` (foto de cámara) y `ai` (imagen generada por IA).
- Detección de imágenes generadas por múltiples generadores: Midjourney, DALL·E, Stable Diffusion, Nano Banana Pro y DALL·E 3 (este último solo en test).
- Integración directa con el pipeline `image-classification` de transformers.
- Etiquetas de clase documentadas en inglés y búlgaro.
- Inferencia ligera: 92,9 M de parámetros, 0,4 GB de repo.
- No soporta tool calling, agentes, generación de texto, visión general ni razonamiento multi-paso: es un clasificador de imagen puro.

## Casos de uso

- Triaje de reportes de emergencia: el modelo clasifica la foto adjunta a un reporte del 112 como `real` o `ai`, aportando una pista al operador antes de validar la incidencia. Es adecuado porque su latencia es baja (modelo de 93 M de parámetros) y su salida es una señal binaria fácil de interpretar.
- Moderación de contenido en plataformas ciudadanas: integrado como filtro previo en pipelines de recepción de imágenes, marca posibles generaciones sintéticas para revisión humana sin bloquear automáticamente.
- Verificación de evidencia fotográfica en seguros: ayuda a peritos a priorizar qué imágenes requieren inspección manual cuando se reportan siniestros con fotos adjuntas.
- Detección de imágenes sintéticas en datasets de investigación: permite limpiar corpus de imágenes antes de usarlos en entrenamiento de otros modelos, descartando las marcadas como `ai`.
- Auditoría de contenido en redes sociales o foros: clasificación por lotes de imágenes subidas por usuarios para señalar posibles generaciones y derivar a revisión.
- Filtro en pipelines de periodismo ciudadano: verificación preliminar de fotos enviadas por lectores antes de su publicación, usando la salida del modelo como una de varias señales (junto con metadatos EXIF y búsqueda inversa).
- Prototipado rápido en aplicaciones de clasificación de imágenes: al ser un modelo pequeño y con licencia abierta en Hugging Face, sirve como baseline para experimentos de detección de imágenes AI antes de entrenar modelos propios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 450 imágenes de test:

| Metrica | Valor |
|---|---|
| Accuracy global | 0,949 |
| Macro F1 | 0,943 |

| Clase | Precision | Recall | F1 | Imagenes |
|---|---|---|---|---|
| real | 0,915 | 0,933 | 0,924 | 150 |
| ai | 0,966 | 0,957 | 0,961 | 300 |

No se han publicado comparaciones con otros modelos en la información disponible. El resultado sobre el generador retenido (DALL·E 3) se reporta por separado mediante `ml/evaluate.py --task origin`, pero su valor numérico no aparece en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (92,9 M de parámetros × 4 bytes ≈ 372 MB), y unos 186 MB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100, e incluso en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas (GTX 1650 en adelante) e incluso en iGPU y CPU.
- Opciones de despliegue: transformers con pipeline `image-classification`, vLLM no aplica (no es un modelo generativo), TGI no aplica, ONNX Runtime y TorchScript son viables para producción. llama.cpp y Ollama no aplican.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sheniz/vigora-photo-origin | 92,9 M | no aplica | Clasificacion real/ai | other | Hugging Face |
| Ateeqq/ai-vs-human-image-detector (modelo base) | no disponible | no aplica | Clasificacion real/ai | no disponible | Hugging Face |
| HPAI-BSC/SuSy-Dataset (baseline del dataset) | no disponible | no aplica | Deteccion de imagenes sinteticas | cc-by-4.0 (dataset) | Hugging Face |

No se dispone de datos de rendimiento comparativos con estos modelos en la información proporcionada. La comparativa se limita a la relación de dependencia (fine-tune del primero) y a la fuente de datos (el segundo).

## Limitaciones y advertencias

- No detecta fotos descargadas de internet: una foto real descargada se clasifica como `real`, lo cual es correcto por definición pero no cubre el caso de uso de detectar imágenes copiadas; Vigora lo gestiona con una comprobación separada.
- Generadores nuevos pueden no ser reconocidos; el modelo se entrenó con Midjourney, DALL·E, Stable Diffusion, Nano Banana Pro y DALL·E 3 (solo test), pero no con generadores posteriores o menos comunes.
- La compresión fuerte, el redimensionado, las capturas de pantalla o las ediciones eliminan parte de las trazas en las que se basa el modelo y degradan la precisión.
- Las fotos reales de entrenamiento provienen de datasets abiertos (mayoritariamente web y COCO), no de teléfonos de personas que envían reportes; el rendimiento sobre fotos de móvil reales puede diferir.
- El modelo es solo una pista para el operador y nunca debe usarse como razón para rechazar un reporte de forma automática.
- Licencia "other": no se especifican los términos exactos de uso comercial en la model card; es necesario consultar al autor antes de un despliegue comercial.
- Riesgo de sesgo: los datasets de origen (COCO, Flickr, DiffusionDB) pueden no representar demográficamente a la población que envía reportes, lo que puede introducir sesgos en la clasificación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos (precisión 0,915 en clase `real`), que deben gestionarse con umbrales y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sheniz/vigora-photo-origin
- Modelo base: https://huggingface.co/Ateeqq/ai-vs-human-image-detector
- Dataset julienlucas/midjourney-dalle-sd-nanobananapro-dataset: https://huggingface.co/datasets/julienlucas/midjourney-dalle-sd-nanobananapro-dataset
- Dataset HPAI-BSC/SuSy-Dataset: https://huggingface.co/datasets/HPAI-BSC/SuSy-Dataset
- Dataset ehristoforu/dalle-3-images (origen de las imágenes DALL·E 3): https://huggingface.co/datasets/ehristoforu/dalle-3-images
- Dataset DiffusionDB (origen de las imágenes DiffusionDB): no disponible enlace directo en la información proporcionada
