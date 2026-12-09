# torch-pointcloud/ptv3-ppt.scannet20.labelmaker

## Resumen

PTv3-ppt.scannet20.labelmaker es un modelo de segmentacion semantica de nubes de puntos basado en Point Transformer V3 (PTv3), una arquitectura de atencion serializada por vecindad que prescinde de mecanismos costosos como el agrupamiento jerarquico o el vecino mas cercano exacto. Lo publica el proyecto torch-pointcloud (Arthur Dujardin) como checkpoint convertido desde labelmaker/PTv3-ARKit-LabelMaker, y esta entrenado para predecir las 20 clases semanticas del dataset ScanNet en escenas interiores 3D.

El modelo resuelve la tarea de asignar una etiqueta semantica a cada punto de una nube 3D capturada con sensores de profundidad o reconstruccion, lo que resulta clave para robotica movil, realidad aumentada, modelado BIM y analisis de interiores. Con 97,5 millones de parametros, 6 canales de entrada (coordenadas, color y normales) y 64 caracteristicas internas, es un modelo compacto pensado para inferencia en GPU.

Su relevancia actual radica en que incorpora Point Prompt Training (PPT), una tecnica de entrenamiento multi-dataset que permite compartir un mismo backbone entre varios conjuntos de etiquetas (ScanNet, ScanNet200, ScanNet++, Structured3D y ARKitScenes) manteniendo estadisticas de normalizacion y clasificadores lineales independientes por conjunto. El checkpoint se distribuye en formato safetensors bajo licencia MIT y se integra en la libreria torch-pointcloud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Point Transformer V3 (atencion serializada por vecindad) |
| Parametros totales | 97.570.018 (97,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (nubes de puntos; ejemplo de 8192 puntos en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo 3D, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (posicion, color, normal) |
| Clases de salida | 20 (ScanNet) |
| Dimension de caracteristicas | 64 |
| Tamano del repositorio | 0,4 GB |
| Libreria | torch-pointcloud |
| Dependencias | spconv, flash-attn (compilacion especifica por torch y CUDA) |

## Arquitectura y entrenamiento

PTv3 es un transformer para nubes de puntos que sustituye el agrupamiento jerarquico y la busqueda exacta de vecinos por una atencion serializada que reorganiza los puntos en funcion de una curva de Hilbert 3D, de modo que los vecinos espaciales quedan contiguos en memoria y la atencion puede calcularse de forma eficiente con kernels tipo FlashAttention. Esta simplificacion reduce el coste computacional y de memoria frente a versiones anteriores (PTv1, PTv2) manteniendo o mejorando la precision. El modelo usa 6 canales de entrada y proyecta a 64 caracteristicas internas.

El entrenamiento se realizo de forma conjunta sobre ScanNet, ScanNet200, ScanNet++, Structured3D y ARKit LabelMaker (ARKitScenes con etiquetas automaticas) aplicando Point Prompt Training: una unica normalizacion compartida y un clasificador lineal por conjunto de etiquetas. Este checkpoint predice por defecto las 20 clases de ScanNet, pero el parametro `condition=` en la llamada forward permite seleccionar otro conjunto (`"ScanNet200"`, `"ScanNet++"`, `"Structured3D"`, `"ALC"`). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF/DPO (no aplicable a un modelo de segmentacion).

## Capacidades

- Segmentacion semantica de nubes de puntos 3D en 20 clases de interiores (ScanNet).
- Segmentacion multi-conjunto de etiquetas mediante `condition=` (ScanNet200, ScanNet++, Structured3D, ALC).
- Extraccion de caracteristicas (embedding de 64 dimensiones por punto) mediante `forward_features` o `reset_classifier(num_classes=0)`.
- Procesamiento de nubes de puntos con posicion, color y normales como entrada.
- Inferencia exclusiva en GPU (kernels CUDA especificos via spconv y flash-attn).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas (no es un modelo de lenguaje).

## Casos de uso

- Robotica movil y navegacion: el modelo etiqueta cada punto de la nube capturada por LiDAR o camaras de profundidad para identificar suelo, paredes, muebles y obstaculos, permitiendo planificacion de trayectorias y evitacion de colisiones en interiores.
- Realidad aumentada: segmentar la escena en tiempo real para anclar objetos virtuales sobre superficies reales (mesas, paredes, suelo) con conocimiento semantico de la geometria.
- Modelado BIM y digitalizacion de interiores: convertir escaneos 3D de edificios en mallas etiquetadas por clase, facilitando la generacion automatica de planos y modelos de informacion.
- Analisis de escenas para retail y facility management: inventariar elementos (estanterias, sillas, mesas) en escaneos de tiendas u oficinas para analitica de espacio.
- Preprocesado para pipelines de reconstruccion: usar las caracteristicas de 64 dimensiones como embedding para tareas downstream como deteccion de instancias, clasificacion de escenas o segmentacion few-shot.
- Investigacion en vision 3D: servir como backbone preentrenado para experimentos de transferencia en nuevos datasets de nubes de puntos, gracias a la API de extraccion de caracteristicas.
- Etiquetado automatico de datos: generar etiquetas semanticas preliminares sobre nuevos escaneos para acelerar la anotacion manual en proyectos de percepcion 3D.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mIoU (ScanNet 20 clases) | 79,09 |
| OA (ScanNet 20 clases) | 92,69 |
| simple/mIoU | 77,35 |
| simple/OA | 92,03 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- Inferencia exclusiva en GPU: los kernels de spconv y flash-attn requieren CUDA; la model card indica `model.cuda().eval()` y "GPU-only kernels".
- VRAM estimada: no disponible de forma explicita; con 97,5 M de parametros en fp32 el peso ocupa unos 0,4 GB, por lo que la VRAM adicional depende del numero de puntos procesados y del batch.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano del modelo cabe en GPUs consumer modernas (p. ej. RTX 3090/4090) siempre que se compile spconv y flash-attn para la version de CUDA correspondiente.
- Despliegue: la libreria torch-pointcloud (PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de nubes de puntos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia cualitativa, el propio paper de PTv3 (arXiv:2312.10035) compara con PTv1 y PTv2, pero no se incluyen cifras en la model card. Se indica "no disponible" para una comparativa numerica fiable.

## Limitaciones y advertencias

- Modelo especializado en escenas interiores de ScanNet; el rendimiento en exteriores u otros dominios no esta garantizado.
- Requiere compilacion de spconv y flash-attn compatible con la version de torch y CUDA, lo que complica el despliegue.
- Inferencia solo en GPU; no hay soporte CPU documentado.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- El checkpoint se entrena con datos de ARKitScenes y ScanNet++, que tienen sus propios terminos no comerciales; aunque la licencia del modelo es MIT, el uso de los datos subyacentes puede estar restringido.
- Riesgo de confusion entre clases semanticas similares en escenas densas o con oclusiones; no se documentan sesgos especificos.
- No es un modelo linguistico: no soporta generacion de texto, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/ptv3-ppt.scannet20.labelmaker
- Paper PTv3: https://arxiv.org/abs/2312.10035
- Paper Point Prompt Training: https://arxiv.org/abs/2308.09718
- Modelo original convertido: https://huggingface.co/labelmaker/PTv3-ARKit-LabelMaker
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion: https://pytorch-pointcloud.org/latest/installation/
