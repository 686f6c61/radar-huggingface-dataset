# Satya842/mosquito-yolo26l

## Resumen

mosquito-yolo26l es un modelo de deteccion de objetos publicado en Hugging Face por el usuario Satya842, entrenado con la libreria Ultralytics sobre la arquitectura YOLO26 en su variante L (large). El modelo esta especializado en la deteccion de mosquitos y distingue seis clases taxonomicas: *Aedes aegypti*, *Aedes albopictus*, *Anopheles*, *Culex*, *Culiseta* y *Japonicus-koreicus*. Su proposito es servir como componente de vision artificial en tareas de vigilancia entomologica, monitorizacion de vectores de enfermedades y estudios ecologicos.

El repositorio tiene un tamano de 0,1 GB y se distribuye bajo licencia AGPL-3.0, lo que condiciona su uso en productos propietarios. La model card es minima: solo declara las clases, la metrica de validacion (mAP50-95 de 0,5479 y mAP50 de 0,6998) y los metadatos de libreria. No se documentan datos de entrenamiento, numero de imagenes, resolucion de entrada ni procedencia del dataset.

A pesar de la escasez de documentacion, el modelo resulta relevante para nichos de salud publica y entomologia, donde los detectores genericos no cubren clases tan especificas. Su integracion con Ultralytics facilita el despliegue mediante la API estandar de la libreria, aunque la falta de informacion sobre el dataset limita la evaluacion de su robustez en dominios distintos al de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (variante L, deteccion de objetos, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (repositorio Ultralytics, probablemente `.pt`; no confirmado) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 en su variante L, una familia de detectores de una sola etapa orientada a inferencia en tiempo real. YOLO26 incorpora mejoras sobre generaciones anteriores de Ultralytics en terminos de eficiencia de entrenamiento y precision, aunque la model card no detalla la configuracion exacta de capas, cabezas de deteccion ni el mecanismo de asignacion de etiquetas utilizado.

No se dispone de informacion sobre el dataset de entrenamiento: se desconoce el numero de imagenes, la resolucion, la composicion por clase, el origen de las anotaciones ni si se aplicaron tecnicas de aumento de datos o ajuste fino desde pesos preentrenados en COCO. Tampoco se documenta si hubo entrenamiento multi-etapa, destilacion o calibracion especifica para las seis clases de mosquito. Los unicos datos objetivos son las metricas de validacion reportadas por el autor.

## Capacidades

- Deteccion de objetos en imagenes con seis clases de mosquito: *aegypti*, *albopictus*, *anopheles*, *culex*, *culiseta* y *japonicus-koreicus*.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase, segun el formato estandar de Ultralytics.
- Inferencia sobre imagenes individuales y, por herencia de la libreria, sobre video y flujos en tiempo real.
- Exportacion potencial a formatos de despliegue soportados por Ultralytics (ONNX, TensorRT, CoreML, TFLite), aunque no se confirma en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No se documentan capacidades de segmentacion, pose ni clasificacion; la pipeline declarada es unicamente `object-detection`.

## Casos de uso

- Vigilancia entomologica en trampas de mosquitos: el modelo puede procesar imagenes capturadas por trampas automaticas con camara y clasificar la especie detectada, permitiendo a los programas de salud publica priorizar inspecciones donde aparezcan vectores como *Aedes aegypti*.
- Monitorizacion de vectores de dengue, zika y chikungunya: al distinguir *Aedes aegypti* y *Aedes albopictus* del resto de clases, facilita la alerta temprana en zonas endemicas donde estas especies son los principales transmisores.
- Estudios ecologicos de biodiversidad: la separacion entre *Culex*, *Culiseta*, *Anopheles* y *Japonicus-koreicus* permite caracterizar comunidades de mosquitos en muestreos de campo sin revision manual exhaustiva.
- Analisis de imagenes de laboratorio: en ensayos de insecticidas o estudios de competencia entre especies, el modelo puede contar y clasificar automaticamente especimenes en placas o fotografias estandarizadas.
- Preprocesado en pipelines de investigacion: integrado con Ultralytics, puede servir como etapa de filtrado para seleccionar imagenes relevantes antes de un analisis manual o de un modelo de mayor resolucion.
- Aplicaciones ciudadanas de ciencia participativa: una app movil podria usar el detector para que usuarios reporten avistamientos con la especie identificada, contribuyendo a mapas de distribucion en tiempo casi real.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| mAP50-95 (validacion) | 0,5479 |
| mAP50 (validacion) | 0,6998 |

No se han publicado resultados desglosados por clase, matrices de confusion, curvas precision-recall ni comparaciones con otros detectores en la informacion disponible. Tampoco se especifica el conjunto de validacion empleado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; por el tamano del repositorio (0,1 GB) y la variante L de YOLO26, es plausible que quepa en GPUs consumer con 4-8 GB, pero no se confirma.
- GPU recomendadas: no disponibles en la documentacion; por la familia YOLO, cabria esperar buen rendimiento en RTX 3060/4060/4090, A100 y H100, sin datos oficiales.
- Cabe en GPU consumer: probablemente si, dado el tamano del artefacto, aunque no verificado.
- Opciones de despliegue: Ultralytics (Python), y potencialmente exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante la propia libreria; no confirmado en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mosquito-yolo26l | no disponible | no aplica | mAP50-95 0,5479 | AGPL-3.0 | Hugging Face |
| YOLOv8-L (COCO) | no disponible | no aplica | metricas COCO, no comparables directamente | AGPL-3.0 | Ultralytics |
| YOLO11-L (COCO) | no disponible | no aplica | metricas COCO, no comparables directamente | AGPL-3.0 | Ultralytics |

No se dispone de comparaciones publicadas con otros detectores especializados en mosquitos ni con variantes YOLO de la misma clase entrenadas sobre el mismo dataset. La comparacion con YOLO genericos no es directa porque las clases y el dominio difieren.

## Limitaciones y advertencias

- Documentacion muy escasa: no se describe el dataset, el proceso de entrenamiento ni la resolucion de entrada, lo que impide evaluar sesgos y generalizacion.
- Riesgo de sobreajuste al dominio de entrenamiento: sin informacion sobre la diversidad de imagenes, no puede garantizarse el rendimiento en condiciones de campo distintas (iluminacion, oclusion, fondo).
- Posibles confusiones entre especies morfologicamente proximas (*Culex* frente a *Culiseta*, o *Aedes* frente a otras especies), no cuantificadas por el autor.
- Licencia AGPL-3.0: el uso en productos o servicios en red puede obligar a liberar el codigo fuente derivado; es una restriccion relevante para uso comercial propietario.
- Modelo de vision sin capacidades de lenguaje, razonamiento ni agentes; no debe presentarse como un modelo generalista.
- Sin datos de sesgo, robustez ni evaluacion externa; no se recomienda su uso en decisiones de salud publica sin validacion local previa.
- Repositorio con cero descargas y cero likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Satya842/mosquito-yolo26l
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
