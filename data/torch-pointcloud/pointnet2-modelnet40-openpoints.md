# torch-pointcloud/pointnet2.modelnet40.openpoints

## Resumen

`pointnet2.modelnet40.openpoints` es un modelo de clasificacion de nubes de puntos 3D basado en PointNet++ (agrupacion jerarquica de conjuntos, o *set abstraction*), entrenado sobre el conjunto de datos ModelNet40 y publicado por el autor `torch-pointcloud` dentro de la libreria PyTorch PointCloud. Recibe como entrada un conjunto de puntos con coordenadas (x, y, z) y, opcionalmente, normales, y devuelve logits sobre 40 categorias de objetos 3D.

El modelo tiene unos 1,5 millones de parametros (1.482.536 segun los metadatos del Hub), una arquitectura de 3 canales de entrada, 40 clases de salida y un vector de caracteristicas de 1024 dimensiones. Su relevancia practica es acotada pero clara: es un peso de referencia ligero y bajo licencia MIT para tareas de clasificacion de nubes de puntos en pipelines de vision 3D, con metricas declaradas de 92,87 de exactitud global (OA) y 89,83 de exactitud media por clase (mAcc) en ModelNet40.

No es un modelo de lenguaje ni un transformer generativo: no tiene contexto de texto, tokenizador ni capacidad multilingue. Es un extractor y clasificador de caracteristicas geometricas, util como componente en sistemas de percepcion 3D, recuperacion de formas o preprocesado de escenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PointNet++ (red neuronal sobre conjuntos de puntos con set abstraction jerarquica) |
| Parametros totales | 1.482.536 (aprox. 1,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica: entrada de nube de puntos; la model card usa 8192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica: modelo de vision 3D, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |

Datos adicionales de la model card: canales de entrada 3 (x, y, z), 3 canales opcionales de normales, 40 clases de salida, vector de caracteristicas de 1024 dimensiones, tamano del repositorio 0,0 GB, libreria `torch-pointcloud`.

## Arquitectura y entrenamiento

PointNet++ organiza el procesamiento en capas jerarquicas de *set abstraction*: en cada capa se muestrean puntos de forma iterativa (farthest point sampling), se agrupan vecinos por radio en un espacio metrico y se aplican capas de perceptron multicapa seguido de una operacion de simetrizacion (max pooling) que hace la prediccion invariante a la permutacion de puntos. Este diseno fue publicado por Qi, Yi, Su y Guibas en NeurIPS 2017 (arXiv:1706.02413) como superacion de PointNet, y en este checkpoint se instancia con 40 clases de salida y un vector de caracteristicas global de 1024 dimensiones.

El entrenamiento se realiza sobre ModelNet40, el conjunto de referencia de 40 categorias de formas 3D introducido con 3D ShapeNets (Wu et al., CVPR 2015). No se han publicado en la informacion disponible detalles del numero de puntos usados durante el entrenamiento, del numero de epocas, de aumentos de datos ni de si hubo tecnicas de regularizacion adicionales. El checkpoint procede de una conversion desde la implementacion MIT de `guochengqian/PointNeXt` hacia el formato de la libreria `torch-pointcloud`.

## Capacidades

- Clasificacion de nubes de puntos 3D en 40 categorias de ModelNet40.
- Extraccion de caracteristicas globales de 1024 dimensiones mediante `forward_features` o `reset_classifier(num_classes=0)`.
- Invariancia a la permutacion de puntos por construccion arquitectonica.
- Entrada con coordenadas (x, y, z) y normales opcionales.
- Uso mediante `tp.create_model("pointnet2.modelnet40.openpoints", pretrained=True, return_info=True)`, con transformacion y `collate` proporcionados por la libreria.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingues: no disponible (no aplica).
- Capacidades especiales (vision 3D, segmentacion, deteccion): las capacidades verificadas son solo clasificacion y extraccion de caracteristicas; no se documentan modos adicionales.

## Casos de uso

- Clasificacion de formas 3D en catalogos industriales: dada una nube de puntos de una pieza escaneada con LiDAR o camara de profundidad, obtener una de 40 categorias de forma como primer filtro en una linea de inventario o inspeccion.
- Recuperacion y agrupacion de objetos 3D: usar el vector de 1024 dimensiones como embedding para clusterizar o buscar formas similares en una base de modelos CAD o escaneos.
- Preprocesado en pipelines de percepcion robotica: clasificar objetos detectados en una escena antes de pasar a etapas de manipulacion o posicionamiento.
- Prototipado rapido en investigacion de vision 3D: punto de partida de ~1,5 M de parametros, con licencia MIT, para comparar arquitecturas o hacer fine-tuning en conjuntos propios de 40 clases.
- Anotacion asistida de datasets 3D: etiquetar previamente nubes de puntos y revisar manualmente solo los casos de baja confianza.
- Extraccion de caracteristicas para modelos downstream: congelar la red y entrenar un clasificador ligero (por ejemplo, una regresion logistica o un MLP) sobre los embeddings de 1024 dimensiones para tareas nuevas con menos datos.
- Filtrado de ruido y deteccion de formas basicas en escenas de interior: usar las categorias de ModelNet40 como taxonomia aproximada para seleccionar objetos candidatos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), tarea de clasificacion de nubes de puntos sobre ModelNet40:

