# skahessay/squash-replay

## Resumen

SquashKit (repositorio `skahessay/squash-replay`) es un toolkit de visión por computador de código abierto orientado al análisis de partidos de squash, desarrollado por el usuario skahessay como base tecnológica de su producto RallyIQ. El modelo resuelve un problema concreto: a partir de una única cámara situada detrás de la pared trasera de la pista, detecta la pista, localiza a los dos jugadores en el suelo en coordenadas métricas y rastrea la pelota, tanto si es negra como blanca, en pistas de club, grabaciones con móvil y retransmisiones profesionales.

La versión 0.2.0 integra varios componentes: un modelo de keypoints de pista (`squash-court-keypoint-s`), un detector de pelota (`squash-ball-s`), el modelo de pose RTMO-t de Xenova para localizar a los jugadores y un backbone MobileNetV4 de timm. El paquete se distribuye en formatos ONNX, Core ML y safetensors, con un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo hace ligero y apto para ejecución local sin conexión.

Su relevancia actual radica en que ofrece una pipeline completa y reproducible (con métricas publicadas sobre un conjunto de test de once fuentes) para analítica deportiva de bajo coste, sin necesidad de hardware especializado ni de múltiples cámaras, y con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computador: detector de keypoints de pista, red de detección de pelota, modelo de pose RTMO-t (Xenova) y backbone MobileNetV4 (timm) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, Core ML y safetensors; la model card menciona el modelo base cuantizado Xenova/RTMO-t) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, Core ML, safetensors |

## Arquitectura y entrenamiento

SquashKit no es un único modelo neuronal, sino una pipeline compuesta por varias redes especializadas. La calibración de la pista se realiza por vista: el vídeo se segmenta en cortes de cámara y cada vista trasera se calibra de forma independiente, ajustando las líneas del suelo en grabaciones cercanas con móvil y recalibrando fotograma a fotograma en grabaciones con paneo. La detección de jugadores emplea RTMO-t de Xenova para estimar la pose de ambos jugadores, y la identidad se resuelve a lo largo de todo el plano combinando movimiento y color de la indumentaria, sin identificación facial.

El rastreo de la pelota utiliza dos redes de pelota que se ejecutan sobre cada fotograma y sobre su copia con colores invertidos, de modo que una pelota blanca sobre cristal oscuro se detecta igual que una pelota oscura sobre pared clara. Un pequeño ranker aprendido puntúa los candidatos y se enlaza la mejor trayectoria a través de cada vista. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Detección de keypoints de la pista de squash y calibración automática de la vista trasera.
- Localización de los dos jugadores en el suelo en coordenadas métricas (metros).
- Rastreo de la pelota en fotogramas individuales y enlazado de trayectorias por vista.
- Funcionamiento con pelota negra y pelota blanca mediante procesamiento con inversión de color.
- Gestión de cortes de cámara y recalibración en grabaciones con paneo.
- Soporte de vídeo horizontal 16:9, grabaciones con móvil (incluidas verticales para pelota) y retransmisiones profesionales.
- Ejecución completamente offline tras la descarga, sin necesidad de fotograma de fondo ni de selección de modos.
- Generación de un fichero JSON de rally (`rally.json`) y visualización mediante `replay.html` en el navegador.
- No realiza identificación facial ni incluye identificadores personales en la distribución.

## Casos de uso

- Análisis táctico de partidos de squash: la pipeline procesa un clip de 0,2 a 120 segundos y produce posiciones de jugadores en metros y trayectoria de la pelota, lo que permite medir distancia a la T y patrones de movimiento en clubes sin infraestructura de vídeo dedicada.
- Retransmisión deportiva en directo: al soportar pistas de cristal profesionales y pelota blanca o negra, puede alimentar gráficos de repetición y estadísticas en directo sobre retransmisiones de torneos.
- Entrenamiento con grabaciones de móvil: la calibración por líneas del suelo y el recalibrado fotograma a fotograma permiten analizar vídeos grabados con teléfono, incluidos clips verticales (con posiciones de pelota únicamente).
- Aplicaciones de entrenamiento personal: el JSON de salida y el visor `replay.html` permiten construir herramientas de revisión de rallies para jugadores y entrenadores sin conexión a la nube.
- Investigación en visión deportiva: el conjunto de test de once fuentes con métricas publicadas (137 de 153 pelotas y 363 de 417 posiciones de jugador en v0.2.0) sirve como referencia reproducible para comparar métodos de rastreo.
- Automatización de estadísticas de liga: el procesado por lotes de clips con `analyze.py` y `summary.py` permite extraer métricas agregadas (tiempo cerca de la T, distancia recorrida) de múltiples partidos.
- Integración en pipelines de producción: al distribuirse en ONNX y Core ML con licencia Apache 2.0, puede desplegarse en servidores CPU o en portátiles Apple Silicon sin dependencias de servicios externos.

## Benchmarks y rendimiento

La model card publica resultados sobre un conjunto de test de once fuentes (tres pistas de cristal profesionales, tres pistas de club con cámara fija y cinco grabaciones con móvil, tres de ellas verticales), con etiquetado manual de un fotograma por segundo.

