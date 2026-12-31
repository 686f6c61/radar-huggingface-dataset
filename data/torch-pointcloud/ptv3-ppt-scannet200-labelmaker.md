# torch-pointcloud/ptv3-ppt.scannet200.labelmaker

## Resumen

`ptv3-ppt.scannet200.labelmaker` es un modelo de segmentacion semantica de nubes de puntos 3D basado en Point Transformer V3 (PTv3), publicado por el autor `torch-pointcloud` y convertido desde el checkpoint `labelmaker/PTv3-ARKit-LabelMaker`. Su tarea es asignar una de 200 clases semanticas (el vocabulario de ScanNet200) a cada punto de una escena interior reconstruida, trabajando con 6 canales de entrada (coordenadas, color y normales).

El checkpoint se entreno de forma conjunta sobre ScanNet, ScanNet200, ScanNet++, Structured3D y ARKit LabelMaker mediante Point Prompt Training (PPT), una tecnica que mantiene un conjunto de capas de normalizacion y un clasificador por cada conjunto de etiquetas. Este archivo conserva las capas y el clasificador correspondientes a ScanNet200. Cuenta con 97,3 millones de parametros (97.570.018 segun los metadatos del Hub), una dimension de caracteristica de 64 y un repositorio de 0,8 GB en formato safetensors.

