# ts3915789/nycLocator-v1

## Resumen

nycLocator-v1 es un modelo de visión por computador especializado en reconocimiento visual de lugares (visual place recognition, VPR) y geolocalización de imágenes, afinado a partir de MegaLoc (gberton/MegaLoc). Lo publica el usuario ts3915789 como un fine-tuning orientado específicamente a la ciudad de Nueva York, con la etiqueta nyclocator en la model card. El modelo resuelve el problema de recuperar la ubicación aproximada de una fotografía consultando un índice de imágenes de referencia, una tarea clave en robótica móvil, realidad aumentada y análisis geoespacial.

Técnicamente es un extractor de características de imagen de 228,6 millones de parámetros, distribuido en formato safetensors y PyTorch, con un tamaño de repositorio de 0,9 GB. Hereda la arquitectura y el pipeline de MegaLoc, un descriptor global de imagen basado en DINOv2 con agregación de características, publicado junto al paper arXiv:2502.17237. El modelo se expone a través del pipeline image-feature-extraction de Hugging Face y está pensado para generar embeddings que se comparan por similitud coseno contra una base de datos de imágenes georreferenciadas.

Su relevancia es acotada pero clara: los modelos VPR genéricos rinden peor cuando se aplican a una única ciudad con condiciones visuales muy particulares (arquitectura, señalización, vegetación urbana). Un fine-tuning específico para Nueva York puede mejorar la precisión de recuperación top-k en ese dominio. El acceso está restringido (gated), requiere aceptar condiciones en Hugging Face, y no se declara licencia ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en MegaLoc (descriptor global de imagen; backbone tipo DINOv2 con agregación de características) |
| Parámetros totales | 228.639.552 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch) |
| Pipeline | image-feature-extraction |
| Tamaño del repositorio | 0,9 GB |
| Modelo base | gberton/MegaLoc |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de MegaLoc, cuyo paper (arXiv:2502.17237) describe un descriptor global de imagen para localización visual. MegaLoc combina un backbone de tipo DINOv2 con módulos de agregación que condensan los mapas de características en un único vector por imagen, optimizado para que imágenes del mismo lugar queden próximas en el espacio de embeddings y las de lugares distintos queden alejadas. nycLocator-v1 conserva esa arquitectura y el mismo número de parámetros que su base, por lo que el fine-tuning se aplicó sobre los pesos del descriptor, no sobre la topología.

No se dispone de información sobre el dataset de entrenamiento empleado en el fine-tuning: ni el número de imágenes, ni la composición (¿imágenes de Google Street View, Mapillary, fotografías de usuarios?), ni si se usaron pares positivos/negativos con minería dura, ni si hubo aumentos de datos específicos. Tampoco se documenta si se congeló el backbone o se ajustó por completo. La model card no incluye hiperparámetros, función de pérdida ni detalles del procedimiento de evaluación. Toda esta información debe considerarse no disponible.

## Capacidades

