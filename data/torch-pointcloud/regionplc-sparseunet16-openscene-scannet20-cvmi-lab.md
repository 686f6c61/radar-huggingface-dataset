# torch-pointcloud/regionplc-sparseunet16-openscene.scannet20.cvmi-lab

## Resumen

RegionPLC (SparseUNet16) es un modelo de segmentacion de nubes de puntos en 3D con vocabulario abierto, publicado en el Hub bajo el identificador `torch-pointcloud/regionplc-sparseunet16-openscene.scannet20.cvmi-lab`. Lo desarrolla el grupo CVMI-Lab y lo distribuye el proyecto PyTorch PointCloud; implementa el metodo RegionPLC, presentado en CVPR 2024, que alinea las caracteristicas regionales de una nube de puntos con el espacio de texto de CLIP mediante aprendizaje contrastivo punto-lenguaje.

El modelo resuelve la segmentacion semantica de escenas interiores sin depender de un conjunto cerrado de clases: produce embeddings de 512 dimensiones por punto, alineados con `openai/clip-vit-base-patch32`, de modo que cualquier etiqueta textual puede asignarse por similitud coseno. Esta version concreta se ha entrenado sobre ScanNet (17 clases) y cuenta con 7,58 millones de parametros.

Es relevante porque permite reutilizar el mismo backbone para vocabularios personalizados sin reentrenar, algo practico en robotica, escaneado de interiores y analisis de escenas 3D, donde las categorias de interes cambian por proyecto. El checkpoint se ha convertido desde el repositorio original CVMI-Lab/PLA y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net convolucional dispersa (SparseUNet16) con alineamiento contrastivo region-texto |
| Parametros totales | 7.583.792 (7,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de 8192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo multimodal 3D-texto; el espacio textual depende de CLIP ViT-B/32) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria `torch-pointcloud`) |
| Canales de entrada | 6 (posicion xyz, color RGB, normales) |
| Dimension del embedding | 512, alineado con `openai/clip-vit-base-patch32` |
| Caracteristicas internas | 16 |
| Dataset de entrenamiento | ScanNet (17 clases) |
| Descargas / likes en el Hub | 75 / 0 |
| Tamano del repositorio | 0,0 GB (redondeado en metadatos) |

## Arquitectura y entrenamiento

El backbone es una U-Net de convoluciones dispersas con 16 canales de caracteristica y 6 canales de entrada (posicion, color y normal por punto). Sobre esa red se aplica el esquema RegionPLC: las caracteristicas de region se proyectan a un embedding de 512 dimensiones que se alinea con el espacio de texto de CLIP ViT-B/32 mediante aprendizaje contrastivo a partir de descripciones regionales generadas para cada region de la nube de puntos. En inferencia, la segmentacion abierta se resuelve comparando el embedding de cada punto con los embeddings de texto de un vocabulario arbitrario y tomando el argmax de la similitud coseno.

No se dispone de datos sobre el numero de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO (no aplica a un modelo de vision). El checkpoint procede de la conversion del modelo original de CVMI-Lab/PLA y esta entrenado exclusivamente sobre ScanNet con 17 clases, excluyendo pared, suelo y otros muebles; segun advierte la propia model card, las metricas resultantes no son comparables con las de configuraciones de 20 clases. La inferencia requiere kernels GPU (spconv y pyg-lib compilados para la version de torch y CUDA del entorno).

## Capacidades

- Segmentacion semantica de nubes de puntos 3D con vocabulario abierto: asigna a cada punto la etiqueta textual mas cercana en el espacio de CLIP.
- Extraccion de caracteristicas por punto mediante `forward_features` o con `reset_classifier(num_classes=0)`, que devuelve vectores de 16 dimensiones.
- Generacion de embeddings de 512 dimensiones alineados con `openai/clip-vit-base-patch32`, lo que permite construir clasificadores lineales o busquedas por similitud sobre ellos.
- Definicion dinamica del vocabulario en tiempo de inferencia: basta con cambiar la lista de prompts de texto, sin reentrenar el backbone.
- Procesamiento de nubes de puntos con atributos de posicion, color y normal (6 canales de entrada).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo puramente de vision 3D.
- No dispone de modo de pensamiento, audio ni capacidades generativas.

## Casos de uso

