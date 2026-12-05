# pgodlews/uk-traffic-lights-yolo11

## Resumen

`uk-traffic-lights-yolo11` es un conjunto de dos modelos YOLO11 afinados por el usuario de Hugging Face pgodlews para la deteccion y clasificacion de semaforos en video de salpicadero (dashcam) en carreteras del Reino Unido. El primero es un detector de objetos de tres clases (`signal_head`, cabezas vistas de espaldas o de lado, y cabezas peatonales) y el segundo es un clasificador de estado de cinco clases (`red`, `red_amber`, `amber`, `green`, `none_lit`) que se aplica sobre los recortes de las cabezas frontales.

El modelo parte de los pesos oficiales de Ultralytics YOLO11 y se ha reentrenado con imagenes de una unica camara frontal (Tesla HW3, 1280x960 a 36 fps) en carreteras britanicas, en condiciones de dia, crepusculo y noche. La propuesta es practica: ambos modelos son lo bastante pequenos (9,4 M y 5,4 M de parametros) para ejecutarse en tiempo real sobre una Jetson AGX Orin con TensorRT FP16, por delante de la frecuencia de la camara.

La relevancia actual esta en el nicho: no existen muchos modelos publicos especificos para semaforos del Reino Unido con distincion entre cabezas frontales, traseras y peatonales, y menos aun con clasificacion explicita del estado de la lampara. La contrapartida es que el dataset de entrenamiento no se publica y las metricas declaradas son de autoria propia y no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), CNN de deteccion en una etapa; variante YOLO11s-cls para el clasificador |
| Parametros totales | Detector `lights3-v4-s`: 9,4 M; detector `lights3-v4-m`: 20,1 M; clasificador `cls-litstate5-v4-s`: 5,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP16 (TensorRT); exportaciones ONNX opset 17 con tamano de entrada fijo y batch 1; no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (vision); el dominio de imagenes es Reino Unido |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch/Ultralytics) y `.onnx` (`*-960x1280.onnx` para detectores, `cls-litstate5-v4-s-128.onnx` para el clasificador); `sha256sums.txt` incluido |

## Arquitectura y entrenamiento

El detector es un YOLO11 afinado a resolucion 1280 con tres clases: cabeza de semaforo frontal (`signal_head`), cabeza vista desde atras o de lado, y cabeza peatonal. El clasificador es un YOLO11s-cls afinado sobre recortes de 128x128 de cabezas frontales, con cinco clases de estado de lampara. La model card especifica que los recortes de entrenamiento se generan ampliando la caja un 25 % del lado mayor por cada lado, escalando sin deformar y centrando sobre gris (114), de modo que el clasificador puede usar la posicion de la lampara encendida ademas del color.

No se publican ni el numero de imagenes de entrenamiento, ni la composicion del dataset, ni si hubo aumento de datos mas alla del estandar de Ultralytics, ni detalles de la funcion de perdida o del proceso de anotacion. Todo el material procede de una unica camara (Tesla HW3) y de un unico coche, lo que limita la diversidad de puntos de vista y de calibracion optica. El autor indica explicitamente que los datos de entrenamiento y el codigo que los construyo no se publican.

## Capacidades

- Deteccion de cabezas de semaforo en imagenes de dashcam, distinguiendo cabezas frontales, traseras/laterales y peatonales.
- Clasificacion del estado de la lampara en cinco clases: rojo, rojo y ambar, ambar, verde y ninguna lampara encendida.
- Inferencia en tiempo real: ambos modelos caben en una Jetson AGX Orin con TensorRT FP16 y procesan por delante de la camara segun el autor.
- Exportacion a ONNX con tamano de entrada fijo y batch 1, lista para construir motores TensorRT.
- Uso combinado detector + clasificador sobre el mismo fotograma, con recorte estandarizado documentado en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Asistencia a la conduccion (ADAS) en vehiculos que circulan por el Reino Unido: el detector localiza cada cabeza de semaforo y el clasificador indica el estado, de modo que el sistema puede avisar al conductor de un rojo no respetado o de un cambio a verde con antelacion.
- Analisis de flotas y telemetria: procesar grabaciones de dashcam para extraer eventos de semaforo (tiempos de espera, arranques en ambar) y agregarlos por ruta o conductor.
- Investigacion de accidentes y peritaje: reconstruir la secuencia de estados de un semaforo a partir del video de un vehiculo, usando la combinacion temporal de respuestas del clasificador.
- Robotica movil y vehiculos de reparto autonomos en campus urbanos britanicos: integracion en la pila de percepcion para detener el vehiculo ante rojo o ambar.
- Monitorizacion de infraestructura viaria: desplegar el modelo en camaras fijas o vehiculos de inspeccion para detectar semaforos con lamparas fundidas (clase `none_lit`) o estados anomalos.
- Prototipado rapido en borde: al ser modelos pequenos con exportacion ONNX, sirven para validar pipelines de vision en Jetson u otros dispositivos embebidos antes de invertir en un modelo mayor.
- Etiquetado asistido: usar el detector para preanotar fotogramas de dashcam y acelerar la creacion de nuevos datasets de semaforos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| `lights3-v4-s` | Deteccion | UK front-dashcam traffic-light test (570 fotogramas, 1.990 cajas, etiquetado automatico, no publicado) | mAP50 | 0,696 |
| `lights3-v4-s` | Deteccion | Mismo dataset | mAP50-95 | 0,544 |
| `lights3-v4-m` | Deteccion | Mismo dataset | mAP50 | 0,726 |
| `lights3-v4-m` | Deteccion | Mismo dataset | mAP50-95 | 0,578 |
| `lights3-v4-s` | Deteccion (recall) | UK front-dashcam traffic-light crops revisados por una persona (143 cabezas frontales) | Recall con clase correcta | 0,958 (137 de 143) |
| `cls-litstate5-v4-s` | Clasificacion | UK front-dashcam traffic-light head crops (2.009 recortes, etiquetado automatico, no publicado) | Top-1 accuracy | 0,952 |
| `cls-litstate5-v4-s` | Clasificacion | Mismo dataset | Macro-F1 | 0,915 |

