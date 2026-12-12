# skahessay/squashkit

## Resumen

SquashKit es un toolkit de visión por computador de código abierto orientado al análisis de partidos de squash. Lo desarrolla el autor `skahessay` como base del sistema RallyIQ, y su objetivo es medir de forma automática la posición de los jugadores y de la bola a partir de una única cámara situada detrás del cristal trasero de la pista. El paquete agrupa siete redes neuronales que cubren la detección de la pista (Court Lock), la localización de los jugadores y el seguimiento de la bola, y ofrece tanto un pipeline offline ("Replay") como un modo ligero para superposiciones en directo ("Live").

La relevancia del proyecto está en que convierte una grabación de vídeo convencional en datos estructurados en metros sobre el plano de la pista, incluyendo la métrica T-Distance (distancia de cada jugador a la T). No es un modelo de lenguaje: es un conjunto de detectores de keypoints y objetos empaquetados en formato ONNX y Core ML, con pesos safetensors para experimentación en PyTorch. El repositorio ocupa unos 0,1 GB y se distribuye bajo licencia Apache 2.0.

La versión v0.1.1 añade una demo reproducible, una comparación configurable de T-Distance y los ficheros de despliegue de Court Lock, manteniendo sin cambios las siete redes respecto a v0.1. La información pública no detalla parámetros totales ni longitud de contexto (no aplica), por lo que varios campos de la ficha figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de siete redes de visión (detección de keypoints de pista, detección de jugadores y seguimiento de bola); el modelo base de bola deriva de timm/mobilenetv4_conv_medium.e500_r256_in1k |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y Core ML; el modelo base de bola aparece como quantized) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, Core ML (.mlpackage), safetensors (carpeta pytorch) |

## Arquitectura y entrenamiento

SquashKit no es una única red, sino un sistema de siete redes de visión que colaboran en cadena. Court Lock estima los keypoints de la pista y calcula una transformación proyectiva 3×3 que convierte metros de suelo en píxeles de imagen, con el origen en la esquina frontal izquierda y la T situada en (3,2; 5,465) metros. Sobre esa referencia, dos detectores de jugador combinan sus salidas para localizar los pies en el suelo y expresar la posición en metros. El seguimiento de bola usa una red de cinco fotogramas que, además, contrasta píxeles locales frente a un fondo mediano construido con fotogramas anteriores y comprueba si las mediciones vecinas apoyan cada candidato.

El modelo de bola original de tres fotogramas (`squash-ball-s`) podía perder la bola cuando rodaba por el suelo; la versión Replay añade la ventana de cinco fotogramas y las comprobaciones de consistencia para mitigarlo. El runner construye un fondo mediano a partir de fotogramas previos (se recomiendan al menos 22 segundos de la misma vista), remuestrea el segmento a 30 fps y un ancho de 1920 píxeles. La carpeta `pytorch` incluye definiciones y pesos safetensors del ancla de jugador y de la red de bola de cinco fotogramas, lo que permite experimentar con reentrenamiento. No se detallan en la información disponible el número de tokens ni la composición exacta de los datasets de entrenamiento.

## Capacidades

- Detección de keypoints de la pista de squash y cálculo de la homografía suelo-imagen (Court Lock).
- Localización de hasta dos jugadores por fotograma, con posición de pies en píxeles, punto en metros, confianza y T-Distance.
- Seguimiento de la bola en píxeles de imagen mediante ventana de cinco fotogramas y validación contra fondo previo.
- Cálculo de la métrica T-Distance: tiempo y número de fotogramas en que cada jugador está más cerca de la T.
- Modo "ball-only" para entrenamientos individuales o cuando falla Court Lock.
- Procesamiento offline de segmentos de 0,2 a 60 segundos y modo "Live" para superposiciones en el navegador con estimación por fotograma.
- Salida estructurada en JSON (transformación proyectiva, jugadores, bola, puntuaciones de decisión).
- Visor HTML (`replay.html`) para explorar las mediciones de forma local.
- Exportación a Core ML para clientes nativos y a ONNX para despliegue multiplataforma.
- No soporta tool calling, agentes ni capacidades multilingües: es un sistema puramente visual.

