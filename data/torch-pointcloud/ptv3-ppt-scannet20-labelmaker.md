# torch-pointcloud/ptv3-ppt.scannet20.labelmaker

## Resumen

`ptv3-ppt.scannet20.labelmaker` es un checkpoint de segmentacion semantica de nubes de puntos 3D basado en Point Transformer V3 (PTv3), publicado por la organizacion `torch-pointcloud` y convertido desde el modelo original `labelmaker/PTv3-ARKit-LabelMaker`. Resuelve la asignacion de una de 20 clases semanticas (suelo, pared, silla, mesa, etc.) a cada punto de una escena interior capturada con sensores de profundidad o LiDAR, con 97,3 millones de parametros y 6 canales de entrada (posicion, color y normal).

El modelo se entreno de forma conjunta sobre ScanNet, ScanNet200, ScanNet++, Structured3D y ARKit LabelMaker mediante Point Prompt Training (PPT), una tecnica que mantiene un conjunto de capas de normalizacion y un clasificador independiente por cada conjunto de etiquetas; este checkpoint conserva los de ScanNet (20 clases). Su relevancia practica radica en que PTv3 sustituye la atencion basada en vecinos kNN por atencion serializada sobre una rejilla espacial, lo que reduce el coste computacional y permite procesar escenas de decenas de miles de puntos en GPU de forma mucho mas eficiente que los transformers de puntos previos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (PTv3) con atencion serializada por vecindad |
| Parametros totales | 97,3 M (97.570.018 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de nube de puntos, no de texto) |
| Tipos de cuantizacion | no disponible (safetensors en punto flotante; sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible (no aplica: tarea de vision 3D) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,4 GB) |
| Canales de entrada | 6 (posicion x,y,z + color RGB; el ejemplo de la model card admite tambien normales) |
| Clases de salida | 20 (conjunto ScanNet20) |
| Dimension de caracteristicas | 64 |
| Libreria | torch-pointcloud |
| Dependencias | spconv y flash-attn compilados para la version de PyTorch y CUDA |

## Arquitectura y entrenamiento

La arquitectura es un transformer de puntos jerarquico de tipo encoder-decoder. PTv3 introduce la atencion serializada por vecindad: en lugar de construir un grafo kNN por capa, los puntos se ordenan sobre una rejilla espacial (pos_grid) de forma que los vecinos cercanos quedan contiguos en memoria, lo que permite aplicar atencion con ventanas deslizantes y reduce el coste frente a los mecanismos de atencion clasicos en nubes de puntos. El modelo opera con kernels GPU especificos (flash-attn y spconv), por lo que la inferencia es solo en GPU.

El entrenamiento es multi-dataset mediante Point Prompt Training (PPT): se entrena conjuntamente sobre ScanNet, ScanNet200, ScanNet++, Structured3D y ARKit LabelMaker (ARKitScenes con etiquetas automaticas), manteniendo una normalizacion y un clasificador por conjunto de etiquetas para evitar la interferencia entre taxonomias. Este checkpoint conserva la cabeza y las normalizaciones del conjunto ScanNet de 20 clases. No se dispone de informacion sobre el numero total de tokens, el numero de epocas, la composicion exacta del dataset ni si se aplico RLHF/DPO (no aplica en una tarea de segmentacion supervisada).

## Capacidades

- Segmentacion semantica de nubes de puntos 3D en 20 clases de interior (ScanNet20).
- Acepta como entrada posiciones (x, y, z), color RGB y normales, con 6 canales efectivos en el checkpoint.
- Extraccion de caracteristicas por punto de dimension 64 mediante `forward_features` o vaciando el clasificador (`reset_classifier(num_classes=0)`), util para tareas posteriores de clasificacion, deteccion o segmentacion de instancias.
- Procesamiento por lotes con `collate`, incluyendo `pos_grid` y `batch` para escenas con distinto numero de puntos.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de texto o audio: es un modelo puramente de vision 3D.
- No es multilingue en sentido textual; no maneja idiomas.

## Casos de uso

