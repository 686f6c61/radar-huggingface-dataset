# skahessay/squashkit

## Resumen

SquashKit es un toolkit de visión por computador de código abierto orientado al análisis de partidos de squash, desarrollado por el usuario de Hugging Face `skahessay` como base tecnológica del proyecto RallyIQ. No es un modelo generativo de lenguaje, sino un conjunto de redes especializadas (detección de keypoints de pista, detección de jugadores mediante pose y seguimiento de pelota) empaquetadas con scripts de análisis (`analyze.py`, `summary.py`) y un visor HTML (`replay.html`). Su objetivo es medir métricas deportivas como el tiempo que cada jugador pasa cerca de la "T" o el recorrido en metros, a partir de una única cámara situada detrás de la pared trasera.

La versión 0.2.0 amplía la cobertura a pistas de club, grabaciones con móvil (incluido vídeo en vertical para la pelota) y retransmisiones profesionales, con pelota negra o blanca. Sobre once fuentes fuera del conjunto de desarrollo, detecta 137 de 153 pelotas etiquetadas frente a 64 en la versión 0.1.1, y coloca correctamente la identidad de 363 de 417 posiciones de jugador frente a 273. El repositorio ocupa 0,1 GB y se distribuye en formatos ONNX, Core ML y safetensors bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de visión por computador: calibración de pista, pose (RTMO-t), detección de pelota (dos redes + ranker aprendido) y asociación de identidades |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa clips de 0,2 a 120 segundos) |
| Tipos de cuantización | no disponible (se distribuyen pesos ONNX, Core ML y safetensors; no se detallan niveles de cuantización) |
| Idiomas soportados | no disponible (tarea de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, Core ML, safetensors |
| Pipeline | keypoint-detection |
| Librería | onnx |
| Modelos base | skahessay/squash-court-keypoint-s, skahessay/squash-ball-s, timm/mobilenetv4_conv_medium.e500_r256_in1k, Xenova/RTMO-t |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

SquashKit integra varios componentes especializados en lugar de una red única. La calibración de pista divide el clip en cortes de cámara y ajusta cada vista trasera por separado: las vistas cercanas de móvil se ajustan a partir de las líneas del suelo y una cámara con paneo se recalibra fotograma a fotograma. La detección de jugadores emplea el modelo de pose RTMO-t (base `Xenova/RTMO-t`) para localizar a ambos jugadores, y la identidad se decide a lo largo de todo el plano combinando movimiento y color de la ropa; no se realiza identificación facial. La pelota se detecta con dos redes que operan sobre cada fotograma y sobre su copia con colores invertidos, de modo que una pelota blanca sobre cristal oscuro se asemeja a una pelota oscura sobre pared clara; un pequeño ranker aprendido puntúa los candidatos y se enlaza la mejor trayectoria en cada vista.

El modelo base de detección de pelota y el de keypoints de pista aparecen como `skahessay/squash-ball-s` y `skahessay/squash-court-keypoint-s`, y se referencia `timm/mobilenetv4_conv_medium.e500_r256_in1k` como backbone de visión. La model card no detalla el número de tokens, la composición del dataset de entrenamiento ni si se aplicó RLHF/DPO (no aplicable en este dominio). Sí describe el protocolo de evaluación: once fuentes recopiladas después de congelar el diseño, con etiquetado manual a un fotograma por segundo sobre 18 rallies y cuatro tramos entre rallies, sin ajustar modelos ni umbrales a ese conjunto.

## Capacidades

- Calibración automática de la pista de squash a partir de vídeo en formato apaisado 16:9 grabado desde detrás de la pista.
- Detección de keypoints de la pista y de las líneas del suelo.
- Detección y seguimiento de ambos jugadores mediante pose (RTMO-t), con asociación de identidad por movimiento y color de ropa.
- Seguimiento de la pelota con detección sobre imagen original e invertida en color, válido para pelota negra o blanca.
- Enlace de trayectorias de pelota por vista mediante un ranker aprendido.
- Segmentación del vídeo en cortes de cámara y recalibración por vista.
- Modo degradado: si no se detecta pista (vídeo no 16:9 o sin vista de pista), devuelve solo posiciones de pelota.
- Soporte de vídeo en vertical para la detección de pelota.
- Ejecución totalmente offline tras la descarga, sin grabaciones, fotografías ni identificadores personales en la release.
- Salida en JSON (`rally.json`) y visor HTML (`replay.html`) para inspeccionar el movimiento de los jugadores.
- No realiza identificación facial.

## Casos de uso

- Análisis táctico de partidos profesionales: procesar retransmisiones de pistas de cristal (El Gouna, Doha, Nueva York) para obtener posiciones de jugador en metros y tiempo cerca de la "T", con 62 de 63 pelotas detectadas dentro de 15 px en la evaluación publicada.
- Seguimiento de jugadores en pistas de club: grabar con cámara fija desde detrás de la pista y ejecutar `analyze.py` para obtener trayectorias e identidades; en el conjunto de prueba se colocaron 90 de 93 posiciones de jugador en cámaras de club (Bermuda, Rotterdam).
- Análisis de grabaciones con móvil: clips en apaisado o vertical con la pelota localizada (33 de 43 pelotas en móvil), útil para entrenadores que graban sesiones con el teléfono.
- Métricas de rendimiento físico: el pipeline coloca a los jugadores en el suelo en metros, lo que permite calcular distancia recorrida y ocupación de zonas de la pista a partir de `rally.json`.
- Revisión visual interactiva: abrir `replay.html` en el navegador y cargar el JSON para inspeccionar el movimiento de los jugadores antes de compartir conclusiones con el cuerpo técnico.
- Procesado por lotes en local: ejecutar `analyze.py` sobre clips de 0,2 a 120 segundos sin conexión, con scripts propios encima del JSON de salida.
- Demostración sin vídeo: `summary.py demo.json --gap-cm 0` ejecuta un ejemplo de diez segundos incluido en el repositorio para validar la instalación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre once fuentes fuera del conjunto de desarrollo (etiquetado manual a 1 fotograma por segundo):

| Pelota dentro de 15 px a 1920 px de ancho | v0.1.1 | v0.2.0 |
|---|---:|---:|
| Pistas profesionales de cristal (El Gouna, Doha, Nueva York) | 0 / 63 | 62 / 63 |
| Cámaras de club (Bermuda, Rotterdam, Whyalla) | 42 / 47 | 42 / 47 |
| Móviles (dos apaisados y dos verticales) | 22 / 43 | 33 / 43 |
| Total de pelotas etiquetadas | 64 / 153 | 137 / 153 |
| Posición incorrecta reportada | 7 | 0 |
| Pelota reportada en 32 fotogramas etiquetados sin pelota | 3 | 1 |

| Jugadores con identidad correcta dentro de 60 px | v0.1.1 | v0.2.0 |
|---|---:|---:|
| Pistas profesionales de cristal (Doha, Nueva York) | 72 / 123 | 116 / 123 |
| Cámaras de club (Bermuda, Rotterdam) | 89 / 93 | 90 / 93 |
| Móvil en trípode, ambos con camiseta blanca y pantalón negro | 56 / 64 | 57 / 64 |
| Móvil en mano (Katowice) y cámara de club gran angular (Whyalla) | 56 / 107 | 100 / 107 |
| El Gouna, donde ninguna versión encontró pista | 0 / 30 | 0 / 30 |
| Total de posiciones de jugador etiquetadas | 273 / 417 | 363 / 417 |

A tolerancia de 5 px (la de las tablas de v0.1), los totales son 64 y 131 de 153, y v0.1.1 supera a v0.2.0 en cámaras de club (42 frente a 38 de 47).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio completo ocupa 0,1 GB, lo que sugiere requisitos de memoria muy reducidos para inferencia.
- GPU recomendadas: no se especifican modelos concretos. La model card indica que en un portátil Apple Silicon ONNX Runtime usa Core ML para las redes de pelota; en otras máquinas se ejecuta en CPU y es más lento.
- Cabe en GPU de consumo: no disponible como afirmación explícita; por el tamaño del repositorio y el uso de Core ML/CPU, es compatible con equipos sin GPU dedicada.
- Velocidad: el conjunto de prueba tardó entre tres y cinco veces su duración en un portátil Apple Silicon.
- Opciones de despliegue: scripts Python 3.12 con `huggingface_hub`, `requirements.txt` del repositorio, ONNX Runtime (con Core ML en Apple Silicon) y FFmpeg como dependencia del sistema.
- No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este pipeline de visión).

