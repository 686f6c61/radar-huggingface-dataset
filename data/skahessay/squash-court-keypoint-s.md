# skahessay/squash-court-keypoint-s

## Resumen

squash-court-keypoint-s es un modelo de deteccion de puntos clave (keypoint detection) especializado en la geometria de la pista de squash. Lo desarrolla skahessay como componente del pipeline de vision de la aplicacion RallyIQ para iPhone, donde recibe el nombre de Court Lock. Su funcion es localizar los 10 puntos de referencia del suelo de una pista de squash individual en un fotograma de video grabado desde detras de la pared trasera, para posteriormente ajustar una homografia y medir en metros la posicion de los jugadores sobre el suelo.

El modelo es deliberadamente pequeno: 1.776.658 parametros, con un encoder de residuales invertidos, un decoder de piramide de caracteristicas y una cabeza de mapas de calor. Se entrena desde cero, sin pesos preentrenados ni modelos de terceros, y se distribuye en cuatro formatos (Core ML, ONNX, TensorFlow Lite y safetensors para PyTorch) con licencia Apache 2.0. Solo detecta lineas de la pista; no detecta ni identifica personas.

Su relevancia practica esta en el nicho: es un modelo de deporte listo para produccion en movil, con formatos nativos para iOS y Android, y con un protocolo de decodificacion documentado paso a paso (letterbox, refinado de pico por parabola logaritmica y deshacer el letterbox). No es un modelo de lenguaje ni un modelo generativo; es una red de vision compacta para una tarea geometrica concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de residuales invertidos + decoder de piramide de caracteristicas + cabeza de mapas de calor (heatmap head) |
| Parametros totales | 1.776.658 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | float16 (Core ML), float32 (ONNX y TFLite); no se documentan otras |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (opset 17), TensorFlow Lite, Core ML (.mlpackage) |
| Entrada | imagen RGB 480 x 480 en rango 0…1, con letterbox y relleno gris 114/255 |
| Salida | heatmaps [N, 10, 120, 120], un mapa de probabilidad por landmark |
| Stride de salida | 4 (celula (row, col) centrada en pixel ((col+0.5)*4, (row+0.5)*4)) |
| Landmarks | 10 (front_left, front_right, short_left_wall, short_left_outer, t_point, short_right_outer, short_right_wall, service_left_rear, service_center_rear, service_right_rear) |

## Arquitectura y entrenamiento

La red es una CNN compacta de 1,75 millones de parametros compuesta por tres bloques: un encoder de residuales invertidos (inverted-residual encoder), un decoder de piramide de caracteristicas y una cabeza que produce 10 mapas de calor de 120 x 120 (resolucion de 1/4 respecto a la entrada de 480 x 480). La decodificacion no usa argmax puro: toma la celula de maximo, la desplaza con un ajuste de parabola logaritmica sobre los dos vecinos de cada eje y aplica despues el inverso del letterbox para volver a pixeles del fotograma original. La confianza de cada landmark es el valor de pico de su mapa.

El entrenamiento combina datos sinteticos y reales. Por un lado, unos 182.000 imagenes sinteticas de pista de squash renderizadas a partir de la geometria oficial, con texturas fotograficas CC0 (ambientCG, Poly Haven), camaras de movil aleatorias, paredes traseras de cristal, jugadores e iluminacion variable; al conocer la geometria, las etiquetas son exactas. Por otro, 1.754 fotogramas de 7 grabaciones de partidos del propio autor, cedidas con consentimiento de las personas filmadas y calibradas a mano a partir de las lineas pintadas. No se distribuye ningun material de video, fotograma ni etiqueta junto con el modelo. Las posiciones de la pista en metros (desde la esquina delantera izquierda del suelo) estan en config.json y siguen la especificacion World Squash sobre centros de linea: linea corta a 5,465 m, lineas interiores de las cajas de servicio a 1,625 m de las paredes laterales y lineas traseras de las cajas a 7,115 m.

## Capacidades

