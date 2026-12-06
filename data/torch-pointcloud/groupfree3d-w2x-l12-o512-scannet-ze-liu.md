# torch-pointcloud/groupfree3d-w2x-l12-o512.scannet.ze-liu

## Resumen

Group-Free 3D es un detector de objetos 3D para nubes de puntos basado en un transformer que opera sobre un conjunto de candidatos a objeto muestreados, en lugar de depender de propuestas ancla o de agrupamiento geometrico. Este checkpoint concreto, publicado por el usuario `torch-pointcloud`, es una conversion del modelo original de Ze Liu y colaboradores (ICCV 2021) al formato de la libreria `torch-pointcloud`, con pesos en `safetensors` y licencia MIT. Está entrenado sobre ScanNet para la deteccion de 18 clases de objetos en escenas interiores.

El modelo resuelve la tarea de deteccion de objetos 3D en interiores a partir de nubes de puntos con coordenadas, color y normales. Con 29,6 millones de parametros y un extractor de caracteristicas de 288 canales, es un modelo compacto pensado para investigacion y prototipado en vision 3D mas que para despliegue a gran escala. Su interes actual radica en que ofrece una implementacion de referencia limpia y reproducible del enfoque Group-Free, con API directa via `torch-pointcloud` y resultados declarados de 69,04 mAP@0.25 y 52,27 mAP@0.5 en ScanNet.

