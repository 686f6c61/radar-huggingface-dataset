# torch-pointcloud/forainet.for-instance.prs-eth

## Resumen

ForAINet es un modelo de segmentación de instancias sobre nubes de puntos 3D diseñado específicamente para el inventario forestal automatizado. Lo desarrolla el grupo de investigación PRS (Photogrammetry and Remote Sensing) de la ETH Zürich, y esta ficha corresponde a la conversión del checkpoint original al ecosistema de la librería `torch-pointcloud`, publicada por el usuario `torch-pointcloud`. El modelo resuelve la identificacion y delimitacion individual de arboles (instancias) a partir de nubes de puntos LiDAR aereo de alta densidad, una tarea clave para estimar biomasa, volumen maderable y estructura del bosque a escala de rodal.

Tecnicamente se trata de una red PointGroup con una cabeza de embedding de instancias, con 11,3 millones de parametros, 4 canales de entrada y una unica clase (arbol). Se entrena sobre el benchmark FOR-instance, un conjunto de datos de escaneo laser UAV para segmentacion semantica y de instancias de arboles individuales. Su relevancia actual radica en que traslada un modelo de investigacion a un formato reproducible y desplegable mediante `torch-pointcloud`, con pesos en safetensors y licencia permisiva BSD-3-Clause.

