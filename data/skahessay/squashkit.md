# skahessay/squashkit

## Resumen

SquashKit es un toolkit de visión por computador de código abierto, desarrollado por el usuario skahessay, orientado al análisis automático de partidos de squash. A partir de una única cámara situada detrás de la pared trasera, el sistema calibra la pista, localiza la posición en el suelo de cada jugador en metros y sigue la trayectoria de la pelota, tanto si es negra como blanca. Es la base tecnológica del proyecto RallyIQ y la versión 0.2.0 añade el script `analyze.py`, que procesa cualquier pista con un solo comando.

El modelo no es una red neuronal única, sino un ensamblaje de varios componentes: un modelo de keypoint detection para la pista (`squash-court-keypoint-s`), un detector de pelota (`squash-ball-s`), el modelo de pose RTMO-t de Xenova para localizar a los jugadores y un backbone MobileNetV4 de timm. Los pesos se distribuyen en formato ONNX, CoreML y safetensors, con un tamaño de repositorio de 0,1 GB. La licencia es Apache 2.0 y el pipeline declarado en Hugging Face es `keypoint-detection`.

Su relevancia radica en que resuelve un problema práctico de análisis deportivo amateur y profesional sin necesidad de infraestructura de múltiples cámaras ni de sensores adicionales. La versión 0.2.0 mejora notablemente la detección de pelota en retransmisiones profesionales (62 de 63 frente a 0 de 63 en la versión anterior) y la identificación de jugadores (363 de 417 frente a 273 de 417), según los datos publicados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensamblaje de modelos: keypoint detection para pista, detector de pelota, RTMO-t (pose) y MobileNetV4 como backbone |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, CoreML, safetensors |

## Arquitectura y entrenamiento

SquashKit es un pipeline de visión por computador compuesto por varios modelos especializados. El componente de pista (`squash-court-keypoint-s`) realiza la detección de keypoints de la cancha y la calibración de la cámara; el componente de pelota (`squash-ball-s`) ejecuta dos redes de detección de pelota sobre cada fotograma y sobre su copia con colores invertidos, de modo que una pelota blanca sobre cristal oscuro se detecta igual que una pelota oscura sobre pared clara. Un pequeño ranker aprendido puntúa los candidatos y enlaza la mejor trayectoria a lo largo de cada vista. Para los jugadores se emplea RTMO-t de Xenova, un modelo de estimación de pose, y las identidades se resuelven a lo largo de todo el plano combinando movimiento y color de la ropa. El backbone MobileNetV4 de timm actúa como extractor de características.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que se trata de un modelo de visión y no de lenguaje. La innovación técnica destacable es el tratamiento dual de la pelota (fotograma original e invertido) y la calibración automática de la pista por vista, incluyendo recalibración fotograma a fotograma en cámaras con paneo. El autor indica que en la versión 0.2.0 se añadió un ajuste de pista de último recurso (`court-lock`) para vistas difíciles como las de Katowice y Whyalla.

## Capacidades

- Detección y seguimiento de la pelota de squash, tanto negra como blanca, en pistas de cristal, pistas de club y grabaciones con teléfono móvil.
- Calibración automática de la pista a partir de las líneas del suelo, con recalibración fotograma a fotograma en cámaras con paneo.
- Localización de los jugadores en el suelo en metros mediante el modelo de pose RTMO-t.
- Identificación de jugadores a lo largo de todo el plano combinando movimiento y color de la ropa, sin identificación facial.
- Segmentación del vídeo en cortes de cámara y calibración independiente de cada vista trasera.
- Procesamiento de vídeo en orientación horizontal y vertical (aunque en vertical solo se obtienen posiciones de pelota).
- Ejecución completamente offline tras la descarga del repositorio.
- Generación de un fichero JSON de análisis (`rally.json`) y visualización mediante `replay.html` en el navegador.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Análisis táctico de partidos amateur: el sistema procesa grabaciones de una sola cámara situada detrás de la pared trasera y genera posiciones de jugadores en metros y trayectoria de la pelota, lo que permite medir qué jugador pasa más tiempo cerca de la T y reconstruir patrones de movimiento.
- Retransmisiones profesionales: con 62 de 63 pelotas detectadas dentro de 15 px en pistas de cristal profesionales (El Gouna, Doha, Nueva York), el modelo es adecuado para extraer estadísticas automáticas de partidos televisados sin operadores humanos.
- Entrenamiento y corrección técnica en clubes: con 42 de 47 pelotas detectadas en cámaras de club fijas (Bermuda, Rotterdam, Whyalla), el toolkit permite a entrenadores revisar posicionamiento y desplazamientos de jugadores con material grabado con equipos sencillos.
- Análisis con teléfono móvil: la versión 0.2.0 detecta 33 de 43 pelotas en grabaciones con teléfono (dos horizontales y dos verticales), lo que abre el uso a jugadores que graban sus partidos con el móvil.
- Integración en pipelines de análisis deportivo automatizado: el script `analyze.py` acepta un vídeo y un rango temporal (`--start`, `--seconds`) y produce un JSON estructurado, fácil de integrar en sistemas de estadísticas o visualización web mediante `replay.html`.
- Investigación en visión por computador aplicada al deporte: el repositorio incluye los modelos base y los scripts de análisis, lo que permite reproducir los resultados publicados y adaptar los componentes a otras disciplinas de raqueta.
- Procesamiento offline en portátil: todo el pipeline funciona sin conexión tras la descarga, con soporte de ONNX Runtime y Core ML en Apple Silicon, lo que facilita su uso en entornos sin infraestructura de servidor.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden a un conjunto de test de once fuentes recopiladas después de congelar el diseño inicial: tres pistas de cristal profesionales, tres pistas de club con cámara fija y cinco grabaciones con teléfono (tres de ellas en vertical). Se etiquetó un fotograma por segundo manualmente.