| Metrica | Valor |
|---|---|
| OA (exactitud global) | 92,87 |
| mAcc (exactitud media por clase) | 89,83 |

No se han publicado en la informacion disponible resultados de otros benchmarks ni comparaciones punto a punto con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamano (aprox. 1,5 M de parametros). Con las cifras de la model card no es posible calcularla de forma exacta porque depende del numero de puntos de entrada; el ejemplo de uso emplea 8192 puntos por muestra. Con 8192 puntos y lotes pequenos el consumo cabe holgadamente en cualquier GPU con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU CUDA de gama media o baja (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es sobrada; en entornos de servidor, una A100 o H100 no aportaria ventaja por lo limitado del modelo. Tambien puede ejecutarse en CPU para prototipado.
- Cabe en GPU de consumo: si, con margen amplio, en cualquier GPU con >= 4 GB de VRAM.
- Opciones de despliegue: la ruta documentada es la libreria `torch-pointcloud` sobre PyTorch (`pip install torch-pointcloud`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `pointnet2.modelnet40.openpoints` | PointNet++ clasificacion | 1,5 M | No aplica | ModelNet40 OA 92,87 / mAcc 89,83 (autor, no verificado) | MIT | Hugging Face Hub |
| PointNet original (Qi et al., 2017) | Clasificacion de nubes de puntos | no disponible en la informacion | No aplica | no disponible en la informacion | no disponible en la informacion | Repositorios academicos |
| PointNeXt (guochengqian) | Clasificacion de nubes de puntos | no disponible en la informacion | No aplica | no disponible en la informacion | MIT | GitHub |
| Otras variantes de PointNet++ en ModelNet40 | Clasificacion de nubes de puntos | no disponible en la informacion | No aplica | no disponible en la informacion | no disponible en la informacion | Repositorios academicos |

Nota: los datos de los modelos comparables no estan recogidos en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad cuando estos datos aparecen en la model card.

## Limitaciones y advertencias

- Las metricas (OA 92,87, mAcc 89,83) estan marcadas como `verified: false` en el `model-index`; proceden del autor y no han sido verificadas de forma independiente.
- Conjunto de entrenamiento restringido: ModelNet40 son 40 categorias de formas mayoritariamente de objetos completos y aislados; el rendimiento en escenas reales, oclusiones, ruido de sensor o categorias fuera de esas 40 clases no esta documentado.
- Las metricas de la model card no especifican configuracion de evaluacion (numero de puntos, si se usan normales, aumento de datos), lo que dificulta la reproduccion exacta.
- No se documenta sesgo sobre distribuciones no vistas; al ser un modelo de vision 3D no hay sesgos linguisticos, pero el dominio de datos ModelNet40 limita la generalizacion a formas de otros dominios.
- Licencia MIT: permite uso comercial, modificacion y redistribucion, con la obligacion de conservar el aviso de copyright y la licencia. Conviene revisar tambien las licencias de los datos y del codigo de origen (PointNeXt, MIT).
- El modelo no genera texto, no tiene contexto conversacional ni soporte de idiomas: no debe encuadrarse en tareas de LLM.
- Para produccion, la libreria `torch-pointcloud` es un proyecto del autor Arthur Dujardin; hay que verificar la estabilidad de la API y fijar versiones antes de desplegar.
- En la informacion disponible no hay estimaciones de latencia, throughput ni cuantizacion, por lo que los requisitos de rendimiento deben medirse en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/pointnet2.modelnet40.openpoints
- Paper PointNet++: https://arxiv.org/abs/1706.02413
- Repositorio PointNeXt (origen de la conversion): https://github.com/guochengqian/PointNeXt
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- DOI de la libreria: https://doi.org/10.5281/zenodo.22159632
- Paper 3D ShapeNets (ModelNet40): referenciado en la model card (Wu et al., CVPR 2015)
