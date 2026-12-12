# vikash128/mosquito-detector-yolo11m

## Resumen

Mosquito detector (yolo11m) es un modelo de deteccion de objetos basado en YOLO11 en su variante mediana, afinado por el usuario vikash128 para detectar y clasificar mosquitos en imagenes tomadas con telefonos moviles en condiciones de baja luminosidad. El modelo distingue seis clases taxonomicas de mosquito: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus, lo que lo orienta a aplicaciones de vigilancia entomologica y salud publica.

El modelo parte de los pesos preentrenados de YOLO11m de Ultralytics y se ha ajustado con un conjunto de datos propio no documentado en la model card. Su interes practico reside en la combinacion de deteccion y clasificacion en un unico paso de inferencia, sobre imagenes de baja calidad capturadas con movil, un escenario habitual en programas de ciencia ciudadana y monitorizacion de vectores.

La informacion publicada es muy escasa: el repositorio ocupa 0.0 GB, no declara licencia, no especifica idiomas ni detalla el dataset de entrenamiento. Los unicos resultados reportados son mAP@0.5 de 0.3303 y mAP@0.5:0.95 de 0.1596 sobre un conjunto de validacion hold-out, cifras modestas que conviene interpretar con cautela dada la ausencia de contexto metodologico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante mediana, yolo11m), detector de objetos de una etapa |
| Parametros totales | no disponible (yolo11m de Ultralytics ronda los 20 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato de pesos .pt de PyTorch; exportable a otros formatos via Ultralytics) |
| Idiomas soportados | no disponible (no aplica; tarea de vision) |
| Licencia | no disponible |
| Formato de pesos | .pt (PyTorch, best.pt) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su escala mediana, un detector de objetos de una sola etapa que combina un backbone con bloques C3k2 y atencion espacial, una neck de tipo PAN y una cabeza de deteccion desacoplada. La salida incluye cajas delimitadoras y clasificacion en seis clases de mosquito en una unica pasada.

El ajuste fino se realizo sobre los pesos preentrenados de Ultralytics para la tarea de deteccion generica. No se especifican en la model card el numero de imagenes de entrenamiento, la composicion del dataset, las tecnicas de aumento de datos ni si se aplicaron estrategias especificas para baja luminosidad, pese a que las etiquetas del modelo mencionan explicitamente el escenario low-light. Tampoco se documentan hiperparametros de entrenamiento ni el procedimiento de validacion mas alla de las metricas reportadas.

## Capacidades

- Deteccion de objetos: localiza mosquitos en imagenes y devuelve cajas delimitadoras con puntuacion de confianza.
- Clasificacion taxonomica en seis clases: aegypti, albopictus, anopheles, culex, culiseta y japonicus/koreicus.
- Inferencia en imagenes de baja luminosidad capturadas con telefonos moviles, segun la descripcion del autor.
- Ajuste del umbral de confianza en inferencia (el ejemplo usa conf=0.001, lo que sugiere que el modelo necesita umbrales bajos para recuperar detecciones).
- Entrada de imagen redimensionada a 640 px (imgsz=640 en el ejemplo de uso).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por tratarse de un modelo de vision.

## Casos de uso

- Vigilancia entomologica en salud publica: procesar lotes de fotografias de trampas o capturas para contabilizar y clasificar especies de mosquito, apoyando programas de control de vectores.
- Ciencia ciudadana: integrar el modelo en aplicaciones moviles donde usuarios fotografian mosquitos y reciben una identificacion preliminar de la especie, con revision humana posterior.
- Triaje de imagenes en campo: filtrar automaticamente capturas con mosquitos presentes antes de enviarlas a un entomologo, reduciendo el volumen de revision manual.
- Monitorizacion de especies invasoras: detectar la presencia de aegypti o albopictus en imagenes recogidas en zonas geograficas concretas para alertas tempranas.
- Investigacion academica: usar el modelo como linea base o componente de un pipeline mayor de vision para estudios de biodiversidad y distribucion de culicidos.
- Preprocesado en sistemas de alerta sanitaria: generar conteos automaticos por especie a partir de imagenes de trampas con camara, alimentando paneles de seguimiento epidemiologico.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los siguientes, sobre el conjunto de validacion hold-out:

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0.3303 |
| mAP@0.5:0.95 | 0.1596 |

No se han publicado resultados comparativos con otros modelos ni desglose por clase en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo yolo11m en precision FP32 ocupa del orden de decenas de MB de pesos; la VRAM real depende del tamano de lote y de la resolucion de entrada (640 px en el ejemplo). No se dispone de mediciones publicadas para este modelo concreto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia en tiempo real; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos unos pocos GB de VRAM, dado el tamano reducido de yolo11m.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics; tambien es posible servirlo con frameworks de inferencia genericos.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, cabria comparar con otros detectores de una etapa (variantes de YOLO, RT-DETR) o con modelos especializados en insectos, pero no se han aportado datos que permitan una comparacion rigurosa de parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-detector-yolo11m | no disponible | no aplica | mAP@0.5 0.3303 | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: un mAP@0.5 de 0.3303 y un mAP@0.5:0.95 de 0.1596 indican deteccion y localizacion imprecisas, insuficientes para uso autonomo en decisiones criticas de salud publica.
- El ejemplo de la model card usa conf=0.001, un umbral muy bajo que sugiere alta tasa de falsos positivos si no se ajusta adecuadamente.
- No se documenta el dataset de entrenamiento, por lo que se desconoce su cobertura geografica, condiciones de captura y posible sesgo hacia determinadas especies o entornos.
- Riesgo de confusion entre especies morfologicamente similares (por ejemplo, dentro del complejo culex o entre aegypti y albopictus), no cuantificado por clase.
- Licencia no declarada: no queda claro si se permite uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- Ausencia de informacion sobre validacion externa, robustez ante distintas condiciones de iluminacion o calidad de imagen mas alla de la mencion low-light.
- El repositorio ocupa 0.0 GB y no se detalla el contenido, lo que impide verificar la integridad o version del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikash128/mosquito-detector-yolo11m
- Ultralytics YOLO11 (documentacion del framework base): https://docs.ultralytics.com/models/yolo11/
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