La ficha describe un checkpoint de vision 3D, no un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no dispone de ventana de contexto en el sentido habitual. Las secciones se adaptan a esa naturaleza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointGroup (red de nubes de puntos) con cabeza de instance embedding |
| Parametros totales | 11.360.494 (11,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D; entrada de nubes de puntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |
| Canales de entrada | 4 |
| Clases | 1 (arbol) |
| Dimension de features | 16 |
| Libreria | torch-pointcloud (requiere spconv) |
| Dataset de entrenamiento | FOR-instance |

## Arquitectura y entrenamiento

El modelo sigue la familia PointGroup: una red que procesa nubes de puntos 3D mediante capas de convolucion dispersas (spconv) para extraer caracteristicas por voxel y, a continuacion, una cabeza de embedding de instancias que agrupa los puntos en objetos individuales. La salida de features por voxel tiene dimension 16 y la red opera sobre puntos con coordenadas `pos` y una rejilla `pos_grid`, generando mascaras de instancia, etiquetas y puntuaciones mediante el metodo `decode`. La entrada consta de 4 canales y predice una unica clase (arbol individual).

El entrenamiento se realiza sobre FOR-instance, un benchmark de escaneo laser UAV para segmentacion semantica y de instancias de arboles, descrito en el articulo de Puliti et al. (2023). El modelo original se presenta en el trabajo de Xiang et al. (2024) sobre inventario forestal automatizado a partir de nubes LiDAR aereo de alta densidad. Esta version concreta es una conversion del repositorio oficial `prs-eth/ForAINet` al formato de `torch-pointcloud`, por lo que la arquitectura y los pesos corresponden al modelo original; no se documentan en la informacion disponible detalles sobre el numero exacto de tokens/puntos de entrenamiento, composicion del dataset ni si hubo aumentacion de datos especifica.

## Capacidades

- Segmentacion de instancias sobre nubes de puntos 3D: identifica arboles individuales y devuelve mascaras de instancia, etiquetas, puntuaciones y asignacion por lote.
- Segmentacion semantica implicita de una unica clase (arbol) a partir de los embeddings por voxel.
- Extraccion de caracteristicas por voxel mediante `forward_features`, con vectores de dimension 16 utiles para tareas posteriores (clasificacion, agrupamiento, recuperacion).
- Procesamiento por lotes (`batch`) de multiples nubes de puntos.
- Inferencia sobre GPU con kernels dispersos (spconv); no soporta CPU de forma nativa segun la model card.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision 3D.

## Casos de uso

- Inventario forestal automatizado: el modelo segmenta arboles individuales en nubes LiDAR aereo de alta densidad, permitiendo contar y delimitar ejemplares para estimar volumen maderable y biomasa por rodal.
- Estimacion de biomasa y carbono: a partir de las instancias segmentadas se pueden derivar metricas por arbol (altura, copa, densidad) que alimentan calculos de stock de carbono en programas de monitorizacion forestal.
- Gestion forestal y planificacion de cortas: la delimitacion de instancias individuales facilita inventarios previos a la tala selectiva y el seguimiento de la evolucion del bosque entre campanas de escaneo.
- Monitorizacion de salud forestal: comparando segmentaciones temporales se detectan perdidas de arboles por plagas, sequia o incendios, usando las puntuaciones y mascaras por instancia.
- Investigacion en teledeteccion: el checkpoint sirve como linea base reproducible para experimentos de segmentacion de instancias en nubes de puntos, con pesos en safetensors y licencia permisiva.
- Integracion en pipelines de procesamiento geoespacial: mediante la API de `torch-pointcloud` (`create_model`, `transform`, `collate`, `decode`) se puede encadenar con herramientas de gestion de nubes de puntos para procesar lotes de escaneos UAV o LiDAR aereo.
- Extraccion de features para modelos downstream: `forward_features` permite obtener representaciones por voxel para clasificacion de especies o agrupamiento no supervisado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el dataset FOR-instance (tarea de segmentacion de instancias en nubes de puntos). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| F1 | 82,64 |
| Precision | 85,95 |
| Recall | 79,57 |
| MUCov | 77,64 |
| mIoU | 74,52 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 11,3 M de parametros el peso del modelo es reducido (decenas de MB), pero el consumo depende del numero de puntos y de la rejilla de voxelizacion, que domina el uso de memoria.
- GPU recomendadas: no disponibles en la informacion; la model card indica que los kernels son GPU-only (spconv), por lo que se requiere una GPU compatible con CUDA y una build de spconv ajustada a la version de torch y CUDA.
- Cabe en GPU de consumo: previsiblemente si en tarjetas consumer con CUDA (por ejemplo, RTX 3090/4090), aunque no se documenta una cifra de VRAM concreta; depende del tamano de la nube de puntos procesada.
- Opciones de despliegue: libreria `torch-pointcloud` con `spconv`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos de segmentacion de instancias sobre FOR-instance ni de especificaciones de alternativas comparables. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| forainet.for-instance.prs-eth | 11,3 M | no aplica | BSD-3-Clause | Hugging Face (torch-pointcloud) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en una unica tarea y una unica clase (arbol); no es generalista ni transferible directamente a otras categorias de objetos sin reentrenamiento.
- Entrenado sobre FOR-instance (escaneo laser UAV); su rendimiento puede degradarse en nubes de puntos con sensores, densidades o entornos forestales distintos a los del benchmark.
- Requiere kernels GPU-only (spconv) con una build compatible con torch y CUDA; la instalacion puede ser fragil y dependiente del entorno.
- No se documentan sesgos especificos, pero al ser un modelo de teledeteccion forestal puede verse afectado por sesgos del dataset (especies, regiones geograficas, condiciones de captura).
- Riesgo de falsos positivos/negativos en la deteccion de instancias en bosques densos o con arboles solapados; las metricas declaradas (F1 82,64, recall 79,57) indican margen de error apreciable.
- Las metricas de la model card no estan verificadas de forma independiente.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y manteniendo el aviso de copyright; conviene revisar las condiciones del repositorio original `prs-eth/ForAINet`.
- No disponible informacion sobre cuantizacion, latencia o consumo de VRAM en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/forainet.for-instance.prs-eth
- Repositorio original ForAINet: https://github.com/prs-eth/ForAINet
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Documentacion e instalacion de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- Paper ForAINet (Xiang et al., 2024): https://arxiv.org/abs/2312.15084
- Paper FOR-instance (Puliti et al., 2023): https://arxiv.org/abs/2309.01279
