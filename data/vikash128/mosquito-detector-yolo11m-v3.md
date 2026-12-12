# vikash128/mosquito-detector-yolo11m-V3

## Resumen

El modelo `vikash128/mosquito-detector-yolo11m-V3` es un detector de objetos basado en YOLO11 en su variante de tamano medio (sufijo `m`), afinado por el usuario vikash128 para la deteccion y clasificacion de mosquitos en imagenes de telefonia movil capturadas en condiciones de baja luminosidad. El modelo distingue seis clases taxonomicas de mosquito: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta` y `japonicus/koreicus`, lo que lo orienta a aplicaciones de vigilancia entomologica y salud publica.

Se distribuye a traves de Hugging Face con la libreria `ultralytics` y el pipeline `object-detection`, e incluye pesos en formato `.pt` (PyTorch) descargables mediante `hf_hub_download`. El repositorio tiene un tamano declarado de 0.0 GB y no registra descargas ni interacciones en el momento de la consulta, lo que sugiere un modelo reciente o de escasa difusion.

La relevancia del modelo radica en su enfoque especifico: la deteccion de vectores de enfermedades (Aedes aegypti, Anopheles, etc.) en imagenes de baja calidad y baja iluminacion, un escenario tipico de capturas con movil en campo. No obstante, los resultados publicados en validacion son moderados (mAP@0.5 de 0.3889), lo que debe tenerse en cuenta antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante `m`, detector de objetos de una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos `.pt`; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`, fichero `best.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 de Ultralytics, un detector de objetos de una sola etapa con backbone convolucional y cabecera de deteccion anclada libremente (anchor-free), en su variante de tamano medio (`m`). La model card no detalla el numero exacto de parametros ni la configuracion de capas; el sufijo `m` indica una capacidad intermedia dentro de la familia YOLO11 (entre `s` y `l`/`x`).

El entrenamiento consiste en un afinado (fine-tuning) de pesos YOLO11 preentrenados sobre un conjunto de imagenes de mosquitos capturadas con telefono movil en condiciones de baja luminosidad, con seis clases taxonomicas. La model card no especifica el numero de imagenes, la composicion del dataset, la resolucion de entrenamiento ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas para baja luz. Tampoco se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion, algo por otra parte esperable en un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes: localiza instancias de mosquito con cajas delimitadoras y etiqueta de clase.
- Clasificacion en seis clases taxonomicas: `aegypti`, `albopictus`, `anopheles`, `culex`, `culiseta`, `japonicus/koreicus`.
- Inferencia sobre imagenes de telefonia movil en condiciones de baja luminosidad (segun declara el autor).
- Prediccion con umbral de confianza configurable (`conf`) y resolucion de entrada ajustable (`imgsz`, por defecto 640).
- Integracion con el ecosistema Ultralytics: carga via `YOLO(...)`, `.predict(...)`, exportacion a otros formatos soportados por la libreria (no documentada en la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Vigilancia entomologica en salud publica: procesar lotes de fotografias tomadas por tecnicos en campo para identificar especies de mosquito y priorizar intervenciones de control vectorial. El modelo esta afinado especificamente para imagenes de movil en baja luz, lo que encaja con capturas nocturnas o en interiores.
- Aplicaciones moviles de citizen science: integrar el detector en una app que permita al usuario fotografiar un mosquito y recibir una identificacion tentativa de especie, con derivacion a un experto cuando la confianza sea baja.
- Monitorizacion de trampas de mosquitos: analizar automaticamente imagenes de trampas de luz o de oviposicion para contar y clasificar especimenes, reduciendo la revision manual.
- Investigacion epidemiologica: generar series temporales de presencia de `aegypti` o `anopheles` a partir de imagenes recogidas en estudios de campo, como variable de exposicion en modelos de riesgo de dengue, zika o malaria.
- Sistemas de alerta temprana: alimentar paneles de vigilancia con detecciones georreferenciadas para detectar la expansion de especies invasoras como `albopictus` o `japonicus/koreicus`.
- Educacion y divulgacion: herramienta de apoyo en talleres de entomologia para ilustrar la morfologia y diferenciacion de generos y especies a partir de fotografias reales.
- Preprocesado en pipelines de vision: usar el detector como etapa de filtrado para recortar regiones con mosquitos antes de un clasificador de especie de mayor resolucion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validacion hold-out:

| Metrica | Valor |
|---|---|
| mAP@0.5 | 0.3889 |
| mAP@0.5:0.95 | 0.2516 |

No se han publicado resultados comparativos con otros modelos ni desglose por clase en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un YOLO11 de tamano `m` a 640 px se estima un consumo moderado (del orden de 1-3 GB en FP32/FP16, segun lote y backend), aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no documentadas. Por el tamano de la variante `m`, cabe esperar buen rendimiento en GPU de consumo como RTX 3060/4060/4090 y en GPU de datacenter (A100, H100) para procesamiento por lotes.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano de la variante `m`, aunque no se aportan mediciones.
- Opciones de despliegue: la libreria `ultralytics` permite inferencia en PyTorch y exportacion a otros formatos (ONNX, TensorRT, etc.) segun su documentacion general; la model card solo documenta la carga via `YOLO` y `hf_hub_download`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | mAP@0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `vikash128/mosquito-detector-yolo11m-V3` | YOLO11m | no disponible | imagen 640 px | 0.3889 | no disponible | Hugging Face |
| YOLO11m (Ultralytics, preentrenado COCO) | YOLO11m | no disponible | imagen 640 px | no comparable (clases COCO) | AGPL-3.0 / comercial | Ultralytics |
| Otros detectores de mosquitos en HF | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas especificas de deteccion de mosquitos.

## Limitaciones y advertencias

- Rendimiento moderado: mAP@0.5 de 0.3889 y mAP@0.5:0.95 de 0.2516 indican una precision limitada; no es adecuado para decisiones criticas sin revision humana.
- Licencia no especificada: la ausencia de licencia explicita impide conocer las condiciones de uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Sesgo de dominio: el modelo esta entrenado para imagenes de movil en baja luz; su rendimiento en imagenes de microscopio, alta resolucion o condiciones de iluminacion distintas no esta documentado.
- Riesgo de falsos positivos y negativos: con umbrales de confianza bajos (la model card usa `conf=0.001`) se generaran muchas detecciones; es necesario calibrar el umbral para cada caso de uso.
- Ambiguedad taxonomica: la clase `japonicus/koreicus` agrupa dos especies, lo que limita la granularidad de la identificacion.
- Sin informacion sobre sesgos geograficos o de composicion del dataset: no se conoce la distribucion de especies ni las regiones de captura, lo que puede introducir sesgos en la deteccion.
- Sin datos de entrenamiento publicados: no se puede evaluar la robustez frente a variaciones de fondo, oclusion o calidad de imagen.
- Repositorio sin actividad: cero descargas y cero likes en el momento de la consulta, lo que reduce la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikash128/mosquito-detector-yolo11m-V3
- Documentacion de Ultralytics YOLO11: https://docs.ultralytics.com/models/yolo11/
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
