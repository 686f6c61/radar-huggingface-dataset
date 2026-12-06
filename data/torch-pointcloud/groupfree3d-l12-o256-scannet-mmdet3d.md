# torch-pointcloud/groupfree3d-l12-o256.scannet.mmdet3d

## Resumen

Group-Free 3D es un detector de objetos 3D para nubes de puntos presentado en el paper "Group-Free 3D Object Detection via Transformers" (ICCV 2021) por investigadores de Microsoft Research Asia. A diferencia de los enfoques anteriores, que dependían de agrupamiento manual o de mecanismos de votación por clústeres para generar candidatos a objeto, este modelo emplea un decodificador transformer que razona directamente sobre todos los puntos de la escena y refina iterativamente un conjunto de candidatos, eliminando la necesidad de agrupar puntos en el espacio 3D.

Esta ficha concreta corresponde a una conversión del modelo original de MMDetection3D al ecosistema `torch-pointcloud`, publicada por el usuario `torch-pointcloud` en Hugging Face. Se trata de la variante `l12-o256` entrenada sobre el dataset ScanNet para detección de 18 clases de objetos en interiores. El checkpoint contiene 27,8 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo es relevante para desarrolladores que trabajan en percepción 3D, robótica de interiores, realidad aumentada o digitalización de espacios, ya que ofrece un detector de objetos 3D con un rendimiento razonable (mAP@0.25 de 66,37 en ScanNet) en un paquete ligero y fácil de integrar en pipelines de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Group-Free 3D: backbone de extracción de puntos + decodificador transformer sobre candidatos a objeto |
| Parametros totales | 27.804.033 (~27,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa nubes de puntos de 8192 puntos en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de visión 3D, no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Clases detectadas | 18 (ScanNet) |
| Canales de características | 288 |
| Dataset de entrenamiento | ScanNet |
| Tarea | Detección de objetos 3D (`3d-object-detection`) |
| Librería | `torch-pointcloud` |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Group-Free 3D, un detector de objetos 3D que sustituye los mecanismos tradicionales de agrupamiento y votación por un decodificador transformer. La entrada es una nube de puntos con coordenadas (pos), color y normales; un backbone de extracción de características (con 288 canales de salida) genera descriptores por punto, y el decodificador transformer refina iterativamente un conjunto de candidatos a objeto (256 candidatos en esta variante, indicado por el sufijo `o256`) mediante atención sobre todos los puntos de la escena. El modelo predice cajas 3D y clases para 18 categorías de objetos de interior definidas en ScanNet.

El entrenamiento se realizó sobre el dataset ScanNet, compuesto por reconstrucciones 3D de escenas interiores anotadas con cajas 3D. El checkpoint original proviene de MMDetection3D (licencia Apache 2.0) y ha sido convertido al formato de `torch-pointcloud` por Arthur Dujardin. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens/puntos de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un detector 3D). La innovación técnica principal es la eliminación del agrupamiento manual de puntos mediante atención transformer sobre candidatos, lo que simplifica el pipeline y mejora la robustez frente a objetos con geometrías complejas.

## Capacidades

