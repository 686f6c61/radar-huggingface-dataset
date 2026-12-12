# vikash128/mosquito-detector-yolo11m-V4

## Resumen

Mosquito detector (yolo11m) es un modelo de deteccion de objetos basado en YOLO11 en su variante media (yolo11m), desarrollado por el usuario vikash128 y publicado en Hugging Face. El modelo ha sido ajustado finamente (fine-tuning) para detectar y clasificar mosquitos en imagenes de telefonia movil tomadas en condiciones de baja luminosidad, una tarea relevante para la vigilancia entomologica y la salud publica en programas de control de vectores.

El modelo distingue seis clases taxonomicas de mosquito: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus. Esta clasificacion es especialmente util porque varias de estas especies son vectores conocidos de enfermedades como el dengue, el zika, la malaria o el virus del Nilo Occidental, lo que convierte al modelo en una herramienta potencial para sistemas de alerta temprana basados en imagenes capturadas con el movil.

La informacion publicada es muy limitada: no se detalla el volumen del dataset de entrenamiento, la composicion de las imagenes, la licencia ni los idiomas soportados. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta, lo que sugiere un modelo reciente o poco difundido. La unica metrica de rendimiento publicada es el mAP en el conjunto de validacion hold-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante media, yolo11m); red neuronal convolucional de deteccion de objetos en una etapa |
| Parametros totales | no disponible (la variante yolo11m de Ultralytics ronda los 20 millones, pero el autor no lo especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato nativo PyTorch .pt; compatible con exportacion a ONNX, TensorRT y otros formatos de Ultralytics, no confirmado por el autor) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | best.pt (PyTorch, pesos de Ultralytics) |

## Arquitectura y entrenamiento

El modelo se basa en YOLO11, la familia de detectores de objetos en una etapa desarrollada por Ultralytics. La variante "m" (medium) equilibra precision y coste computacional dentro de la familia YOLO11, que emplea un backbone convolucional con modulos de agregacion de caracteristicas y una cabeza de deteccion anclada libre (anchor-free) con asignacion dinamica de etiquetas. La salida incluye cajas delimitadoras y clasificacion de las seis clases de mosquito.

No se dispone de informacion sobre el dataset de entrenamiento: numero de imagenes, procedencia, balance de clases, aumentos de datos aplicados ni si se realizo algun proceso de destilado o ajuste adicional. La model card unicamente indica que el ajuste se orienta a imagenes de movil en condiciones de baja luminosidad, lo que sugiere un dataset especifico de capturas nocturnas o con poca luz, pero no se aportan detalles cuantitativos. Tampoco se documenta el proceso de anotacion ni la estrategia de validacion mas alla de un split hold-out.

## Capacidades

- Deteccion de objetos en imagenes: localiza mosquitos mediante cajas delimitadoras con sus coordenadas y nivel de confianza.
- Clasificacion taxonomica en seis clases: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus.
- Robustez declarada ante condiciones de baja luminosidad, orientada a fotografias tomadas con telefonos moviles.
- Inferencia mediante la libreria Ultralytics con la funcion `predict`, con parametros ajustables como `conf` e `imgsz`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de procesamiento de texto.
- No se documentan capacidades especiales adicionales (vision multimodal, audio, thinking mode, etc.).

## Casos de uso

- Vigilancia entomologica en salud publica: el modelo puede procesar fotografias de trampas o capturas ciudadanas para identificar especies de mosquito y alimentar mapas de riesgo de transmision de enfermedades. Es adecuado por su clasificacion en seis especies vectores relevantes.
- Aplicaciones moviles de ciencia ciudadana: integrado en una app de telefono, permite al usuario fotografiar un mosquito y obtener una identificacion preliminar de la especie, gracias a su entrenamiento especifico con imagenes de movil en baja luz.
- Monitorizacion de trampas con camaras: en despliegues de sensores con captura periodica, el modelo puede clasificar automaticamente los especimenes capturados y reducir la revision manual de imagenes.
- Investigacion de campo: los equipos de entomologia pueden usar el modelo para prefiltrar grandes volumenes de imagenes recogidas en campo y priorizar la revision experta de las detecciones mas relevantes.
- Sistemas de alerta temprana: al detectar especies como aegypti o anopheles en imagenes de una zona, el modelo puede integrarse en pipelines que disparen avisos a autoridades sanitarias locales.
- Educacion y divulgacion: permite construir herramientas interactivas que ayuden a identificar mosquitos comunes y a concienciar sobre especies vectores, usando la inferencia ligera de YOLO11m en dispositivos de consumo.

## Benchmarks y rendimiento

| Split | mAP@0.5 | mAP@0.5:0.95 |
|---|---|---|
| hold-out val | 0.5221 | 0.3963 |

No se han publicado resultados adicionales (por clase, por tamano de objeto ni comparativas con otros modelos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano tipico de yolo11m, la inferencia en FP32 a 640 px requiere del orden de 2-4 GB de VRAM, aunque el autor no lo confirma.
- GPU recomendadas: no especificadas por el autor. Por la naturaleza del modelo, es apto para GPU de consumo como RTX 3060, RTX 4060 o superiores, y para GPU de datacenter (A100, H100) si se requiere alto throughput.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de la variante "m" de YOLO11, aunque no hay confirmacion del autor.
- Opciones de despliegue: la libreria Ultralytics permite inferencia en PyTorch, y habitualmente exportacion a ONNX, TensorRT, OpenVINO y otros formatos; el autor solo documenta el uso con `ultralytics` y pesos `best.pt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-detector-yolo11m-V4 | no disponible (variante m de YOLO11) | no aplica | 0.5221 | no disponible | Hugging Face |
| YOLO11m base (Ultralytics, COCO) | ~20 M (aprox.) | no aplica | no comparable (80 clases COCO) | AGPL-3.0 / comercial | Ultralytics |
| Otros detectores de mosquitos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con otros detectores especificos de mosquitos. La comparacion con el YOLO11m base solo es orientativa, ya que la tarea y el dataset difieren.

## Limitaciones y advertencias

- Rendimiento moderado: un mAP@0.5 de 0.5221 y un mAP@0.5:0.95 de 0.3963 indican margen de mejora, especialmente en localizacion precisa de objetos pequenos.
- Dataset no documentado: se desconoce el volumen, la procedencia y el balance de clases, lo que impide evaluar sesgos o generalizacion a otras regiones o condiciones de captura.
- Dominio restringido: el modelo esta ajustado a imagenes de movil en baja luminosidad; su rendimiento en otras condiciones (microscopia, trampas con flash, otras camaras) no esta validado.
- Riesgo de falsos positivos y negativos: con umbrales de confianza bajos (el ejemplo usa `conf=0.001`) pueden aparecer muchas detecciones espurias; en produccion conviene calibrar el umbral.
- Licencia no especificada: la ausencia de licencia explicita impide confirmar si se permite el uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- Sin soporte de texto ni multilingue: no es un modelo de lenguaje, por lo que no puede emplearse en tareas de generacion o razonamiento textual.
- Modelo con escasa traccion: cero descargas y cero likes en el momento de la consulta, sin validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/vikash128/mosquito-detector-yolo11m-V4
- Ultralytics (libreria y documentacion de YOLO11): https://docs.ultralytics.com
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