El autor senala que la variante `m` mejora el mAP sobre el test etiquetado automaticamente pero no sobre los recortes revisados a mano, y que corre a aproximadamente la mitad de velocidad que la `s`.

## Requisitos de hardware

- VRAM estimada: el detector `s` (9,4 M de parametros) ocupa unos 19 MB en FP32 y el clasificador unos 11 MB; en FP16 la huella de pesos es inferior a 20 MB en total, aunque el consumo real depende del runtime y del tamano de entrada (1280 px para el detector).
- GPU recomendadas: Jetson AGX Orin (entorno objetivo declarado por el autor, con TensorRT FP16); tambien valido en cualquier GPU NVIDIA con soporte TensorRT o CUDA.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar ambos modelos; una RTX 3060 o superior es mas que suficiente.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT (exportaciones ONNX incluidas con opset 17, entrada fija y batch 1). No se documentan integraciones con vLLM, llama.cpp ni Ollama, que no aplican a vision.
- Latencia y throughput: el autor afirma que ambos modelos corren por delante de la camara (36 fps) en una Jetson AGX Orin con TensorRT FP16, pero no publica cifras concretas de latencia ni de FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `uk-traffic-lights-yolo11` (este) | 9,4 M (s) / 20,1 M (m) | Imagen 1280 px | mAP50 0,696 (s) / 0,726 (m) en test propio no publicado | AGPL-3.0 | Hugging Face, pesos y ONNX |
| YOLO11 oficial (Ultralytics) | 2,6 M (n) a 62,6 M (x) | Imagen configurable | COCO mAP; no especifico de semaforos | AGPL-3.0 | GitHub y docs de Ultralytics |
| YOLOv8 oficial (Ultralytics) | 3,2 M a 68,2 M | Imagen configurable | COCO mAP; clase `traffic light` generica en COCO | AGPL-3.0 | GitHub y docs de Ultralytics |

No se dispone de informacion sobre otros modelos publicos especificos de semaforos del Reino Unido con los que comparar directamente; los datos de YOLO11 y YOLOv8 oficiales son de caracter general y no evaluan la tarea concreta.

## Limitaciones y advertencias

- Dataset de entrenamiento no publicado: no es posible reproducir el entrenamiento ni auditar la composicion de los datos.
- Metricas no verificadas: todos los resultados del model-index estan marcados como `verified: false` y proceden del propio autor.
- Dominio muy estrecho: una sola camara (Tesla HW3), un solo coche y carreteras del Reino Unido; el rendimiento puede degradarse con otras opticas, alturas de montaje o paises.
- El test de deteccion principal esta etiquetado automaticamente, lo que puede inflar o sesgar las metricas; solo el conjunto de 143 recortes fue revisado por una persona.
- El ambar es el estado mas debil segun el autor, y el clasificador no tiene clase para semaforos intermitentes (pelican crossings), por lo que leera la mitad oscura del parpadeo como `none_lit`.
- Riesgo de falsos positivos y de confusion entre cabezas frontales, traseras y peatonales en escenas con muchas senales o mala iluminacion.
- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el codigo fuente derivado; conviene revisar con cuidado antes de integrarlo en producto.
- No hay garantia de mantenimiento ni soporte por parte del autor; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No debe usarse como unica fuente de decision en sistemas de seguridad critica sin validacion adicional y redundancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgodlews/uk-traffic-lights-yolo11
- Repositorio de Ultralytics YOLO11 (modelo base): https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Modelo base en Hugging Face: https://huggingface.co/Ultralytics/YOLO11
