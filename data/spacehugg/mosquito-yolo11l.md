# spaceHugg/mosquito-yolo11l

## Resumen

mosquito-yolo11l es un modelo de deteccion de objetos basado en YOLO11-L, la variante grande de la familia YOLO11 de Ultralytics, afinado para detectar mosquitos en imagenes de baja luminosidad. Lo publica el usuario spaceHugg en Hugging Face y resuelve un problema concreto de vision artificial aplicada a entomologia y salud publica: identificar y clasificar mosquitos por genero o especie en condiciones de poca luz, donde los detectores genericos rinden peor.

El modelo se distribuye como un checkpoint de pesos `best.pt` compatible con la libreria Ultralytics y expone seis clases: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` y `japonicus/koreicus`. Estas clases agrupan vectores relevantes de enfermedades como el dengue, el zika, la malaria o el virus del Nilo Occidental, lo que lo hace util para vigilancia entomologica.

La informacion publicada es muy escasa: no hay datos de licencia, idiomas, composicion del dataset de entrenamiento, metricas de validacion ni detalles del proceso de afinado. El repositorio ocupa aproximadamente 0,1 GB, coherente con los pesos de un YOLO11-L en precision FP32. Es relevante ahora por la creciente demanda de herramientas automaticas de monitorizacion de vectores, aunque su falta de documentacion limita su uso en produccion sin una validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11-L (detector de objetos, familia Ultralytics) |
| Parametros totales | no disponible (YOLO11-L ronda los 25 M de parametros en la implementacion de referencia de Ultralytics, dato no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato nativo PyTorch; exportable a ONNX/TensorRT/OpenVINO mediante Ultralytics) |
| Idiomas soportados | no disponible (no aplica, tarea de vision) |
| Licencia | no disponible |
| Formato de pesos | `best.pt` (checkpoint PyTorch compatible con Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLO11-L, un detector de objetos de una sola etapa con backbone convolucional y cabecera de deteccion con asignacion dinamica de etiquetas, segun el diseno publicado por Ultralytics. El autor indica que el modelo se ha afinado sobre imagenes de mosquitos en condiciones de baja luminosidad, pero no especifica el numero de imagenes, la procedencia del dataset, el numero de epocas, el tamano de entrada ni las tecnicas de aumento de datos empleadas.

No hay informacion sobre el proceso de entrenamiento mas alla de la mencion al afinado en baja luminosidad. Se desconoce si se partio de los pesos oficiales de YOLO11-L preentrenados en COCO, si se congelaron capas, que hiperparametros se usaron o si se aplicaron tecnicas especificas para escenas oscuras (por ejemplo, aumento de brillo, ruido o imagenes infrarrojas). Tampoco se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica mosquitos con cajas delimitadoras.
- Clasificacion en seis clases taxonomicas: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` y `japonicus/koreicus`.
- Inferencia en condiciones de baja luminosidad, segun declara el autor.
- Compatibilidad con el ecosistema Ultralytics: carga mediante `YOLO(...)`, entrenamiento, validacion y exportacion a otros formatos.
- Exportacion a formatos desplegables (ONNX, TensorRT, OpenVINO, CoreML) a traves de la API de Ultralytics, aunque no esta confirmada por el autor.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente visual.

## Casos de uso

- Vigilancia entomologica automatizada: procesar trampas de luz con camaras para contar y clasificar mosquitos por especie, reduciendo el trabajo manual de identificacion en campo.
- Monitorizacion de salud publica: detectar presencia de `aegypti` o `albopictus` en zonas urbanas para activar protocolos de control vectorial antes de brotes de dengue o zika.
- Investigacion ecologica: analizar series temporales de capturas nocturnas y estudiar la composicion de especies en distintos habitats con bajo coste de anotacion.
- Sistemas de alerta temprana en movil o dispositivo edge: al ser un YOLO11-L exportable, puede desplegarse en GPU de consumo o aceleradores para preprocesar imagenes en campo.
- Control de calidad en laboratorio: preclasificar muestras de mosquitos fotografiadas antes de la revision taxonomica humana, acelerando el triaje.
- Educacion y divulgacion: aplicaciones interactivas que identifican especies a partir de fotografias tomadas por ciudadanos en programas de ciencia ciudadana.
- Integracion en pipelines de vision con Ultralytics: entrenamiento incremental con nuevas imagenes etiquetadas y revalidacion del modelo dentro del mismo framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no incluye metricas de mAP, precision, recall ni matrices de confusion, ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. Para un YOLO11-L en FP32 se estima un consumo moderado (del orden de 1-2 GB incluyendo el runtime de PyTorch y buffers de inferencia), pero es una estimacion no confirmada por el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP32; para entrenamiento o lotes grandes se recomienda una RTX 3090/4090, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en modelos como RTX 3060, RTX 4060 o superiores, aunque no hay mediciones publicadas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO, CoreML o TFLite mediante la API de Ultralytics.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-yolo11l | no disponible (YOLO11-L) | no aplica | no disponible | no disponible | Hugging Face |
| YOLO11-L oficial (Ultralytics) | ~25 M (referencia) | no aplica | mAP COCO publicado por Ultralytics | AGPL-3.0 / Enterprise | GitHub y docs de Ultralytics |
| YOLOv8-L oficial (Ultralytics) | ~43 M (referencia) | no aplica | mAP COCO publicado por Ultralytics | AGPL-3.0 / Enterprise | GitHub y docs de Ultralytics |

No se dispone de otros detectores especificos de mosquitos publicados con los que comparar directamente en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin metricas de validacion: se desconoce la precision real del modelo, incluida la matriz de confusion entre especies morfologicamente parecidas.
- Dataset de entrenamiento no documentado: no se sabe si cubre distintas regiones geograficas, condiciones de iluminacion o camaras, lo que afecta a la generalizacion.
- Riesgo de falsos positivos y negativos en escenas con ruido, insectos similares o mosquitos parcialmente ocluidos.
- El modelo esta especializado en baja luminosidad; su comportamiento en condiciones de luz diurna no esta descrito.
- Sin soporte de texto ni razonamiento: no puede integrarse en flujos que requieran explicaciones o decisiones basadas en lenguaje.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por la comunidad.
- La clasificacion por especie a partir de imagenes puede ser ambigua; conviene combinar el detector con revision experta en aplicaciones criticas de salud publica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spaceHugg/mosquito-yolo11l
- Documentacion de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
