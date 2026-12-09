# torch-pointcloud/regionplc-sparseunet32.scannet20.cvmi-lab

## Resumen

RegionPLC es un modelo de segmentacion de nubes de puntos en 3D con capacidad de vocabulario abierto (open-vocabulary), desarrollado originalmente por el grupo CVMI-Lab y empaquetado aqui para la libreria `torch-pointcloud` de Arthur Dujardin. El checkpoint concreto `regionplc-sparseunet32.scannet20.cvmi-lab` ha sido entrenado sobre el dataset ScanNet con 20 clases semanticas y consta de 30,2 millones de parametros.

La propuesta tecnica del modelo consiste en un U-Net con convoluciones dispersas (sparse convolutions) de 32 canales de caracteristicas, cuyo espacio de embedding de 512 dimensiones esta alineado con el espacio de texto del modelo CLIP (`openai/clip-vit-base-patch16`) mediante aprendizaje contrastivo region-texto. Esto permite asignar etiquetas a cada punto de una escena 3D no solo entre las clases vistas durante el entrenamiento, sino frente a un vocabulario arbitrario definido por prompts de texto en lenguaje natural.

Es relevante para desarrolladores e investigadores que trabajan en percepcion 3D, robotica de interiores y reconstruccion de escenas, porque ofrece un pipeline reproducible y ligero (repo de 0,1 GB) para segmentacion semantica de nubes de puntos, con pesos en formato safetensors y una licencia permisiva Apache-2.0. No es un modelo de lenguaje: es un modelo puramente de vision 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse convolutional U-Net (SparseUNet32) con alineacion contrastiva a CLIP |
| Parametros totales | 30.196.160 (30,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa nubes de puntos de tamano variable) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (modelo de vision 3D; los prompts de texto dependen de CLIP, que soporta principalmente ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card: 6 canales de entrada, embedding de 512 dimensiones, 32 canales de caracteristicas, alineado con `openai/clip-vit-base-patch16`.

## Arquitectura y entrenamiento

El modelo es un U-Net con convoluciones dispersas (sparse convolutional U-Net) que opera sobre nubes de puntos organizadas en rejillas dispersas. Recibe puntos con posicion (3 canales) y color (3 canales), es decir, 6 canales de entrada, y produce un embedding de 512 dimensiones por punto que queda alineado con el espacio de texto de CLIP ViT-B/16. El checkpoint se ha entrenado sobre ScanNet con 20 clases semanticas de interiores.

La innovacion principal, descrita en el paper RegionPLC (Yang et al., CVPR 2024), es el aprendizaje contrastivo region-texto: en lugar de alinear la nube de puntos completa con una unica descripcion textual, se alinean regiones locales de la escena con captions regionales, lo que permite una segmentacion open-vocabulary mas fina. El modelo se ha convertido desde el repositorio original `CVMI-Lab/PLA` (Apache-2.0) al formato de la libreria `torch-pointcloud`. No se detalla en la informacion disponible el numero exacto de tokens/puntos de entrenamiento ni si se aplicaron fases de RLHF o DPO (no aplica en un modelo de vision).

## Capacidades

- Segmentacion semantica de nubes de puntos 3D en interiores (clases de ScanNet-20: sillas, mesas, paredes, suelo, etc.).
- Segmentacion open-vocabulary: asignacion de etiquetas a cada punto mediante similitud coseno frente a embeddings de prompts de texto arbitrarios generados por CLIP.
- Extraccion de caracteristicas por punto mediante `forward_features`, que devuelve 32 canales de caracteristicas.
- Procesamiento de nubes de puntos de tamano variable mediante rejillas dispersas (`pos_grid` y `batch`).
- Integracion con el ecosistema PyTorch y la libreria `torch-pointcloud`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: no es un modelo de lenguaje.
- Capacidades multilingues: no disponibles; los prompts de texto dependen de CLIP, orientado a ingles.

## Casos de uso

- Segmentacion semantica de escenas de interior para robotica movil: el modelo etiqueta cada punto de una nube capturada por LiDAR o RGB-D, permitiendo a un robot identificar suelo, paredes, muebles y obstaculos con 30,2 M de parametros y baja huella de memoria.
- Reconstruccion y modelado BIM: a partir de escaneos de edificios, el modelo clasifica elementos estructurales y mobiliario para generar planos o modelos semanticos automaticamente.
- Anotacion asistida de datasets 3D: el caracter open-vocabulary permite preetiquetar nuevas clases definidas por texto sin reentrenar, acelerando el etiquetado manual de grandes nubes de puntos.
- Realidad aumentada y virtual: segmentacion en tiempo de ejecucion de escenas capturadas por dispositivos moviles para insertar objetos virtuales sobre superficies correctas (mesas, suelo, paredes).
- Busqueda semantica en escenas 3D: usando embeddings de CLIP, se pueden localizar objetos descritos en lenguaje natural dentro de una reconstruccion 3D, util en inventarios de espacios o inspeccion de instalaciones.
- Investigacion en open-vocabulary 3D: punto de partida reproducible (pesos safetensors, licencia Apache-2.0) para comparar tecnicas de alineacion region-texto y evaluar mIoU sobre ScanNet-20.
- Preprocesado en pipelines de vision por computador: extraccion de caracteristicas por punto (32 canales) como entrada para tareas posteriores de deteccion o agrupacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| ScanNet (20 clases) | Segmentacion de nubes de puntos | mIoU | 59,65 |
| ScanNet (20 clases) | Segmentacion de nubes de puntos | mAcc | 77,55 |
| ScanNet (20 clases) | Segmentacion de nubes de puntos | OA | 78,36 |

No se han publicado en la informacion disponible resultados comparativos adicionales (latencia, throughput) ni evaluaciones en otros datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 30,2 M de parametros en fp32 los pesos ocupan aproximadamente 120 MB, mas las activaciones de la rejilla dispersa (dependientes del numero de puntos).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA compatible con `spconv`; una RTX 3090, RTX 4090, A100 o H100 son mas que suficientes. El modelo esta pensado para ejecutarse en GPU (kernels GPU-only segun la model card).
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo RTX 3060 en adelante), siempre que se compile `spconv` para la version de CUDA y PyTorch correspondiente.
- Opciones de despliegue: la libreria `torch-pointcloud` con `spconv` y `transformers` (para el codificador de texto CLIP). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de vision 3D.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros modelos comparables sobre el mismo checkpoint. Como referencia cualitativa de la categoria (segmentacion 3D open-vocabulary):

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| regionplc-sparseunet32.scannet20 (este) | 30,2 M | Nube de puntos variable, 6 canales | Apache-2.0 | Hugging Face (torch-pointcloud) |
| Otros modelos open-vocabulary 3D (PLA, OpenScene, etc.) | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible comparativas numericas con alternativas.

