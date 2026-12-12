# skahessay/squash-court-keypoint-s

## Resumen

Squash-court-keypoint-s es un modelo de visión por computador de pequeno tamano (1,78 millones de parametros) desarrollado por skahessay para detectar los 10 puntos de referencia del suelo de una pista de squash individual en fotogramas de video grabados desde detras de la pared trasera. A partir de esos puntos se ajusta una homografia que permite medir en metros la posicion de los jugadores sobre el suelo. Es el modelo de deteccion de pista ("Court Lock") de la aplicacion para iPhone RallyIQ.

El modelo no detecta personas ni identifica jugadores: unicamente localiza las lineas de la pista. Se distribuye en cuatro formatos (Core ML, ONNX, TensorFlow Lite y PyTorch/safetensors) generados a partir de los mismos pesos, lo que facilita su despliegue tanto en iOS como en Android, web o escritorio. La licencia es Apache 2.0 y el repositorio ocupa practicamente 0 GB.

Es relevante para desarrolladores de analitica deportiva porque ofrece una alternativa ligera y de codigo abierto para el paso de calibracion de pista, un componente critico en cualquier sistema de analisis de squash, tenis o deportes de raqueta con vision artificial. El autor ha trasladado el desarrollo activo a un proyecto mas amplio llamado SquashKit, aunque esta pagina se mantiene por compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de residuales invertidos con decoder de piramide de caracteristicas y cabeza de mapas de calor (heatmap head), definida en `court_net.py` |
| Parametros totales | 1.776.658 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada de imagen 480 x 480) |
| Tipos de cuantizacion | float16 (Core ML), float32 (ONNX, TFLite, PyTorch); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (opset 17), TensorFlow Lite, Core ML mlpackage |

## Arquitectura y entrenamiento

La red es una CNN compacta compuesta por un encoder de bloques residuales invertidos, un decoder con piramide de caracteristicas y una cabeza que produce 10 mapas de calor de 120 x 120 (uno por punto de referencia), con un stride efectivo de 4 pixeles respecto a la entrada de 480 x 480. Se entreno desde cero, sin pesos preentrenados ni modelos de terceros.

El conjunto de entrenamiento combina aproximadamente 182.000 imagenes sinteticas de pistas de squash renderizadas a partir de la geometria oficial, con texturas fotograficas CC0 (ambientCG, Poly Haven), camaras de movil aleatorias, paredes traseras de cristal, jugadores e iluminacion variable; las etiquetas son exactas porque la geometria es conocida. A esto se suman 1.754 fotogramas de 7 grabaciones de partidos del propio autor, cedidas con consentimiento y calibradas manualmente a partir de las lineas pintadas. No se distribuye ningun material de video ni etiqueta con el modelo. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo puramente perceptivo.

La decodificacion de los mapas de calor usa un ajuste de parabola logaritmica sobre la celda pico y sus vecinas en cada eje, y la posicion se mapea de vuelta a pixeles del fotograma deshaciendo el letterbox. Las coordenadas de la pista en metros (segun la especificacion World Squash) estan en `config.json`.

## Capacidades

- Deteccion de 10 puntos de referencia del suelo de una pista de squash individual: `front_left`, `front_right`, `short_left_wall`, `short_left_outer`, `t_point`, `short_right_outer`, `short_right_wall`, `service_left_rear`, `service_center_rear`, `service_right_rear`.
- Salida de mapas de calor de probabilidad `[N, 10, 120, 120]` con confianza por punto (valor pico del mapa).
- Ajuste de homografia a partir de los puntos detectados para convertir posiciones de imagen a coordenadas metricas sobre el suelo.
- Entrada RGB de 480 x 480 en rango 0-1 con letterbox (relleno gris 114/255) y filtro antialias en el reescalado.
- Ejecucion en iOS 17+ y macOS via Core ML (float16), Android/web/Windows/Linux via ONNX Runtime (float32) y Android via TensorFlow Lite/LiteRT (float32, entrada NCHW).
- Inferencia en PyTorch para ejecucion o fine-tuning.
- No detecta ni identifica personas; solo lineas de pista.
- No dispone de tool calling, agentes, capacidades multilingues ni modo de razonamiento (es un modelo de vision puro).

## Casos de uso

