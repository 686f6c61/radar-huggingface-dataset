# torch-pointcloud/regionplc-sparseunet16.scannet20.cvmi-lab

## Resumen

regionplc-sparseunet16.scannet20.cvmi-lab es un checkpoint de segmentacion de nubes de puntos en 3D con capacidad open-vocabulary, desarrollado por el grupo CVMI-Lab y empaquetado para la libreria torch-pointcloud. Implementa la arquitectura RegionPLC (Regional Point-Language Contrastive Learning), un U-Net convolucional disperso (sparse convolutional U-Net) con 16 canales de caracteristicas y 7,6 millones de parametros, cuyo espacio de embeddings de 512 dimensiones esta alineado con el espacio de texto de CLIP (openai/clip-vit-base-patch16). El modelo resuelve la segmentacion semantica de escenas 3D etiquetando cada punto con la clase cuyo prompt textual presenta mayor similitud coseno.

El checkpoint se ha entrenado sobre ScanNet con 20 clases, el subconjunto estandar de segmentacion semantica de interiores, y declara un mIoU de 57,03, una mAcc de 75,66 y una OA de 76,26. Frente a los segmentadores cerrados tradicionales, la alineacion con CLIP permite sustituir el vocabulario de etiquetas sin reentrenar: basta con proporcionar nuevos prompts de texto para obtener nuevas categorias, lo que resulta relevante para aplicaciones de robotica y realidad aumentada donde el conjunto de objetos no se conoce de antemano.

La relevancia actual del modelo reside en su caracter abierto y su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales, y en su integracion en el ecosistema torch-pointcloud, que ofrece una API de creacion de modelo y extraccion de caracteristicas. Su tamano reducido (7,6 M de parametros) lo hace adecuado para despliegue en entornos con recursos limitados, aunque requiere kernels GPU especificos (spconv) y no dispone de pipeline declarado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse convolutional U-Net (RegionPLC), 16 canales de caracteristicas, embeddings de 512 dimensiones alineados con CLIP |
| Parametros totales | 7.585.840 (7,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa nubes de puntos, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (el vocabulario depende de los prompts de texto de CLIP; el modelo base CLIP es multilingue limitado al ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (posicion xyz + color RGB) |
| Dataset de entrenamiento | ScanNet (20 clases) |
| Libreria | torch-pointcloud (requiere spconv y transformers) |
| Dimension del embedding | 512, alineado con openai/clip-vit-base-patch16 |

## Arquitectura y entrenamiento

El modelo es un U-Net convolucional disperso (sparse U-Net) con 16 canales de caracteristicas y 7,6 millones de parametros que procesa nubes de puntos con 6 canales de entrada (coordenadas xyz y color RGB). La innovacion central de RegionPLC es el aprendizaje contrastivo region-punto-texto: el modelo se entrena para alinear embeddings de regiones 3D con descripciones textuales a nivel de region, de modo que el espacio latente de 512 dimensiones queda alineado con el espacio de texto de CLIP (openai/clip-vit-base-patch16). Esto permite clasificar puntos comparando su embedding con los embeddings de texto de prompts arbitrarios mediante similitud coseno.

El checkpoint se ha entrenado sobre ScanNet con 20 clases y se ha convertido desde el repositorio CVMI-Lab/PLA (Apache-2.0), que corresponde a la implementacion oficial del paper RegionPLC presentado en CVPR 2024. No se dispone en la informacion proporcionada del numero de tokens, la composicion exacta del dataset ni los detalles del regimen de entrenamiento (si hubo RLHF/DPO, que no aplica a un modelo de vision 3D). La model card no documenta innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Segmentacion semantica de nubes de puntos 3D con vocabulario abierto: etiqueta cada punto con la clase cuyo prompt textual presenta mayor similitud coseno en el espacio CLIP.
- Segmentacion open-vocabulary: permite definir categorias nuevas mediante prompts de texto sin reentrenar el modelo.
- Extraccion de caracteristicas: el metodo forward_features devuelve un tensor de 16 canales por punto, utilizable como backbone para tareas posteriores.
- Procesamiento de nubes de puntos con color: acepta 6 canales de entrada (xyz + RGB).
- Alineacion multimodal punto-texto: los embeddings de 512 dimensiones son comparables directamente con embeddings de texto de CLIP.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles de forma nativa; dependen del modelo de texto CLIP utilizado para generar los prompts.
- Capacidad especial: segmentacion 3D abierta y extraccion de features para pipelines de vision 3D.

## Casos de uso

- Segmentacion semantica de escenas de interior para robotica movil: el modelo etiqueta cada punto de una nube de puntos capturada por LiDAR o RGB-D con categorias como silla, mesa o pared, lo que permite a un robot construir mapas semanticos del entorno y planificar la navegacion evitando obstaculos.
- Realidad aumentada y reconstruccion 3D: dado un escaneo de una habitacion, el modelo segmenta los objetos y permite anclar contenido virtual sobre superficies identificadas (mesas, paredes, suelos) con conocimiento semantico.
- Inventario y analisis de espacios interiores: procesar escaneos de oficinas o viviendas para contar y localizar muebles y elementos estructurales, aprovechando la capacidad open-vocabulary para adaptar el vocabulario a cada cliente sin reentrenar.
- Preprocesado para pipelines de vision 3D: usar forward_features para extraer descriptores de 16 canales por punto que alimenten tareas posteriores como deteccion, reconstruccion o clasificacion de escenas.
- Prototipado rapido de vocabularios personalizados: en investigacion, cambiar los prompts de texto para evaluar como responde el modelo a categorias no vistas durante el entrenamiento, sin necesidad de reentrenar.
- Despliegue en entornos con recursos limitados: con 7,6 M de parametros y pesos safetensors, el modelo cabe en GPUs de consumo y puede integrarse en estaciones de trabajo con una sola GPU para procesamiento por lotes de escaneos.
- Sistemas de accesibilidad y asistencia: segmentar escenas 3D capturadas por dispositivos portatiles para describir el entorno a personas con discapacidad visual, usando el vocabulario abierto para adaptar las descripciones.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados):

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| ScanNet (20 clases) | Segmentacion de nubes de puntos | mIoU | 57,03 |
| ScanNet (20 clases) | Segmentacion de nubes de puntos | mAcc | 75,66 |
| ScanNet (20 clases) | Segmentacion de nubes de puntos | OA | 76,26 |

No se han publicado en la informacion disponible resultados comparativos adicionales (por ejemplo, frente a otros metodos de segmentacion 3D) ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 7,6 M de parametros (unos 30 MB en fp32) el modelo es muy ligero, y el consumo dominante proviene del codificador de texto CLIP (openai/clip-vit-base-patch16, aproximadamente 150 M de parametros) y de los kernels spconv.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y kernels spconv compatibles; el modelo es GPU-only segun la model card. Una RTX 3090, RTX 4090, A100 o H100 son suficientes, y probablemente tambien GPUs de gama media con suficiente memoria.
- Cabe en GPU de consumo: si, dado el reducido numero de parametros; la restriccion practica es la compilacion de spconv contra la version de torch y CUDA instalada.
- Opciones de despliegue: la libreria torch-pointcloud (API create_model) junto con spconv y transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision 3D.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otros segmentadores 3D open-vocabulary como PLA, OpenScene o ScanNet200). La siguiente tabla recoge unicamente los atributos conocidos de este checkpoint; el resto de celdas queda como no disponible.

