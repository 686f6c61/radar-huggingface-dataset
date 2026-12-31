# torch-pointcloud/pointpillars-multihead.nuscenes.openpcdet

## Resumen

PointPillars-multihead es un detector de objetos 3D sobre nubes de puntos LiDAR, entrenado sobre el conjunto de datos nuScenes y publicado por el usuario torch-pointcloud. Implementa la arquitectura PointPillars: un codificador de columnas (pillar encoder) que proyecta la nube de puntos en una pseudo-imagen 2D y aplica un backbone convolucional 2D seguido de una cabeza de deteccion multi-clase. El modelo tiene 6,09 millones de parametros, recibe 5 canales de entrada y predice 10 clases de objetos propios de nuScenes.

Su relevancia practica radica en que es un checkpoint ligero y rapido, convertido desde OpenPCDet y empaquetado para la libreria `torch-pointcloud`. Con 6,1 M de parametros y una arquitectura 2D, es adecuado para prototipado rapido de percepcion 3D, extraccion de caracteristicas (384 canales) y despliegue en entornos con presupuesto de computo limitado, a diferencia de detectores 3D basados en voxelizacion dispersa o transformers de mayor coste.

El modelo esta publicado bajo licencia Apache 2.0, con pesos en formato safetensors, y declara en su model card un mAP de 44,67 y un NDS de 58,26 sobre nuScenes. No es un modelo de lenguaje: no procesa texto ni idiomas, sino coordenadas, intensidad y marcas temporales de puntos LiDAR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointPillars: pillar encoder + backbone convolucional 2D + cabeza de deteccion multi-clase |
| Parametros totales | 6.089.398 (6,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de nube de puntos; 8192 puntos en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de vision 3D, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Canales de entrada | 5 |
| Clases de salida | 10 |
| Dimensión de caracteristicas | 384 |
| Libreria | torch-pointcloud |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura PointPillars descrita en el articulo de Lang et al. (CVPR 2019). La nube de puntos LiDAR se agrupa en columnas verticales (pillars) sobre una rejilla en el plano XY; cada pillar se codifica como un vector de caracteristicas y se dispone en una pseudo-imagen 2D que procesa un backbone convolucional 2D. Sobre las caracteristicas extraidas se aplican cabezas de deteccion que regresan cajas 3D (posicion, dimensiones y orientacion) y clasifican entre 10 clases. El checkpoint ha sido convertido desde la implementacion de OpenPCDet (Apache 2.0) y se distribuye para la libreria `torch-pointcloud`.

La model card indica que el entrenamiento se realizo sobre el conjunto nuScenes, con 5 canales de entrada, 10 clases y una dimension de caracteristicas de 384. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon fases de ajuste fino, aumentado de datos o tecnicas de regularizacion concretas; esa informacion no esta disponible en la documentacion proporcionada. El modelo expone ademas un metodo `forward_features` para extraer caracteristicas de 384 canales, util para tareas de percepcion aguas abajo.

## Capacidades

- Deteccion de objetos 3D en nubes de puntos LiDAR con prediccion de cajas delimitadoras orientadas.
- Clasificacion de 10 clases de objetos propias de nuScenes.
- Regresion de posicion, dimensiones y orientacion (yaw) de cada objeto.
- Extraccion de caracteristicas intermedias de 384 canales mediante `forward_features`.
- Procesamiento de nubes de puntos con coordenadas 3D, intensidad, marca temporal y segmento.
- Integracion en pipelines PyTorch mediante `torch_pointcloud`, con transformaciones y `collate` incluidos en `info`.
- No soporta generacion de texto, razonamiento simbolico, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de vision 2D basada en imagenes RGB ni de procesamiento de audio.

## Casos de uso

- Prototipado de percepcion 3D para vehiculos autonomos: el modelo predice cajas 3D sobre nuScenes y sirve como linea base rapida para validar pipelines de deteccion antes de escalar a detectores mas pesados.
- Extraccion de caracteristicas para tareas aguas abajo: `forward_features` devuelve 384 canales por pillar, utiles para clasificacion de escenas, segmentacion o entrenamiento de cabezas personalizadas.
- Investigacion academica en deteccion 3D: al estar convertido desde OpenPCDet, permite reproducir resultados de referencia de PointPillars sobre nuScenes dentro del ecosistema `torch-pointcloud`.
- Despliegue en vehiculos o robots con computo limitado: sus 6,1 M de parametros y su backbone 2D ofrecen una alternativa mucho mas ligera que detectores 3D basados en voxelizacion dispersa o transformers.
- Validacion de sensores LiDAR en entornos de simulacion: con entradas sinteticas (como el ejemplo de la model card con 8192 puntos) se pueden probar formatos, transformaciones y flujos de inferencia sin datos reales.
- Frameworks de fusion de sensores: las detecciones 3D y las caracteristicas del modelo pueden combinarse con ramas de vision 2D o radar en arquitecturas de fusion multimodal.
- Educacion y benchmarking de librerias: sirve como ejemplo de conversión de checkpoints OpenPCDet a `torch-pointcloud` y de uso de `spconv` en inferencia.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (sin verificacion externa, `verified: false`) sobre nuScenes son:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| 3D object detection | nuScenes | mAP | 44,67 |
| 3D object detection | nuScenes | NDS | 58,26 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (por ejemplo, por clase, por rango de distancia, ni comparativas desglosadas con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 6,09 M de parametros y pesos safetensors, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA y `spconv`; no requiere A100 ni H100 para inferencia (el checkpoint pesa del orden de decenas de MB).
- Compatibilidad con GPU consumer: si, cabe en RTX 3060, RTX 4070, RTX 4090 y similares, e incluso en GPUs de gama baja, siempre que `spconv` se compile para la version de PyTorch y CUDA instalada.
- Opciones de despliegue: `torch-pointcloud` con PyTorch para inferencia directa; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision 3D).
- Dependencias criticas: `spconv` con build compatible con la version de torch y CUDA, segun la guia de instalacion del proyecto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP (nuScenes) | NDS (nuScenes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pointpillars-multihead.nuscenes.openpcdet | 6,1 M | Nube de puntos LiDAR, 5 canales, 10 clases | 44,67 | 58,26 | Apache 2.0 | Hugging Face / torch-pointcloud |
| PointPillars original (OpenPCDet) | no disponible | Nube de puntos LiDAR | no disponible en la informacion | no disponible en la informacion | Apache 2.0 | GitHub (OpenPCDet) |
| Otros detectores 3D (voxel/transformer) | no disponible | Nube de puntos LiDAR | no disponible en la informacion | no disponible en la informacion | variable | variable |

No se dispone de datos comparativos oficiales mas alla del propio modelo; la unica referencia documentada es la implementacion de OpenPCDet de la que se convirtio el checkpoint.

## Limitaciones y advertencias

- Riesgo de alucinacion: como todo detector, puede generar falsos positivos y cajas con orientacion o dimensiones imprecisas en zonas con poca densidad de puntos.
- Sesgos conocidos: entrenado unicamente sobre nuScenes, por lo que puede degradarse en distribuciones de sensores, condiciones climaticas o escenarios geograficos distintos a los del dataset.
- Limitaciones de dominio: solo detecta las 10 clases de nuScenes; no generaliza automaticamente a nuevas categorias.
- Dependencia de `spconv`: requiere compilacion compatible con la version de torch y CUDA; un mismatch de versiones impide cargar el modelo.
- Licencia Apache 2.0: permite uso comercial y modificacion, siempre que se conserven los avisos de copyright y la atribucion; conviene revisar tambien la licencia de nuScenes para el uso de datos derivados.
- Verificacion de metricas: el model-index indica `verified: false`; los valores de mAP y NDS son declarados por el autor y no han sido verificados externamente.
- No apto para tareas de lenguaje ni de vision 2D: la ausencia de seccion de idiomas en la ficha es esperable, no un dato pendiente.
- Para produccion conviene validar el modelo frente a datos propios y considerar calibracion y umbrales de confianza especificos del dominio.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/pointpillars-multihead.nuscenes.openpcdet
- Paper PointPillars: https://arxiv.org/abs/1812.05784
- OpenPCDet: https://github.com/open-mmlab/OpenPCDet
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion: https://pytorch-pointcloud.org/latest/installation/
- Dataset nuScenes: https://www.nuscenes.org/
- DOI del software: https://doi.org/10.5281/zenodo.22159632