| Pelota a menos de 15 px (ancho 1920 px) | v0.1.1 | v0.2.0 |
|---|---:|---:|
| Pistas de cristal profesionales: El Gouna, Doha, Nueva York | 0 / 63 | 62 / 63 |
| Cámaras de club: Bermuda, Rotterdam, Whyalla | 42 / 47 | 42 / 47 |
| Teléfonos: dos horizontales y dos verticales | 22 / 43 | 33 / 43 |
| Total de pelotas etiquetadas | 64 / 153 | 137 / 153 |
| Posición errónea reportada | 7 | 0 |
| Pelota reportada en 32 fotogramas etiquetados sin pelota | 3 | 1 |

| Jugadores con identidad correcta a menos de 60 px | v0.1.1 | v0.2.0 |
|---|---:|---:|
| Pistas de cristal profesionales: Doha, Nueva York | 72 / 123 | 116 / 123 |
| Cámaras de club: Bermuda, Rotterdam | 89 / 93 | 90 / 93 |
| Teléfono en trípode, ambos jugadores con camiseta blanca y pantalón negro | 56 / 64 | 57 / 64 |
| Teléfono en mano (Katowice) y cámara de club gran angular (Whyalla) | 56 / 107 | 100 / 107 |
| El Gouna, donde ninguna versión encontró pista | 0 / 30 | 0 / 30 |
| Total de posiciones de jugador etiquetadas | 273 / 417 | 363 / 417 |

A una tolerancia de 5 px (la de las tablas de v0.1), los totales son 64 y 131 de 153, y v0.1.1 supera a v0.2.0 en cámaras de club (42 frente a 38 de 47). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,1 GB y el pipeline ejecuta modelos de visión ligeros (RTMO-t, MobileNetV4, detectores de pelota), por lo que cabe en GPUs de gama media y en CPU.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que en un portátil con Apple Silicon el conjunto de test tardó entre tres y cinco veces su duración, con ONNX Runtime usando Core ML para las redes de pelota. En otras máquinas se usa la CPU y es más lento.
- Cabe en GPU de consumo: sí, dado el tamaño del repositorio (0,1 GB) y la naturaleza ligera de los modelos; no se enumeran modelos concretos.
- Opciones de despliegue: ONNX Runtime (con backend Core ML en Apple Silicon), Python 3.12 y FFmpeg como dependencias; los pesos están en ONNX, CoreML y safetensors.
- Latencia y throughput estimados: el autor indica que el conjunto de test tardó entre tres y cinco veces su duración en un portátil Apple Silicon; no se proporcionan cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de una comparativa con modelos alternativos de la misma categoría en la información proporcionada. El modelo se apoya en componentes conocidos (RTMO-t de Xenova y MobileNetV4 de timm) cuyos datos comparativos propios no se incluyen en la ficha. Se indica "no disponible" para la comparativa con alternativas.

## Limitaciones y advertencias

- Los ajustes de pista de último recurso (`court-lock`) son aproximados: en el conjunto de test su peor línea estuvo a 46 px de la pintura a 1280 px de ancho (3,6%). Un modelo de IA valoró 15 superposiciones muestreadas y las consideró aproximadamente correctas, pero ninguna persona las revisó y el error en metros no se midió.
- Algunas vistas no obtienen pista: El Gouna, una pista de cristal filmada de noche, no obtuvo calibración. En 76 vistas de desarrollo, la calibración fue correcta en 65, ligeramente desviada en tres, no encontró nada en ocho y nunca fue claramente errónea. Los fallos habituales son suelos de cristal oscuro con reflejos fuertes, planos generales de estadio, cámaras a ras de suelo o con ojo de pez y vistas laterales.
- Pelota entre rallies: en tres tramos sin pelota en vista, 80 de 900 fotogramas tuvieron una posición de pelota reportada.
- Equipación idéntica: con ambos jugadores con camiseta blanca y pantalón negro, se intercambiaron tres pares etiquetados.
- Teléfonos: v0.2.0 encuentra 33 de 43 pelotas en grabaciones con teléfono, frente a 62 de 63 en retransmisiones. El vídeo en vertical solo obtiene posiciones de pelota.
- Velocidad: el conjunto de test tardó entre tres y cinco veces su duración en un portátil Apple Silicon; en otras máquinas se usa la CPU y es más lento.
- Cambios de escena: un desplazamiento de cámara, personas fuera de la pista, reflejos, pies ocultos o un tercer jugador pueden afectar al análisis.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor indica que la versión publicada no incluye grabaciones, fotografías ni identificadores personales.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos en la detección de pelota (1 fotograma de 32 etiquetados sin pelota en v0.2.0) y de intercambio de identidades de jugadores.

## Enlaces

- Hugging Face: https://huggingface.co/skahessay/squashkit
- Modelo base de pose: https://huggingface.co/Xenova/RTMO-t
- Repositorio del modelo base de pista: https://huggingface.co/skahessay/squash-court-keypoint-s
- Repositorio del modelo base de pelota: https://huggingface.co/skahessay/squash-ball-s
- Backbone: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
