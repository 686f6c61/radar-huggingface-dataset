# skahessay/squash-replay

## Resumen

SquashKit (repositorio `skahessay/squash-replay`) es un conjunto de modelos de visión por computador orientado al análisis automático de partidos de squash, desarrollado por el usuario `skahessay` como motor del proyecto RallyIQ. El paquete integra detección de la cancha, seguimiento de jugadores y seguimiento de la pelota a partir de una única cámara situada detrás del fondo de la pista, sin necesidad de calibrar manualmente la escena ni de disponer de un fotograma de fondo limpio.

La versión 0.2.0 del pipeline combina varios modelos base: `Xenova/RTMO-t` para estimación de pose de los jugadores, `timm/mobilenetv4_conv_medium.e500_r256_in1k` como backbone de las redes de pelota y dos modelos propios anteriores (`squash-court-keypoint-s` y `squash-ball-s`). Los pesos se distribuyen en formato ONNX, Core ML y safetensors, con el repositorio ocupando aproximadamente 0,1 GB.

Su relevancia actual radica en que resuelve un problema práctico poco cubierto por la visión comercial estándar: analizar partidos de squash grabados con móviles o cámaras de club, no solo retransmisiones profesionales, y producir coordenadas métricas de jugadores y trayectoria de la pelota. El modelo está publicado bajo licencia Apache 2.0, lo que permite uso comercial y modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computador con múltiples componentes: RTMO-t (estimación de pose), MobileNetV4 como backbone de detección de pelota, redes de keypoints de cancha; ejecución en ONNX Runtime y Core ML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (distribución en ONNX, Core ML y safetensors) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, Core ML, safetensors |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | keypoint-detection |
| Modelos base | skahessay/squash-court-keypoint-s, skahessay/squash-ball-s, timm/mobilenetv4_conv_medium.e500_r256_in1k, Xenova/RTMO-t |

## Arquitectura y entrenamiento

El sistema es un pipeline modular de visión por computador, no un modelo único. La detección de la cancha se realiza calibrando cada vista tras segmentar el vídeo en cortes de cámara; las vistas de fondo se ajustan a partir de las líneas pintadas del suelo, y las vistas de móvil con paneo se recalibran fotograma a fotograma. Los jugadores se localizan con el modelo de pose RTMO-t de Xenova, y la identidad de cada uno se decide a lo largo del plano combinando movimiento y color de la ropa, sin reconocimiento facial.

La detección de la pelota emplea dos redes (una para pelota negra y otra para pelota blanca) que se ejecutan sobre cada fotograma y sobre su versión con colores invertidos, con el objetivo de detectar pelotas blancas sobre cristal oscuro y pelotas oscuras sobre pared clara. Un pequeño ranker aprendido puntúa los candidatos y se enlaza la trayectoria óptima a lo largo de cada vista. El backbone de estas redes es MobileNetV4 (`mobilenetv4_conv_medium.e500_r256_in1k`).

No se han publicado datos sobre el número de tokens o muestras de entrenamiento, composición del dataset ni si hubo ajuste fino con refuerzo. La model card menciona que el conjunto de test se construyó con once fuentes recopiladas después de congelar el diseño inicial, y que ningún modelo ni umbral se ajustó a ese conjunto.

## Capacidades

- Detección y calibración automática de la cancha de squash a partir de líneas del suelo, con soporte para vistas de fondo, vistas de móvil con paneo y recálculo fotograma a fotograma.
- Estimación de pose de dos jugadores mediante RTMO-t y asignación de identidad estable a lo largo del plano por movimiento y color de ropa.
- Seguimiento de la pelota en dos variantes (pelota negra y pelota blanca) con inversión de color para manejar fondos oscuros y claros.
- Enlace de trayectorias de pelota mediante un ranker aprendido que puntúa candidatos por fotograma.
- Posicionamiento de jugadores en coordenadas métricas sobre el suelo de la pista.
- Funcionamiento offline tras la descarga, sin necesidad de fotograma de fondo ni de selección de modos.
- Procesamiento de vídeo de 0,2 a 120 segundos por ejecución.
- Generación de un archivo `rally.json` con la trayectoria y las posiciones, más un `summary.py` para resumirlo y un visor `replay.html` para visualizar el movimiento de los jugadores.
- No realiza identificación facial ni almacena datos personales en la distribución.

