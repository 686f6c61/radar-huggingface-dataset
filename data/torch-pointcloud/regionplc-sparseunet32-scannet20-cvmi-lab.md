# torch-pointcloud/regionplc-sparseunet32.scannet20.cvmi-lab

## Resumen

regionplc-sparseunet32.scannet20.cvmi-lab es un modelo de segmentacion de nubes de puntos en modo open-vocabulary, desarrollado por el autor torch-pointcloud, que implementa la arquitectura RegionPLC (Regional Point-Language Contrastive Learning) descrita en el paper de Yang et al. (CVPR 2024). El modelo es un U-Net convolucional disperso (SparseUNet) de 32 caracteristicas cuyo espacio de embeddings de 512 dimensiones esta alineado con el espacio de texto de `openai/clip-vit-base-patch16`, lo que permite etiquetar puntos con vocabulario abierto sin un clasificador cerrado.

Con 30,2 millones de parametros, 6 canales de entrada (posicion, color y normal) y un peso de repositorio de 0,1 GB, es un modelo ligero disenado para escenas interiores 3D. Fue entrenado sobre ScanNet y evaluado sobre 17 clases (excluyendo suelo, pared y otros muebles), obteniendo un mIoU de 59,65, mAcc de 77,55 y OA de 78,36.

Su relevancia actual radica en que ofrece segmentacion 3D con vocabulario abierto en un unico checkpoint convertible, empaquetado para la libreria torch-pointcloud y con licencia Apache 2.0, lo que facilita su integracion en pipelines de robotica, AR/VR y analisis de escenas sin reentrenamiento por conjunto de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SparseUNet32 (U-Net convolucional disperso, RegionPLC) |
| Parametros totales | 30.196.160 (30,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision 3D, embeddings alineados con CLIP) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Otros datos tecnicos: canales de entrada 6 (posicion, color, normal), embedding de 512 dimensiones alineado con `openai/clip-vit-base-patch16`, caracteristicas internas 32, libreria `torch-pointcloud`, tamano del repositorio 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un SparseUNet de 32 caracteristicas que procesa nubes de puntos mediante convoluciones dispersas (implementadas con `spconv` y `pyg-lib`). La arquitectura RegionPLC proyecta las caracteristicas de cada region de la nube de puntos a un espacio de 512 dimensiones alineado con el espacio de texto de CLIP, de modo que la clasificacion se realiza por similitud coseno entre los embeddings de puntos y los embeddings de prompts textuales. El checkpoint se ha convertido desde el repositorio oficial CVMI-Lab/PLA (Apache-2.0).

El entrenamiento se realizo sobre ScanNet (anotaciones de 17 clases) mediante aprendizaje contrastivo region-punto-texto, sin que la informacion proporcionada detalle el numero de tokens, la composicion del dataset ni tecnicas de RLHF o DPO. La innovacion tecnica principal es la alineacion punto-lenguaje para segmentacion 3D open-vocabulary: en inferencia se calculan embeddings por punto y se asignan etiquetas eligiendo el prompt mas cercano de un vocabulario definido por el usuario.

## Capacidades

- Segmentacion de nubes de puntos 3D sobre 17 clases de ScanNet.
- Segmentacion open-vocabulary: etiquetado de puntos mediante similitud coseno con prompts de texto de CLIP, permitiendo vocabularios arbitrarios.
- Generacion de embeddings por punto de 512 dimensiones alineados con el espacio de texto de CLIP.
- Extraccion de caracteristicas mediante `forward_features` y `reset_classifier(num_classes=0)` para obtener vectores de 32 dimensiones.
- Entrada de 6 canales: posicion, color RGB y normal por punto.
- Requiere kernel GPU (solo CUDA) para la inferencia.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni vision de imagenes 2D.

## Casos de uso

