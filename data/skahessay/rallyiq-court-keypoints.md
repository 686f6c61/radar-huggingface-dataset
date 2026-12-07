# skahessay/rallyiq-court-keypoints

## Resumen

RallyIQ court keypoint model (v0.1) es un modelo de deteccion de puntos clave (keypoint detection) desarrollado por el autor independiente skahessay para la aplicacion RallyIQ, una app de iOS orientada al analisis de partidos de squash. El modelo localiza los 10 puntos de referencia del suelo de una pista de squash individual en video grabado con un movil desde detras del muro trasero, lo que permite a la aplicacion ajustar la homografia de la pista y medir la posicion de los jugadores en metros sobre el plano del suelo (estado que la app denomina Court Lock).

Tecnicamente es una red convolucional compacta de 1,75 millones de parametros, compuesta por un encoder de bloques residuales invertidos, un decoder de piramide de caracteristicas y una cabeza de mapas de calor (heatmaps). Se distribuye en formato Core ML para ejecucion en el dispositivo (iOS 17 o superior, precision float16), junto con los pesos PyTorch para las herramientas de entrenamiento. No se apoya en pesos preentrenados ni en modelos de terceros: se entrena desde cero.

Su relevancia es acotada pero clara: demuestra un caso de uso de vision por computador muy especializado (deportes de raqueta, geometria de pista) que cabe en un movil sin conexion a servidores. El modelo no detecta personas ni identifica jugadores; es exclusivamente un detector de lineas de pista. La licencia es Apache-2.0, aunque la marca RallyIQ queda fuera de ella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con encoder de bloques residuales invertidos, decoder de piramide de caracteristicas y cabeza de heatmaps |
| Parametros totales | 1,75 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 480 x 480) |
| Tipos de cuantizacion | float16 (Core ML); pesos PyTorch en el paquete de entrenamiento |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 (la marca y el icono RallyIQ no estan cubiertos) |
| Formato de pesos | Core ML `.mlpackage` (float16) y `.pt` (PyTorch, `state_dict` con `width: 1.0`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal convolucional disenada especificamente para deteccion de puntos clave sobre imagenes de 480 x 480 RGB. El encoder emplea bloques residuales invertidos (estilo MobileNet), seguido de un decoder en piramide de caracteristicas que produce mapas de calor de resolucion 120 x 120, uno por cada uno de los 10 puntos de referencia de la pista. La cabeza de heatmaps genera valores de probabilidad entre 0 y 1, y la posicion de cada punto se decodifica mediante el pico del mapa y un ajuste de parabola logaritmica sobre las celdas vecinas en cada eje, lo que permite obtener coordenadas subpixel. El modelo incluye metadatos que declaran el contrato de entrada/salida (`rallyiq.court.contract = heatmap-v1`) y el orden de los puntos clave (`rallyiq.court.landmarks`), y la app rechaza modelos cuyo metadata no coincida.

El entrenamiento se realizo desde cero, sin pesos preentrenados. El conjunto de datos combina aproximadamente 182.000 imagenes sinteticas de pistas de squash renderizadas a partir de la geometria oficial (con texturas fotograficas CC0 de ambientCG y Poly Haven, camaras de movil aleatorias, muros traseros de cristal, jugadores e iluminacion variable) y 1.754 fotogramas reales procedentes de 7 grabaciones de partidos del propio autor, calibradas manualmente a partir de las lineas pintadas. Las etiquetas sinteticas son exactas por construccion geometrica. No se distribuye ningun material de video ni etiqueta con el modelo. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision.

## Capacidades

- Deteccion de los 10 puntos de referencia del suelo de una pista de squash individual: `front_left`, `front_right`, `short_left_wall`, `short_left_outer`, `t_point`, `short_right_outer`, `short_right_wall`, `service_left_rear`, `service_center_rear`, `service_right_rear`.
- Estimacion de confianza por punto clave a partir del valor pico del mapa de calor correspondiente.
- Localizacion subpixel mediante ajuste de parabola logaritmica sobre las celdas vecinas del pico.
- Salida de mapas de calor de 120 x 120 por punto clave, compatible con el contrato `heatmap-v1`.
- Ejecucion en el dispositivo (on-device) mediante Core ML en iOS 17 o superior, sin necesidad de servidor.
- No detecta ni identifica personas; es exclusivamente un detector de lineas de pista.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Medicion de posicion de jugadores en squash: la app ajusta la homografia a partir de los 10 puntos clave y convierte la posicion de los jugadores en coordenadas metricas sobre el suelo, lo que permite calcular distancias recorridas y cobertura de pista.
- Analisis tactico de partidos amateur: con el estado Court Lock, un entrenador o jugador puede revisar donde se situa en la pista en cada punto y detectar patrones de movimiento, sin infraestructura de servidor.
- Calibracion automatica de camara en grabaciones con movil: el modelo sustituye la calibracion manual de lineas que el autor realizo en sus 7 grabaciones de entrenamiento, agilizando el flujo de trabajo.
- Aplicaciones de entrenamiento con feedback en tiempo real: al ejecutarse en el dispositivo con Core ML, permite mostrar al jugador su posicion en metros durante la sesion sin enviar video a la nube, lo que reduce latencia y preserva la privacidad.
- Investigacion en vision deportiva: sirve como base o referencia para experimentos de deteccion de geometria de pista en deportes de raqueta con recursos computacionales muy limitados (1,75 M de parametros).
- Prototipado de analitica deportiva en iOS: desarrolladores que quieran integrar deteccion de pista de squash en sus propias apps pueden reutilizar el contrato `heatmap-v1` y los pesos PyTorch para reentrenar o ajustar el modelo.
- Verificacion de integridad de modelos en produccion: el mecanismo de metadatos que rechaza modelos con contrato u orden de puntos incorrecto es un patron reutilizable para pipelines de despliegue de modelos en apps moviles.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes (conjuntos de test pequenos, segun el autor, por lo que deben tomarse como indicativos):

| Test | Resultado |
|---|---|
| 8 pistas de club de videos publicos no vistos en entrenamiento (1 fotograma cada una) | 6 de 8 logran Court Lock; una de las dos que no bloquean solo muestra 6 puntos clave, por lo que es imposible. Error mediano en el suelo de 4,3 cm en las pistas bloqueadas. Error de punto clave de 5,1 px (1080p) |
| 2 grabaciones held-out no vistas en entrenamiento, bloqueadas desde 30 fotogramas como hace la app | Error en el suelo de 3,2 cm y 8,0 cm |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, algo logico al tratarse de un modelo de vision especializado y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en dispositivo (Core ML, float16), no para GPU de servidor.
- GPU recomendadas: no aplica en el caso de uso principal (iPhone con Neural Engine/GPU integrada). Para reentrenamiento o inferencia con los pesos PyTorch, cualquier GPU consumer moderna es suficiente dado el tamano (1,75 M de parametros).
- Cabe en GPU consumer: si, con enorme holgura; el modelo ocupa del orden de pocos MB en float16.
- Opciones de despliegue: Core ML en iOS 17 o superior (formato `.mlpackage`); pesos PyTorch (`.pt`) para las herramientas de entrenamiento de RallyIQ. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no medidos en iPhone segun la model card ("Speed on an iPhone has not been measured yet").

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RallyIQ court keypoint model v0.1 | 1,75 M | 480 x 480 RGB | Keypoints de pista de squash (10 puntos) | Apache-2.0 | Hugging Face (Core ML + PyTorch) |
| MediaPipe Pose / BlazePose | no disponible | imagen RGB | Keypoints corporales (33 puntos) | Apache-2.0 | Google MediaPipe |
| HRNet (keypoint detection generico) | variable (desde ~9 M) | imagen RGB | Keypoints genericos (pose, faciales) | MIT (implementacion) | Repositorios publicos |

No se dispone de comparativas directas publicadas con otros detectores de geometria de pista de squash en la informacion proporcionada. Los modelos citados son alternativas genericas de deteccion de keypoints, no equivalentes funcionales: ninguno de ellos estima la homografia de una pista de squash ni esta especializado en lineas de pista.

## Limitaciones y advertencias

- Solo soporta la vista desde detras del muro trasero, a traves de cristal o desde arriba; las vistas laterales y frontales no estan soportadas.
- Camaras colocadas bajas detras de cristal esmerilado suelen fallar al bloquear la pista.
- La distorsion de lentes de gran angular (camaras de accion) curva las lineas de la pista y la homografia no puede seguirla.
- Solo pistas individuales (singles); las pistas de dobles y de hardball usan otras dimensiones.
- Probado en pocas instalaciones hasta la fecha, y los conjuntos de test son pequenos (8 pistas y 2 grabaciones), por lo que las metricas son indicativas.
- No detecta ni identifica personas; cualquier uso esperando deteccion de jugadores requerira un modelo adicional.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si puede producir puntos clave con confianza alta en posiciones incorrectas cuando las lineas no son visibles o estan ocluidas.
- Licencia Apache-2.0 permite uso comercial del modelo, pero la marca y el icono RallyIQ no estan cubiertos por la licencia; no se pueden usar sin permiso.
- La velocidad de inferencia en iPhone no ha sido medida, por lo que el rendimiento en produccion movil es incierto.
- No se distribuyen datos de entrenamiento ni etiquetas, lo que limita la reproducibilidad y la auditoria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skahessay/rallyiq-court-keypoints
- Especificacion oficial de la pista de squash (World Squash): no disponible en la informacion proporcionada
- Texturas CC0 utilizadas en el entrenamiento: https://ambientcg.com y https://polyhaven.com
- Core ML (Apple Developer): https://developer.apple.com/documentation/coreml
