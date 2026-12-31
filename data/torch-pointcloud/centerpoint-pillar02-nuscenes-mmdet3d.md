# torch-pointcloud/centerpoint-pillar02.nuscenes.mmdet3d

## Resumen

centerpoint-pillar02.nuscenes.mmdet3d es un checkpoint de deteccion 3D de objetos basado en CenterPoint, un detector center-based que opera sobre un mapa de calor en vista aerea (BEV). Lo publica el proyecto torch-pointcloud (Arthur Dujardin) y esta entrenado sobre el dataset nuScenes para predecir cajas 3D de 10 clases propias de la conduccion autonoma a partir de nubes de puntos LiDAR.

El modelo procede de una conversion de los pesos originales de open-mmlab/mmdetection3d, por lo que mantiene la arquitectura y los resultados del CenterPoint original de Yin, Zhou y Krähenbühl (CVPR 2021), pero empaquetado para la libreria `torch-pointcloud`. Es un modelo pequeno (alrededor de 6,0 millones de parametros), lo que facilita su despliegue en GPUs de gama media y su uso como componente de percepcion en pipelines de conduccion autonoma o robotica.

Su relevancia radica en dos aspectos: por un lado, ofrece resultados reproducibles sobre el benchmark nuScenes (mAP 48,8 y NDS 59,82 segun el autor) con licencia Apache-2.0; por otro, la integracion en una libreria de PyTorch con API de alto nivel reduce la friccion para investigadores que quieren experimentar con deteccion 3D sin configurar el entorno de MMDetection3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterPoint (CenterNet sobre mapa de calor BEV), backbone tipo PointPillars con PillarFeatureNet y tronco convolucional 2D |
| Parametros totales | 5.993.606 (aproximadamente 6,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de nube de puntos, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (el peso se distribuye en safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo de vision 3D, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: canales de entrada 5, 10 clases, 384 canales de caracteristicas.

## Arquitectura y entrenamiento

CenterPoint es un detector center-based que transforma la nube de puntos LiDAR en pilares (voxelizacion en columnas), extrae caracteristicas por pilar con PillarFeatureNet y las dispersa en una rejilla BEV. Sobre esa rejilla aplica un tronco convolucional 2D y una cabeza que predice un mapa de calor de centros de objeto, dimensiones, orientacion y velocidad, sin necesidad de anclas (anchor-free). En esta variante "pillar02" el backbone es ligero, lo que explica el reducido numero de parametros.

El checkpoint entrenado en nuScenes fue convertido desde open-mmlab/mmdetection3d (licencia Apache-2.0) por el proyecto torch-pointcloud. La model card no detalla el numero de tokens/vistas de entrenamiento, la composicion exacta del dataset ni si se empleo alguna fase de ajuste adicional; esos datos no estan disponibles. Se recomienda consultar el paper de CenterPoint para la configuracion de entrenamiento. La inferencia requiere `spconv` compilado para la version de PyTorch y CUDA correspondiente.

## Capacidades

- Deteccion 3D de objetos sobre nubes de puntos LiDAR: prediccion de cajas 3D con clase, centro, dimensiones, orientacion y velocidad para 10 clases de nuScenes.
- Deteccion center-based sin anclas, con asignacion por mapa de calor.
- Extraccion de caracteristicas BEV de 384 canales mediante `forward_features`, util para tareas aguas abajo (segmentacion, tracking, clasificacion de escenas).
- Entrada por pilares (voxelizacion en columnas), lo que reduce coste frente a voxelizacion 3D completa.
- Requiere GPU (kernels GPU-only de spconv); no esta pensado para ejecucion en CPU.
- No incluye capacidades de lenguaje, tool calling, agentes ni multilingues.

## Casos de uso

- Percepcion en vehiculo autonomo: deteccion de coches, peatones, ciclistas y vehiculos pesados a partir de LiDAR en tiempo real, con las 10 clases de nuScenes; el modelo es lo bastante pequeno (6 M de parametros) para integrarse en un stack de percepcion embarcado.
- Prototipado de investigacion en deteccion 3D: como baseline reproducible sobre nuScenes con mAP 48,8 y NDS 59,82 para comparar nuevas arquitecturas o tecnicas de aumento de datos con la API de `torch-pointcloud`.
- Extraccion de caracteristicas BEV: usar `forward_features` para obtener representaciones de 384 canales que alimentan tareas aguas abajo como prediccion de mapa de ocupacion, segmentacion semantica BEV o estimacion de trayectorias.
- Robotica movil y logistica autonoma: deteccion de obstaculos y objetos en almacenes o entornos exteriores con LiDAR 3D, aprovechando el bajo coste computacional del backbone de pilares.
- Generacion de datos sinteticos y pruebas de pipeline: el ejemplo de la model card crea muestras sinteticas para validar la integracion del checkpoint en un pipeline de procesamiento antes de conectarlo a datos reales.
- Analisis offline de grabaciones: procesamiento por lotes de secuencias de nuScenes para generar anotaciones, estadisticas de objetos por escena o validacion de datasets propios frente a nuScenes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| nuScenes | 3D object detection | mAP | 48,8 |
| nuScenes | 3D object detection | NDS | 59,82 |

No se han publicado resultados de benchmarks adicionales (por ejemplo por clase o desglose de metricas de nuScenes) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA compatible con `spconv`; los kernels de spconv son GPU-only, por lo que se descarta inferencia en CPU.
- VRAM estimada: no disponible en la model card; por el tamano del modelo (aproximadamente 6 M de parametros) y el coste de las operaciones sparse de spconv, cabe holgadamente en GPUs consumer de 8-16 GB con lotes pequenos, pero la cifra exacta no esta publicada.
- GPU recomendadas: no disponibles; el autor no especifica GPU de referencia. Para produccion se espera que cualquier GPU Ampere o superior (RTX 30/40, A100, H100) sea suficiente; el modelo cabe presumiblemente en RTX 3060/4060 y superiores.
- Despliegue: libreria `torch-pointcloud` con PyTorch y `spconv`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de vision 3D y no de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | mAP nuScenes | NDS nuScenes | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| centerpoint-pillar02.nuscenes.mmdet3d | 6,0 M | nube de puntos LiDAR | 48,8 | 59,82 | Apache-2.0 | Hugging Face (torch-pointcloud) |
| CenterPoint original (mmdetection3d, checkpoint 01) | no disponible en la informacion | nube de puntos LiDAR | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | Repositorio mmdetection3d |
| PointPillars | no disponible en la informacion | nube de puntos LiDAR | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | mmdetection3d y otros |
| PointRCNN | no disponible en la informacion | nube de puntos LiDAR | no disponible en la informacion | no disponible en la informacion | Apache-2.0 | mmdetection3d |

No se dispone de cifras de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa; las filas se indican como referencia de categoria y sus datos deberian verificarse en las fuentes originales.

## Limitaciones y advertencias

- Los resultados de mAP y NDS estan declarados por el autor y marcados como no verificados en el model-index.
- Modelo especifico de nuScenes: las 10 clases y la distribucion de sensores corresponden a ese dataset; su rendimiento en otros dominios (LiDAR con otra geometria o densidad) no esta documentado.
- No se han publicado analisis de sesgos por clase ni de robustez ante condiciones meteorologicas o de iluminacion; nuScenes incluye diversas condiciones, pero la model card no reporta desgloses.
- Riesgo de falsos positivos y negativos inherente a la deteccion center-based en escenas densas; no hay datos de calibracion.
- Dependencia critica de `spconv` con compilacion especifica por version de PyTorch y CUDA; la instalacion puede fallar si el entorno no esta alineado.
- Requiere GPU: no es viable en CPU, lo que limita despliegue en entornos sin aceleracion.
- Licencia Apache-2.0 del checkpoint; el codigo de mmdetection3d y de torch-pointcloud tambien es Apache-2.0 segun la informacion disponible. Verificar los terminos del dataset nuScenes para uso comercial de los datos de entrenamiento.
- No se especifica la precision numerica de los pesos (FP32/FP16/FP16 acumulada); conviene validar el comportamiento antes de desplegarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/centerpoint-pillar02.nuscenes.mmdet3d
- Paper CenterPoint: https://arxiv.org/abs/2006.11275
- Repositorio mmdetection3d: https://github.com/open-mmlab/mmdetection3d
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Documentacion e instalacion de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- Paper nuScenes: https://arxiv.org/abs/2006.11275 (referenciado en la cita como Caesar et al., CVPR 2020; el enlace del paper de nuScenes no esta disponible en la informacion)