- Segmentacion de escenas interiores en escaneos: el modelo etiqueta cada punto de una reconstruccion de ScanNet o de un escaneo propio con un vocabulario de mobiliario definido por el usuario, aprovechando que el embedding esta alineado con CLIP y no exige reentrenamiento.
- Robotica de interiores con categorias personalizadas: un robot puede reclasificar objetos de una escena cambiando solo la lista de prompts (por ejemplo, "chair", "table", "wall"), lo que simplifica la adaptacion a nuevos entornos.
- Etiquetado asistido para anotacion: los embeddings de 16 o 512 dimensiones sirven como preetiquetas para acelerar el etiquetado manual de nubes de puntos en pipelines de datos.
- Busqueda semantica en catalogos 3D: calculando embeddings por region y comparandolos con consultas de texto en el espacio de CLIP se pueden recuperar objetos o zonas de un escaneo mediante descripciones en lenguaje natural.
- Analisis de escenas para realidad aumentada: la segmentacion por punto permite delimitar superficies y objetos sobre los que superponer contenido, con la ventaja de que el vocabulario se ajusta al caso de uso.
- Control de calidad en capturas 3D: detectar regiones que no encajan con ninguna etiqueta del vocabulario, usando la similitud coseno maxima como medida de confianza.
- Prototipado de investigacion en vision 3D: el checkpoint es un punto de partida ligero (7,6 M de parametros) para experimentos de segmentacion abierta y aprendizaje punto-lenguaje.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index del Hub, sobre ScanNet con 17 clases (sin pared, suelo y otros muebles):

| Conjunto de datos | Metrica | Valor | Verificado |
|---|---|---|---|
| ScanNet (17 clases) | mIoU | 60,37 | No |
| ScanNet (17 clases) | mAcc | 74,67 | No |
| ScanNet (17 clases) | OA | 79,93 | No |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos comparables. La model card advierte de que estas cifras corresponden a una evaluacion de 17 clases y no son comparables con las de configuraciones de 20 clases.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 7,6 M de parametros, los pesos en precision completa ocupan del orden de decenas de MB, pero el consumo real depende del numero de puntos procesados y de las estructuras dispersas de spconv.
- GPU recomendadas: no disponible. El ejemplo de la model card ejecuta el modelo en CUDA (`model.cuda().eval()`), ya que requiere kernels GPU.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; al necesitar spconv y pyg-lib compilados, la viabilidad depende de la version de CUDA y de la tarjeta.
- Opciones de despliegue: la libreria `torch-pointcloud` (con `transformers` para el codificador de texto CLIP). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, otras variantes de RegionPLC o metodos de segmentacion abierta sobre ScanNet) con los que contrastar parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | mIoU ScanNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regionplc-sparseunet16-openscene.scannet20.cvmi-lab | 7,6 M | no aplica | 60,37 (17 clases) | Apache-2.0 | Hub de Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas publicadas (mIoU 60,37) corresponden a una evaluacion de 17 clases sin pared, suelo y otros muebles; no deben compararse con resultados de configuraciones de 20 clases.
- El modelo esta entrenado solo sobre ScanNet; el rendimiento fuera del dominio de escenas interiores de ese dataset no esta documentado.
- La calidad de la segmentacion abierta depende del vocabulario de prompts y de la calidad del codificador de texto CLIP ViT-B/32 empleado; prompts mal formulados degradan la asignacion.
- Riesgo de asignacion erronea: al usar argmax sobre similitudes coseno, todos los puntos reciben una etiqueta aunque ningun prompt sea adecuado.
- Requiere GPU y dependencias nativas (spconv, pyg-lib) que deben compilarse para la version exacta de torch y CUDA, lo que complica el despliegue en entornos heterogeneos.
- La licencia Apache-2.0 permite uso comercial del modelo, pero el codificador de texto CLIP y las dependencias externas tienen sus propias condiciones que deben revisarse.
- Los resultados del model-index estan marcados como no verificados.
- El numero de descargas (75) y de likes (0) indica un uso muy limitado, por lo que el soporte y la validacion de la comunidad son escasos.
- No dispone de funcionalidades de generacion de texto, tool calling ni agentes; cualquier flujo conversacional debe construirse sobre otro modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/regionplc-sparseunet16-openscene.scannet20.cvmi-lab
- Articulo RegionPLC (arXiv:2304.00962): https://arxiv.org/abs/2304.00962
- Repositorio original CVMI-Lab/PLA: https://github.com/CVMI-Lab/PLA
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion de PyTorch PointCloud: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
- Dataset ScanNet: no disponible en la informacion proporcionada
- Codificador de texto CLIP ViT-B/32: modelo `openai/clip-vit-base-patch32` (enlace no disponible en la informacion proporcionada)
