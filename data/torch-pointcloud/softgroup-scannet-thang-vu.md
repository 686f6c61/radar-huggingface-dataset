# torch-pointcloud/softgroup.scannet.thang-vu

## Resumen

SoftGroup es un modelo de segmentación de instancias en nubes de puntos 3D desarrollado originalmente por Thang Vu, Kookhoi Kim, Tung M. Luu, Xuan Thanh Nguyen y Chang D. Yoo (KAIST), y publicado en CVPR 2022. Este checkpoint concreto, `softgroup.scannet.thang-vu`, es una conversión del repositorio oficial de los autores al formato de la librería `torch-pointcloud`, mantenida por Arthur Dujardin, empaquetada en safetensors y publicada en Hugging Face por el espacio `torch-pointcloud`.

El modelo resuelve la tarea de segmentación de instancias sobre nubes de puntos: dado un conjunto de puntos 3D con coordenadas y color, predice qué puntos pertenecen a cada objeto individual y a qué clase pertenecen. Está entrenado sobre el dataset ScanNet (interiores de escenas reales) con 18 clases semánticas y un total de 30,8 millones de parámetros, lo que lo sitúa como un modelo ligero y desplegable en GPUs de consumo.

Su relevancia actual radica en que la segmentación de instancias 3D es un componente clave en robótica, realidad aumentada y digitalización de interiores, y SoftGroup sigue siendo una referencia de la familia de métodos de agrupación semántica suave con refinamiento de propuestas de arriba hacia abajo. El checkpoint está pensado para inferencia en PyTorch con kernels CUDA específicos (spconv), no para generación de texto ni tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SoftGroup (red de segmentación de instancias 3D sobre backbone de nube de puntos, agrupación semántica suave y refinamiento de propuestas) |
| Parametros totales | 30.858.096 (30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre nubes de puntos, no secuencial); entrada típica de 8.192 puntos por muestra según el ejemplo de la model card |
| Tipos de cuantizacion | no disponible (checkpoint en safetensors de precisión completa; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de visión 3D, no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Canales de entrada | 6 (coordenadas XYZ + color RGB) |
| Clases | 18 |
| Dimension de features | 32 |
| Dataset de entrenamiento | ScanNet |
| Libreria | torch-pointcloud (requiere spconv y pyg-lib) |

## Arquitectura y entrenamiento

SoftGroup sigue un esquema de segmentación de instancias en dos etapas. Primero aplica una agrupación semántica suave ("soft semantic grouping") que permite que cada punto contribuya a varias propuestas de instancia en lugar de asignarse de forma rígida a una sola, mitigando los errores de segmentación semántica en los bordes de los objetos. Después, un módulo de refinamiento de propuestas de arriba hacia abajo ("top-down proposal refinement") ajusta las instancias candidatas combinando información de la nube completa con las características locales de cada propuesta.

El backbone procesa nubes de puntos con 6 canales de entrada (posición y color) y produce características de 32 dimensiones por punto, que se usan tanto para la segmentación como para la extracción de features (`forward_features`). El modelo se entrena sobre ScanNet, un dataset de reconstrucciones 3D de interiores con 18 clases de objetos anotadas, y se ha convertido desde el repositorio oficial `thangvubk/SoftGroup` (licencia MIT) manteniendo los pesos y la lógica de decodificación.

Los kernels de agrupación y convolución dispersa dependen de `spconv` y `pyg-lib`, que deben compilarse de forma compatible con la versión de PyTorch y CUDA del entorno. El modelo es exclusivamente GPU (`model.cuda().eval()`), y la decodificación devuelve índices de máscara, etiquetas, puntuaciones y lote por instancia.

## Capacidades

- Segmentación de instancias 3D sobre nubes de puntos de interiores: predice máscaras por objeto y etiqueta de clase entre 18 categorías de ScanNet.
- Segmentación semántica por punto como subproducto del pipeline de agrupación.
- Extracción de características por punto (`forward_features`), útil para tareas posteriores como clasificación, detección o recuperación.
- Procesamiento de nubes de puntos con color (6 canales: XYZ + RGB).
- Manejo de lotes de escenas mediante el esquema de `collate` y las claves `batch`, `inverse` y `batch_inverse`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión 2D, audio ni generación de texto.

## Casos de uso

- Digitalización de interiores y gemelos digitales: el modelo segmenta objetos individuales (sillas, mesas, paredes) en reconstrucciones 3D de habitaciones, lo que permite generar inventarios automáticos de mobiliario a partir de escaneos.
- Robótica de manipulación: un brazo robótico puede usar las máscaras de instancia para identificar y aislar objetos concretos sobre una superficie antes de agarrarlos, aprovechando la separación por instancia que proporciona SoftGroup.
- Realidad aumentada en interiores: la segmentación por instancia permite anclar contenido virtual a objetos físicos concretos (por ejemplo, colocar una etiqueta sobre una mesa específica) en aplicaciones de AR sobre escaneos de ScanNet.
- Anotación asistida de datasets 3D: el modelo preetiqueta nubes de puntos para que anotadores humanos solo corrijan las instancias, reduciendo el coste de construir nuevos datasets de interiores.
- Navegación de robots móviles en interiores: la segmentación semántica e instancial de la escena ayuda a distinguir obstáculos, suelo transitable y mobiliario, alimentando mapas semánticos de navegación.
- Análisis de escenas para arquitectura e ingeniería: extracción de elementos de una habitación escaneada para mediciones, planos o estudios de ocupación, usando las 18 clases de ScanNet.
- Investigación en visión 3D: servir de baseline reproducible para comparar nuevos métodos de segmentación de instancias, dado que la conversión a `torch-pointcloud` facilita la carga del checkpoint con `tp.create_model`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Metrica | Dataset | Valor |
|---|---|---|
| mAP | ScanNet | 46,06 |
| mAP@0.5 | ScanNet | 67,58 |
| mAP@0.25 | ScanNet | 79,41 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 30,8 M de parámetros y una entrada típica de 8.192 puntos, el modelo es ligero y cabe holgadamente en GPUs de consumo, aunque el consumo real depende del tamaño del lote y de la resolución de la nube.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA compatible con `spconv` y `pyg-lib`; el ejemplo de la model card usa `.cuda()`, por lo que se requiere GPU.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4070 o RTX 4090, siempre que se compile `spconv` para la versión de CUDA correspondiente.
- Opciones de despliegue: inferencia directa con PyTorch y la librería `torch-pointcloud`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP ScanNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| softgroup.scannet.thang-vu | 30,8 M | nube de puntos (8.192 puntos en el ejemplo) | 46,06 | MIT | Hugging Face (torch-pointcloud) |
| SoftGroup original (thangvubk/SoftGroup) | ~30,8 M (misma arquitectura) | nube de puntos | 46,06 (referencia del paper) | MIT | GitHub |
| Otros métodos de segmentación de instancias 3D (p. ej. HAIS, PointGroup) | no disponible | nube de puntos | no disponible | no disponible | no disponible |

No se dispone de datos verificados de benchmarks de HAIS o PointGroup en la información proporcionada, por lo que la comparación cuantitativa con alternativas queda limitada a la referencia del propio paper de SoftGroup.

## Limitaciones y advertencias

- Modelo especializado en nubes de puntos de interiores (ScanNet); su rendimiento fuera de ese dominio (exteriores, escenas industriales, objetos a escala muy distinta) no está garantizado.
- Solo reconoce 18 clases de ScanNet; los objetos no incluidos en esas categorías se etiquetarán de forma incorrecta o se agruparán en clases genéricas.
- Requiere kernels CUDA específicos (`spconv`, `pyg-lib`) compilados para la versión exacta de PyTorch y CUDA; un desajuste de versiones provoca fallos de carga o de ejecución.
- Es un modelo exclusivamente GPU: no hay ruta de inferencia en CPU documentada.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela.
- Riesgo de alucinación en el sentido de instancias espurias: la agrupación suave puede generar propuestas falsas en zonas ambiguas o con oclusión, que el refinamiento no siempre elimina.
- Sesgos potenciales derivados del dataset ScanNet: sobrerrepresentación de ciertos tipos de habitaciones y mobiliario de oficina/hogar occidentales.
- Licencia MIT: permite uso comercial y modificación, pero exige conservar el aviso de copyright; conviene revisar también las licencias de las dependencias (`spconv`, `pyg-lib`) antes de distribuir en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint convertido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/softgroup.scannet.thang-vu
- Paper SoftGroup (arXiv): https://arxiv.org/abs/2203.01509
- Repositorio original: https://github.com/thangvubk/SoftGroup
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Guía de instalación de torch-pointcloud: https://pytorch-pointcloud.org/latest/installation/
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
- Dataset ScanNet (referencia en la cita): no disponible como enlace directo en la información proporcionada
