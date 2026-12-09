# torch-pointcloud/regionplc-sparseunet16-openscene.scannet20.cvmi-lab

## Resumen

RegionPLC es un modelo de segmentación de nubes de puntos en 3D con capacidad de vocabulario abierto (open-vocabulary), desarrollado por el grupo CVMI-Lab y empaquetado para su distribución por el proyecto torch-pointcloud. Su objetivo es asignar una etiqueta semántica a cada punto de una escena 3D sin depender de un conjunto cerrado de clases predefinidas: en lugar de ello, alinea las representaciones de las regiones 3D con el espacio de texto de CLIP, de modo que la clase de cada punto se decide por similitud con un prompt de texto arbitrario.

El checkpoint concreto que nos ocupa es un SparseUNet16 entrenado sobre ScanNet con 20 clases, con 7,58 millones de parámetros y una dimensión de embedding de 512 alineada con `openai/clip-vit-base-patch32`. La arquitectura es una U-Net de convoluciones dispersas (sparse convolutions) que procesa nubes de puntos con 6 canales de entrada (coordenadas y color), lo que la hace especialmente adecuada para escenas de interior capturadas con sensores RGB-D.

Su relevancia radica en que combina un modelo muy ligero (7,6 M de parámetros) con la flexibilidad del aprendizaje contrastivo punto-texto, permitiendo reutilizar la misma red para vocabularios personalizados sin reentrenamiento. Es un modelo de investigación orientado a visión 3D, no un modelo de lenguaje, y su pipeline en Hugging Face no está declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SparseUNet16 (U-Net de convoluciones dispersas) con alineación contrastiva a CLIP |
| Parametros totales | 7.583.792 (7,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa nubes de puntos, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje de forma generativa; usa prompts de texto via CLIP) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (posición + color) |
| Dimension de embedding | 512 (alineada con openai/clip-vit-base-patch32) |
| Canales de caracteristicas | 16 |
| Dataset de entrenamiento | ScanNet (20 clases) |
| Libreria | torch-pointcloud |

## Arquitectura y entrenamiento

El modelo sigue el diseño RegionPLC, presentado en el paper *RegionPLC: Regional Point-Language Contrastive Learning for Open-World 3D Scene Understanding* (CVPR 2024). La columna vertebral es una SparseUNet16, una U-Net compuesta por convoluciones dispersas que operan directamente sobre la estructura de vóxeles de la nube de puntos, lo que evita el coste de densificar el espacio 3D. La red recibe 6 canales por punto (coordenadas espaciales y color) y produce un embedding de 512 dimensiones por punto, alineado con el espacio latente del codificador de texto de CLIP (`openai/clip-vit-base-patch32`).

El entrenamiento se basa en aprendizaje contrastivo región-texto: las regiones 3D se emparejan con descripciones textuales (region captions) y se optimiza la similitud entre ambos espacios, lo que permite clasificar puntos por comparación con prompts de texto en lugar de con una cabeza de clasificación fija. El checkpoint se ha convertido desde el repositorio original CVMI-Lab/PLA (licencia Apache 2.0) al formato de la librería torch-pointcloud. No se detallan en la información disponible el número de tokens, la composición exacta del dataset más allá de ScanNet ni si se aplicaron etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Segmentación semántica de nubes de puntos 3D con vocabulario abierto: cada punto se etiqueta por similitud coseno con prompts de texto de una clase arbitraria.
- Extracción de características por punto mediante `forward_features`, con 16 canales de salida.
- Alineación multimodal punto-texto: los embeddings 3D son compatibles con el espacio de CLIP, lo que permite definir vocabularios personalizados en tiempo de inferencia.
- Procesamiento de escenas de interior con información de color (6 canales de entrada).
- Uso de convoluciones dispersas (requiere `spconv`) para eficiencia sobre estructuras de vóxeles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo puramente perceptivo de visión 3D.
- Capacidades multilingües: no disponibles como tales; los prompts de texto dependen del codificador CLIP, cuyo comportamiento multilingüe no se declara.

