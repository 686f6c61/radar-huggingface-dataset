# torch-pointcloud/ptv3-ppt.scannet20.pointcept

## Resumen

ptv3-ppt.scannet20.pointcept es un modelo de segmentación semántica de nubes de puntos 3D basado en Point Transformer V3 (PTV3), publicado por el autor torch-pointcloud y convertido desde la implementación de referencia Pointcept. El checkpoint está entrenado para predecir las 20 clases semánticas del dataset ScanNet, con 97,4 millones de parámetros y 6 canales de entrada (coordenadas, color y normales). No es un modelo de lenguaje: es un modelo viso-espacial puro que opera sobre geometría 3D y no procesa texto.

La relevancia de este checkpoint radica en que aplica Point Prompt Training (PPT), una técnica de entrenamiento multi-dataset que combina ScanNet con Structured3D. Cada capa de normalización mantiene estadísticas por dataset y la cabeza de clasificación puntúa las clases de cada dataset contra los embeddings de texto de CLIP ViT-B/16 de sus nombres. El resultado es un modelo que puede segmentar tanto las 20 clases de ScanNet como las 25 de Structured3D seleccionando la condición en la llamada forward.

Arquitectónicamente, PTV3 sustituye la atención de vecindad clásica por una serialización espacial que permite usar kernels de atención flash, reduciendo el coste computacional frente a versiones anteriores de Point Transformer. El modelo está empaquetado para la librería torch-pointcloud y requiere spconv y flash-attn compilados contra la versión concreta de PyTorch y CUDA del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (atención de vecindad serializada) |
| Parametros totales | 97.432.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de nubes de puntos; ventana de atención sobre vecinos serializados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo 3D, sin capacidad de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (posicion, color, normal) |
| Clases de salida | 20 (ScanNet) por defecto; 25 (Structured3D) con `condition="Structured3D"` |
| Dimension de features | 64 |
| Libreria | torch-pointcloud |
| Dependencias | spconv, flash-attn |

## Arquitectura y entrenamiento

PTV3 es un transformer para nubes de puntos que reorganiza la atención local en una secuencia serializada según el orden espacial de los puntos, lo que permite aplicar kernels de atención flash estándar y reduce el coste frente a la atención de vecindad tradicional de Point Transformer. El modelo usa 64 canales de features internos y una cabeza de segmentación por punto que produce logits sobre las clases del dataset.

El entrenamiento combina ScanNet (20 clases) y Structured3D (25 clases) mediante Point Prompt Training: cada capa de normalización conserva un conjunto de estadísticas por dataset, y la cabeza de clasificación se condiciona mediante los embeddings de texto CLIP ViT-B/16 de los nombres de clase. Esto permite un único checkpoint que sirve para ambos dominios. No se documentan en la información disponible el número de tokens/puntos de entrenamiento, la composición exacta del dataset ni si hubo etapas de refinamiento adicionales.

## Capacidades

- Segmentación semántica por punto de nubes de puntos 3D de interiores (20 clases ScanNet).
- Segmentación con 25 clases de Structured3D mediante el argumento `condition="Structured3D"`.
- Extracción de features por punto de dimensión 64 mediante `forward_features` o `reset_classifier(num_classes=0)`.
- Procesamiento de nubes con posición, color y normales (6 canales de entrada).
- Ejecución GPU-only mediante kernels de spconv y flash-attn.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente geométrico.

## Casos de uso

- Reconstrucción semántica de interiores: a partir de nubes de puntos capturadas con RGB-D o LiDAR, el modelo asigna una clase a cada punto (suelo, pared, silla, mesa, etc.), habilitando mapas semánticos de escenas indoor.
- Anotación automática de datasets 3D: pre-etiquetar nubes de puntos para reducir el coste de anotación manual, usando las 20 clases de ScanNet como esquema base.
- Robótica móvil indoor: percepción semántica de escenas para planificación de navegación, aprovechando la clasificación por punto para distinguir superficies transitables de obstáculos.
- Digitalización de edificios (BIM): segmentación de elementos estructurales y mobiliario en escaneos de interiores, con la posibilidad de cambiar a las 25 clases de Structured3D para escenas sintéticas de edificios.
- Preprocesado para modelos posteriores: usar las features de 64 dimensiones por punto como entrada a clasificadores, detectores o modelos de instancia-segmentación.
- Realidad aumentada y gemelos digitales: enriquecer mallas o nubes de puntos con etiquetas semánticas para experiencias interactivas y mantenimiento de activos.
- Investigación en aprendizaje 3D: servir como baseline reproducible de PTV3 + PPT para comparar técnicas de segmentación semántica en ScanNet.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| mIoU | ScanNet (20 clases) | 78,47 |
| OA | ScanNet (20 clases) | 92,43 |
| simple/mIoU | ScanNet (20 clases) | 77,24 |
| simple/OA | ScanNet (20 clases) | 91,91 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- Inferencia exclusivamente en GPU: los kernels de spconv y flash-attn no tienen implementación CPU funcional en este checkpoint.
- VRAM estimada: el modelo tiene 97,4 M de parámetros (unos 390 MB en fp32 y unos 195 MB en fp16), pero el consumo real depende del número de puntos por muestra y del grafo de vecindad; para nubes de 8.192 puntos se puede ejecutar en GPUs consumer con 8-12 GB de VRAM, mientras que escenas completas con cientos de miles de puntos requieren GPUs de datacenter.
- GPUs recomendadas: A100, H100 o L40S para escenas completas; RTX 4090, RTX 3090 o RTX 4080 para muestras reducidas.
- Cabe en GPUs consumer (RTX 3060 12 GB en adelante) si se limita el número de puntos por forward.
- Opciones de despliegue: la librería torch-pointcloud con PyTorch, spconv y flash-attn compilados para la versión exacta de CUDA; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos 3D).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU ScanNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptv3-ppt.scannet20.pointcept | 97,4 M | Nube de puntos, 6 canales | 78,47 | MIT | Hugging Face |
| Point Transformer V2 (referencia) | no disponible | Nube de puntos | no disponible en la informacion | MIT (Pointcept) | GitHub Pointcept |
| PointNeXt | no disponible | Nube de puntos | no disponible en la informacion | MIT | GitHub |
| Minkowski Engine / MinkUNet | no disponible | Nube de puntos | no disponible en la informacion | MIT | GitHub |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos alternativos para una comparación numérica rigurosa; la tabla recoge solo la existencia de alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo especializado en segmentación semántica de interiores: no generaliza a texto, imágenes 2D ni otras modalidades sin adaptación.
- Entrenado principalmente sobre ScanNet y Structured3D; el rendimiento en dominios muy distintos (exteriores, LiDAR aéreo, escenas industriales) no está validado.
- Requiere kernels GPU (spconv, flash-attn) compilados contra la versión exacta de PyTorch y CUDA; los desajustes de versión provocan fallos en tiempo de ejecución.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- Riesgo de confusión entre clases geométricamente similares en escenas con oclusión o ruido de captura.
- El cambio de condición a `Structured3D` no está validado en la información disponible más allá de la descripción del autor.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar la atribución a Pointcept, PTV3 y torch-pointcloud según las citas de la model card.
- No hay métricas publicadas de latencia ni de escalabilidad a nubes de puntos muy grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/ptv3-ppt.scannet20.pointcept
- Paper PTV3: https://arxiv.org/abs/2312.10035
- Paper Point Prompt Training: https://arxiv.org/abs/2308.09718
- Repositorio Pointcept: https://github.com/Pointcept/Pointcept
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación: https://pytorch-pointcloud.org/latest/installation/
