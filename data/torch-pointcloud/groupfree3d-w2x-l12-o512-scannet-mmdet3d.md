# torch-pointcloud/groupfree3d-w2x-l12-o512.scannet.mmdet3d

## Resumen

Group-Free 3D es un detector de objetos 3D para nubes de puntos de interiores, publicado originalmente por investigadores de Microsoft Research Asia (Liu et al., ICCV 2021). Este checkpoint concreto, `groupfree3d-w2x-l12-o512.scannet.mmdet3d`, es una conversión del modelo original de MMDetection3D al formato de la librería `torch-pointcloud`, empaquetado con pesos en safetensors y una API de carga unificada. Detecta 18 clases de objetos (sillas, mesas, puertas, etc.) sobre escenas reconstruidas del dataset ScanNet.

A diferencia de los detectores 3D clásicos basados en votación de puntos (como VoteNet), Group-Free elimina el agrupamiento heurístico de semillas y formula la detección como un problema de atención sobre un conjunto de candidatos a objeto. El modelo tiene 29,6 millones de parámetros, extrae características de 288 canales y es relevante para quien quiera desplegar detección 3D de interiores sin depender del ecosistema MMDetection3D completo, usando una librería ligera de PyTorch.

No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido de los LLM. Su entrada es una nube de puntos con posición, color y normal, y su salida son cajas 3D con clase y puntuación de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Group-Free 3D (detector transformer sobre candidatos a objeto, backbone PointNet++ con FPN) |
| Parametros totales | 29.597.377 (29,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa nubes de puntos de 8.192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de visión 3D, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,1 GB) |
| Clases | 18 |
| Canales de características | 288 |
| Dataset de entrenamiento | ScanNet |
| Librería | torch-pointcloud |
| Pipeline | object-detection (3D) |

## Arquitectura y entrenamiento

Group-Free 3D es un transformer que opera directamente sobre un conjunto de candidatos a objeto generados a partir de las características de la nube de puntos. El backbone es una red PointNet++ con FPN que produce características de 288 canales por punto; a partir de ellas se muestrean semillas y se generan propuestas iniciales de caja. Un decoder transformer con atención entre candidatos refina iterativamente esas propuestas, permitiendo que cada objeto "vea" al resto y ajuste su caja en función del contexto de la escena. La variante `w2x-l12-o512` corresponde a la configuración con 2 capas de atención ampliadas, 12 capas del decoder y 512 candidatos a objeto.

El entrenamiento se realizó sobre ScanNet, el dataset de referencia de reconstrucciones 3D de interiores con anotaciones de instancia. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplica en este dominio). La innovación principal del paper es precisamente la eliminación del agrupamiento de semillas típico de VoteNet, sustituido por atención directa entre candidatos, lo que simplifica el pipeline y mejora la precisión.

## Capacidades

- Detección de objetos 3D en nubes de puntos de interiores: devuelve cajas 3D con clase y confianza para 18 categorías de ScanNet.
- Procesamiento de nubes de puntos con posición (xyz), color RGB y normales.
- Extracción de características por punto de 288 canales mediante `forward_features`, útil para tareas downstream (segmentación, clasificación, retrieval).
- Inferencia por lotes mediante `collate` de `torch-pointcloud`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión 2D, audio ni otras modalidades.

## Casos de uso

- Inventario automático de interiores: el modelo detecta sillas, mesas, puertas y otros 15 tipos de objeto en reconstrucciones 3D de habitaciones, lo que permite generar inventarios de mobiliario a partir de escaneos con escáneres LiDAR o fotogrametría.
- Robótica de interior: un robot móvil equipado con cámara de profundidad puede usar el modelo para localizar obstáculos y objetos manipulables en cajas 3D, con la ventaja de que el transformer razona sobre el contexto global de la escena.
- Realidad aumentada y modelado BIM: integración en pipelines que convierten escaneos de edificios en modelos semánticos, etiquetando automáticamente elementos como mesas o estanterías.
- Análisis de escenas para accesibilidad: detección de obstáculos y mobiliario para planificación de rutas en interiores, aprovechando las 18 clases de ScanNet.
- Preentrenamiento y transferencia: usar `forward_features` para obtener descriptores de 288 canales por punto y alimentar tareas de segmentación semántica o clasificación de escenas con menos datos etiquetados.
- Investigación en detección 3D: servir de baseline reproducible en formato safetensors para comparar con VoteNet, FCAF3D o detectores basados en transformers, sin necesidad de montar MMDetection3D.
- Control de calidad en escaneos: detectar objetos mal reconstruidos o duplicados comparando las cajas predichas con el inventario esperado de una habitación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre ScanNet (no verificados):

| Metrica | Valor |
|---|---|
| mAP@0.25 | 68,1 |
| mAP@0.5 | 50,48 |

No se han publicado en la información disponible resultados de otros benchmarks (por ejemplo, mAP@0.5 en clases por categoría, ni comparaciones con otros detectores).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 29,6 M de parámetros (unos 118 MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer; la VRAM dominante será la de la nube de puntos y los mapas de atención (512 candidatos), estimada en menos de 2 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes. Para lotes grandes o entrenamiento, se recomienda A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `torch-pointcloud` (carga con `tp.create_model`), PyTorch nativo; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dataset | mAP@0.25 | mAP@0.5 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Group-Free 3D (este checkpoint) | 29,6 M | ScanNet | 68,1 | 50,48 | Apache 2.0 | safetensors |
| VoteNet | no disponible en la informacion | ScanNet | no disponible | no disponible | Apache 2.0 (MMDetection3D) | pth |
| FCAF3D | no disponible en la informacion | ScanNet | no disponible | no disponible | Apache 2.0 (MMDetection3D) | pth |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada; la comparativa se limita a la disponibilidad de formato y licencia. VoteNet y FCAF3D son las alternativas canónicas en detección 3D de interiores sobre ScanNet, pero sus métricas no están incluidas aquí.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente en ScanNet, por lo que su rendimiento puede degradarse en escenas de exteriores, nubes de puntos con sensores distintos o densidades muy diferentes.
- Riesgo de alucinación: como todo detector, puede producir cajas falsas positivas en regiones ambiguas; las puntuaciones de confianza no están calibradas de forma explícita en la model card.
- Limitaciones de contexto: el ejemplo de uso emplea 8.192 puntos; no se documenta el comportamiento con nubes mucho mayores o menores, ni el manejo de escenas muy grandes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de MMDetection3D (también Apache 2.0) y de ScanNet, cuyo uso está sujeto a los términos del dataset original para fines de investigación.
- Caveat para producción: los pesos están en safetensors y dependen de `torch-pointcloud`, una librería con menos adopción que MMDetection3D; conviene validar la paridad numérica con el modelo original antes de desplegar.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en la model card.
- No se documentan cuantizaciones, por lo que el despliegue en entornos con restricciones de memoria debe hacerse en fp32 o fp16 manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-w2x-l12-o512.scannet.mmdet3d
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- MMDetection3D (origen de la conversión): https://github.com/open-mmlab/mmdetection3d
- Dataset ScanNet: https://github.com/ScanNet/ScanNet
- DOI de torch-pointcloud: https://doi.org/10.5281/zenodo.22159632