| Pelota a menos de 15 px (ancho 1920 px) | v0.1.1 | v0.2.0 |
|---|---:|---:|
| Pistas de cristal profesionales (El Gouna, Doha, Nueva York) | 0 / 63 | 62 / 63 |
| Cámaras de club (Bermuda, Rotterdam, Whyalla) | 42 / 47 | 42 / 47 |
| Móviles (dos horizontales y dos verticales) | 22 / 43 | 33 / 43 |
| Total de pelotas etiquetadas | 64 / 153 | 137 / 153 |
| Posición errónea reportada | 7 | 0 |
| Pelota reportada en 32 fotogramas etiquetados sin pelota | 3 | 1 |

| Jugadores con identidad correcta a menos de 60 px | v0.1.1 | v0.2.0 |
|---|---:|---:|
| Pistas de cristal profesionales (Doha, Nueva York) | 72 / 123 | 116 / 123 |
| Cámaras de club (Bermuda, Rotterdam) | 89 / 93 | 90 / 93 |
| Móvil en trípode, ambos jugadores con camiseta blanca y pantalón negro | 56 / 64 | 57 / 64 |
| Móvil en mano (Katowice) y cámara de club gran angular (Whyalla) | 56 / 107 | 100 / 107 |
| El Gouna (ninguna versión encontró pista) | 0 / 30 | 0 / 30 |
| Total de posiciones de jugador etiquetadas | 273 / 417 | 363 / 417 |

A una tolerancia de 5 px, los totales son 64 y 131 de 153 para pelota, y v0.1.1 supera a v0.2.0 en cámaras de club (42 frente a 38 de 47).

## Requisitos de hardware

- Tamaño del repositorio: aproximadamente 0,1 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU de consumo.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del paquete y el uso de MobileNetV4 y RTMO-t, es esperable que quepa en GPUs de consumo, aunque la model card no publica cifras.
- GPU recomendadas: no disponible. La model card indica que en un portátil Apple Silicon ONNX Runtime usa Core ML para las redes de pelota; en otras máquinas se ejecuta en CPU y es más lento.
- Cabe en GPU de consumo: sí, por tamaño del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (con Core ML en Apple Silicon), formatos ONNX y Core ML incluidos en el repositorio; scripts `analyze.py` y `summary.py` para ejecución local.
- Latencia y throughput estimados: el conjunto de test tardó entre tres y cinco veces su duración en un portátil Apple Silicon; en CPU es más lento. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SquashKit (skahessay/squash-replay) | Pipeline de visión para squash (keypoints, pose, pelota) | no disponible | no aplica | 137/153 pelotas y 363/417 jugadores en test propio | Apache 2.0 | Hugging Face, ONNX/Core ML/safetensors |
| Xenova/RTMO-t | Modelo de pose (base de SquashKit) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |
| timm/mobilenetv4_conv_medium.e500_r256_in1k | Backbone de clasificación (base de SquashKit) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face / timm |
| skahessay/squash-ball-s | Detector de pelota (componente de SquashKit) | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone de información sobre otros modelos comparables específicos de análisis de squash en la información proporcionada.

## Limitaciones y advertencias

- Los ajustes de pista de último recurso (`court-lock`) son aproximados: en el conjunto de test su peor línea estuvo a 46 px de la pintura a 1280 px de ancho (3,6 %), y el error en metros no se midió.
- Algunas vistas no obtienen pista: en El Gouna (pista de cristal filmada de noche) no se encontró ninguna. En 76 vistas de desarrollo, la calibración fue correcta en 65, ligeramente desviada en tres, no encontró nada en ocho y nunca fue claramente errónea.
- Fallos habituales: suelos de cristal oscuro con reflejos fuertes, planos generales de estadio, cámaras a ras de suelo o con ojo de pez, y vistas laterales.
- Pelota entre rallies: en tres tramos sin pelota en imagen, 80 de 900 fotogramas tuvieron una posición de pelota reportada.
- Indumentaria idéntica: con ambos jugadores con camiseta blanca y pantalón negro, se intercambiaron tres pares etiquetados.
- Rendimiento en móviles: v0.2.0 encuentra 33 de 43 pelotas en grabaciones con móvil frente a 62 de 63 en retransmisiones; el vídeo vertical solo obtiene posiciones de pelota.
- Velocidad: el conjunto de test tardó de tres a cinco veces su duración en un portátil Apple Silicon; en otras máquinas se ejecuta en CPU y es más lento.
- Cambios de escena: los desplazamientos de cámara, personas fuera de la pista, reflejos, pies ocultos o un tercer jugador pueden afectar al rastreo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- No se realizan identificaciones faciales ni se incluyen identificadores personales en la distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skahessay/squash-replay
- Modelo base de pose: https://huggingface.co/Xenova/RTMO-t
- Modelo base de keypoints de pista: https://huggingface.co/skahessay/squash-court-keypoint-s
- Modelo base de pelota: https://huggingface.co/skahessay/squash-ball-s
- Backbone MobileNetV4: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Paquete SquashKit: https://huggingface.co/skahessay/squashkit
