# torch-pointcloud/groupfree3d-l6-o256.scannet.mmdet3d

## Resumen

Group-Free 3D es un detector de objetos 3D sobre nubes de puntos presentado originalmente en el paper "Group-Free 3D Object Detection via Transformers" (ICCV 2021) por investigadores de Microsoft Research Asia. Este checkpoint concreto, publicado por el usuario torch-pointcloud, es una conversión del modelo original de MMDetection3D al formato de la librería PyTorch PointCloud, lo que permite cargarlo con una única llamada a `create_model` y ejecutar inferencia o extracción de características directamente en PyTorch.

El modelo aborda la detección de objetos 3D en escenas interiores a partir de nubes de puntos anotadas con coordenadas, color y normales. Frente a enfoques anteriores que dependían de agrupamiento heurístico de puntos (vote clustering), Group-Free 3D sustituye ese paso por un decodificador transformer que refina directamente un conjunto de candidatos a objeto, eliminando la dependencia de hiperparámetros de agrupamiento y simplificando el pipeline.

Con 14,5 millones de parámetros y 288 canales de características, es un modelo compacto orientado a investigación y prototipado en visión 3D. Está entrenado sobre ScanNet (18 clases de objetos interiores) y declara métricas de mAP@0.25 de 65,42 y mAP@0.5 de 46,99. Su relevancia actual reside en que ofrece una implementación ligera y reproducible de una arquitectura de referencia para detección 3D, útil como baseline o como extractor de características en pipelines de percepción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Group-Free 3D: backbone de extracción de puntos + decodificador transformer sobre candidatos a objeto |
| Parametros totales | 14.495.937 (14,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre nubes de puntos de 8.192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (modelo de visión 3D, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) |
| Canales de caracteristicas | 288 |
| Clases de objeto | 18 (ScanNet) |
| Dataset de entrenamiento | ScanNet |
| Libreria | torch-pointcloud |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

Group-Free 3D se apoya en un backbone que extrae características por punto (288 canales en esta variante) y en un decodificador transformer que toma un conjunto de candidatos a objeto (object candidates) y los refina iterativamente mediante atención. La innovación central del paper es precisamente esa: en lugar de agrupar votos de puntos con clustering dependiente de hiperparámetros (como en VoteNet), el transformer aprende a agrupar y refinar las propuestas de forma diferenciable, lo que simplifica el diseño y mejora la precisión. El nombre "l6-o256" del checkpoint sugiere 6 capas en el decodificador y 256 candidatos a objeto, aunque estos detalles de configuración no se explicitan en la model card.

El entrenamiento se realizó sobre ScanNet, un dataset de reconstrucciones 3D de escenas interiores con anotaciones densas de 18 clases de objetos. La model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de refinamiento adicionales más allá del entrenamiento supervisado estándar de detección. El checkpoint es una conversión desde MMDetection3D (Apache-2.0) al formato de torch-pointcloud, por lo que los pesos y la arquitectura subyacente son los del modelo original de referencia.

## Capacidades

- Detección de objetos 3D en nubes de puntos de escenas interiores, con cajas 3D y etiquetas de clase sobre 18 categorías de ScanNet.
- Entrada multimodal por punto: coordenadas (pos), color RGB y normales, tal como muestra el ejemplo de uso de la model card.
- Extracción de características por punto mediante `forward_features`, con 288 canales, reutilizable para tareas下游 como segmentación, clasificación o clustering.
- Procesamiento por lotes mediante la función `collate` de torch-pointcloud, con soporte de `batch` para múltiples nubes en una misma pasada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de visión 3D.
- Sin capacidades multilingües, de generación de texto, código, matemáticas, visión 2D, audio ni modo thinking.

## Casos de uso

- Detección de objetos en escenas interiores para robótica móvil: el modelo identifica sillas, mesas, puertas y otros 18 tipos de objetos en nubes de puntos captadas por LiDAR o RGB-D, proporcionando cajas 3D que un planificador de navegación puede usar para evitar obstáculos.
- Reconstrucción semántica de interiores: integrado en un pipeline de escaneo de edificios, el modelo etiqueta y localiza objetos en la nube fusionada, facilitando la generación de gemelos digitales o inventarios de mobiliario.
- Baseline de investigación en detección 3D: al ser una conversión limpia de MMDetection3D con métricas declaradas, sirve como referencia reproducible para comparar nuevas arquitecturas sobre ScanNet.
- Extracción de características para tareas downstream: usando `forward_features` con 288 canales, se pueden entrenar cabezales ligeros de segmentación semántica o instancia sin reentrenar el backbone.
- Prototipado rápido en PyTorch: la instalación vía `pip install torch-pointcloud` y la carga con `create_model` permiten validar ideas en horas en lugar de días, sin gestionar dependencias de MMDetection3D.
- Anotación asistida de datasets 3D: el modelo puede pre-etiquetar nubes de puntos nuevas y un humano solo revisa y corrige, acelerando la creación de datasets propios de escenas interiores.
- Análisis de entornos industriales o domésticos: detección de equipos, estanterías o mobiliario en escaneos 3D para mantenimiento predictivo o control de inventario.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| mAP@0.25 | ScanNet | 65,42 |
| mAP@0.5 | ScanNet | 46,99 |

No se han publicado en la información disponible otros benchmarks (por ejemplo, mAP@0.5 en SUN RGB-D, latencia o throughput) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 14,5 M de parámetros (unos 58 MB en FP32), por lo que la VRAM dominante proviene de la nube de puntos y de las activaciones intermedias, no de los pesos. Con 8.192 puntos por muestra, la inferencia cabe holgadamente en GPUs de 4-6 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece margen para lotes mayores. Para entrenamiento o fine-tuning se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 2060, RTX 3050 en adelante) e incluso en CPU para inferencia puntual, aunque con mayor latencia.
- Opciones de despliegue: la librería torch-pointcloud sobre PyTorch es la vía oficial. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. Para servir el modelo se puede envolver en un endpoint con TorchServe, FastAPI o un script de inferencia por lotes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dataset | mAP@0.25 (ScanNet) | mAP@0.5 (ScanNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Group-Free 3D (este checkpoint) | 14,5 M | ScanNet | 65,42 | 46,99 | Apache-2.0 | Hugging Face (torch-pointcloud) |
| VoteNet | no disponible en la informacion | ScanNet | no disponible | no disponible | MIT (repo original) | Repo oficial Facebook Research |
| Group-Free 3D original (MMDetection3D) | 14,5 M | ScanNet | mismos pesos convertidos | mismos pesos convertidos | Apache-2.0 | GitHub open-mmlab |

No se dispone en la información proporcionada de resultados numéricos de VoteNet u otras alternativas sobre ScanNet para una comparación cuantitativa directa. La comparación cualitativa relevante es que este checkpoint es una conversión del modelo original de MMDetection3D, por lo que su rendimiento debería ser equivalente al de la implementación de referencia, con la ventaja de una API más simple vía torch-pointcloud.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente en ScanNet (escenas interiores), por lo que su generalización a exteriores, vehículos autónomos o entornos industriales no está validada.
- 18 clases fijas: solo detecta las categorías de ScanNet; cualquier objeto fuera de ese vocabulario no será reconocido.
- Métricas no verificadas: los valores de mAP declarados en la model card tienen `verified: false` y no han sido reproducidos de forma independiente en la información disponible.
- Sin información sobre sesgos: la model card no documenta sesgos demográficos, geográficos ni de composición del dataset más allá de la referencia a ScanNet.
- Riesgo de alucinación de detecciones: como todo detector, puede generar falsos positivos en regiones ambiguas de la nube de puntos, especialmente con oclusiones o puntos dispersos.
- Dependencia de la calidad de la nube: el rendimiento cae con nubes ruidosas, densidades muy distintas a las de ScanNet o ausencia de color/normales, ya que el ejemplo de uso asume los tres canales.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias del dataset ScanNet y del código original de MMDetection3D si se redistribuye el modelo o se usa en producción.
- Sin soporte de cuantización publicado: no hay variantes GGUF, INT8 ni ONNX oficiales, lo que limita optimizaciones de despliegue listas para usar.
- Mantenimiento incierto: el autor es un usuario individual (torch-pointcloud) y el checkpoint se actualizó por última vez en noviembre de 2026; no hay garantía de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-l6-o256.scannet.mmdet3d
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Repositorio MMDetection3D (origen de la conversión): https://github.com/open-mmlab/mmdetection3d
- Dataset ScanNet: https://github.com/ScanNet/ScanNet
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