## Casos de uso

- **Análisis de partidos amateur grabados con móvil**: el pipeline está diseñado para vídeos de club y grabaciones de teléfono, incluyendo vídeo en vertical (aunque en ese caso solo devuelve posiciones de pelota). Se usaría para medir tiempo cerca de la T, distancia recorrida o patrones de movimiento de jugadores en partidos no profesionales.
- **Análisis de retransmisiones profesionales**: sobre pistas de cristal profesionales (El Gouna, Doha, New York) el modelo detecta 62 de 63 pelotas etiquetadas dentro de 15 px a 1920 px de ancho, lo que permite extraer estadísticas de rally a partir de emisiones televisivas.
- **Generación de estadísticas de rally**: el archivo `rally.json` y el resumen (`summary.py`) permiten calcular métricas como tiempo de posesión por jugador, distancia a la T o trayectorias de pelota, útiles para entrenadores y analistas.
- **Visualización interactiva de jugadas**: el visor `replay.html` carga el JSON de rally y muestra el movimiento de los jugadores sobre la pista, útil para revisión táctica o para demostraciones en clubes.
- **Automatización de anotación de vídeo deportivo**: el modelo puede integrarse en un pipeline de procesado por lotes que recibe vídeos de un club y produce anotaciones automáticas de posiciones de jugadores y pelota, reduciendo el etiquetado manual.
- **Investigación en visión deportiva**: al ser un pipeline modular con pesos abiertos (Apache 2.0) y modelos base conocidos, sirve como punto de partida para experimentos en seguimiento de pelota pequeña, calibración de cancha con una sola cámara y reidentificación de jugadores por color de ropa.
- **Detección de pelota en condiciones difíciles**: la doble red con inversión de color permite manejar pelotas blancas sobre cristal oscuro y pelotas negras sobre pared clara, escenario habitual en pistas de squash de club.

## Benchmarks y rendimiento

La model card publica resultados sobre un conjunto de test de once fuentes (tres pistas de cristal profesionales, tres cámaras de club fijas y cinco grabaciones de móvil, tres de ellas en vertical), con etiquetado manual a un fotograma por segundo. Se compara la versión 0.1.1 con la 0.2.0.

| Pelota dentro de 15 px a 1920 px de ancho | v0.1.1 | v0.2.0 |
|---|---:|---:|
| Pistas de cristal profesionales (El Gouna, Doha, New York) | 0 / 63 | 62 / 63 |
| Cámaras de club (Bermuda, Rotterdam, Whyalla) | 42 / 47 | 42 / 47 |
| Móviles (dos horizontales y dos verticales) | 22 / 43 | 33 / 43 |
| Total de pelotas etiquetadas | 64 / 153 | 137 / 153 |
| Posición incorrecta reportada | 7 | 0 |
| Pelota reportada en 32 fotogramas etiquetados sin pelota | 3 | 1 |

| Jugadores con identidad correcta dentro de 60 px | v0.1.1 | v0.2.0 |
|---|---:|---:|
| Pistas de cristal profesionales (Doha, New York) | 72 / 123 | 116 / 123 |
| Cámaras de club (Bermuda, Rotterdam) | 89 / 93 | 90 / 93 |
| Móvil en trípode, ambos jugadores con camiseta blanca y pantalón negro | 56 / 64 | 57 / 64 |
| Móvil en mano (Katowice) y cámara de club gran angular (Whyalla) | 56 / 107 | 100 / 107 |
| El Gouna, donde ninguna versión encontró cancha | 0 / 30 | 0 / 30 |
| Total de posiciones de jugador etiquetadas | 273 / 417 | 363 / 417 |

