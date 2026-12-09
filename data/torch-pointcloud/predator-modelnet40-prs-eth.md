# torch-pointcloud/predator.modelnet40.prs-eth

## Resumen

Predator es una red neuronal para el registro de nubes de puntos 3D (point cloud registration), es decir, la estimacion de la transformacion rigida que alinea dos escaneos parciales de una misma escena. Este checkpoint concreto, `predator.modelnet40.prs-eth`, es una conversion a la libreria `torch-pointcloud` del modelo original publicado por el grupo de investigacion de ETH Zurich (PRS-ETH) en el articulo "PREDATOR: Registration of 3D Point Clouds with Low Overlap" (CVPR 2021). El modelo esta entrenado sobre el dataset sintetico ModelNet40 y cuenta con 22,6 millones de parametros.

El problema que resuelve es el de la baja superposicion (low overlap): en la practica, dos escaneos de la misma escena rara vez comparten mas de una fraccion de su superficie, lo que rompe los metodos clasicos basados en correspondencias densas. Predator introduce un mecanismo de atencion sobre las regiones de solapamiento que aprende a ponderar los puntos compartidos antes de estimar la transformacion, mejorando la robustez frente a pares con poco solape.

Este checkpoint es relevante para desarrolladores que trabajan con pipelines de vision 3D en PyTorch y quieren integrar registro de nubes de puntos sin reimplementar el modelo original: la conversion a `torch-pointcloud` permite cargarlo con una sola llamada (`tp.create_model`) y obtener directamente la matriz de transformacion 4x4 y las correspondencias. No es un modelo de lenguaje ni un modelo generativo: es un modelo geometrico de regresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predator: red de atencion sobre solapamiento con descriptores de puntos (point cloud registration) |
| Parametros totales | 22.567.513 (22,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo geometrico; entrada de hasta 8192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 1 |
| Dimension de features | 2048 |
| Dataset de entrenamiento | ModelNet40 |
| Libreria | torch-pointcloud (requiere `pyg-lib`) |

## Arquitectura y entrenamiento

Predator es una red de deep learning para nubes de puntos que combina un backbone de extraccion de features por punto con un modulo de atencion sobre el solapamiento. El modelo procesa dos nubes (source y reference) de forma conjunta, estima para cada punto un descriptor y una probabilidad de pertenecer a la region de solapamiento, y a partir de las correspondencias ponderadas calcula la transformacion rigida. La innovacion central del articulo es precisamente ese mecanismo de overlap attention, que permite descartar puntos sin correspondencia valida antes de la estimacion final, algo critico cuando el solape entre escaneos es bajo.

El checkpoint se ha entrenado sobre ModelNet40, un dataset de 12.311 modelos CAD de 40 categorias de objetos, del que se generan pares de nubes de puntos sinteticos con transformaciones conocidas. La model card no detalla el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La conversion desde el repositorio original `prs-eth/OverlapPredator` (MIT) a `torch-pointcloud` la firma Arthur Dujardin, autor de la libreria.

## Capacidades

- Registro de nubes de puntos 3D: estima la transformacion rigida (matriz 4x4) que alinea un par de nubes source/reference.
- Estimacion de correspondencias punto a punto entre ambas nubes.
- Prediccion de la probabilidad de solapamiento por punto, que permite filtrar correspondencias no fiables.
- Manejo de pares con baja superposicion gracias al modulo de overlap attention.
- Entrada de hasta 8192 puntos en el ejemplo oficial de uso (configurable segun memoria).
- Salida directa de la transformacion y las correspondencias mediante `model.decode(out)`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente geometrico.

## Casos de uso

- Reconstruccion 3D por escaneo multiple: alinear sucesivos escaneos parciales de un objeto o escena para fusionarlos en una unica nube de puntos, usando la transformacion 4x4 que devuelve el modelo para encadenar las poses.
- Localizacion y mapeo visual en robotica: registrar la nube de puntos actual del sensor LiDAR contra un mapa previo para estimar la pose del robot, aprovechando la robustez frente a bajo solape.
- Inspeccion industrial y control de calidad: comparar la nube de puntos de una pieza escaneada con el modelo CAD de referencia y calcular la desviacion geometrica tras el registro.
- Digitalizacion de patrimonio: alinear escaneos parciales de esculturas o edificios tomados desde angulos distintos para obtener un modelo completo.
- Realidad aumentada y vision por computador: estimar la pose relativa entre la nube de puntos del entorno captada por el dispositivo y un modelo 3D conocido, para anclar contenido virtual.
- Preprocesado en pipelines de aprendizaje automatico 3D: generar pares alineados y sus transformaciones ground-truth para aumentar datasets de entrenamiento de otros modelos de registro o segmentacion.
- Odometria LiDAR en vehiculos autonomos: usar el registro entre escaneos consecutivos como estimacion del movimiento relativo, combinado con filtros de estado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el dataset ModelNet40 y la tarea de registro de nubes de puntos:

| Metrica | Valor | Conjunto |
|---|---|---|
| RRE (Rotation Relative Error) | 1,752 | ModelNet40 |
| RTE (Translation Relative Error) | 0,018 | ModelNet40 |
| RMSE | 0,018 | ModelNet40 |
| ModelLoNet/RRE | 4,983 | ModelNet40 |
| ModelLoNet/RTE | 0,131 | ModelNet40 |
| ModelLoNet/RMSE | 0,128 | ModelNet40 |

No se han publicado en la informacion disponible resultados comparativos adicionales (por ejemplo frente a otros metodos de registro) ni curvas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,1 GB en safetensors; con activaciones para 8192 puntos el consumo real sera mayor, pero no se dispone de cifras oficiales (no disponible).
- GPU recomendadas: cualquier GPU CUDA compatible con PyTorch y `pyg-lib`; para el ejemplo de 8192 puntos una GPU consumer moderna (RTX 3060 o superior) deberia ser suficiente, aunque no hay datos publicados de consumo.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo (22,6 M de parametros); las GPU integradas o CPU no estan documentadas.
- Opciones de despliegue: `torch-pointcloud` (recomendado, es la libreria nativa del checkpoint); requiere `pyg-lib` compilado contra la version de torch y CUDA del entorno. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| predator.modelnet40.prs-eth (este) | 22,6 M | hasta 8192 puntos (ejemplo) | Registro de nubes de puntos | MIT | Hugging Face, torch-pointcloud |
| Predator original (prs-eth/OverlapPredator) | 22,6 M (misma arquitectura) | no disponible | Registro de nubes de puntos | MIT | GitHub (referencia) |
| Otros metodos de registro (D3Feat, RPM-Net, GeoTransformer) | no disponible en la informacion | no disponible | Registro de nubes de puntos | no disponible | no disponible |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; solo se dispone de los resultados del propio modelo sobre ModelNet40.

## Limitaciones y advertencias

- Modelo geometrico, no linguistico: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Entrenado sobre ModelNet40, un dataset sintetico de objetos CAD; su generalizacion a escaneos reales con ruido, oclusiones y densidades distintas no esta documentada.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados.
- Requiere `pyg-lib` compilado contra la version concreta de torch y CUDA, lo que complica el despliegue en entornos heterogeneos.
- No se han publicado variantes cuantizadas ni pesos en formatos ligeros (GGUF, ONNX), lo que limita opciones de despliegue optimizado.
- Riesgo de fallo en pares con solape extremadamente bajo o con simetrias geometricas, donde la transformacion puede ser ambigua.
- Licencia MIT: permite uso comercial y modificacion, pero conviene conservar el aviso de copyright y la cita del paper original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/predator.modelnet40.prs-eth
- Paper PREDATOR (arXiv): https://arxiv.org/abs/2011.13005
- Repositorio original OverlapPredator: https://github.com/prs-eth/OverlapPredator
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Documentacion de instalacion de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- Dataset ModelNet40 (paper 3D ShapeNets, CVPR 2015): no disponible como enlace directo en la informacion proporcionada
