# torch-pointcloud/ptv3-ppt.scannet200.labelmaker

## Resumen

ptv3-ppt.scannet200.labelmaker es un modelo de segmentacion semantica de nubes de puntos basado en Point Transformer V3 (PTv3), una arquitectura de atencion por vecindad serializada disenada para sustituir los mecanismos de atencion por pares tradicionales por un esquema mas simple y rapido. Lo desarrolla el autor torch-pointcloud a partir de la conversion del checkpoint original de LabelMaker (PTv3-ARKit-LabelMaker), empaquetado para la libreria PyTorch PointCloud de Arthur Dujardin. El modelo resuelve la asignacion de una clase semantica a cada punto de una escena 3D, con 200 categorias definidas por el dataset ScanNet200.

El checkpoint tiene 97,5 millones de parametros, acepta 6 canales de entrada (coordenadas, color y normales) y produce logits sobre 200 clases. Se entreno de forma conjunta sobre ScanNet, ScanNet200, ScanNet++, Structured3D y ARKit LabelMaker mediante Point Prompt Training (PPT), una tecnica que mantiene un conjunto de estadisticas de normalizacion y un clasificador lineal por cada conjunto de etiquetas, de modo que un mismo backbone puede predecir distintas taxonomias seleccionando la condicion en la llamada forward.

Es relevante porque demuestra un flujo de trabajo de etiquetado automatico multi-dominio (interiores reales, sinteticos y ARKit) con un unico modelo, y porque su integracion en PyTorch PointCloud facilita la experimentacion reproducible en tareas de segmentacion 3D sin necesidad de reimplementar el pipeline de entrenamiento. La licencia es MIT para el checkpoint, aunque los datos subyacentes de ScanNet++ y ARKitScenes incorporan terminos no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (atencion por vecindad serializada) |
| Parametros totales | 97.570.018 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (nubes de puntos; ejemplo de 8192 puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo 3D, sin procesamiento de lenguaje) |
| Licencia | MIT (checkpoint); datos ScanNet++ y ARKitScenes con terminos no comerciales |
| Formato de pesos | safetensors |

Otros datos declarados: canales de entrada 6, clases de salida 200, dimension de caracteristicas 64, tamano del repo 0,4 GB.

## Arquitectura y entrenamiento

PTv3 organiza los puntos en una rejilla serializada y aplica atencion solo entre vecinos cercanos, lo que reduce el coste computacional frente a la atencion global y permite escalar a nubes de puntos grandes. El modelo usa 6 canales de entrada (posicion, color y normales), proyecta a 64 caracteristicas y termina en una cabeza de clasificacion lineal sobre 200 clases. La implementacion depende de kernels GPU especificos: `spconv` y `flash-attn`, compilados contra la version de torch y CUDA del entorno.

El entrenamiento combina cinco fuentes: ScanNet, ScanNet200, ScanNet++, Structured3D y ARKit LabelMaker (ARKitScenes con etiquetas automaticas). Point Prompt Training mantiene estadisticas de normalizacion independientes y un clasificador lineal por conjunto de etiquetas, y el argumento `condition=` del forward selecciona la taxonomia a predecir (`"ScanNet"`, `"ScanNet++"`, `"Structured3D"`, `"ALC"` o la de ScanNet200 por defecto). El conjunto de entrenamiento incluye las escenas de validacion de ScanNet con sus etiquetas de 20 clases, por lo que las escenas de validacion de ScanNet200 no estan completamente separadas; las metricas `simple/` son de una sola pasada sobre ese split de validacion.

## Capacidades

- Segmentacion semantica de nubes de puntos en 200 clases de interior (ScanNet200).
- Prediccion bajo multiples taxonomias mediante el parametro `condition=`: ScanNet (20 clases), ScanNet++, Structured3D y ALC.
- Extraccion de caracteristicas por punto de 64 dimensiones mediante `forward_features` o `reset_classifier(num_classes=0)`.
- Procesamiento de nubes con posicion, color y normales como entrada.
- Inferencia por lotes con `collate` de PyTorch PointCloud.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente geometrico.