A tolerancia de 5 px, los totales son 64 y 131 de 153 pelotas; en cámaras de club, v0.1.1 obtiene 42 frente a 38 de 47 de v0.2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa ~0,1 GB y los modelos son de tipo MobileNetV4 y RTMO-t, por lo que el consumo esperado es bajo, aunque no se publica una cifra concreta.
- GPU recomendadas: no disponible. La model card menciona que en un portátil con Apple Silicon el conjunto de test tardó entre tres y cinco veces su duración, usando Core ML para las redes de pelota a través de ONNX Runtime.
- En otras máquinas se ejecuta en CPU y es más lento.
- Cabe en GPU de consumo: no confirmado explícitamente, pero el tamaño del repositorio (0,1 GB) y el uso de MobileNetV4 y RTMO-t sugieren que es viable en GPU de consumo; no se especifica modelo concreto.
- Opciones de despliegue: ONNX Runtime (con Core ML en Apple Silicon) y ejecución local mediante el script `analyze.py` del paquete SquashKit. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el conjunto de test tardó de tres a cinco veces su duración en un portátil Apple Silicon; en CPU es más lento. No se publican cifras de throughput.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos equivalentes de seguimiento de squash en la información proporcionada. Los modelos base utilizados (RTMO-t, MobileNetV4) son componentes conocidos, pero no se ofrecen métricas comparativas frente a alternativas de seguimiento de pelota o de jugadores en squash.

| Modelo | Tipo | Licencia | Disponibilidad |
|---|---|---|---|
| SquashKit (skahessay/squash-replay) | Pipeline de visión para squash | Apache 2.0 | Hugging Face, ~0,1 GB |
| Xenova/RTMO-t | Pose estimation (componente) | no disponible en la información | Hugging Face |
| timm/mobilenetv4_conv_medium.e500_r256_in1k | Backbone de visión (componente) | no disponible en la información | timm / Hugging Face |

## Limitaciones y advertencias

- **Ajustes de cancha de último recurso aproximados**: el campo `shots[].method` indica cómo se calibró cada vista. El método `court-lock` no confirma el ajuste contra las líneas pintadas; en el conjunto de test su peor línea estuvo a 46 px de la pintura a 1280 px de ancho (3,6 %). Un modelo de IA valoró 15 superposiciones muestreadas y las consideró aproximadamente correctas, pero ninguna persona las revisó y el error en metros no se midió.
- **Sin cancha en algunas vistas**: El Gouna, pista de cristal filmada de noche, no obtuvo calibración. En 76 vistas de desarrollo, la calibración fue correcta en 65, ligeramente desviada en tres, no encontró nada en ocho y nunca fue claramente errónea. Los fallos habituales son suelos de cristal oscuro con reflejos fuertes, planos generales de estadio, cámaras a ras de suelo o con ojo de pez, y vistas laterales.
- **Pelota entre rallies**: en tres tramos sin pelota en escena, 80 de 900 fotogramas tuvieron una posición de pelota reportada.
- **Ropa idéntica**: cuando ambos jugadores visten camiseta blanca y pantalón negro, tres pares etiquetados aparecieron intercambiados.
- **Móviles**: v0.2.0 encuentra 33 de 43 pelotas en grabaciones de móvil, frente a 62 de 63 en retransmisiones. El vídeo en vertical solo devuelve posiciones de pelota.
- **Velocidad**: el conjunto de test tardó de tres a cinco veces su duración en un portátil Apple Silicon; en otras máquinas se ejecuta en CPU y es más lento.
- **Cambios de escena**: los cambios de cámara, personas fuera de la pista, reflejos, pies ocultos o un tercer jugador pueden afectar al seguimiento.
- **Riesgo de alucinación**: no aplica en el sentido habitual de modelos de lenguaje; el riesgo equivalente es reportar una pelota o un jugador en una posición incorrecta, algo que la versión 0.2.0 reduce a cero posiciones incorrectas de pelota en el conjunto de test.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la información proporcionada.
- **Caveat para producción**: el pipeline asume una vista horizontal de la pista desde detrás del fondo; vistas laterales, verticales o con ojo de pez reducen la fiabilidad. En producción conviene validar el campo `method` de calibración y filtrar vistas con `court-lock` si la precisión métrica es crítica.

## Enlaces

- Hugging Face: https://huggingface.co/skahessay/squash-replay
- Modelo base RTMO-t: https://huggingface.co/Xenova/RTMO-t
- Repositorio del paquete SquashKit: `hf download skahessay/squashkit --revision v0.2.0` (según la model card)
- Visor de rallies: `replay.html` incluido en el paquete SquashKit
