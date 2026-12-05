# saa938/presonance-generalist-vision-metric-v1

## Resumen

Presonance-generalist-vision-metric-v1 es un checkpoint de investigación publicado por el usuario saa938 (bajo la etiqueta de licencia "presonance-generalist-research-only") que añade una cabeza métrica entrenada de 1.147.264 parámetros sobre los backbones de visión EVA/DINOv3 congelados de su modelo base saa938/presonance-generalist-vision-v1. No es un modelo generativo ni un clasificador completo: es un módulo de extracción de características de imagen orientado a recuperación (image-retrieval), que produce un vector unitario de 128 dimensiones que se concatena con el embedding base de 4.352 dimensiones para dar un embedding final de 4.480 dimensiones, comparado mediante producto escalar.

El interés del checkpoint es acotado y muy específico: documenta con transparencia inusual un experimento de ajuste de una cabeza métrica sobre un encoder congelado, con resultados mixtos (mejora en CUB200, degradación en Stanford Cars, NIGHTS, FORB y SOP) y un aparato de evidencia reproducible (hashes, recuentos, receta de entrenamiento). Está pensado para investigadores que evalúan cabezas métricas sobre backbones fijos, no para despliegue en producción.

La relevancia ahora mismo es metodológica: el autor publica tanto los resultados favorables como los desfavorables, incluye la función de entrenamiento que reproduce las cabezas bit a bit y advierte explícitamente de que las diferencias pequeñas no establecen superioridad estadística. Es un ejemplo de release de investigación con trazabilidad, aunque su utilidad práctica directa sea limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza métrica lineal/MLP entrenada sobre backbones de visión EVA/DINOv3 congelados (encoder base fijo) |
| Parámetros totales | 1.147.264 (solo la cabeza métrica; los backbones no se incluyen en el repo y se descargan de repos upstream fijados) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantización | No disponible (los parámetros del backbone usan FP32 con cómputo BF16; la cabeza usa FP32 en CPU) |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | presonance-generalist-research-only (research-only; se aplican además los términos upstream en NOTICE y DINOv3_LICENSE.md) |
| Formato de pesos | Pesos y código propios en el repo (custom_code, `trust_remote_code=True`); backbones descargados desde repos upstream fijados |
| Dimensión de embedding de salida | 128 (cabeza) concatenada con 4.352 (base) = 4.480, con pesos √0,3 y √0,7 |
| Similitud | Producto escalar (dot product) |
| Tamaño del repo | 0,0 GB (solo pesos pequeños y código) |
| Hardware requerido | GPU CUDA (el encoder base fijado lo exige) |

## Arquitectura y entrenamiento

El modelo no entrena los backbones: mantiene congelados los encoders EVA/DINOv3 del modelo base y entrena únicamente una cabeza métrica de 1.147.264 parámetros que proyecta a un vector unitario de 128 dimensiones. El embedding final se obtiene concatenando la salida de la cabeza con el embedding base de 4.352 dimensiones, aplicando pesos de raíz cuadrada 0,3 y 0,7 respectivamente, y se compara mediante producto escalar. La fuerza de geometría es 0 y el refit final usa semilla 261222 con 300 actualizaciones AdamW.

El entrenamiento utilizó las uniones cacheadas de TRAIN de FER2013, Caltech101, OxfordPets, OxfordFlowersClassification, DTD, CIFAR10, STL10, EuroSAT y GTSRB, sin usar todas las imágenes TRAIN en bruto. La receta y la función de entrenamiento ejecutable están incluidas y reproducen ambas cabezas publicadas bit a bit desde las características TRAIN cacheadas originales en una verificación de 600 actualizaciones, sin cargar filas de TEST. La identidad byte a byte entre dispositivos no se garantiza: la evaluación completa en CUB sobre los vectores del runtime exacto reprodujo 5.016/5.794 aciertos top-1 (0,86572), con una diferencia máxima de vector de 1,862645149e-07 respecto a la referencia de investigación en CPU, por debajo del umbral de 2e-6, aunque la identidad byte a byte no se cumple y no se reclama.

## Capacidades