- Deteccion de los 10 puntos clave del suelo de una pista de squash individual en fotogramas grabados desde detras de la pared trasera.
- Estimacion de homografia a partir de los landmarks con confianza minima de 0,5; RallyIQ exige 8 de 10 puntos para bloquear la pista.
- Medicion en metros de posiciones sobre el suelo una vez ajustada la homografia.
- Inferencia en iOS y macOS via Core ML (float16), en Android via TensorFlow Lite/LiteRT, y en Android, web, Windows y Linux via ONNX Runtime (float32, opset 17).
- Ejecucion y ajuste fino en PyTorch mediante safetensors, config.json y court_net.py.
- No detecta ni identifica personas; se limita a las lineas de la pista.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Analitica de posicionamiento en partidos de squash: con la homografia ajustada a los 10 landmarks, se puede proyectar la posicion de los jugadores al plano del suelo y medir en metros su distancia a la T, su cobertura de la pista o su posicion respecto a la linea corta. El modelo es adecuado porque su error mediano de suelo es de 3,9 cm en grabaciones no vistas.
- Aplicaciones moviles de entrenamiento: el paquete Core ML permite integrar Court Lock en una app iOS 17+ con Vision (VNCoreMLModel) y procesar fotogramas de la camara del telefono sin backend.
- Vision por computador en Android: la version TFLite con entrada NCHW [1, 3, 480, 480] permite ejecutar la deteccion en el dispositivo con el interprete LiteRT, util para apps de analisis de video en movil.
- Procesamiento por lotes en servidor: el modelo ONNX con ONNX Runtime permite procesar grabaciones completas en Linux o Windows para generar estadisticas de partido o mapas de calor de movimiento.
- Calibracion automatica de camaras en retransmisiones o videos de club: el modelo puede sustituir la calibracion manual de las lineas pintadas, que es precisamente el proceso que se uso para etiquetar las grabaciones reales de entrenamiento.
- Investigacion en deteccion de puntos clave con datos sinteticos: el codigo court_net.py y los pesos safetensors permiten reentrenar o hacer ajuste fino con nuevas geometrias, iluminaciones o tipos de camara.
- Herramientas de arbitraje o revision de jugadas: la homografia permite comprobar si un jugador estaba dentro de la zona de servicio o si la pelota impacto dentro de las lineas, aunque el modelo por si solo no detecta la pelota.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Prueba | Resultado |
|---|---|
| 8 pistas de club de videos publicos no vistos, un fotograma cada una | 6 de 8 bloquean; mediana de error de suelo 4,3 cm; error de landmark 5,1 px a 1080p |
| 4 grabaciones no vistas, bloqueo desde 30 fotogramas | Las 4 bloquean; error de suelo 3,2, 8,0, 3,3 y 4,5 cm (mediana 3,9 cm) |
| Las mismas 4 grabaciones con el pipeline Swift de RallyIQ (simulador iOS) | Error de suelo 3,1, 7,8, 3,3 y 4,8 cm |

Una de las dos pistas que no bloquean muestra solo 6 landmarks, por lo que no puede alcanzar el umbral de 8 de 10. No se han publicado resultados de latencia ni de throughput en movil; la model card indica explicitamente que la velocidad en telefono aun no se ha medido. Tampoco hay comparaciones con otros modelos de keypoint detection.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 1,78 millones de parametros; en float32 ocupa aproximadamente 7 MB de pesos y en float16 unos 3,5 MB, por lo que cabe holgadamente en cualquier GPU consumer y en memoria unificada de moviles.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 1 GB de memoria es suficiente. Para servidor, una T4, L4, A10 o superior es mas que suficiente; en consumer, cualquier RTX o incluso iGPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas e integradas modernas.
- Opciones de despliegue: Core ML con Vision en iOS 17+ y macOS; ONNX Runtime en Android, web, Windows y Linux; TensorFlow Lite/LiteRT en Android; PyTorch para ejecucion y ajuste fino.
- Latencia y throughput: no disponibles; la model card indica que la velocidad en telefono no se ha medido.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos de deteccion de puntos clave de pista de squash. Como referencia cualitativa, se puede comparar con alternativas genericas:

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| squash-court-keypoint-s | 1,78 M | 480 x 480 RGB | 10 keypoints de pista de squash | Apache 2.0 | Hugging Face (Core ML, ONNX, TFLite, safetensors) |
| Detectores de keypoints genericos (p. ej. families tipo HRNet o RTMPose) | no disponible | variable | keypoints humanos o de objetos | variable | frameworks de vision |
| Calibracion manual de lineas | no aplica | no aplica | homografia de pista | no aplica | proceso manual |

No se han publicado comparaciones cuantitativas con estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Modelo de nicho: solo funciona con pistas de squash individual vistas desde detras de la pared trasera; no cubre pistas dobles ni otras perspectivas.
- Requiere un minimo de 8 de 10 landmarks con confianza de 0,5 para bloquear la pista; si la imagen muestra menos puntos, no se puede ajustar la homografia.
- El preprocesado es critico: hay que reducir con filtro antialias (bilinear con antialiasing o Lanczos) y sin gestion de color, o las lineas finas desaparecen.
- El error de suelo medido varia entre 3,1 y 8,0 cm segun la grabacion; en una de las cuatro pruebas reales el error sube a 8,0 cm, lo que puede ser relevante para mediciones finas.
- No detecta personas ni la pelota; cualquier analitica de jugadores requiere un detector adicional.
- No se han publicado datos de sesgos, pero el entrenamiento combina imagenes sinteticas y 7 grabaciones reales, por lo que la generalizacion a condiciones de iluminacion, camaras o superficies muy distintas no esta cuantificada.
- La velocidad de inferencia en movil no se ha medido, lo que impide garantizar tiempo real en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de las texturas CC0 y de las grabaciones (no se distribuyen con el modelo).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skahessay/squash-court-keypoint-s
- Aplicacion RallyIQ (referenciada en la model card, sin URL directa en la informacion disponible)
- Texturas CC0 utilizadas en el entrenamiento: https://ambientcg.com y https://polyhaven.com
- Especificacion World Squash de geometria de pista (referenciada en la model card, sin URL directa en la informacion disponible)
