# nkttp/detr-resnet-50-hardhat-finetuned

## Resumen

`nkttp/detr-resnet-50-hardhat-finetuned` es un modelo de deteccion de objetos basado en la arquitectura DETR (DEtection TRansformer) con backbone ResNet-50, afinado por el usuario nkttp a partir del checkpoint `facebook/detr-resnet-50-dc5`. El nombre del repositorio indica que el ajuste fino se ha orientado a la deteccion de cascos de seguridad (hardhats), un caso de uso tipico de vision artificial industrial y de seguridad laboral en obras y plantas.

El modelo combina un backbone convolucional ResNet-50 con un encoder-decoder Transformer que predice conjuntos de cajas y clases sin necesidad de post-procesado como NMS (non-maximum suppression) ni de anchors. Con aproximadamente 41,6 millones de parametros y un peso de repositorio de 0,2 GB, es lo bastante ligero para inferencia en GPU de gama media y para despliegues en el borde.

Su relevancia practica es acotada pero concreta: sirve como punto de partida o demostracion para pipelines de deteccion de equipos de proteccion personal (EPP) en imagenes de vigilancia o inspeccion. No obstante, la model card esta practicamente vacia (sin metricas, sin descripcion del dataset de entrenamiento y sin resultados de evaluacion), por lo que cualquier uso en produccion exige una validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (Transformer encoder-decoder) con backbone ResNet-50 y variante DC5 (dilated C5) |
| Parametros totales | 41.608.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada configurable, tipicamente 800 px en el lado corto |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | object-detection |
| Modelo base | facebook/detr-resnet-50-dc5 |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 57 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DETR de Facebook AI Research: un backbone ResNet-50 extrae caracteristicas visuales, un encoder Transformer modela las relaciones globales entre regiones y un decoder Transformer genera un conjunto fijo de predicciones (cajas y etiquetas) mediante matching bipartito durante el entrenamiento. La variante DC5 (dilated C5) sustituye la ultima etapa de convoluciones por convoluciones dilatadas, lo que aumenta la resolucion efectiva del mapa de caracteristicas y mejora la deteccion de objetos pequenos a costa de algo mas de computo.

El ajuste fino se realizo con el `Trainer` de Hugging Face sobre un dataset no identificado en la model card ("unknown dataset"). Los hiperparametros registrados son: learning rate 8e-05, batch de entrenamiento 16, batch de evaluacion 8, semilla 42, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-08, scheduler coseno con 0,1 de warmup, 8 epocas y precision mixta AMP nativa. Las versiones de framework son Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3.

No se documenta el numero de imagenes de entrenamiento, la composicion del dataset, si hubo aumento de datos ni si se aplico algun tipo de regularizacion o congelado de capas. Tampoco se indica el numero de clases finales del cabezal de deteccion, aunque por el nombre del modelo se infiere que al menos incluye la clase "hardhat".

## Capacidades

- Deteccion de objetos en imagenes mediante la pipeline `object-detection` de transformers.
- Prediccion de cajas delimitadoras y etiquetas de clase en una sola pasada, sin NMS ni anchors.
- Deteccion especifica de cascos de seguridad (hardhats), segun el nombre del repositorio.
- Inferencia con imagenes de resolucion variable (DETR redimensiona la entrada al lado corto configurado).
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No dispone de capacidades multilingues ni de procesamiento de audio.

## Casos de uso

