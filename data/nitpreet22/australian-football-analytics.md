# nitpreet22/australian-football-analytics

## Resumen

Los modelos `australian-football-analytics` son un conjunto de tres checkpoints publicados por el desarrollador independiente nitpreet22 como parte del proyecto footylab, una herramienta de línea de comandos para el análisis de partidos de fútbol australiano (Australian Football League, AFL). El paquete no contiene un modelo de lenguaje, sino tres componentes de visión por computador: un detector de objetos basado en RF-DETR Small, un extractor de puntos clave del terreno de juego también basado en RF-DETR, y un pequeño clasificador MobileNetV3-small que lee los números de las camisetas.

El problema que resuelve es el de la analítica deportiva automatizada: localizar jugadores, árbitros y balón en el vídeo de un partido, calibrar la geometría del campo (hasta 40 puntos clave nombrados) y asociar identidades a jugadores mediante el número de dorsal. Está pensado para integrarse en el pipeline de footylab, que combina seguimiento de objetos, calibración del terreno y lectura de dorsales.

Es relevante por su enfoque práctico y ligero: el lector de dorsales ocupa 3,9 MB y corre en CPU a unas 500 recortes por segundo en 4 núcleos, lo que lo hace desplegable en hardware modesto. La licencia Apache-2.0 y el uso de RF-DETR (también Apache-2.0) facilitan su reutilización. La contrapartida es que solo se ha validado en un estadio (el MCG) y en los equipamientos de un único partido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (deteccion de objetos); RF-DETR keypoint preview (puntos clave); MobileNetV3-small con cabezas de digitos (clasificador de dorsales) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch); el lector de dorsales es un diccionario con `backbone` y `state_dict` |

## Arquitectura y entrenamiento

El detector y el extractor de puntos clave son checkpoints de RF-DETR (Roboflow Detection Transformer), un detector basado en transformer con backbone DINOv2, ajustados finamente sobre imágenes de AFL. RF-DETR Small detecta jugadores, árbitros y balón, además de clases auxiliares que footylab ignora (`number_region`, `screen`, `others`, `Water-Boy`). El modelo de puntos clave localiza hasta 40 puntos nombrados del campo según el esquema de footylab. Ambos se cargan con `rfdetr.from_checkpoint(path)` desde rfdetr 1.12.1 o superior.

El clasificador de dorsales es una MobileNetV3-small inicializada con pesos ImageNet de torchvision (BSD-3-Clause) y equipada con cabezas de dígitos; pesa 3,9 MB y devuelve el número de camiseta de un recorte de la espalda del jugador o "ninguno legible". Los datos de entrenamiento proceden de tres conjuntos de Roboflow Universe con licencia CC BY 4.0: `afl player` (3.211 imágenes), `sport-keypoints` (versión 4, ampliación de sportscvanalysis/sport-keypoints) y `afl-keypoint-detection` (versión 2), más etiquetas propias del autor. El lector de dorsales se entrenó con 43.724 recortes etiquetados por Qwen3-VL-4B-Instruct como número legible y 15.804 como ninguno o incierto, extraídos del partido Melbourne v GWS (cuartos 1-3).

## Capacidades

- Detección de objetos en imágenes de partidos de AFL: jugadores, árbitros y balón.
- Detección de puntos clave del terreno de juego (hasta 40 puntos nombrados) para calibración geométrica del campo.
- Lectura de números de dorsal a partir de recortes de la espalda de los jugadores, con salida "ninguno legible".
- Integración con el pipeline de footylab: calibración de terreno, seguimiento de objetos y lectura de números.
- Ejecución en CPU para el lector de dorsales; GPU opcional para detector y puntos clave.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Seguimiento de jugadores en retransmisiones de AFL: el detector localiza a los jugadores en cada fotograma (unos 33-37 por fotograma en vistas amplias detrás de los palos) y footylab los enlaza en trayectorias.
- Calibración automática de la cámara: el modelo de puntos clave estima la geometría del campo con un error mediano de 2,0 m, que aflcv refina a 0,7-0,8 m en cámaras detrás de los palos y unos 1,5 m en cámara lateral.
- Identificación de jugadores por dorsal: el clasificador lee el número en la espalda para asociar identidades a las trayectorias, con unas 500 lecturas por segundo en 4 núcleos de CPU.
- Analítica táctica y mapas de posición: combinando detección y calibración se pueden generar mapas de posicionamiento de jugadores en coordenadas del campo.
- Detección de árbitros y personal auxiliar: el detector incluye clases de árbitros y `Water-Boy`, útiles para filtrar el análisis.
- Procesado por lotes de vídeo en servidores sin GPU: el lector de dorsales es lo bastante ligero para correr en CPU junto a un pipeline de vídeo.
- Investigación en visión deportiva: los checkpoints sirven como base para fine-tuning en otros deportes o estadios.