- Extracción de características de imagen: genera embeddings de 4.480 dimensiones (128 de la cabeza + 4.352 del backbone) para recuperación de imágenes.
- Recuperación de imágenes (image-retrieval): comparación por producto escalar entre embeddings.
- Evaluación de cabezas métricas: sirve como artefacto de investigación para estudiar el efecto de una cabeza entrenada sobre un encoder congelado.
- Reproducibilidad: incluye función de entrenamiento, receta, manifiesto de datos y evidencia con hashes.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión generativa ni audio.
- No tiene capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Investigación sobre cabezas métricas: usar el checkpoint como referencia reproducible para estudiar cómo una cabeza de 1,1 M de parámetros modifica la geometría de un embedding congelado de 4.352 dimensiones, comparando con la v1 fija en las mismas tareas.
- Recuperación de imágenes en dominios de objetos: aplicar el embedding de 4.480 dimensiones con producto escalar para búsqueda de imágenes por similitud en conjuntos tipo CUB200 o Stanford Cars, donde el modelo reporta hit@1 de 0,86572 y 0,92115 respectivamente.
- Auditoría de metodología de evaluación: reutilizar los artefactos de evidencia (TRANSFER_RESULTS.json, TRAINING_RECIPE.json, EVIDENCE.json) para verificar recuentos, intervalos agrupados y condiciones de reproducción en un estudio propio.
- Reproducción de experimentos: ejecutar la función de entrenamiento incluida sobre las características TRAIN cacheadas para regenerar las cabezas y validar la estabilidad numérica entre dispositivos.
- Estudio de transferencia entre tareas: analizar la degradación observada en NIGHTS, FORB y SOP frente a la v1 fija para caracterizar cuándo una cabeza métrica entrenada sobre un conjunto de datasets transfiere mal.
- Docencia y formación en evaluación de modelos: usar el release como caso práctico de publicación transparente de resultados mixtos, con comparaciones retrospectivas y advertencias sobre significancia estadística.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Referencia capturada en auditoría | Alcance |
|---|---:|---:|---|
| CUB200 native hit@1 | 0,86572 | 0,86244 | 5.794 consultas; por encima del líder capturado; aún no es un rank público aceptado |
| Stanford Cars native hit@1 | 0,92115 | 0,93359 | 8.041 consultas; por debajo del líder capturado |
| NIGHTS NDCG@10 | 0,26699 | 0,27075 (v1 fija) | Ambas cabezas entrenadas pierden frente a la v1 fija |
| FORB legacy native hit@1 | 0,57358 | 0,69660 | 13.250 consultas; por debajo del líder publicado; no enviado |
| SOP full native hit@1 | 0,66862 | 0,69056 | 120.053 consultas; por debajo del líder publicado; no enviado |

El autor advierte de que son métricas y tareas distintas y no deben promediarse; las tres comparaciones son seguimientos retrospectivos. Las evaluaciones completas de FORB y SOP están terminadas. El registro oficial en MTEB está pendiente.

## Requisitos de hardware

- GPU CUDA obligatoria: el encoder base fijado la exige; el ejemplo de la model card usa `device="cuda"`.
- VRAM estimada: no disponible en la información proporcionada; depende del backbone EVA/DINOv3 descargado, que no se incluye en el repo.
- GPU recomendadas: el autor verificó la carga real del AutoModel público en H200, incluyendo 64 comprobaciones de API con imágenes TRAIN.
- Cabe en GPU de consumo: no disponible; no se especifica.
- Despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `predict_features(pil_images, batch_size=64)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Precisión: parámetros del backbone en FP32 con cómputo BF16; la cabeza usa FP32 en CPU con lotes internos de 512 filas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| presonance-generalist-vision-metric-v1 | 1.147.264 (cabeza) + backbone congelado | No aplica | CUB200 0,86572; Cars 0,92115; NIGHTS 0,26699; FORB 0,57358; SOP 0,66862 | Research-only | Hugging Face, 114 descargas |
| saa938/presonance-generalist-vision-v1 (v1 fija) | No disponible | No aplica | NIGHTS NDCG@10 0,27075; supera a ambas cabezas entrenadas en NIGHTS | No disponible | Hugging Face (modelo base) |
| Encoders EVA/DINOv3 upstream | No disponible | No aplica | No disponible | Términos upstream (DINOv3_LICENSE.md) | Repos upstream fijados |

No se dispone de datos suficientes para comparar con alternativas externas de la misma categoría; el propio autor señala que las diferencias pequeñas no establecen superioridad estadística sin predicciones emparejadas.

## Limitaciones y advertencias

- Resultados mixtos: mejora en CUB200 pero degrada en Stanford Cars, NIGHTS, FORB y SOP frente a las referencias capturadas.
- Checkpoint de investigación: el registro oficial en MTEB está pendiente y los rangos públicos no están aceptados.
- Licencia research-only: los términos de código y pesos son solo para investigación; se aplican además los términos upstream de NOTICE y DINOv3_LICENSE.md, lo que restringe el uso comercial.
- Sin capacidades de texto ni multilingües: es un extractor de características visuales, no un modelo de lenguaje.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las métricas de recuperación pueden verse afectadas por duplicados cercanos y solapamiento con el preentrenamiento de los backbones, que el autor declara no resueltos.
- FER2013: el modelo fue entrenado con FER2013 y debe declararse así en cualquier evaluación sobre ese conjunto.
- Reproducibilidad numérica: la identidad byte a byte entre dispositivos no se garantiza; diferencias de dispositivo y librería pueden alterar los valores finales.
- Datos de evaluación: FORB conserva marcadores de descarga fallida de la tarea legacy; Stanford Cars comparte imágenes con una evaluación de clasificación anterior.
- Los scores de recuperación de objetos no miden inteligencia emocional ni respuestas cerebrales individuales, según advierte el autor.
- Requiere `trust_remote_code=True` y fijar la revisión del commit para resultados reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-generalist-vision-metric-v1
- Modelo base: https://huggingface.co/saa938/presonance-generalist-vision-v1
- Artefactos citados en el repo: TRANSFER_RESULTS.json, TRAINING_RECIPE.json, EVIDENCE.json, TRAINING_MANIFEST.json, LICENSE, NOTICE, DINOv3_LICENSE.md (disponibles en el repositorio del modelo)
- Paper, blog, repositorio de código o demo adicionales: no disponibles en la información proporcionada.
