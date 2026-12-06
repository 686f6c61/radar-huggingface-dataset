# torch-pointcloud/groupfree3d-w2x-l12-o256.scannet.ze-liu

## Resumen

Group-Free 3D es un detector de objetos 3D para nubes de puntos presentado en el paper "Group-Free 3D Object Detection via Transformers" (ICCV 2021) por investigadores de Microsoft Research Asia. Este checkpoint concreto, `groupfree3d-w2x-l12-o256.scannet.ze-liu`, es una conversión del modelo original de Ze Liu al formato de la librería `torch-pointcloud`, publicada por el autor de dicha librería (Arthur Dujardin). El modelo resuelve la detección de objetos 3D en escenas interiores de nubes de puntos, prediciendo cajas 3D y clases para 18 categorías de objetos sobre el dataset ScanNet.

La innovación principal del modelo es prescindir por completo de agrupamiento geométrico (clustering) o supresión de no máximos (NMS) en la generación de propuestas: en su lugar, utiliza un decodificador transformer que razona directamente sobre las semillas (semillas de puntos) y refina iterativamente las propuestas de objetos. Con 29,6 millones de parámetros y una dimensión de características de 288, es un modelo compacto en comparación con los detectores de imágenes 2D modernos, lo que lo hace viable para investigación y prototipado en hardware modesto.