## Benchmarks y rendimiento

Datos medidos por el autor en footylab sobre un partido (Melbourne v GWS, ronda 1 de 2025, MCG), en fotogramas etiquetados manualmente y reservados:

| Componente | Metrica | Resultado |
|---|---|---|
| Puntos clave del terreno | Error mediano de suelo (solo puntos clave) | 2,0 m |
| Puntos clave del terreno | Error tras refinado con lineas pintadas (camaras tras los palos) | 0,7-0,8 m |
| Puntos clave del terreno | Error tras refinado (camara lateral) | aprox. 1,5 m |
| Detector | Jugadores detectados por fotograma (vistas amplias tras los palos) | 33-37 (36 en el campo) |
| Detector | Balon en vistas amplias | rara vez detectado |
| Lector de dorsales (197 recortes, 75 con numero legible) | Aciertos / errores / omitidos a probabilidad >= 0,9 | 47 / 2 / 26 |
| Lector de dorsales (122 recortes sin numero legible) | Falsas lecturas | 0 |
| Lector de dorsales (mismos recortes, Qwen3-VL-4B-Instruct) | Aciertos / errores / omitidos / falsas lecturas | 46 / 5 / 24 / 2 |
| Lector de dorsales | Throughput en CPU | aprox. 500 recortes/s en 4 nucleos |

## Requisitos de hardware

- Detector y puntos clave: GPU recomendada (el ejemplo de la model card usa `--device cuda`); no se especifica VRAM mínima.
- Lector de dorsales: CPU suficiente; unas 500 lecturas por segundo en 4 núcleos.
- GPU consumer: no se confirma compatibilidad con RTX 4090 u otras consumer, pero al tratarse de RF-DETR Small es plausible que quepan; no disponible como dato verificado.
- Despliegue: paquete `australian-football-analytics[cv]` de PyPI, con `huggingface_hub` para descargar los checkpoints; requiere rfdetr 1.12.1 o superior.
- Latencia y throughput: solo se documenta el del lector de dorsales (aprox. 500 recortes/s en 4 núcleos de CPU).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Notas |
|---|---|---|---|---|
| nitpreet22/australian-football-analytics | Deteccion + puntos clave + clasificador | no disponible | Apache-2.0 | Especifico de AFL, validado en un solo estadio |
| RF-DETR (base, Roboflow) | Detector de objetos | no disponible | Apache-2.0 | Modelo general sobre el que se fine-tunea este |
| Qwen3-VL-4B-Instruct | Modelo vision-lenguaje | 4B | Apache-2.0 | Usado como etiquetador y comparado en lectura de dorsales (peor en falsas lecturas) |

## Limitaciones y advertencias

- Validado únicamente en un estadio (el MCG) y con los equipamientos de un solo partido (Melbourne v GWS); la generalización a otros campos y camisetas no está demostrada.
- El balón rara vez se detecta en vistas amplias detrás de los palos.
- El lector de dorsales omite muchos números legibles (26 de 75 en la prueba) y solo es fiable a probabilidad alta.
- El error de calibración lateral (aprox. 1,5 m) es mayor que el de las cámaras tras los palos.
- Las imágenes de entrenamiento contienen metraje de retransmisión cuyos derechos pertenecen a los radiodifusores; la licencia CC BY 4.0 cubre las etiquetas, no el metraje.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- No se documentan sesgos, riesgos de alucinación ni cuantizaciones disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nitpreet22/australian-football-analytics
- Repositorio footylab: https://github.com/nitpreet22/australian-football-analytics
- RF-DETR: https://github.com/roboflow/rf-detr
- Dataset detector (afl player): https://universe.roboflow.com/nitpreets-workspace/afl-player
- Dataset puntos clave (sport-keypoints): https://universe.roboflow.com/nitpreets-workspace/sport-keypoints-d8fmg
- Dataset puntos clave original: https://universe.roboflow.com/sportscvanalysis/sport-keypoints
- Dataset puntos clave (afl-keypoint-detection): https://universe.roboflow.com/aeyron/afl-keypoint-detection
- Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