- Digitalizacion de interiores y gemelos digitales: el modelo etiqueta cada punto de un escaneo LiDAR o RGB-D con su clase semantica (suelo, pared, techo, mobiliario), lo que permite construir planos y modelos BIM a partir de escaneos de edificios. Su mIoU de 79,09 en ScanNet20 lo hace adecuado para pipelines de reconstruccion asistida.
- Robotica movil y navegacion en interiores: integrado en un robot con camara de profundidad, el modelo genera una nube semantica en tiempo real que permite distinguir suelo transitable, obstaculos y mobiliario, alimentando planificadores de trayectoria y mapas de coste semanticos.
- Realidad aumentada y mixta: en aplicaciones de AR, la segmentacion por punto permite ocluir objetos virtuales frente a superficies reales y anclar elementos virtuales sobre paredes o mesas identificadas por clase.
- Segmentacion de instancias y deteccion 3D como etapa previa: las caracteristicas de 64 dimensiones por punto extraidas con `forward_features` sirven como backbone congelado para entrenar cabezas de deteccion 3D o segmentacion de instancias con menos datos y computo.
- Analisis de espacios en arquitectura e ingenieria: cuantificar superficies de suelo, pared y mobiliario en escaneos de obra para estimar areas, volumenes o inventario de elementos, aprovechando la salida densa por punto.
- Etiquetado asistido de datos 3D: usar el modelo como preetiquetador automatico sobre escaneos nuevos y revisar manualmente las predicciones, reduciendo el coste de anotacion de datasets propios de nubes de puntos.
- Control de calidad de capturas: detectar regiones mal segmentadas o clases ausentes en escaneos para decidir si una captura necesita repeticion, usando la confianza de los logits por punto.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mIoU (ScanNet 20 clases) | 79,09 |
| OA (exactitud global) | 92,69 |
| simple/mIoU | 77,35 |
| simple/OA | 92,03 |

No se han publicado en la informacion disponible resultados adicionales ni comparaciones oficiales con otros modelos.

## Requisitos de hardware

- Inferencia solo en GPU: los kernels de PTv3 (flash-attn y spconv) no tienen implementacion CPU en este checkpoint.
- VRAM estimada: no disponible de forma oficial. Con 97,3 M de parametros en punto flotante (unos 0,4 GB de pesos) y escenas de 8.192 a decenas de miles de puntos, el pico de memoria depende sobre todo de los mapas de atencion serializada y de spconv; se recomienda al menos 8-12 GB de VRAM para lotes pequenos de escenas de 8k-50k puntos, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. Por el uso de flash-attn y spconv, se esperan GPUs NVIDIA con CUDA reciente (por ejemplo, RTX 3090/4090 para inferencia y A100/H100 para lotes grandes), pero el autor no publica requisitos concretos.
- Cabe en GPU de consumo: previsiblemente si en tarjetas NVIDIA con 8 GB o mas, siempre que se compile spconv y flash-attn para la version de CUDA y PyTorch instalada.
- Opciones de despliegue: la unica via documentada es la libreria `torch-pointcloud` (`pip install torch-pointcloud`) con `spconv` y `flash-attn`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptv3-ppt.scannet20.labelmaker | 97,3 M | Segmentacion semantica 3D (20 clases) | Nube de puntos, 6 canales | MIT | Hugging Face, libreria torch-pointcloud |
| PTv3-ARKit-LabelMaker (labelmaker) | no disponible | Segmentacion semantica 3D multi-dataset | Nube de puntos | MIT | Hugging Face (origen de esta conversion) |
| Otros modelos de segmentacion de nubes de puntos (PointNet++, MinkowskiNet, etc.) | no disponible | Segmentacion semantica 3D | Nube de puntos | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles de forma explicita; el entrenamiento se centra en escenas interiores de ScanNet, Structured3D y ARKitScenes, por lo que el rendimiento en exteriores, escenas industriales o nubes con sensores distintos puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existen errores de clasificacion por punto en regiones ambiguas u ocluidas; los logits no estan calibrados de forma documentada.
- Limitaciones de contexto o idioma: no maneja texto ni idiomas; la entrada esta limitada a nubes de puntos con posicion, color y normal, y el numero de puntos por escena debe gestionarse con `collate` y `pos_grid`.
- Restricciones de licencia: el checkpoint es MIT, pero los datos de entrenamiento ScanNet++ y ARKitScenes tienen terminos no comerciales propios; el autor advierte explicitamente de esta circunstancia, por lo que conviene revisar el uso comercial del modelo entrenado con esos datasets.
- Dependencias fragiles: requiere compilar `spconv` y `flash-attn` contra la version exacta de PyTorch y CUDA, lo que complica el despliegue en entornos no estandar.
- Solo GPU: no hay ruta de inferencia en CPU documentada.
- Verificacion: los resultados de benchmarks estan marcados como no verificados en el model-index.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, razonamiento, tool calling ni tareas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/ptv3-ppt.scannet20.labelmaker
- Modelo original: https://huggingface.co/labelmaker/PTv3-ARKit-LabelMaker
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion: https://pytorch-pointcloud.org/latest/installation/
- Paper PTv3: https://arxiv.org/abs/2312.10035
- Paper Point Prompt Training: https://arxiv.org/abs/2308.09718
- Paper ScanNet: https://arxiv.org/abs/1702.04405
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
