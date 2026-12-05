# Polymanius/skyPeak-11n

## Resumen

skyPeak-11n es un detector de objetos basado en YOLO11n (la variante nano de Ultralytics) afinado sobre el conjunto de datos VisDrone2019-DET para la deteccion de personas y vehiculos en imagenes capturadas desde drones. Lo desarrolla el usuario Polymanius y se publica en Hugging Face bajo licencia AGPL-3.0. El modelo parte de los pesos preentrenados en COCO y se reentrena a una resolucion de 960 px para preservar la visibilidad de los objetos pequenos y lejanos tipicos de la fotografia aerea.

El problema que aborda es la deteccion en escenarios de vision aerea, donde los objetos ocupan pocos pixeles y los detectores genericos rinden por debajo de lo esperado. Al especializarse en las diez clases de VisDrone (peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, triciclos con toldo, autobuses y motocicletas), ofrece una alternativa ligera y rapida para pipelines de analitica sobre video de dron.

Su relevancia practica reside en el tamano reducido de la variante nano, que permite despliegue en hardware modesto, y en el ajuste fino a 960 px, que mejora la deteccion de instancias pequenas frente al entrenamiento estandar a 640 px. Los resultados publicados en el split de validacion de VisDrone (548 imagenes) son modestos: mAP50 de 0,425 y mAP50-95 de 0,248.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), detector de una etapa tipo CNN |
| Parametros totales | no disponible (variante nano de YOLO11; el autor no publica el conteo exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato .pt de PyTorch; admite exportacion a otros formatos via Ultralytics) |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

skyPeak-11n emplea la arquitectura YOLO11n de Ultralytics, un detector de objetos de una sola etapa con backbone convolucional y cabecera de deteccion. Se inicializa desde los pesos `yolo11n.pt` preentrenados en COCO y se afina sobre el split de entrenamiento completo de VisDrone2019-DET, de aproximadamente 6.500 imagenes.

El entrenamiento se realizo durante 39 epocas a 960 px de resolucion, con batch de 32, precision mixta (AMP), programacion de tasa de aprendizaje coseno y desactivacion del mosaico de aumento en las ultimas 5 epocas. El coste computacional fue de unos 24 minutos en una unica GPU A100 con Ultralytics 8.4.211. La eleccion de 960 px responde a la necesidad de mantener visibles los objetos pequenos caracteristicos de las imagenes aereas, que a 640 px quedarian por debajo del umbral de deteccion.

## Capacidades

- Deteccion de objetos en imagenes aereas de dron en diez clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Inferencia a 960 px, resolucion de entrenamiento, recomendada por el autor para replicar las condiciones del ajuste fino.
- Deteccion de instancias pequenas y lejanas gracias a la resolucion elevada de entrenamiento.
- Integracion directa con la libreria Ultralytics (`YOLO.predict`), lo que facilita el encadenamiento con utilidades de tracking, exportacion y visualizacion.
- Exportacion a otros formatos de despliegue (ONNX, TensorRT, etc.) mediante las herramientas estandar de Ultralytics, aunque el autor no documenta conversiones especificas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Analitica de trafico urbano desde dron: el modelo detecta coches, furgonetas y autobuses en imagenes aereas, lo que permite contar vehiculos por carril o estimar densidad de trafico en zonas concretas con un pipeline de inferencia por fotograma.
- Monitorizacion de aglomeraciones: la deteccion de peatones y personas a 960 px facilita el conteo de personas en plazas, eventos o estaciones, util para planes de aforo y seguridad.
- Vigilancia de infraestructuras: sobrevuelos periodicos de carreteras, puentes o aparcamientos permiten inventariar vehiculos y detectar presencia humana en zonas restringidas mediante inferencia por lotes.
- Seguridad y emergencias: en operaciones de busqueda o evaluacion de danos, el modelo puede procesar rapidamente fotogramas de dron para localizar personas y vehiculos, con la ventaja de su bajo coste computacional.
- Investigacion en vision aerea: sirve como linea base ligera para experimentos sobre VisDrone, comparacion de estrategias de aumento o estudio del efecto de la resolucion de entrenamiento en objetos pequenos.
- Prototipado en hardware de borde: al derivar de la variante nano, es adecuado para pruebas en GPUs de consumo o dispositivos embebidos con exportacion a ONNX o TensorRT, siempre que se respeten las restricciones de licencia.
- Gestion de aparcamientos y flotas: la deteccion de coches, motos y triciclos en imagenes aereas permite estimar ocupacion de plazas o auditar flotas en recintos cerrados.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de validacion de VisDrone (548 imagenes):

| Metrica | Valor |
|---|---|
| Precision | 0,538 |
| Recall | 0,411 |
| mAP50 | 0,425 |
| mAP50-95 | 0,248 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al derivar de YOLO11n, el consumo esperado es bajo (del orden de pocos GB), pero el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizo en una A100; para inferencia, cualquier GPU moderna con suficiente memoria para procesar imagenes a 960 px deberia ser suficiente, aunque no hay mediciones publicadas.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; la variante nano sugiere que cabria en GPUs de consumo, pero no hay datos de VRAM ni latencia.
- Opciones de despliegue: Ultralytics (Python) de forma nativa; exportacion a ONNX, TensorRT u otros formatos mediante las utilidades de la libreria, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, skyPeak-11n se situa en la categoria de detectores ligeros especializados en vision aerea (variantes nano de la familia YOLO afinadas sobre VisDrone), pero no se han publicado comparaciones numericas con alternativas.

| Modelo | Parametros | Contexto | mAP50 (VisDrone val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| skyPeak-11n | no disponible | no aplica | 0,425 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento modesto: mAP50-95 de 0,248 y recall de 0,411 indican que el modelo pierde una parte significativa de objetos, especialmente en escenas densas o con oclusiones.
- Entrenado exclusivamente sobre VisDrone2019-DET: puede generalizar mal a otras camaras, altitudes, condiciones de iluminacion o dominios geograficos distintos.
- Licencia del dataset: VisDrone esta bajo CC BY-NC-SA 3.0, que prohibe el uso comercial; el autor advierte explicitamente de que el modelo no esta pensado para uso comercial.
- Licencia del modelo: AGPL-3.0, lo que impone obligaciones de copyleft sobre obras derivadas y sobre el software que lo integre en red.
- Resolucion de inferencia fija recomendada: usar 960 px; a resoluciones menores el rendimiento puede degradarse de forma notable.
- Sin documentacion sobre sesgos: no se han publicado analisis de sesgo por genero, etnia, hora del dia o tipo de escena.
- Riesgo de falsos positivos y negativos en objetos muy pequenos o parcialmente ocluidos, inherente a la deteccion aerea.
- No apto para tareas fuera de la deteccion de las diez clases definidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Polymanius/skyPeak-11n
- Paper del dataset VisDrone: Zhu et al., "Detection and Tracking Meet Drones Challenge", IEEE TPAMI, 2021
- Ultralytics YOLO11 (documentacion y repositorio): https://github.com/ultralytics/ultralytics
- Conjunto de datos VisDrone: http://visdrone.org/