No es un modelo de lenguaje ni tiene capacidades de generacion de texto: es exclusivamente un detector 3D. Por tanto, las secciones de esta ficha se adaptan a esa naturaleza (point cloud, deteccion de objetos, inferencia sobre GPUs convencionales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre candidatos a objeto (Group-Free 3D) |
| Parametros totales | 29.597.377 (29,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre 8192 puntos por muestra en el ejemplo de la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de vision 3D, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Clases detectadas | 18 (ScanNet) |
| Canales de caracteristicas | 288 |
| Dataset de entrenamiento | ScanNet |
| Libreria | torch-pointcloud |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Group-Free 3D propuesta por Liu et al. (ICCV 2021). En lugar de generar propuestas mediante anclas o agrupamiento geometrico, el detector muestrea un conjunto de candidatos a objeto (aqui con configuracion `w2x-l12-o512`, es decir, 2 bloques de atencion, 12 capas y 512 candidatos) y refina iterativamente sus caracteristicas mediante capas de transformer con atencion entre candidatos y entre puntos. El backbone produce caracteristicas de 288 canales que se agregan por atencion para predecir clase, centro, dimensiones y orientacion de cada objeto.

Los detalles de entrenamiento (numero de epocas, aumentos de datos, funcion de perdida exacta y composicion del dataset) no se documentan en la model card mas alla de indicar que se entreno sobre ScanNet. El checkpoint es una conversion de los pesos originales de `zeliu98/Group-Free-3D` (MIT) al formato de `torch-pointcloud`, por lo que el entrenamiento corresponde al del trabajo original, no a un reentrenamiento. No se especifica si hubo ajuste fino adicional, RLHF ni tecnicas de decodificacion especulativa (no aplicables a este dominio).

## Capacidades

- Deteccion de objetos 3D en escenas interiores: predice cajas 3D (centro, dimensiones, orientacion) y clase para 18 categorias de ScanNet.
- Entrada multimodal de nube de puntos: acepta coordenadas `pos`, color `color` y normales `normal` por punto.
- Extraccion de caracteristicas: metodo `forward_features` que devuelve un vector de 288 canales por punto, utilizable como backbone para otras tareas 3D.
- Procesamiento por lotes: soporta `collate` y batching mediante el indice `batch`.
- Inferencia en modo evaluacion (`model.eval()`) con `torch.no_grad()`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No tiene modo de pensamiento (thinking), vision 2D, audio ni generacion de texto.

## Casos de uso

- Deteccion de objetos en escenas interiores escaneadas: el modelo procesa nubes de puntos de ScanNet y devuelve cajas 3D con clase, adecuado para pipelines de reconstruccion y anotacion automatica de interiores.
- Backbone para tareas 3D derivadas: `forward_features` entrega caracteristicas de 288 canales por punto que pueden alimentar clasificacion semantica, segmentacion de instancias o modelos de navegacion.
- Prototipado de investigación en vision 3D: al ser una conversion reproducible del Group-Free original con API sencilla, sirve para comparar variantes de detectores transformer sobre nubes de puntos.
- Robotica de interiores: deteccion de muebles y objetos en mapas de puntos generados por LiDAR o RGB-D para planificacion de manipulacion y navegacion en entornos domesticos.
- Realidad aumentada y escaneo 3D: localizacion de objetos en mallas o nubes capturadas por el usuario para insertar contenido virtual o generar inventarios automaticos.
- Benchmarking y evaluacion: referencia para medir mAP@0.25 y mAP@0.5 en ScanNet frente a otros detectores 3D en trabajos academicos.
- Preprocesado en pipelines de datos 3D: deteccion de instancias como paso previo a la extraccion de objetos individuales para etiquetado o modelado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| mAP@0.25 | ScanNet | 69,04 |
| mAP@0.5 | ScanNet | 52,27 |

No se han publicado en la informacion disponible resultados adicionales de benchmarks (latencia, throughput, comparativas con otros metodos) mas alla de estos dos valores.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 29,6 M de parametros (unos 118 MB en FP32), por lo que la VRAM dominante la determina el tamano de la nube de puntos (8192 puntos en el ejemplo) y el batching, no los pesos. Con 8192 puntos y batch 1, cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para lotes grandes o nubes de puntos mayores conviene 16-24 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 8 GB o mas.
- Opciones de despliegue: `torch-pointcloud` sobre PyTorch (unico camino documentado). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@0.25 (ScanNet) | mAP@0.5 (ScanNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Group-Free 3D (este checkpoint) | 29,6 M | 8192 puntos (ejemplo) | 69,04 | 52,27 | MIT | Hugging Face |
| Group-Free 3D original (`zeliu98/Group-Free-3D`) | ~29,6 M | variable | no disponible en esta ficha | no disponible en esta ficha | MIT | GitHub |
| Otros detectores 3D en ScanNet | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados de modelos alternativos (VoteNet, H3DNet, etc.) para una comparativa cuantitativa fiable; por tanto, solo se compara con el repositorio original del que deriva.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente en ScanNet (escenas interiores), por lo que el rendimiento fuera de ese dominio (exteriores, objetos industriales, escenas sinteticas) no esta garantizado.
- 18 clases fijas: no detecta categorias fuera del vocabulario de ScanNet sin reentrenamiento.
- Sesgos de dataset: ScanNet contiene escenas de interiores con una distribucion geografica y de mobiliario concreta, lo que puede introducir sesgos en la deteccion de objetos poco representados.
- Riesgo de falsos positivos y negativos: como todo detector, puede alucinar objetos o pasar por alto instancias pequenas u ocluidas; los valores mAP declarados no estan verificados (`verified: false`).
- Sin soporte de lenguaje: no procesa texto ni idiomas, por lo que no aplica ninguna evaluacion multilingue.
- Licencia MIT: permite uso comercial y modificacion con atribucion; conviene conservar el aviso de copyright y las citas del paper original y de ScanNet.
- Requiere preprocesado especifico: la entrada debe pasar por `info["transform"]` y `collate` de `torch-pointcloud`; el numero de puntos y el formato de las claves (`pos`, `color`, `normal`, `segment`, `instance`) deben respetarse.
- Repo pequeno y pocas descargas (79 descargas, 0 likes en el momento de la consulta): menor validacion comunitaria que otras alternativas.
- Sin datos de latencia ni de rendimiento en produccion: no se puede garantizar un throughput concreto sin medicion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-w2x-l12-o512.scannet.ze-liu
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio original: https://github.com/zeliu98/Group-Free-3D
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- DOI de la libreria: https://doi.org/10.5281/zenodo.22159632
- Dataset ScanNet: https://github.com/ScanNet/ScanNet
- Paper ScanNet: https://arxiv.org/abs/1702.04405
