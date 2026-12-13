# yajant/dlp-week10-mosquito-detector

## Resumen

El modelo `dlp-week10-mosquito-detector` es un detector de objetos basado en YOLO11s (la variante small de la familia YOLO11 de Ultralytics) afinado por el usuario yajant sobre las imagenes de entrenamiento de la competicion Kaggle "DLP Week 10". Su tarea es la deteccion y clasificacion de mosquitos en imagenes, distinguiendo entre seis clases taxonomicas: *Aedes aegypti*, *Aedes albopictus*, *Anopheles*, *Culex*, *Culiseta* y el grupo *japonicus/koreicus*.

Se trata de un checkpoint de competicion, no de un modelo de proposito general: el autor indica que el checkpoint se selecciono por su fitness de validacion y que es el mismo que se uso para la submission al leaderboard de Kaggle. La relevancia practica es acotada pero clara para el nicho de entomologia y salud publica: un detector ligero (familia YOLO11s) que puede ejecutarse en una GPU de consumo o incluso en hardware modesto para tareas de vigilancia de vectores.

La informacion publicada es escasa: no hay datos de benchmarks mas alla de la mencion al leaderboard, no se detalla el numero de imagenes de entrenamiento ni el proceso de anotacion, y el repositorio tiene 0 GB declarados y ninguna descarga. La ficha se completa con lo disponible y se marca explicitamente lo que falta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics, CNN de deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 documentado en inferencia; otras cuantizaciones no documentadas |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, checkpoint `best.pt`) |
| Tamano de entrada en inferencia | 768 pixeles (usado en el leaderboard) |
| Clases | 6 (IDs 0-5: aegypti, albopictus, anopheles, culex, culiseta, japonicus/koreicus) |
| SHA-256 del checkpoint | `0d32fa5ee97bac2384522ee5d18bc9851e45424198b42dc84876867e13cc7d10` |
| Version de Ultralytics | v8.4.31 |

## Arquitectura y entrenamiento

La arquitectura es YOLO11s, la variante "small" de la familia YOLO11 de Ultralytics. Se trata de un detector de objetos en una sola etapa basado en redes convolucionales, con un backbone de extraccion de caracteristicas, un cuello de agregacion multiescala y una cabeza de prediccion que emite cajas delimitadoras y probabilidades de clase. El checkpoint `.pt` almacena conjuntamente la arquitectura, los pesos y el mapeo de clases, de modo que se carga directamente con la clase `YOLO` de Ultralytics sin necesidad de definir la red a mano.

