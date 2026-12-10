# sargondzn/dfine-x-voc-noisy

## Resumen

D-FINE-X fine-tuned on noisy PASCAL VOC labels es un modelo de deteccion de objetos derivado de `ustc-community/dfine-xlarge-obj2coco` (la variante XLarge de D-FINE, preentrenada en Objects365 y afinada en COCO). El autor, sargondzn, lo ha reentrenado durante 3 epocas sobre un conjunto de imagenes de PASCAL VOC 2012 con 20 clases, cuyas etiquetas fueron limpiadas automaticamente mediante un script basado en reglas. El modelo conserva la cabeza de 80 clases de COCO y reutiliza los identificadores COCO para las 20 clases VOC, evitando inicializar un clasificador nuevo desde cero.

La relevancia de esta ficha es acotada: se trata de un experimento academico vinculado a una competicion de curso en Kaggle, no de un modelo de proposito general. Su interes tecnico reside en dos aspectos: la estrategia de reutilizacion de la cabeza COCO para clases VOC (que evita el colapso tipico de clasificadores reinicializados con pocos datos) y la demostracion de que un ajuste fino corto sobre etiquetas ruidosas limpiadas mejora la mAP@0.5 en clases con definiciones divergentes entre COCO y VOC (mesa de comedor +0.083, silla +0.057, planta en maceta +0.039, sofa +0.034).