- Detección de objetos 3D en nubes de puntos de escenas interiores: predice cajas 3D (posición, dimensiones, orientación) y clase para 18 categorías de ScanNet.
- Procesamiento de nubes de puntos con coordenadas, color y normales (entrada de 8192 puntos en el ejemplo de la model card).
- Extracción de características por punto mediante `forward_features`, con 288 canales de salida, útil para tareas downstream (segmentación, clasificación, etc.).
- Razonamiento sobre la escena completa mediante atención transformer, sin necesidad de agrupamiento previo de puntos.
- No soporta tool calling, function calling, agentes ni multi-step reasoning (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto (no procesa lenguaje natural).
- No dispone de modo thinking, visión 2D, audio ni otras capacidades multimodales más allá de la nube de puntos 3D.

## Casos de uso

- Robótica de interiores: el modelo puede detectar objetos (muebles, electrodomésticos, sanitarios) en nubes de puntos capturadas por sensores LiDAR o RGB-D de un robot, permitiendo navegación y manipulación informadas por la escena. Su ventana de 8192 puntos y su decodificador transformer son adecuados para escenas de habitación con múltiples objetos.
- Realidad aumentada y mixta: integrado en un pipeline de captura de escena, el detector identifica objetos físicos para anclar contenido virtual o generar mapas semánticos del entorno, gracias a su capacidad de procesar la escena completa sin agrupamiento manual.
- Digitalización y modelado BIM: a partir de escaneos 3D de interiores, el modelo extrae instancias de objetos para poblar modelos de información de edificios o gemelos digitales, con las 18 clases de ScanNet como vocabulario base.
- Análisis de inventario en retail y almacenes: detección de estanterías, productos y mobiliario en nubes de puntos de espacios comerciales para control de stock o planificación de layout.
- Segmentación y preprocesado para pipelines downstream: usar `forward_features` para obtener descriptores de 288 canales por punto que alimenten tareas de segmentación semántica, clasificación o registro de escenas.
- Investigación en percepción 3D: servir como baseline reproducible y ligero (27,8 M de parámetros) para comparar arquitecturas de detección 3D sobre ScanNet, gracias a su integración en `torch-pointcloud` y a los resultados declarados en la model card.
- Prototipado rápido en PyTorch: al instalarse con `pip install torch-pointcloud` y cargarse con una única llamada a `create_model`, es adecuado para validar ideas de detección 3D en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Dataset | Valor |
|---|---|---|
| mAP@0.25 | ScanNet | 66,37 |
| mAP@0.5 | ScanNet | 47,80 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 27,8 M de parámetros (~111 MB en fp32), la VRAM necesaria es reducida; el cuello de botella es la nube de puntos de entrada (8192 puntos) y las activaciones intermedias del transformer, no el tamaño de los pesos. Una GPU con 4-8 GB de VRAM debería ser suficiente para inferencia en fp32.
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 3060 o superior, A100, H100) es más que suficiente; el modelo es ligero y no requiere hardware de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: al estar integrado en `torch-pointcloud`, el despliegue natural es PyTorch nativo con `torch.no_grad()`. No se dispone de información sobre soporte en vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector 3D).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@0.25 (ScanNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Group-Free 3D (este modelo, l12-o256) | 27,8 M | 8192 puntos (ejemplo) | 66,37 | Apache 2.0 | Hugging Face (`torch-pointcloud`) |
| Group-Free 3D (variantes originales MMDetection3D) | no disponible | no disponible | no disponible | Apache 2.0 | GitHub (open-mmlab/mmdetection3d) |
| VoteNet | no disponible | no disponible | no disponible | Apache 2.0 | MMDetection3D |
| otros detectores 3D sobre ScanNet | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de los modelos alternativos para una comparación cuantitativa rigurosa. La comparativa se limita a la disponibilidad y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está entrenado exclusivamente sobre ScanNet, un dataset de escenas interiores con una distribución concreta de objetos y entornos; su rendimiento puede degradarse en escenas exteriores, industriales o con clases no representadas en las 18 categorías de ScanNet.
- Riesgo de alucinación: como todo detector, puede generar falsos positivos (cajas espurias) o falsos negativos en objetos ocluidos, pequeños o con geometrías atípicas; los resultados deben validarse en el dominio de despliegue.
- Limitaciones de contexto o idioma: no procesa lenguaje natural ni texto; no tiene capacidades multilingües. La entrada es una nube de puntos con un número fijo de puntos en el ejemplo (8192), y el comportamiento con otras densidades no está documentado en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de licencia y la atribución correspondiente. El modelo original proviene de MMDetection3D (también Apache 2.0).
- Caveats para producción: los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); conviene reproducirlos antes de tomar decisiones de despliegue. El modelo es una conversión de un checkpoint de MMDetection3D, por lo que pueden existir diferencias sutiles respecto al original. La fecha de creación del repositorio (2026) y la dependencia de la librería `torch-pointcloud` implican verificar la compatibilidad de versiones en el entorno de producción.

## Enlaces

- Hugging Face: https://huggingface.co/torch-pointcloud/groupfree3d-l12-o256.scannet.mmdet3d
- Paper Group-Free 3D: https://arxiv.org/abs/2104.00678
- Repositorio MMDetection3D (origen del checkpoint): https://github.com/open-mmlab/mmdetection3d
- Librería torch-pointcloud: https://github.com/arthurdjn/pytorch-pointcloud
- Dataset ScanNet: https://github.com/ScanNet/ScanNet