- Extracción de descriptores globales de imagen para recuperación visual (image retrieval).
- Reconocimiento visual de lugares (VPR) orientado a la ciudad de Nueva York.
- Geolocalización aproximada por comparación de embeddings contra un índice de referencia georreferenciado.
- Generación de embeddings compatibles con búsqueda por similitud (coseno o producto escalar).
- Integración en pipelines de PyTorch y con la librería transformers vía pipeline image-feature-extraction.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo puramente visual.
- No procesa texto ni audio; no tiene capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Localización de fotografías urbanas de Nueva York: dada una imagen de consulta, se extrae su embedding y se busca el vecino más cercano en un índice de imágenes georreferenciadas de la ciudad, devolviendo coordenadas aproximadas. Adecuado porque el fine-tuning está especializado en la apariencia visual de Nueva York.
- Robótica móvil y navegación: un robot equipado con cámara puede usar el descriptor para reconocer lugares ya visitados y cerrar bucles en SLAM visual, gracias a la invariancia del descriptor global frente a cambios de punto de vista moderados.
- Realidad aumentada urbana: anclar contenido digital a ubicaciones físicas reconociendo el entorno con una sola imagen, sin necesidad de marcadores, usando la recuperación top-k sobre una base de referencia.
- Moderación y verificación de contenido: comprobar si una imagen supuestamente tomada en Nueva York coincide con la ubicación declarada, comparando su embedding con el índice de referencia.
- Análisis geoespacial y periodismo de datos: agrupar y geolocalizar lotes de imágenes de archivo para estudios de evolución urbana, usando los embeddings como señal de similitud entre localizaciones.
- Detección de cambios y duplicados visuales: identificar imágenes casi idénticas del mismo lugar tomadas en fechas distintas, útil para catalogación de archivos fotográficos o detección de reutilización de imágenes.
- Construcción de índices de búsqueda visual: generar embeddings de un corpus de imágenes de Nueva York para habilitar búsqueda por imagen en aplicaciones de turismo o cartografía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recuperación (Recall@1, Recall@5, Recall@10), ni comparaciones con MegaLoc original u otros descriptores VPR, ni detalles del conjunto de evaluación empleado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,9 GB solo para los pesos (228,6 M de parámetros × 4 bytes), más activaciones; en la práctica, entre 2 y 4 GB según el tamaño de lote y la resolución de entrada.
- En FP16/BF16: alrededor de 0,46 GB para los pesos; el modelo cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: RTX 3060/4060 o superiores para inferencia por lotes; A100/H100 solo necesarias para indexar corpus muy grandes a gran velocidad.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 6-8 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch nativo, transformers con pipeline image-feature-extraction, ONNX Runtime tras exportación, y servidores de embeddings como TorchServe o FastAPI. No se documenta soporte de vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nycLocator-v1 | 228,6 M | No aplica | VPR/geolocalización (Nueva York) | No disponible | Gated en Hugging Face |
| MegaLoc (gberton/MegaLoc) | ~228 M (base) | No aplica | VPR genérico | No disponible | Público en Hugging Face |
| DINOv2 (ViT-B/14) | ~86 M | No aplica | Características visuales genéricas | Licencia DINOv2 (uso comercial con condiciones) | Público |
| NetVLAD | ~25 M | No aplica | VPR clásico | Varía según implementación | Repos académicos |

La comparación con MegaLoc es la más directa: nycLocator-v1 parte de sus pesos y solo cambia el dominio de especialización. Frente a DINOv2 puro, MegaLoc y sus fine-tunings incorporan agregación específica para recuperación de lugares, lo que suele traducirse en mejores resultados en VPR a costa de perder generalidad para otras tareas visuales. No se dispone de métricas comparativas publicadas para cuantificar la mejora de nycLocator-v1 sobre su base.

## Limitaciones y advertencias

- Especialización geográfica: el modelo está afinado para Nueva York; su rendimiento fuera de esa ciudad probablemente se degrade y no está documentado.
- Sesgos visuales: al entrenarse sobre imágenes de una ciudad concreta, puede sobrerrepresentar distritos, estilos arquitectónicos y condiciones de iluminación presentes en el dataset de fine-tuning, con peor rendimiento en zonas o barrios poco representados.
- Sin datos de entrenamiento ni evaluación: no se puede verificar la calidad real del fine-tuning ni el riesgo de sobreajuste.
- Licencia no disponible: no se declara licencia, lo que impide determinar si el uso comercial está permitido. El acceso restringido añade una condición adicional que debe aceptarse en Hugging Face.
- Modelo base con licencia propia: MegaLoc y DINOv2 tienen sus propias condiciones de uso que se heredan; conviene revisarlas antes de cualquier despliegue en producción.
- No es un modelo generativo: no produce texto ni respuestas; solo genera embeddings. Cualquier sistema de geolocalización requiere un índice de referencia y una capa de búsqueda por similitud externa.
- Riesgo de falsos positivos: la recuperación del vecino más cercano puede devolver lugares visualmente similares pero geográficamente distintos (fachadas repetidas, cadenas comerciales), sin una etapa de verificación geométrica.
- Sin soporte declarado de cuantización: no se documentan variantes GGUF, ONNX ni INT8, lo que limita optimizaciones de despliegue listas para usar.
- Madurez baja: 5 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ts3915789/nycLocator-v1
- Modelo base MegaLoc: https://huggingface.co/gberton/MegaLoc
- Paper de MegaLoc: https://arxiv.org/abs/2502.17237
- DINOv2 (backbone de referencia): https://github.com/facebookresearch/dinov2