Con 62.854.784 parametros y un peso de repositorio de 0.3 GB, el modelo es ligero y desplegable en GPUs de consumo. Formo parte del ensemble que alcanzo 0.9709 mAP@0.5 en la clasificacion privada del concurso (segundo puesto), aunque su rendimiento individual es de 0.888 mAP@0.5 con test-time augmentation (normal + flip) y 0.8823 en una sola pasada sobre un conjunto de desarrollo de 400 imagenes revisadas manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (DETR con refinamiento de distribucion fino, fine-grained Distribution Refinement) |
| Parametros totales | 62.854.784 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp16/fp32; no se documentan variantes GGUF u ONNX) |
| Idiomas soportados | no aplica (modelo de deteccion de objetos, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

D-FINE es una familia de detectores DETR que redefine la tarea de regresion de cajas como un refinamiento iterativo de distribuciones finas (fine-grained Distribution Refinement), lo que mejora la localizacion respecto a los DETR clasicos. La variante XLarge parte de `ustc-community/dfine-xlarge-obj2coco`, preentrenada en Objects365 y afinada en COCO, y conserva la cabeza de 80 clases COCO sin reemplazarla: las 20 clases VOC se entrenan usando sus identificadores COCO correspondientes, de modo que no se introduce un clasificador nuevo con inicializacion aleatoria.

El ajuste fino se realizo sobre 7.436 imagenes de entrenamiento con 20.642 cajas, cuyas etiquetas fueron limpiadas automaticamente mediante un script basado en reglas. La receta emplea AdamW con learning rate 2e-5 para decoder y cabeza, 2e-6 para el backbone, weight decay 1e-4, warm-up de 300 pasos seguido de cosine, gradient clipping de 0.1, batch 4, flip horizontal, entrada 640x640 y autocast fp16, durante 4 epocas en una unica GPU T4. La seleccion de epoca se hizo por mAP en el conjunto de desarrollo, resultando la epoca 3 la mejor (registrada en `training_history.json`). No se documenta uso de RLHF ni de tecnicas de decodificacion especulativa, por tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes para las 20 clases de PASCAL VOC: aeroplane, bicycle, bird, boat, bottle, bus, car, cat, chair, cow, diningtable, dog, horse, motorbike, person, pottedplant, sheep, sofa, train y tvmonitor.
- Conserva la cabeza de 80 clases COCO, aunque las 60 clases no VOC no fueron reentrenadas y pueden haber sufrido deriva.
- Salida de cajas delimitadoras con puntuaciones de confianza y etiquetas de clase, procesables con `post_process_object_detection` de Transformers.
- Compatible con el pipeline `object-detection` de Hugging Face y con `DFineForObjectDetection`.
- No dispone de tool calling, razonamiento multi-paso, capacidades de agente, multilingues, vision-lenguaje, audio ni modo de pensamiento: es exclusivamente un detector visual.

## Casos de uso

- Prototipado academico de deteccion VOC: el modelo sirve como punto de partida reproducible para experimentos docentes sobre limpieza de etiquetas y ajuste fino corto, dado que el autor documenta la receta completa y el historial de entrenamiento.
- Ensemble de deteccion en competiciones: su contribucion mas citada es como miembro clave de un ensemble que alcanzo 0.9709 mAP@0.5, por lo que su uso previsto es combinarse con otros detectores y no operar en solitario.
- Deteccion de las clases con mayor ganancia (mesa de comedor, silla, planta en maceta, sofa): en escenarios donde estas categorias son prioritarias, el ajuste fino aporta mejoras de +0.083, +0.057, +0.039 y +0.034 AP respectivamente frente al modelo base.
- Investigacion sobre robustez a ruido en etiquetas: permite estudiar como un ajuste fino breve sobre etiquetas limpiadas por reglas afecta a clases con definiciones divergentes entre COCO y VOC.
- Filtrado previo en pipelines de vision: con 62,8 M de parametros y 0,3 GB de pesos, puede desplegarse como etapa de deteccion de objetos cotidianos (persona, coche, silla, perro) en entornos con recursos limitados.
- Evaluacion comparativa de tecnicas de reutilizacion de cabeza: util para medir el efecto de mantener la cabeza COCO frente a reemplazarla por una de 20 clases en conjuntos pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de desarrollo de 400 imagenes con etiquetas revisadas manualmente (nunca el conjunto de test):

| Modelo | mAP@0.5 (normal + flip) | mAP@0.5 (una sola pasada) |
|---|---|---|
| D-FINE-X sin ajuste (off-the-shelf) | 0.878 | 0.8771 |
| D-FINE-X ajustado (este modelo) | 0.888 | 0.8823 |

Ganancias y perdidas por clase (AP) tras el ajuste fino:

| Clase | Variacion AP |
|---|---|
| dining table | +0.083 |
| chair | +0.057 |
| potted plant | +0.039 |
| sofa | +0.034 |
| cow | -0.048 |
| sheep | -0.038 |
| bottle | -0.037 |

No se han publicado resultados de benchmarks estandar (COCO val, VOC2007 test) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en fp16 para el modelo (62,8 M de parametros, 0,3 GB de pesos), mas el consumo del procesador de imagen y los tensores intermedios a 640x640.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una unica T4, lo que confirma que el modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y equivalentes, e incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` con `DFineForObjectDetection` (via principal documentada), exportacion a ONNX o TensorRT no documentada pero factible; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sargondzn/dfine-x-voc-noisy (este) | 62,8 M | 640x640 | 0.888 mAP@0.5 (dev, normal + flip) | Apache-2.0 | Hugging Face |
| ustc-community/dfine-xlarge-obj2coco | no disponible en la informacion | 640x640 | 0.878 mAP@0.5 (mismo dev) | Apache-2.0 | Hugging Face |
| D-FINE variantes S/M/L | no disponible en la informacion | 640x640 | no disponible en la informacion | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a las variantes de la familia D-FINE, ya que no se proporcionan datos de alternativas como RT-DETR, YOLOv8 o YOLO11 en la informacion disponible.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion y educacion; el autor no lo valida para produccion.
- Probado solo con imagenes de estilo PASCAL VOC de aproximadamente 500 px; el comportamiento con resoluciones u dominios distintos no esta evaluado.
- Las 60 clases COCO no VOC no se reentrenaron y pueden haber derivado durante el ajuste fino.
- Rendimiento desigual por clase: pierde entre 0.037 y 0.048 AP en cow, sheep y bottle, por lo que el autor recomienda usarlo dentro de un ensemble.
- Una fraccion pequena de cajas predichas (0,01-0,05%) puede ser degenerada (x2 <= x1 o y2 <= y1); deben descartarse en postprocesado.
- Las imagenes de entrenamiento provienen de PASCAL VOC 2012 (Flickr) y estan sujetas a los terminos de uso de PASCAL VOC, con fines educativos y de investigacion; la licencia Apache-2.0 cubre los pesos, no necesariamente el uso comercial de los datos subyacentes.
- Riesgo de sesgo heredado del preentrenamiento en Objects365 y COCO, no evaluado por el autor.
- No se documentan riesgos de alucinacion en el sentido linguistico (no genera texto), pero si falsos positivos y localizaciones imprecisas en clases poco representadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el enlace al repositorio de codigo figura como TODO en la model card, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sargondzn/dfine-x-voc-noisy
- Modelo base: https://huggingface.co/ustc-community/dfine-xlarge-obj2coco
- Paper D-FINE (arXiv:2410.13842): https://arxiv.org/abs/2410.13842
- Paper PASCAL VOC (Everingham et al., 2010): https://link.springer.com/article/10.1007/s11263-009-0275-4
- Repositorio de codigo, split de datos y ensemble: no disponible (la model card lo marca como TODO)
