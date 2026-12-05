# saa938/presonance-generalist-vision-geometry-v1

## Resumen

Presonance-generalist-vision-geometry-v1 es un checkpoint de investigación publicado por el usuario saa938 que añade una cabeza métrica entrenada de 1.147.264 parámetros sobre los backbones de visión congelados EVA/DINOv3 de su codificador base fijo (saa938/presonance-generalist-vision-v1). El modelo no modifica los backbones: la contribución es exclusivamente la cabeza de lectura ("readout") que proyecta las características del encoder base a un vector unitario de 128 dimensiones, pensado para tareas de recuperación de imágenes (image retrieval) y extracción de características.

El problema que aborda es la preservación de similitud semántica en el espacio de embeddings: concatenando la salida de 128 dimensiones con las 4.352 dimensiones del base, con pesos de raíz cuadrada 0,3 y 0,7, se obtienen embeddings de imagen de 4.480 dimensiones sobre los que se calcula similitud mediante producto escalar. El modelo se distribuye con licencia de solo investigación (presonance-generalist-research-only) y su registro oficial en MTEB está pendiente.

Es relevante ahora como artefacto reproducible de investigación: incluye receta de entrenamiento, función de reentrenamiento y evidencias de evaluación, aunque sus resultados son mixtos frente a las referencias capturadas (mejora en CUB200, empeora en Stanford Cars, NIGHTS, FORB y SOP). No es un modelo generativo ni conversacional: es un extractor de características de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cabeza métrica (readout) entrenada sobre backbones de visión congelados EVA/DINOv3 |
| Parámetros totales | 1.147.264 (solo la cabeza; los backbones se descargan aparte) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de visión) |
| Tipos de cuantización | no disponible (FP32 en CPU para el readout, BF16 para cómputo del base) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | presonance-generalist-research-only (solo investigación) |
| Formato de pesos | no disponible (carga vía transformers con trust_remote_code; tamaño de repo 0.0 GB, pesos del base se obtienen de repos upstream fijados) |

## Arquitectura y entrenamiento

La arquitectura es un esquema de dos etapas: un codificador base fijo compuesto por backbones EVA/DINOv3 que produce características de 4.352 dimensiones, y una cabeza métrica entrenada de 1.147.264 parámetros que genera un vector unitario de 128 dimensiones. La concatenación ponderada (raíz cuadrada de 0,3 para la cabeza y 0,7 para el base) da lugar a embeddings de 4.480 dimensiones. El base permanece congelado; solo se entrena la cabeza. Los parámetros FP32 del base usan cómputo BF16, mientras que el readout opera en CPU FP32 con lotes internos de 512 filas.

El entrenamiento utilizó las uniones cacheadas de TRAIN de FER2013, Caltech101, OxfordPets, OxfordFlowersClassification, DTD, CIFAR10, STL10, EuroSAT y GTSRB, sin usar todas las imágenes crudas de TRAIN. El refit final emplea la semilla 261222 y 300 actualizaciones AdamW, con fuerza de geometría 1. La función de entrenamiento incluida recreó ambas cabezas publicadas bit a bit desde las características TRAIN cacheadas en una verificación de 600 actualizaciones, sin cargar filas de TEST. La identidad de bytes entre dispositivos no está garantizada; la diferencia máxima de vector respecto a la referencia CPU fue de 1,341104507e-07, por debajo del umbral de 2e-6, aunque la identidad byte a byte no se reclama.

## Capacidades

- Extracción de características de imagen: genera embeddings de 4.480 dimensiones mediante `predict_features`.
- Recuperación de imágenes (image retrieval): similitud por producto escalar entre embeddings.
- Preservación de similitud métrica: la cabeza está entrenada para conservar relaciones de similitud sobre el espacio del base.
- Evaluación en benchmarks de recuperación: resultados reportados en CUB200, Stanford Cars, NIGHTS, FORB y SOP.
- Reproducibilidad: incluye receta de entrenamiento, función ejecutable y manifiesto de datos.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No es un modelo conversacional ni multimodal de entrada de texto.

## Casos de uso