Es relevante porque ofrece una implementacion de PTv3 con atencion de vecindad serializada, convergida a un paquete de PyTorch (`torch-pointcloud`) que expone inferencia y extraccion de caracteristicas, lo que facilita evaluar y reutilizar un backbone 3D representativo en tareas de segmentacion de interiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (PTv3) con atencion de vecindad serializada |
| Parametros totales | 97,3 M (97.570.018 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (trabaja sobre nubes de puntos; ejemplo oficial con 8192 puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (posicion, color, normal) |
| Clases de salida | 200 (ScanNet200) |
| Dimension de caracteristica | 64 |
| Libreria | torch-pointcloud |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Point Transformer V3, que sustituye el atencion espacial clasico por atencion de vecindad serializada: los puntos se ordenan mediante una curva de espacio de relleno (space-filling curve) y se agrupan en ventanas serializadas para calcular la atencion sobre vecinos cercanos. Esta simplificacion reduce el coste frente a versiones anteriores de Point Transformer y permite entrenar con lotes mayores. El modelo opera sobre 6 canales de entrada, produce caracteristicas de 64 dimensiones y termina en un clasificador de 200 clases.

El entrenamiento es conjunto sobre ScanNet, ScanNet200, ScanNet++, Structured3D y ARKit LabelMaker (ARKitScenes con etiquetas automaticas), aplicando Point Prompt Training: una unica red con un conjunto de capas de normalizacion y un clasificador distintos por cada conjunto de etiquetas. El checkpoint distribuido conserva las capas de normalizacion y el clasificador de ScanNet200. La conversion procede de `labelmaker/PTv3-ARKit-LabelMaker` (MIT) y la implementacion se apoya en `torch-pointcloud`.

## Capacidades

- Segmentacion semantica de nubes de puntos 3D en interiores con 200 clases (vocabulario ScanNet200).
- Consumo de atributos por punto: posicion (3), color (3) y normal (3); el modelo esta configurado para 6 canales de entrada.
- Inferencia por lotes mediante `collate` de `torch-pointcloud`.
- Extraccion de caracteristicas de 64 dimensiones por punto con `forward_features` o desactivando el clasificador (`reset_classifier(num_classes=0)`).
- Ejecucion solo en GPU: los kernels de `spconv` y `flash-attn` requieren CUDA.
- No dispone de generacion de texto, razonamiento, codigo, vision 2D, tool calling ni modo de pensamiento; es un modelo puramente discriminativo sobre geometria 3D.

## Casos de uso

- Reconstruccion semantica de interiores: procesar mallas o nubes de puntos de escaneos RGB-D y etiquetar cada punto con una de las 200 clases de ScanNet200 para generar mapas semanticos de la escena.
- Robotica movil en interiores: integrar el modelo en un pipeline de percepcion para segmentar suelo, paredes, muebles y objetos y alimentar planificacion de navegacion o manipulacion.
- Preetiquetado para anotacion 3D: usar el modelo como generador de etiquetas iniciales sobre nubes de puntos nuevas y reducir el coste manual de anotadores que revisan y corrigen la segmentacion.
- Analisis de espacios construidos: clasificar elementos de interiores escaneados (estructura, mobiliario, pequenos objetos) en tareas de inventario, accesibilidad o modelado BIM.
- Backbone para tareas derivadas: extraer caracteristicas de 64 dimensiones por punto y reentrenar cabezas para segmentacion de instancias, deteccion 3D o recuperacion de escenas.
- Investigacion con Point Prompt Training: reutilizar las capas de normalizacion y clasificadores multi-dominio como base para adaptar el modelo a otros vocabularios o conjuntos de etiquetas.
- Evaluacion comparativa de backbones 3D: servir como linea base reproducible de PTv3 sobre ScanNet200 (mIoU 37,44, OA 84,71) frente a otros modelos de segmentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (ScanNet200, tarea `point-cloud-segmentation`):

| Metrica | Valor |
|---|---|
| mIoU | 37,44 |
| OA | 84,71 |
| simple/mIoU | 35,49 |
| simple/OA | 83,75 |

Los cuatro valores figuran como no verificados en el model-index del autor. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El uso oficial es GPU-only: el ejemplo carga el modelo con `model.cuda()` porque los kernels de `spconv` y `flash-attn` dependen de CUDA.
- VRAM estimada: no disponible en la informacion proporcionada. El repositorio pesa 0,8 GB y el modelo tiene 97,3 M de parametros; a partir de esos datos, el peso en fp32 ronda los 0,4 GB, pero la memoria de trabajo depende del numero de puntos por lote (el ejemplo usa 8192 puntos).
- GPU recomendadas: no disponible. Al depender de `flash-attn` y `spconv`, se requieren GPUs NVIDIA con CUDA y una compilacion compatible de ambas librerias.
- GPU de consumo: no confirmado; `flash-attn` suele requerir arquitecturas Ampere o superiores, pero la ficha del autor no lo especifica.
- Opciones de despliegue: `torch-pointcloud` (unica via documentada). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScanNet200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ptv3-ppt.scannet200.labelmaker | 97,3 M | no disponible | mIoU 37,44; OA 84,71 | MIT | Hugging Face |
| labelmaker/PTv3-ARKit-LabelMaker | no disponible | no disponible | no disponible | MIT (segun la model card del checkpoint convertido) | Hugging Face |
| Otros modelos de segmentacion 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas de la misma categoria (por ejemplo, PointNet++, PointNeXt o MinkowskiNet) no se ha publicado en la informacion disponible. El unico punto de referencia directo es el checkpoint original de LabelMaker del que deriva esta conversion.

## Limitaciones y advertencias

- La licencia del checkpoint es MIT y permite uso comercial, pero la model card advierte de que ScanNet++ y ARKitScenes tienen terminos propios no comerciales; conviene revisar la implicacion para usos derivados del entrenamiento.
- El modelo es especifico de interiores: las 200 clases son las de ScanNet200 y no cubre categorias fuera de ese vocabulario ni escenas exteriores.
- Riesgo de alucinacion de etiquetas: los resultados declarados (mIoU 37,44) son moderados, por lo que pueden aparecer clases incorrectas o mal calibradas en puntos ambiguos o de minoritarias.
- Los valores de benchmark figuran como no verificados en el model-index del autor.
- Requiere GPU con CUDA, `spconv` y `flash-attn` compilados para la version exacta de torch y CUDA; la instalacion es sensible al entorno.
- No se dispone de informacion sobre cuantizacion, despliegue en CPU ni en dispositivos de borde.
- El modelo no procesa texto, imagenes 2D, audio ni los idiomas no disponibles; no es un modelo de lenguaje.
- El uso en produccion exige controlar el numero de puntos por lote, ya que la memoria de trabajo depende de la nube de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/ptv3-ppt.scannet200.labelmaker
- Checkpoint original: https://huggingface.co/labelmaker/PTv3-ARKit-LabelMaker
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion: https://pytorch-pointcloud.org/latest/installation/
- Paper PTv3: https://arxiv.org/abs/2312.10035
- Paper Point Prompt Training: https://arxiv.org/abs/2308.09718
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