## Limitaciones y advertencias

- Modelo especializado en segmentacion de nubes de puntos 3D; no genera texto ni razona en lenguaje natural.
- Entrenado sobre ScanNet-20 (escenas de interior); su rendimiento fuera de ese dominio (exteriores, industria, objetos aislados) no esta documentado y probablemente degrade.
- Los prompts de texto dependen de CLIP ViT-B/16, orientado a ingles; el uso en castellano u otros idiomas puede reducir la calidad de la alineacion.
- Riesgo de confusion entre clases visualmente similares y de errores en regiones con oclusion o ruido en la nube de puntos.
- Los resultados de benchmarks (mIoU 59,65, mAcc 77,55, OA 78,36) estan declarados por el autor y marcados como no verificados.
- Requiere compilar `spconv` contra la version exacta de PyTorch y CUDA; la incompatibilidad de versiones es un problema frecuente en produccion.
- Ejecucion GPU-only segun la model card; no se garantiza funcionamiento en CPU.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias del modelo CLIP asociado y del dataset ScanNet para usos derivados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/regionplc-sparseunet32.scannet20.cvmi-lab
- Paper RegionPLC (arXiv): https://arxiv.org/abs/2304.00962
- Repositorio original CVMI-Lab/PLA: https://github.com/CVMI-Lab/PLA
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion: https://pytorch-pointcloud.org/latest/installation/
- Dataset ScanNet: https://github.com/ScanNet/ScanNet