## Casos de uso

- Análisis táctico de partidos: procesar una grabación completa con el pipeline Replay para obtener, fotograma a fotograma, la posición en metros de ambos jugadores y calcular quién pasó más tiempo cerca de la T, útil para entrenadores que preparan informes post-partido.
- Entrenamientos individuales: con `--ball-only`, el sistema sigue la bola aunque Court Lock falle, lo que permite analizar drills de golpeo sin necesidad de dos jugadores en pista.
- Superposición en directo para retransmisión: el modo Live usa `court.onnx`, `player.onnx` y opcionalmente `ball-v01.onnx` para dibujar posiciones, T-Distance y cobertura sobre el vídeo en el navegador, con análisis que permanece en el dispositivo.
- Aplicación nativa de club: integrando los paquetes Core ML (incluido `CourtKeypointModel.mlpackage.zip`) en una app iOS o macOS para medir sesiones sin subir vídeo a la nube.
- Investigación en visión deportiva: la carpeta `pytorch` con safetensors permite reentrenar el ancla de jugador o la red de bola de cinco fotogramas sobre nuevos datasets y comparar variantes.
- Automatización de estadísticas de liga: el JSON de salida (con `court_to_pixel`, `players` y `ball`) se puede ingerir en un pipeline de datos para generar métricas agregadas de cobertura y dominio de pista por jugador.
- Herramientas de arbitraje asistido: la T-Distance y las posiciones en metros sirven como apoyo objetivo en revisiones de jugadas, aunque el propio autor aclara que los relojes comparan distancias y no determinan quién ganó el rally.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 0,1 GB y las redes son ligeras (el modelo base de bola deriva de MobileNetV4 conv medium), por lo que es plausible su ejecución en CPU, aunque no se confirma.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el diseño con ONNX y Core ML sugiere despliegue en CPU, GPU integrada o Neural Engine de Apple.
- Opciones de despliegue: ONNX Runtime (ficheros `.onnx`), Core ML (`.mlpackage`), scripts Python (`from_video.py`, `replay.py`) y visor HTML local. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El modo Live "salta fotogramas bajo carga" en el navegador, lo que indica que el rendimiento depende del dispositivo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de seguimiento de squash en la documentación proporcionada. Como referencia de la misma familia, el propio autor publica los modelos base `skahessay/squash-ball-s` (detección de bola de tres fotogramas) y `skahessay/squash-court-keypoint-s` (Court Lock), que SquashKit integra y amplía; el modelo de bola parte de `timm/mobilenetv4_conv_medium.e500_r256_in1k`. No hay datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Requiere una vista fija en horizontal de la pista, con dos jugadores y marcas de suelo visibles; los cortes de cámara obligan a iniciar un nuevo segmento con su propio fondo.
- Necesita al menos tres segundos de la misma vista antes del segmento (se recomiendan 22) para construir el fondo mediano; los dos primeros y los dos últimos fotogramas carecen de ventana de bola completa.
- Las puntuaciones de decisión no están calibradas, por lo que no deben interpretarse como probabilidades.
- Una bola en vuelo no se puede mapear a 3D con la transformación de suelo; solo se obtiene su punto en píxeles.
- Los relojes de T-Distance comparan distancias y no determinan el ganador del rally; las mediciones ausentes quedan como huecos.
- El modo Live tiene características de rendimiento y precisión distintas (y peores) que el pipeline Replay offline.
- No se documentan sesgos ni riesgos de alucinación al no ser un modelo generativo, pero la precisión depende de la calidad de la imagen, la iluminación y la oclusión de jugadores o bola.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los modelos base y de las dependencias (FFmpeg se instala por separado).
- La información pública no detalla parámetros, datasets de entrenamiento ni métricas de error, lo que dificulta evaluar su robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skahessay/squashkit
- Modelo base de bola: https://huggingface.co/skahessay/squash-ball-s
- Modelo base de keypoints de pista (Court Lock): https://huggingface.co/skahessay/squash-court-keypoint-s
- Modelo base de timm: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r256_in1k