- Calibracion de pista en apps de analitica de squash: el modelo localiza los 10 puntos del suelo en un fotograma y, ajustando una homografia, permite medir en metros donde esta cada jugador. Es adecuado porque la app RallyIQ ya lo usa en produccion y requiere solo 8 de 10 puntos con confianza >= 0,5 para bloquear la pista.
- Analisis de posicionamiento y movimiento de jugadores: una vez calibrada la pista, se pueden calcular distancias recorridas, cobertura de la T y zonas de servicio a partir de las coordenadas metricas derivadas de la homografia.
- Estadisticas de saque y resto: los puntos `service_left_rear`, `service_center_rear` y `service_right_rear` permiten delimitar las cajas de servicio y clasificar donde impacta el saque.
- Herramientas de entrenamiento para clubs: integracion en apps moviles (iOS/Android) que graban partidos desde la pared trasera y generan mapas de calor de ocupacion de pista sin infraestructura de servidor, gracias a los formatos Core ML y TFLite.
- Investigacion en vision deportiva: modelo ligero y de licencia Apache 2.0 que sirve como baseline o componente de calibracion en pipelines de deteccion de jugadores y tracking, sin dependencia de modelos propietarios.
- Prototipado rapido en Python: con ONNX Runtime y el ejemplo de la model card se puede validar la deteccion sobre fotogramas sueltos antes de integrarla en produccion.
- Despliegue en web o escritorio: el formato ONNX permite ejecutar el modelo en navegador o en Windows/Linux para herramientas de analisis de video offline.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| 8 pistas de club de videos publicos no vistos en entrenamiento, un fotograma cada una | 6 de 8 bloquean la pista (una de las otras dos muestra solo 6 puntos, por lo que no puede); error mediano en el suelo de 4,3 cm |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo de lenguaje. La velocidad en movil no se ha medido todavia segun la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,78 millones de parametros, los pesos en float32 ocupan aproximadamente 7 MB y en float16 unos 3,5 MB, por lo que la memoria necesaria es minima (no se publican cifras oficiales).
- GPU recomendadas: cualquier GPU moderna sirve; para servidor, A100, H100 o L4 son sobredimensionadas para este modelo. En movil, la Neural Engine (Core ML) o la GPU integrada (TFLite/ONNX) son suficientes.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) e incluso en CPU, dado el reducido tamano.
- Opciones de despliegue: Core ML/Vision en iOS y macOS, ONNX Runtime en Android, web, Windows y Linux, TensorFlow Lite/LiteRT en Android, y PyTorch para ejecucion o fine-tuning.
- Latencia y throughput: no disponibles; la model card indica que la velocidad en telefono aun no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| squash-court-keypoint-s | 1,78 M | Imagen 480 x 480 | Keypoints de pista de squash | Apache 2.0 | Hugging Face (Core ML, ONNX, TFLite, safetensors) |
| Alternativas de keypoint detection de pista | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables de deteccion de keypoints de pista de squash en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo detecta las lineas de la pista; no detecta ni identifica personas, por lo que no debe usarse para reconocimiento de jugadores.
- Entrenado principalmente con datos sinteticos y un conjunto limitado de grabaciones reales (1.754 fotogramas de 7 partidos); puede degradarse en condiciones de iluminacion, angulos de camara o superficies de pista no representadas.
- En la evaluacion con 8 pistas de club, 2 no bloquearon la pista (una por mostrar solo 6 puntos), lo que indica fallos en escenarios reales.
- Requiere un preprocesado cuidadoso: letterbox sin estirar, filtro antialias en el reescalado (si no, las lineas finas desaparecen) y sin gestion de color.
- La velocidad de inferencia en movil no se ha medido, por lo que el rendimiento en tiempo real no esta garantizado.
- No se documentan sesgos especificos, pero al ser un modelo de vision entrenado con texturas y geometria sinteticas puede tener sesgos hacia ciertas condiciones de pista.
- Riesgo de alucinacion: al ser un modelo perceptivo, puede producir puntos de referencia con baja confianza en fotogramas sin pista o con oclusiones; se recomienda exigir un umbral de confianza (RallyIQ usa >= 0,5 y 8 de 10 puntos).
- Licencia Apache 2.0 permite uso comercial, pero el autor no distribuye datos de entrenamiento ni garantiza resultados en dominios no vistos.
- El desarrollo activo se ha trasladado a SquashKit; esta pagina se mantiene por compatibilidad y podria no recibir actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/skahessay/squash-court-keypoint-s
- Proyecto SquashKit (desarrollo activo): https://huggingface.co/skahessay/squashkit
- Repositorio del modelo (archivos y SHA256SUMS): https://huggingface.co/skahessay/squash-court-keypoint-s/tree/main