El entrenamiento consistio en un fine-tuning sobre las imagenes de entrenamiento de la competicion Kaggle "DLP Week 10". El autor no detalla el numero de imagenes, la composicion del dataset, el numero de epocas, el esquema de aumentacion ni si hubo etapas de preentrenamiento adicionales; solo indica que el checkpoint se selecciono por fitness de validacion y que procede de la ejecucion enviada al leaderboard. No se documenta ningun proceso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes con salida de cajas delimitadoras normalizadas.
- Clasificacion en seis clases de mosquito: *Aedes aegypti*, *Aedes albopictus*, *Anopheles*, *Culex*, *Culiseta* y *japonicus/koreicus*.
- Inferencia en FP16 sobre GPU (documentada en Tesla T4) con entradas de 768 pixeles.
- Emision de una caja normalizada por imagen en el flujo de inferencia del leaderboard (configuracion de la competicion, no necesariamente la unica posible).
- Integracion directa con la libreria Ultralytics (carga via `YOLO(path)`), lo que habilita entrenamiento adicional, validacion y exportacion a otros formatos que soporte la libreria.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Vigilancia entomologica en salud publica: procesar trampas de mosquitos fotografidas periodicamente para contar y clasificar especies vectoras, priorizando especies como *Aedes aegypti* por su papel en la transmision de dengue, zika y chikungunya.
- Monitorizacion de criaderos en campanas de control: analizar imagenes de puntos de agua estancada para detectar presencia de larvas o adultos y activar protocolos de fumigacion o eliminacion de criaderos.
- Investigacion de campo automatizada: sustituir el conteo manual de capturas en estudios ecologicos, reduciendo el sesgo del observador y el tiempo de analisis de lotes de imagenes.
- Sistemas de alerta temprana: integrar el detector en un pipeline que procese imagenes de trampas con marca temporal y geolocalizacion, generando series temporales de abundancia por especie para modelos epidemiologicos.
- Aplicaciones ciudadanas de ciencia participativa: permitir que usuarios envien fotos de mosquitos y obtener una clasificacion preliminar, con revision experta posterior.
- Control de calidad en laboratorios de insectarios: verificar automaticamente la composicion de colonias mantenidas en cautividad y detectar contaminaciones entre especies.
- Prototipado rapido en entornos con recursos limitados: al ser YOLO11s, puede ejecutarse en una GPU de consumo o en el borde (edge) para pruebas de concepto antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo menciona que el checkpoint se selecciono por fitness de validacion y que se uso para la submission al leaderboard de Kaggle, sin cifras de mAP, precision, recall ni posicion en el ranking.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Para un YOLO11s en FP16 a 768 pixeles, el consumo tipico es de unos pocos GB, aunque el autor no publica la cifra.
- GPU documentada por el autor: Tesla T4 (16 GB), usada con FP16 en la inferencia del leaderboard.
- GPU de consumo: YOLO11s es una variante "small" de YOLO11, por lo que cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060 o superiores; no se aporta medicion concreta.
- Opciones de despliegue: Ultralytics (carga directa del `.pt`); exportacion a otros formatos (ONNX, TensorRT, etc.) posible a traves de la propia libreria, aunque no documentada por el autor.
- Latencia y throughput: no disponibles. El autor no publica tiempos por imagen ni FPS.

## Comparativa con modelos similares

| Modelo | Arquitectura | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yajant/dlp-week10-mosquito-detector` | YOLO11s | 6 (mosquitos) | 768 px | AGPL-3.0 | Hugging Face |
| YOLO11s (Ultralytics, preentrenado COCO) | YOLO11s | 80 (COCO) | configurable | AGPL-3.0 | Ultralytics / GitHub |
| YOLOv8s (Ultralytics, preentrenado COCO) | YOLOv8s | 80 (COCO) | configurable | AGPL-3.0 | Ultralytics / GitHub |

La comparacion con los modelos preentrenados de Ultralytics es la mas directa en cuanto a arquitectura y licencia, pero no en cuanto a tarea: este checkpoint esta especializado en seis clases de mosquito, mientras que los preentrenados cubren las 80 clases de COCO. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset y metricas no documentados: se desconoce el volumen de imagenes, la distribucion de clases y el rendimiento real (mAP, precision, recall) fuera del leaderboard de Kaggle.
- Riesgo de sobreajuste al dominio de la competicion: al ser un fine-tuning sobre imagenes de un concurso concreto, puede degradarse en condiciones de captura distintas (iluminacion, fondo, resolucion, camara).
- Desbalanceo de clases probable: en datasets de mosquitos, especies como *Aedes aegypti* suelen estar sobrerrepresentadas frente a *Culiseta* o *japonicus/koreicus*; el autor no aporta informacion al respecto.
- Salida restringida en el flujo documentado: el autor indica que la inferencia del leaderboard emitia una caja normalizada por imagen, lo que puede no reflejar el comportamiento del modelo en escenas con multiples individuos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo que use el modelo en servicios en red; es una restriccion relevante para uso comercial cerrado.
- Sin soporte de texto ni multilingue: no apto para tareas de lenguaje, razonamiento o agentes.
- Sin garantias de mantenimiento: repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026; no hay evidencia de soporte continuado.
- Validacion experta recomendada: cualquier uso en salud publica deberia acompanarse de revision por entomologos, dado el riesgo de falsos negativos en especies vectores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yajant/dlp-week10-mosquito-detector
- Codigo fuente de Ultralytics (version referenciada v8.4.31): https://github.com/ultralytics/ultralytics/tree/v8.4.31
- Repositorio principal de Ultralytics: https://github.com/ultralytics/ultralytics
