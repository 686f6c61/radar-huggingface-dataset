# torch-pointcloud/groupfree3d-l12-o256.scannet.ze-liu

## Resumen

Group-Free 3D es un detector de objetos 3D sobre nubes de puntos, presentado por Ze Liu, Zheng Zhang, Yue Cao, Han Hu y Xin Tong en ICCV 2021. Este checkpoint concreto, `groupfree3d-l12-o256.scannet.ze-liu`, es una conversión del modelo original de `zeliu98/Group-Free-3D` al formato de la librería `torch-pointcloud` de Arthur Dujardin, publicada por el autor `torch-pointcloud` bajo licencia MIT.

El modelo aborda la detección de objetos 3D en escenas interiores a partir de nubes de puntos, prediciendo cajas 3D y clases para 18 categorías de objetos. Frente a aproximaciones anteriores basadas en agrupamiento heurístico de propuestas (vote clustering), Group-Free 3D elimina el agrupamiento y utiliza un decoder transformer que predice directamente las cajas a partir de un conjunto de candidatos muestreados, con un mecanismo de atención que permite a cada candidato "ver" el resto de la escena.

La relevancia actual del checkpoint es práctica: empaqueta un modelo de investigación de 2021 en una interfaz unificada (`tp.create_model`) con pesos en safetensors, 27,8 millones de parámetros (0,1 GB de repo) y un pipeline de inferencia reproducible. Está entrenado exclusivamente sobre ScanNet, el benchmark de referencia de detección 3D en interiores, con mAP@0.25 de 66,21 y mAP@0.5 de 49,38.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer detector sobre candidatos de objeto muestreados (Group-Free 3D, backbone de extracción de features + decoder transformer) |
| Parametros totales | 27.804.033 (27,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre nubes de puntos de 8.192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de features | 288 canales |
| Clases | 18 |
| Dataset de entrenamiento | ScanNet |
| Tarea | 3D object detection (pipeline: object-detection) |
| Libreria | torch-pointcloud |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

Group-Free 3D sustituye el agrupamiento de votos de los detectores 3D previos por un decoder transformer que opera sobre un conjunto fijo de candidatos de objeto (256 candidatos en esta variante, indicado por el sufijo `o256`; `l12` hace referencia a la configuración de 12 capas del decoder). Cada candidato se inicializa como una consulta y, mediante self-attention entre candidatos y cross-attention sobre las features de la nube de puntos, refina iterativamente su posición y clase. La innovación central del paper es precisamente esta: la atención entre candidatos permite razonar de forma conjunta sobre la escena y elimina la dependencia de hiperparámetros de clustering (radio, número mínimo de votos) que hacían frágiles a los detectores anteriores.

El backbone extrae features por punto (288 canales, según la model card) que alimentan al decoder. El entrenamiento se realizó sobre ScanNet, el dataset de reconstrucciones interiores con anotaciones de instancias 3D; la model card no detalla el número de tokens, la composición exacta del dataset ni si hubo etapas de refinamiento adicionales más allá de lo descrito en el paper original. La conversión a `torch-pointcloud` mantiene la arquitectura y los pesos del repositorio oficial `zeliu98/Group-Free-3D` (MIT).

## Capacidades

- Detección de objetos 3D en nubes de puntos de escenas interiores: predice cajas 3D (centro, dimensiones, orientación) y clase para cada instancia.
- Clasificación en 18 categorías de objetos de interior (definidas por ScanNet).
- Procesamiento de nubes de puntos con posición (xyz), color RGB y normales como entradas, según el ejemplo de uso de la model card.
- Extracción de features por punto mediante `forward_features`, con 288 canales, reutilizable para tareas downstream (segmentación, clasificación de puntos, etc.).
- Inferencia por lotes mediante la utilidad `collate` de `torch-pointcloud`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión 2D, audio ni generación de texto.

## Casos de uso

- Robótica de interiores y navegación: el modelo detecta sillas, mesas, puertas y otros 18 tipos de objetos en nubes de puntos de escenas interiores, lo que permite a un robot construir un mapa semántico de su entorno y planificar la interacción con objetos concretos.
- Digitalización de espacios y BIM: a partir de escaneos 3D de edificios (por ejemplo, con LiDAR o fotogrametría), el modelo localiza y clasifica mobiliario e instalaciones para generar inventarios automáticos de activos.
- Realidad aumentada y mixta: detección en tiempo de escaneo de la escena para anclar contenido virtual sobre objetos físicos (mesas, sillas, pantallas) con cajas 3D y orientación.
- Anotación asistida de datasets 3D: preetiquetado automático de nubes de puntos para reducir el coste de anotación manual de instancias, con revisión humana posterior; útil por su licencia MIT y su tamaño reducido (27,8 M de parámetros).
- Análisis de escenas para accesibilidad: identificación de obstáculos y elementos del entorno en aplicaciones de asistencia a personas con discapacidad visual que combinen escaneo 3D con interfaces de audio.
- Investigación en detección 3D: baseline reproducible sobre ScanNet para comparar nuevas arquitecturas de detección de objetos 3D, gracias a la integración en `torch-pointcloud` y a los pesos en safetensors.
- Extracción de features para transfer learning: usar `forward_features` (288 canales) como encoder preentrenado en tareas de segmentación semántica o de instancias sobre nubes de puntos de interiores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index), no verificados de forma independiente:

| Metrica | Dataset | Valor |
|---|---|---|
| mAP@0.25 | ScanNet | 66,21 |
| mAP@0.5 | ScanNet | 49,38 |

La model card no incluye comparaciones con otros modelos ni resultados en otros datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 27,8 M de parámetros (unos 111 MB en fp32 y unos 56 MB en fp16), por lo que los pesos caben holgadamente en cualquier GPU consumer; el cuello de botella es la nube de puntos de entrada (8.192 puntos en el ejemplo) y las activaciones del backbone, no los parámetros.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia por lotes pequeños; para lotes grandes o entrenamiento, se recomienda una RTX 3090/4090 (24 GB) o una A100/H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU NVIDIA moderna con soporte CUDA; también puede ejecutarse en CPU para pruebas puntuales, con mayor latencia.
- Opciones de despliegue: la vía documentada es la librería `torch-pointcloud` (`pip install torch-pointcloud`) sobre PyTorch; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del número de puntos de la nube, del tamaño de lote y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Dataset | mAP@0.25 | mAP@0.5 | Licencia |
|---|---|---|---|---|---|
| groupfree3d-l12-o256.scannet.ze-liu | 27,8 M | ScanNet | 66,21 | 49,38 | MIT |
| VoteNet | No disponible en la informacion | ScanNet | No disponible | No disponible | MIT (repo original) |
| Group-Free 3D original (zeliu98) | No disponible en la informacion | ScanNet | No disponible | No disponible | MIT |

No se dispone en la información proporcionada de resultados numéricos de VoteNet ni del repositorio original de Group-Free 3D para una comparación cuantitativa; la tabla refleja únicamente los datos verificables del checkpoint. Como referencia cualitativa, Group-Free 3D se publicó como una mejora sobre los detectores basados en agrupamiento de votos (VoteNet y variantes), pero no se aportan cifras comparativas en esta ficha.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente sobre ScanNet (escenas interiores de habitaciones y oficinas); el rendimiento fuera de ese dominio (exteriores, industria, vehículos) no está garantizado y probablemente sea deficiente.
- 18 clases fijas: solo detecta las categorías de ScanNet; no es extensible a nuevas clases sin reentrenamiento.
- Dependencia de la calidad de la nube de puntos: requiere posición, color y normales; escaneos ruidosos, incompletos o con otra densidad de puntos pueden degradar las detecciones.
- Riesgo de falsos positivos y negativos en objetos pequeños, ocluidos o parcialmente escaneados, habitual en detección 3D sobre nubes de puntos.
- Sesgos de dataset: ScanNet está sesgado hacia entornos interiores occidentales y a una distribución concreta de mobiliario; puede fallar en configuraciones atípicas.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias del dataset ScanNet y de las dependencias de `torch-pointcloud` para despliegues en producción.
- Resultados de benchmarks no verificados (`verified: false` en el model-index): deben tomarse como declaraciones del autor.
- No es un modelo generativo ni conversacional: no debe emplearse para tareas de texto, razonamiento o agentes.
- Fecha de creación del repo (2026-10-30) y actualización (2026-11-15): verificar la versión de `torch-pointcloud` compatible antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-l12-o256.scannet.ze-liu
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio original Group-Free 3D: https://github.com/zeliu98/Group-Free-3D
- Libreria torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- DOI de PyTorch PointCloud: https://doi.org/10.5281/zenodo.22159632
- Paper ScanNet: https://arxiv.org/abs/1704.03847