- Segmentacion semantica de escenas interiores: el modelo particiona nubes de puntos de habitaciones en 17 clases de ScanNet, adecuado para procesos de reconstruccion 3D y catalogacion de escenas.
- Etiquetado open-vocabulary: definir un vocabulario arbitrario de prompts (por ejemplo "silla", "mesa", "pared") y asignar cada punto al prompt mas cercano por similitud coseno, sin reentrenar el modelo.
- Robotica movil y navegacion: segmentar superficies y objetos en el entorno del robot para planificacion de movimiento, aprovechando los 6 canales de entrada (incluye normales y color).
- Realidad aumentada y virtual: identificar objetos en escenas reconstruidas para ocultacion y anclaje de contenido digital.
- Analisis forense y arquitectonico de nubes de puntos: clasificacion automatica de objetos y estructuras en escaneos interiores.
- Extraccion de caracteristicas para recuperacion 3D: generar embeddings de 32 dimensiones por punto o de region para busqueda y agrupacion semantica en bases de datos de nubes de puntos.
- Transferencia y fine-tuning: servir como backbone preentrenado con `reset_classifier(num_classes=0)` para tareas aguas abajo de clasificacion o segmentacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card, no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| point-cloud-segmentation | ScanNet (17 classes) | mIoU | 59,65 |
| point-cloud-segmentation | ScanNet (17 classes) | mAcc | 77,55 |
| point-cloud-segmentation | ScanNet (17 classes) | OA | 78,36 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. La model card advierte de que las metricas se calculan sobre 17 clases, excluyendo pared, suelo y otros muebles, por lo que no son comparables con resultados de 20 clases.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 30,2 M de parametros y pesos en safetensors en un repositorio de 0,1 GB, la inferencia en precision completa ocupa aproximadamente 0,12 GB de pesos, aunque el consumo real depende de la libreria `spconv` y del tamano de la nube de puntos procesada.
- GPU recomendadas: no disponible; la model card indica que el modelo requiere kernel solo GPU (CUDA).
- Compatibilidad con GPU de consumo: no confirmada por el autor; dado el tamano del modelo, cabe esperar que quepa en GPU de consumo, pero requiere `spconv` y `pyg-lib` compilados para la version de PyTorch y CUDA correspondiente.
- Despliegue: la libreria `torch-pointcloud` con `tp.create_model(...)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El propio autor advierte que las metricas sobre 17 clases no son comparables con las de 20 clases, lo que refuerza la ausencia de una comparativa directa fiable.

| Modelo | Parametros | Contexto / vocabulario | Licencia | Fuente |
|---|---|---|---|---|
| regionplc-sparseunet32.scannet20.cvmi-lab | 30,2 M | ScanNet 17 clases, open-vocabulary | apache-2.0 | Hugging Face / torch-pointcloud |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas declaradas (mIoU 59,65, mAcc 77,55, OA 78,36) no estan verificadas en el model-index.
- Evaluado sobre 17 clases de ScanNet, excluyendo pared, suelo y otros muebles; no es comparable con resultados de 20 clases.
- Entrenado exclusivamente con datos de interiores (ScanNet); el rendimiento en escenas exteriores o dominios distintos no esta documentado.
- La cuantizacion y el despliegue en CPU no estan soportados ni documentados; requiere kernel CUDA, `spconv` y `pyg-lib` compilados para la version exacta de PyTorch y CUDA.
- Dependencia de un encoder de texto externo (`openai/clip-vit-base-patch16`) y de la plantilla de prompt para la clasificacion open-vocabulary; los resultados dependen del vocabulario y de la redaccion de los prompts.
- Sesgos y riesgo de alucinacion: no documentados en la informacion disponible.
- Licencia Apache 2.0: se permite uso comercial, pero se recomienda revisar las condiciones de las dependencias (`spconv`, `pyg-lib`, CLIP de OpenAI) y del dataset ScanNet.
- Repositorio con 75 descargas y 0 likes; la documentacion disponible es limitada y no incluye notas de versionado del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/regionplc-sparseunet32.scannet20.cvmi-lab
- Paper RegionPLC (arXiv): https://arxiv.org/abs/2304.00962
- Repositorio original CVMI-Lab/PLA: https://github.com/CVMI-Lab/PLA
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