- Monitorizacion de seguridad en obra: el modelo se aplica sobre fotogramas de camaras fijas para detectar la presencia o ausencia de casco en trabajadores; al ser un DETR ligero (41,6 M de parametros) puede ejecutarse en tiempo casi real sobre GPU de gama media.
- Inspeccion de plantas industriales: integrado en un pipeline de vision que procesa imagenes periodicas de zonas restringidas y genera alertas cuando no se detecta EPP en personas identificadas.
- Filtrado previo en revision de imagenes de auditoria: el modelo actua como primer filtro para priorizar imagenes con posibles incumplimientos, reduciendo la carga de revision manual.
- Prototipado de sistemas de deteccion de EPP: sirve como base afinable para anadir clases adicionales (chalecos, gafas, guantes) mediante fine-tuning sobre un dataset propio.
- Demostracion y evaluacion de DETR en entornos docentes: su tamano reducido y su licencia Apache 2.0 lo hacen adecuado para practicas de fine-tuning de deteccion de objetos con la libreria transformers.
- Analisis de imagenes en el borde: con 0,2 GB de pesos en safetensors y la posibilidad de exportar a ONNX o TensorRT, puede desplegarse en dispositivos con GPU integrada para inspeccion local sin envio de imagenes a la nube.
- Generacion de datasets etiquetados de forma asistida: las detecciones del modelo pueden usarse como pre-etiquetado para acelerar la anotacion manual de nuevos conjuntos de imagenes de seguridad laboral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un `model-index` con la lista `results` vacia, por lo que no hay metricas de evaluacion (mAP, recall, precision) declaradas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,5-2 GB, incluyendo pesos (unos 166 MB en FP32) y activaciones para una imagen de 800 px de lado corto.
- VRAM estimada en FP16: aproximadamente 0,8-1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas, aunque el modelo esta muy por debajo de la capacidad de las GPU de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (incluso GTX 1650 o integradas con 4 GB compartidos).
- Opciones de despliegue: pipeline `object-detection` de transformers, servidor de inferencia de Hugging Face (endpoints compatibles), exportacion a ONNX Runtime o TensorRT para produccion, y despliegue en FastAPI o TorchServe.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en una RTX 4090 se espera del orden de decenas de imagenes por segundo con batch, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nkttp/detr-resnet-50-hardhat-finetuned | 41,6 M | Resolucion configurable (tipica 800 px lado corto) | Sin metricas publicadas | Apache 2.0 | Hugging Face (57 descargas) |
| facebook/detr-resnet-50-dc5 | ~41 M | Resolucion configurable | mAP COCO ~43,3 (referencia del modelo base, no verificado en esta ficha) | Apache 2.0 | Hugging Face, ampliamente usado |
| facebook/detr-resnet-50 | ~41 M | Resolucion configurable | mAP COCO ~42,0 (referencia del modelo base, no verificado en esta ficha) | Apache 2.0 | Hugging Face |
| YOLOv8n (Ultralytics) | ~3,2 M | 640 px | mAP COCO ~37,3 (referencia, no verificado en esta ficha) | AGPL-3.0 | GitHub, PyPI |

La comparativa con el modelo base es la mas relevante: el fine-tuning solo tiene sentido si mejora la deteccion de cascos respecto a `facebook/detr-resnet-50-dc5` en el dominio objetivo, algo que no se puede verificar con la informacion disponible. Frente a detectores tipo YOLO, DETR ofrece un pipeline sin NMS pero con mayor coste computacional por imagen.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento ni el numero de clases; se desconoce si el modelo detecta solo "hardhat" o tambien otras clases (persona, cabeza sin casco, etc.).
- No hay metricas de evaluacion publicadas, por lo que el rendimiento real en el dominio objetivo es desconocido y debe validarse antes de cualquier uso en produccion.
- Riesgo de alucinacion y falsos positivos/negativos: como cualquier detector afinado con datos no documentados, puede fallar en condiciones de iluminacion, oclusion o resolucion distintas a las del entrenamiento.
- Sesgos desconocidos: no se informa de la distribucion demografica, geografica ni de condiciones de las imagenes de entrenamiento.
- El modelo es de vision pura: no procesa texto ni idiomas, y no debe usarse en tareas de generacion o razonamiento.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar que el modelo base `facebook/detr-resnet-50-dc5` y los datos de entrenamiento (no documentados) no impongan restricciones adicionales.
- El numero de descargas (57) y likes (0) indica un modelo de uso muy limitado y sin validacion comunitaria; no hay garantia de mantenimiento.
- Para deteccion de EPP en produccion se recomienda complementar con un detector mas moderno (YOLO, RT-DETR) y comparar curvas precision-recall en un conjunto de validacion propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkttp/detr-resnet-50-hardhat-finetuned
- Modelo base: https://huggingface.co/facebook/detr-resnet-50-dc5
- Paper original de DETR (End-to-End Object Detection with Transformers): https://arxiv.org/abs/2005.12872
- Repositorio oficial de DETR en GitHub: https://github.com/facebookresearch/detr
- Documentacion de la pipeline object-detection de transformers: https://huggingface.co/docs/transformers/tasks/object_detection