## Comparativa con modelos similares

No se han publicado comparativas con otros toolkits de análisis de squash en la información disponible. La única comparación interna es con la versión anterior del propio proyecto (v0.1.1), recogida en la sección de benchmarks.

| Modelo | Tipo | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|
| SquashKit v0.2.0 | Pipeline de visión (pose + pelota + calibración) | Apache 2.0 | Hugging Face, 0,1 GB | 137/153 pelotas, 363/417 jugadores |
| SquashKit v0.1.1 | Versión anterior del mismo pipeline | Apache 2.0 | Referenciada en la model card | 64/153 pelotas, 273/417 jugadores |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los ajustes de pista de último recurso (`court-lock`) son aproximados: no se confirman contra las líneas pintadas y su peor línea se desvió 46 px sobre 1280 px de ancho (3,6 %) en el conjunto de prueba. La validación la hizo un modelo de IA sobre 15 superposiciones muestreadas, sin revisión humana ni medición del error en metros.
- No se detecta pista en algunas vistas: El Gouna (cristal de noche) no obtuvo calibración. Sobre 76 vistas de desarrollo, la calibración fue correcta en 65, ligeramente desviada en 3, no encontró nada en 8 y nunca fue claramente errónea. Fallan habitualmente suelos de cristal oscuro con reflejos fuertes, planos anchos de estadio, cámaras a ras de suelo o con ojo de pez y vistas laterales.
- Pelota entre rallies: en tres tramos sin pelota en imagen, 80 de 900 fotogramas tuvieron una posición de pelota reportada.
- Equipación idéntica: con ambos jugadores de camiseta blanca y pantalón negro se intercambiaron tres pares etiquetados.
- Móviles: se detectan 33 de 43 pelotas en grabaciones con teléfono frente a 62 de 63 en retransmisiones. El vídeo en vertical solo obtiene posiciones de pelota.
- Cambios de escena: desplazamientos de cámara, personas fuera de la pista, reflejos, pies ocultos o un tercer jugador pueden afectar al seguimiento (la model card corta la enumeración en este punto).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se han documentado restricciones adicionales.
- No se realiza identificación facial, lo que limita el uso a métricas de movimiento y posición.

## Enlaces

- Hugging Face: https://huggingface.co/skahessay/squashkit
- Modelo base de keypoints de pista: https://huggingface.co/skahessay/squash-court-keypoint-s
- Modelo base de pelota: https://huggingface.co/skahessay/squash-ball-s
- Modelo de pose RTMO-t: https://huggingface.co/Xenova/RTMO-t
- Backbone MobileNetV4: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
- Visor de replay incluido en el repositorio: `replay.html` (dentro del directorio descargado con `hf download`)