## Casos de uso

- Segmentación semántica de escenas de interior: dado un escaneo RGB-D de una habitación, el modelo etiqueta cada punto como silla, mesa, pared, etc., usando un vocabulario de prompts definido por el usuario. Es adecuado por su entrenamiento específico sobre ScanNet.
- Construcción de mapas semánticos para robótica móvil: integrado en un pipeline de percepción, permite que un robot doméstico identifique superficies y objetos navegables en tiempo real gracias a sus 7,6 M de parámetros.
- Anotación asistida de datasets 3D: el modelo puede preetiquetar nubes de puntos para revisión humana, reduciendo el coste de anotación en proyectos de visión 3D.
- Prototipado de vocabularios abiertos: al no requerir reentrenamiento, permite experimentar con nuevas categorías (por ejemplo, "monitor", "teclado") simplemente cambiando los prompts de texto y midiendo la similitud con CLIP.
- Realidad aumentada y gemelos digitales: segmentación de escenas capturadas para insertar objetos virtuales con oclusión coherente respecto a la geometría real.
- Investigación en aprendizaje punto-texto: sirve como baseline reproducible (Apache 2.0) para comparar métodos de alineación contrastiva 3D-texto sobre ScanNet.
- Extracción de características para tareas posteriores: el método `forward_features` permite obtener descriptores por punto de 16 canales para clasificación, detección o clustering aguas abajo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`) sobre ScanNet con 20 clases:

| Metrica | Valor |
|---|---|
| mIoU | 60,37 |
| mAcc | 74,67 |
| OA | 79,93 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 7,6 M de parámetros el modelo es muy ligero, pero el consumo real depende del número de puntos y de la resolución de vóxeles de la escena.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA suficiente para `spconv`; el modelo exige kernels solo para GPU (`model.cuda()`), por lo que no se ejecuta en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, 4060 o superiores, dado el reducido tamaño del modelo; la memoria vendrá dominada por la nube de puntos y las estructuras dispersas, no por los pesos.
- Opciones de despliegue: librería `torch-pointcloud` con `spconv` y `transformers` (para el codificador CLIP); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegionPLC SparseUNet16 (este) | 7,6 M | Nube de puntos, 6 canales | ScanNet (20 clases) | Apache 2.0 | Hugging Face (torch-pointcloud) |
| RegionPLC original (CVMI-Lab/PLA) | no disponible | Nube de puntos | ScanNet | Apache 2.0 | GitHub |
| Alternativas de segmentación 3D open-vocabulary | no disponible | Nube de puntos | ScanNet | no disponible | no disponible |

No se dispone en la información proporcionada de resultados de benchmarks de modelos alternativos para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigación: los resultados de benchmarks están declarados por el autor y no verificados (`verified: false`).
- Entrenado únicamente sobre ScanNet (escenas de interior, 20 clases); el rendimiento fuera de ese dominio (exteriores, objetos industriales) no está garantizado.
- Requiere `spconv` compilado contra la versión concreta de PyTorch y CUDA, lo que complica el despliegue y la reproducibilidad.
- Solo se ejecuta en GPU; no hay soporte CPU documentado.
- El etiquetado depende del codificador de texto CLIP: prompts mal formulados o vocabularios alejados del dominio de CLIP pueden degradar la precisión.
- Riesgo de confusión entre clases geométricamente similares y de errores en regiones con oclusión o ruido de sensor.
- No es un modelo generativo: no produce texto, no razona y no admite tool calling; no debe presentarse como un LLM.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de las dependencias (`spconv`, CLIP, torch-pointcloud) antes de producción.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de las métricas de ScanNet.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/regionplc-sparseunet16-openscene.scannet20.cvmi-lab
- Paper RegionPLC (arXiv): https://arxiv.org/abs/2304.00962
- Repositorio original CVMI-Lab/PLA: https://github.com/CVMI-Lab/PLA
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- Dataset ScanNet: https://github.com/ScanNet/ScanNet