| Modelo | Parametros | Contexto / entrada | mIoU ScanNet 20 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| regionplc-sparseunet16.scannet20.cvmi-lab | 7,6 M | Nube de puntos 3D (xyz + RGB) | 57,03 | Apache-2.0 | Hugging Face (torch-pointcloud) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a ScanNet (escenas de interior con 20 clases), por lo que el modelo puede degradarse en entornos exteriores, objetos no representados o dominios visuales distintos.
- Riesgo de alucinacion: al ser open-vocabulary, la asignacion de etiquetas depende de los prompts de texto; vocabularios ambiguos o mal formulados pueden producir etiquetados incorrectos con alta confianza.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; el soporte multilingue depende del codificador CLIP utilizado, que esta principalmente entrenado en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el codificador de texto CLIP subyacente tiene su propia licencia que debe verificarse por separado.
- Dependencias de compilacion: requiere spconv y transformers compilados contra la version concreta de torch y CUDA, lo que complica el despliegue reproducible.
- Solo GPU: la model card indica que los kernels son GPU-only; no se contempla inferencia en CPU.
- Sin pipeline declarado en Hugging Face y con cero descargas y likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/regionplc-sparseunet16.scannet20.cvmi-lab
- Paper RegionPLC (CVPR 2024): https://arxiv.org/abs/2304.00962
- Repositorio original CVMI-Lab/PLA: https://github.com/CVMI-Lab/PLA
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guia de instalacion de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- Dataset ScanNet: https://www.scan-net.org/