## Casos de uso

- Etiquetado automatico de escenas de interior: el modelo asigna 200 clases a los puntos de un escaneo, lo que permite preanotar datasets antes de la revision humana y reducir el coste de anotacion manual.
- Preentrenamiento y ajuste fino en segmentacion 3D: las caracteristicas de 64 dimensiones sirven como backbone congelado para tareas posteriores (deteccion, clasificacion de escena) con cabezas ligeras.
- Robotica de interior: segmentar suelo, paredes, mobiliario y objetos permite construir mapas semanticos para navegacion y manipulacion en entornos domesticos.
- Realidad aumentada: con la condicion ALC, el modelo predice etiquetas compatibles con ARKitScenes, util para insertar contenido virtual coherente con la geometria real.
- Modelado y digitalizacion de edificios: con Structured3D como condicion, se pueden etiquetar planos, ventanas y puertas en reconstrucciones arquitectonicas.
- Control de calidad de anotaciones: comparar las predicciones del modelo con etiquetas existentes permite detectar errores o clases ausentes en datasets propios.
- Investigacion en representacion 3D: el checkpoint sirve de referencia para reproducir resultados de PTv3 con PPT y evaluar variantes de arquitectura.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), tarea point-cloud-segmentation sobre ScanNet200:

| Metrica | Valor |
|---|---|
| simple/mIoU | 38,33 |
| simple/OA | 86,75 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No se dispone de comparaciones con otros modelos en la model card.

## Requisitos de hardware

- Inferencia exclusivamente en GPU: la model card indica "GPU-only kernels" y requiere `spconv` y `flash-attn` compilados para la version de torch y CUDA del entorno.
- VRAM estimada: no disponible en la informacion proporcionada. Con 97,5 M de parametros en precision completa el peso ocupa aproximadamente 0,39 GB; el consumo real depende del numero de puntos por lote y de las estructuras intermedias de la atencion serializada.
- GPU recomendadas: no disponible. Por el uso de `flash-attn` y kernels CUDA, se requiere una GPU NVIDIA compatible con la version de CUDA usada en la compilacion.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el peso en si es pequeno, pero la viabilidad depende de los kernels y de la memoria para lotes grandes.
- Opciones de despliegue: la libreria PyTorch PointCloud (`pip install torch-pointcloud`) con `tp.create_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de segmentacion de nubes de puntos ni datos de alternativas como PointNet++, MinkowskiNet o variantes de PTv3 en otros checkpoints.

## Limitaciones y advertencias

- El checkpoint se entreno con las escenas de validacion de ScanNet incluidas en el conjunto de entrenamiento, por lo que las escenas de validacion de ScanNet200 no estan separadas; las metricas `simple/` pueden estar optimistas.
- Las metricas del model-index no estan verificadas (`verified: false`).
- Dependencia de kernels GPU especificos (`spconv`, `flash-attn`): la instalacion debe coincidir con la version de torch y CUDA, lo que complica el despliegue reproducible.
- Licencia MIT para el checkpoint, pero ScanNet++ y ARKitScenes tienen terminos no comerciales que pueden afectar al uso comercial derivado de esos datos.
- Sin soporte de cuantizacion documentado ni de CPU: no es apto para entornos sin GPU NVIDIA.
- Riesgo de confusion entre clases en categorias raras de ScanNet200 (200 clases con pocos ejemplos por clase), coherente con el mIoU de 38,33.
- No procesa lenguaje ni imagenes 2D; no aplica a tareas multimodales de texto.
- No se documentan sesgos especificos mas alla de los del dataset de interiores (posible peor rendimiento en escenas exteriores o industriales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/ptv3-ppt.scannet200.labelmaker
- Checkpoint original: https://huggingface.co/labelmaker/PTv3-ARKit-LabelMaker
- Paper PTv3: https://arxiv.org/abs/2312.10035
- Paper Point Prompt Training: https://arxiv.org/abs/2308.09718
- Libreria PyTorch PointCloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion: https://pytorch-pointcloud.org/latest/installation/