- Recuperación visual en catálogos de productos: indexar embeddings de 4.480 dimensiones de imágenes de inventario y recuperar por similitud ante una consulta visual, aprovechando la cabeza métrica para preservar vecindades semánticas.
- Búsqueda por similitud en colecciones científicas de imágenes: usar los embeddings para agrupar o recuperar especímenes (por ejemplo, aves o coches) en conjuntos como CUB200 o Stanford Cars, donde el modelo reporta hit@1 de 0,86555 y 0,92252 respectivamente.
- Deduplicación y clustering de imágenes: calcular la matriz de similitud (`embeddings @ embeddings.T`) para detectar near-duplicates en grandes corpus, con la cautela de que el autor señala que los near-duplicates no están resueltos.
- Investigación en representaciones visuales: estudiar cómo una cabeza de 1,1 M de parámetros modula el espacio de un backbone congelado, con receta y evidencias reproducibles incluidas.
- Baseline para evaluación de retrieval: usar el checkpoint como referencia en experimentos de recuperación de imágenes sobre los datasets de entrenamiento (FER2013, Caltech101, OxfordPets, etc.), declarando el uso de FER2013 en cualquier evaluación sobre ese dataset.
- Prototipado de sistemas de búsqueda visual en investigación académica: integrar el modelo en pipelines de extracción de características con `AutoModel.from_pretrained` fijando una revisión inmutable del commit para garantizar reproducibilidad.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Referencia capturada en auditoría | Alcance |
|---|---:|---:|---|
| CUB200 native hit@1 | 0,86555 | 0,86244 | 5.794 consultas; por encima del líder capturado; no es un ranking público aceptado |
| Stanford Cars native hit@1 | 0,92252 | 0,93359 | 8.041 consultas; por debajo del líder capturado |
| NIGHTS NDCG@10 | 0,26783 | 0,27075 (v1 fijo propio) | Ambas cabezas entrenadas pierden frente al v1 fijo |
| FORB legacy native hit@1 | 0,58415 | 0,69660 | 13.250 consultas; por debajo del líder; no enviado |
| SOP full native hit@1 | 0,66846 | 0,69056 | 120.053 consultas; por debajo del líder; no enviado |

El autor advierte que son métricas y tareas distintas y no deben promediarse; todas las comparaciones son seguimientos retrospectivos. Las evaluaciones completas de FORB y SOP están terminadas. El archivo TRANSFER_RESULTS.json incluye todos los modelos congelados, recuentos e intervalos agrupados. Diferencias pequeñas no establecen superioridad estadística sin predicciones emparejadas.

## Requisitos de hardware

- GPU CUDA obligatoria: el codificador base fijado la requiere explícitamente.
- VRAM estimada: no disponible en la información proporcionada; depende del backbone EVA/DINOv3 descargado aparte.
- GPU recomendadas: el autor verificó la carga real del AutoModel en H200, incluyendo 64 comprobaciones de API con imágenes de TRAIN.
- Cabe en GPU de consumo: no disponible; no se especifica el tamaño de los backbones base.
- Opciones de despliegue: transformers con `trust_remote_code=True`, fijando `revision` y `code_revision` al mismo commit inmutable; el readout opera en CPU FP32 con lotes internos de 512 filas.
- Latencia y throughput: no disponibles. Se advierte que diferencias de dispositivo y librería pueden afectar a los valores finales en coma flotante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| presonance-generalist-vision-geometry-v1 | 1.147.264 (cabeza) + backbones EVA/DINOv3 | no aplica | CUB200 0,86555; Cars 0,92252; NIGHTS 0,26783 | solo investigación | Hugging Face (124 descargas, 1 like) |
| presonance-generalist-vision-v1 (base fijo) | no disponible | no aplica | NIGHTS 0,27075 (referencia) | no disponible | Hugging Face (modelo base) |
| Backbones EVA/DINOv3 originales | no disponible | no aplica | no disponible | términos upstream (NOTICE, DINOv3_LICENSE.md) | repos upstream fijados |

No se dispone de comparativas con otros modelos de retrieval de imagen en la información proporcionada.

## Limitaciones y advertencias

- Licencia de solo investigación: los términos de código y pesos en LICENSE y los términos upstream en NOTICE y DINOv3_LICENSE.md restringen el uso comercial.
- Registro oficial en MTEB pendiente: los resultados no constituyen un ranking público aceptado.
- Rendimiento mixto: pierde frente a las referencias capturadas en Stanford Cars, NIGHTS, FORB y SOP; solo supera en CUB200.
- Sesgos y solapamiento de datos: los near-duplicates y el solapamiento con el preentrenamiento de los backbones no están resueltos; Stanford Cars comparte imágenes con una evaluación de clasificación anterior.
- Entrenado con FER2013: debe declararse en cualquier evaluación sobre ese dataset.
- Riesgo de alucinación: no aplica en sentido generativo, pero los embeddings pueden producir recuperaciones erróneas en dominios alejados de los datos de entrenamiento.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Reproducibilidad: la identidad bit a bit entre dispositivos no está garantizada; es necesario fijar la revisión del commit y mantener el entorno numérico.
- Advertencia explícita del autor: las puntuaciones de recuperación de objetos no miden inteligencia emocional ni respuestas cerebrales individuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saa938/presonance-generalist-vision-geometry-v1
- Modelo base: https://huggingface.co/saa938/presonance-generalist-vision-v1
- Archivo de resultados de transferencia: TRANSFER_RESULTS.json (referenciado en la model card)
- Receta de entrenamiento: TRAINING_RECIPE.json (referenciado en la model card)
- Evidencias: EVIDENCE.json (referenciado en la model card)
- Manifiesto de entrenamiento: TRAINING_MANIFEST.json (referenciado en la model card)
- Licencia: LICENSE (en el repositorio)
- Términos upstream: NOTICE y DINOv3_LICENSE.md (en el repositorio)
