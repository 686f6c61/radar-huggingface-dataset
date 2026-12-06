# torch-pointcloud/groupfree3d-l6-o256.scannet.ze-liu

## Resumen

Group-Free 3D es un detector de objetos 3D sobre nubes de puntos presentado en el paper "Group-Free 3D Object Detection via Transformers" (ICCV 2021) por Ze Liu, Zheng Zhang, Yue Cao, Han Hu y Xin Tong. Este checkpoint concreto, `groupfree3d-l6-o256.scannet.ze-liu`, es una conversion del repositorio original `zeliu98/Group-Free-3D` al formato de la libreria `torch-pointcloud`, mantenida por el autor Arthur Dujardin. El modelo resuelve la deteccion de objetos 3D en escenas interiores, prediciendo cajas 3D y clases semanticas a partir de nubes de puntos anotadas con color y normales.

La innovacion central del metodo es eliminar por completo el agrupamiento manual de puntos (clustering) que dominaba los detectores 3D previos: en su lugar, un decoder transformer con self-attention sobre un conjunto de candidatos a objeto aprende directamente las relaciones entre puntos y objetos. El modelo tiene 14,5 millones de parametros, 18 clases semanticas y un vector de caracteristicas de 288 dimensiones, entrenado sobre el dataset ScanNet.

Es relevante para desarrolladores e investigadores que trabajen en percepcion 3D, robotica de interiores o realidad aumentada, porque ofrece un checkpoint ligero (0,1 GB) con pesos en safetensors, licencia MIT y una API Python sencilla a traves de `torch-pointcloud`, lo que facilita su integracion en pipelines de PyTorch sin depender del codigo original de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer detector sobre candidatos a objeto (Group-Free 3D) |
| Parametros totales | 14.495.937 (14,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de nube de puntos, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Clases | 18 |
| Dimension de caracteristicas | 288 |
| Numero de puntos de entrada | 8192 (segun el ejemplo de uso) |
| Dataset de entrenamiento | ScanNet |
| Tarea | Deteccion de objetos 3D (`3d-object-detection`) |
| Libreria | torch-pointcloud |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Group-Free 3D: un backbone de extraccion de caracteristicas por punto (que produce vectores de 288 canales) alimenta un conjunto de candidatos a objeto, y un decoder transformer con self-attention refina iterativamente esos candidatos aplicando atencion entre puntos y objetos. A diferencia de enfoques como VoteNet, no requiere un paso de agrupamiento (grouping) ni de votacion explicita: la asignacion punto-objeto emerge del mecanismo de atencion, lo que simplifica el diseno y mejora la precision. La variante `l6` indica 6 capas en el decoder y `o256` hace referencia a 256 candidatos a objeto.

El entrenamiento se realizo sobre ScanNet, un dataset de reconstrucciones 3D de escenas interiores con anotaciones ricas (Dai et al., CVPR 2017), cubriendo 18 clases semanticas de objetos de interior. La model card no documenta el numero exacto de tokens, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal. El checkpoint es una conversion directa del repositorio original `zeliu98/Group-Free-3D` (MIT) al formato de `torch-pointcloud`.

## Capacidades

- Deteccion de objetos 3D en nubes de puntos de escenas interiores: predice cajas 3D (centro, dimensiones, orientacion) y clase semantica para cada objeto.
- Clasificacion en 18 clases semanticas de interior definidas por ScanNet.
- Extraccion de caracteristicas por punto mediante `forward_features`, que devuelve vectores de 288 canales utiles para tareas downstream (segmentacion, retrieval, etc.).
- Procesamiento de nubes de puntos con atributos `pos` (coordenadas), `color` y `normal`.
- Entrada de hasta 8192 puntos por muestra en el ejemplo de uso documentado.
- Integracion con PyTorch mediante la libreria `torch-pointcloud` y su funcion `create_model`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Robotica de interiores: un robot movil puede usar el modelo para detectar sillas, mesas, puertas y otros objetos de las 18 clases de ScanNet a partir de la nube de puntos de su sensor LiDAR o RGB-D, planificando la navegacion y la manipulacion en consecuencia.
- Realidad aumentada y mixta: superponer etiquetas y bounding boxes 3D sobre objetos reales capturados por la camara del dispositivo, aprovechando el bajo peso del checkpoint (0,1 GB) para ejecucion en el borde.
- Digitalizacion de espacios y gemelos digitales: inventariar automaticamente el mobiliario y los objetos de una habitacion escaneada, generando un catalogo semantico con posiciones y dimensiones.
- Preprocesado para reconstruccion o segmentacion: usar `forward_features` para obtener descriptores de 288 dimensiones por punto y alimentar modelos downstream de segmentacion semantica o de instancia.
- Investigacion en percepcion 3D: servir de baseline reproducible y ligero (14,5 M de parametros) para comparar tecnicas de deteccion 3D sobre ScanNet sin necesidad de reentrenar desde cero.
- Prototipado rapido en PyTorch: gracias a la API `tp.create_model(..., pretrained=True)` y a los pesos en safetensors, se puede integrar en un pipeline de inferencia en pocas lineas de codigo.
- Analisis de accesibilidad o seguridad en interiores: detectar obstaculos y elementos relevantes en escaneos de edificios para auditorias automatizadas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index de la model card (no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| ScanNet | mAP@0.25 | 65,58 |
| ScanNet | mAP@0.5 | 47,9 |

No se han publicado otros resultados de benchmarks (tiempo de inferencia, throughput, comparaciones) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 14,5 M de parametros los pesos ocupan aproximadamente 58 MB en FP32 y unos 29 MB en FP16, mas el coste de activaciones para 8192 puntos.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, pero el modelo esta claramente sobredimensionado para GPUs de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso es viable en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con la libreria `torch-pointcloud`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision 3D).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dataset | mAP@0.25 | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| groupfree3d-l6-o256.scannet.ze-liu | 14,5 M | ScanNet | 65,58 | 47,9 | MIT | Hugging Face (torch-pointcloud) |
| VoteNet | no disponible en la informacion | ScanNet | no disponible | no disponible | MIT (repo original) | Repositorio de investigacion |
| Group-Free 3D original (zeliu98) | no disponible en la informacion | ScanNet | no disponible | no disponible | MIT | GitHub |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible. La ventaja principal de este checkpoint frente al codigo original es su empaquetado en safetensors y su integracion con `torch-pointcloud`, que simplifica la carga y el uso.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con ScanNet, por lo que su rendimiento puede degradarse en escenas exteriores, industriales o con objetos fuera de las 18 clases de interior.
- Riesgo de alucinacion: como todo detector, puede generar falsos positivos en regiones ambiguas o con oclusiones severas; las metricas mAP@0.5 (47,9) indican que la localizacion precisa sigue siendo un reto.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto textual ni de idioma; la entrada esta limitada a nubes de puntos de aproximadamente 8192 puntos segun el ejemplo documentado.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; conviene revisar tambien la licencia del dataset ScanNet para usos derivados.
- Caveats para produccion: los benchmarks del model-index estan marcados como no verificados (`verified: false`); el modelo tiene solo 100 descargas y 0 likes, por lo que su validacion en la comunidad es limitada; no se documentan variantes cuantizadas ni soporte para frameworks de serving estandar.
- Dependencia de la libreria `torch-pointcloud` y de su API (`create_model`, `forward_features`), lo que puede limitar la portabilidad a otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-l6-o256.scannet.ze-liu
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio original: https://github.com/zeliu98/Group-Free-3D
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
- Dataset ScanNet (paper CVPR 2017): https://arxiv.org/abs/1702.04405