La relevancia actual reside en su disponibilidad como pesos `safetensors` listos para usar a través de `torch-pointcloud`, una librería que estandariza la carga y el preprocesado de modelos de nubes de puntos. Esto elimina la fricción de reproducir el entorno original de entrenamiento y permite integrar el detector en pipelines de PyTorch con pocas líneas de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer detector de objetos 3D sobre semillas de puntos (Group-Free 3D) |
| Parametros totales | 29.597.377 (29,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre nubes de puntos de 8.192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión completa, presumiblemente FP32) |
| Idiomas soportados | No aplica (modelo de visión 3D, no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Clases de salida | 18 categorías de objetos de ScanNet |
| Dimension de caracteristicas | 288 |
| Dataset de entrenamiento | ScanNet |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Group-Free 3D, un detector de objetos 3D basado en transformer que opera sobre nubes de puntos. A diferencia de enfoques anteriores como VoteNet o detectores basados en agrupamiento, Group-Free 3D elimina el clustering y el NMS: parte de un conjunto de semillas (puntos candidatos) y utiliza un decodificador transformer con atención sobre las características de los puntos para refinar iterativamente las propuestas de objetos. Cada consulta del decodificador aprende a "agrupar" información de los puntos relevantes para predecir una caja 3D y su clase, de ahí el nombre "group-free". La variante `w2x-l12-o256` indica la configuración concreta de capas y dimensiones del decodificador (12 capas, 256 consultas de objeto, según la nomenclatura del repositorio original).

El entrenamiento se realizó sobre ScanNet, un dataset de reconstrucciones 3D de escenas interiores con anotaciones de instancias y cajas 3D para 18 categorías de objetos. El modelo consume nubes de puntos con posición (3 canales), color (3 canales) y normal (3 canales), y produce cajas 3D con clase y puntuación de confianza. No se dispone de información detallada sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO, ya que no es un modelo generativo de lenguaje. La conversión a `torch-pointcloud` preserva los pesos originales del repositorio `zeliu98/Group-Free-3D` (MIT) y los expone mediante una API unificada de carga y preprocesado.

## Capacidades

- Detección de objetos 3D en nubes de puntos de escenas interiores: predice cajas 3D (centro, dimensiones, orientación) y clase para 18 categorías de ScanNet.
- Procesamiento de nubes de puntos con posición, color y normales como entrada.
- Extracción de características por punto de 288 canales mediante `forward_features`, útil para tareas downstream (segmentación, clasificación, etc.).
- Inferencia en modo evaluación con pesos preentrenados listos para usar vía `torch-pointcloud`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo "thinking", visión 2D, audio ni otras capacidades generativas.

## Casos de uso

- Detección de objetos en escenas interiores para robótica móvil: el modelo puede procesar nubes de puntos capturadas por sensores RGB-D o LiDAR para localizar muebles, electrodomésticos y estructuras, facilitando la navegación y manipulación en entornos domésticos.
- Anotación automática de datasets 3D: dadas reconstrucciones de escenas, el modelo genera propuestas de cajas 3D que pueden servir como preanotaciones para acelerar el etiquetado manual en proyectos de visión 3D.
- Análisis de escenas para realidad aumentada: identificar objetos y su extensión espacial en una habitación permite anclar contenido virtual de forma coherente con la geometría real.
- Extracción de características para tareas downstream: la función `forward_features` proporciona descriptores por punto de 288 canales que pueden alimentar clasificadores o segmentadores semánticos personalizados.
- Investigación en detección 3D: el modelo sirve como baseline reproducible para comparar nuevas arquitecturas de detección de objetos 3D sobre ScanNet, gracias a su licencia MIT y a la disponibilidad de pesos en safetensors.
- Prototipado rápido en pipelines de PyTorch: la integración con `torch-pointcloud` permite cargar el modelo y ejecutar inferencia con pocas líneas de código, ideal para validar ideas antes de invertir en entrenamiento desde cero.
- Inventario automatizado de espacios: en aplicaciones de gestión de activos o inmobiliarias, el modelo puede contar y localizar objetos en reconstrucciones 3D de interiores.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el dataset ScanNet para la tarea de detección de objetos 3D:

| Metrica | Valor |
|---|---|
| mAP@0.25 | 68,48 |
| mAP@0.5 | 51,29 |

No se han publicado en la información disponible resultados adicionales de benchmarks (por ejemplo, desglose por clase, mAP@0.1 u otras métricas) ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 29,6 M de parámetros en FP32, los pesos ocupan aproximadamente 118 MB. La memoria adicional necesaria para activaciones y nubes de puntos (8.192 puntos × 9 canales) es moderada, estimándose un uso total de VRAM inferior a 1 GB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente. Se puede ejecutar en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna con 2 GB o más de VRAM.
- Opciones de despliegue: la librería `torch-pointcloud` sobre PyTorch es la vía principal. No se dispone de soporte documentado para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el reducido tamaño del modelo, se espera una latencia de milisegundos por nube de puntos en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@0.25 (ScanNet) | mAP@0.5 (ScanNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Group-Free 3D (este checkpoint) | 29,6 M | Nube de puntos (8.192 puntos en ejemplo) | 68,48 | 51,29 | MIT | Hugging Face (safetensors) |
| VoteNet | No disponible en la informacion | Nube de puntos | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Repositorio original |
| VoteNet++ | No disponible en la informacion | Nube de puntos | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Repositorio original |

No se dispone de datos comparativos verificados en la información proporcionada para establecer una comparativa cuantitativa rigurosa con alternativas como VoteNet o VoteNet++. La comparativa se limita a señalar la existencia de estos detectores 3D sobre ScanNet, sin cifras confirmadas.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente sobre ScanNet, un dataset de escenas interiores con una distribución concreta de objetos y entornos. Su rendimiento en escenas exteriores, industriales o con categorías no presentes en ScanNet será deficiente.
- Riesgo de alucinación: como todo detector, puede generar falsos positivos (cajas sobre regiones sin objeto) y falsos negativos, especialmente en objetos pequeños, ocluidos o con geometría atípica.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto textual ni de idioma; sin embargo, la entrada está limitada a nubes de puntos con el formato esperado (posición, color, normal) y a un número de puntos manejable (el ejemplo usa 8.192).
- Restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de copyright. No obstante, el dataset ScanNet tiene sus propias condiciones de uso que deben respetarse si se reentrena o se redistribuyen datos derivados.
- Caveats para producción: los resultados de benchmarks están declarados por el autor y no verificados; conviene validar el modelo en el dominio objetivo antes de desplegarlo. La integración depende de la librería `torch-pointcloud`, cuyo mantenimiento y compatibilidad con versiones futuras de PyTorch deben comprobarse. No se proporcionan métricas de latencia ni de robustez ante ruido en la nube de puntos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-w2x-l12-o256.scannet.ze-liu
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio original Group-Free-3D: https://github.com/zeliu98/Group-Free-3D
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Dataset ScanNet: https://arxiv.org/abs/1702.04405 (paper) y http://www.scan-net.org/ (sitio oficial)
