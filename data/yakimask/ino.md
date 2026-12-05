# Yakimask/ino

## Resumen

Ino es un sistema de robótica de navegación y exploración autonoma desarrollado por el usuario Yakimask, que combina un modelo computacional del circuito neuronal de la mosca (LPLC2) con un pipeline de visión por computador basado en una única cámara para construir mapas de ocupación de interiores sin mapa previo. No se trata de un modelo de lenguaje ni de una red neuronal profunda entrenada con grandes corpus, sino de un controlador bioinspirado que implementa ecuaciones de circuitos neuronales de insectos documentados en la literatura (Zhao & Xi para detección de looming, Mussells Pires et al. para el steering del complejo central) junto con heurísticas geométricas de proyección de imagen a suelo.

El sistema resuelve el problema de exploración y mapeo de interiores (SLAM simplificado a mapping de rejilla) usando exclusivamente una cámara monocular de 320×180 píxeles montada a 1,6 m de altura con inclinación de 50° hacia abajo. La relevancia radica en su enfoque minimalista: no requiere LiDAR, ni odometría externa, ni modelos de lenguaje, y demuestra que circuitos neuronales de insectos pueden transferirse a tareas de navegación robótica con resultados medibles (95,9 % de cobertura de suelo transitable, 0 colisiones en 480 s de recorrido).

El repositorio tiene 0 GB de tamaño, 0 descargas y 0 likes en el momento de la consulta, y la model card está redactada íntegramente en japonés. El nombre "Ino" homenajea a Ino Tadataka, el cartógrafo japonés del periodo Edo que recorrió Japón a pie elaborando mapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema bioinspirado: modelo de circuito neuronal LPLC2 (EMD → LPLC2 → GF) + proyección geométrica de imagen a suelo + rejilla de ocupación 0,25 m |
| Parametros totales | no disponible (no es una red neuronal entrenada con pesos; implementa ecuaciones de circuitos y heurísticas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de percepción de ~0,06 m a ~7,5 m de distancia al suelo |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | japones (documentación y model card); el código es independiente del idioma |
| Licencia | Apache 2.0 (con NOTICE para código de terceros bajo MIT) |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene código Python: run.py, grid_map4.py, down_safety.py, loom_fast.py, check_steering.py, map_camera.py, fast_render.py, sim.py, score_map.py) |

## Arquitectura y entrenamiento

El sistema no emplea entrenamiento con descenso de gradiente ni ajuste fino. Se compone de varios módulos deterministas: (1) un modelo del circuito LPLC2 de la mosca implementado en `loom_fast.py` a partir de las ecuaciones de Zhao & Xi (EMD → LPLC2 → GF), que detecta expansión de estímulos visuales para determinar la dirección del peligro y girar en sentido contrario; (2) un módulo de selección de rumbo sobre el suelo en `down_safety.py` que combina el color del suelo (memorizado en la posición de inicio) con el flujo óptico aparente para delimitar la superficie transitable, muestreando tres bandas en abanico (izquierda, frontal, derecha); (3) un módulo de mapeo en rejilla en `grid_map4.py` que proyecta píxeles del borde inferior de la imagen al plano del suelo y marca celdas como suelo, pared o desconocido, con criterios estrictos para declarar pared (visibilidad desde al menos dos posiciones separadas ≥0,3 m, conteo suficiente frente a observaciones de suelo, exclusión de bordes verticales abruptos); (4) un módulo de exploración por fronteras que elige el límite entre suelo conocido y desconocido con menor coste temporal de giro y desplazamiento, planificando rutas que mantienen 1 celda de separación de las paredes; y (5) un módulo de seguridad podal que retiene puntos de "no suelo" vistos por la cámara dentro de 1,5 m y detiene el avance si alguno cae a menos de 0,35 m delante del robot.

La innovación técnica principal es la transferencia directa de modelos de circuitos neuronales de insectos (LPLC2 para looming, complejo central para steering según Mussells Pires et al., 2024) a un controlador robótico con una sola cámara y sin aprendizaje. La geometría de la cámara (altura 1,6 m, inclinación 50°, 320×180 px, cobertura de 0,06 m a 7,5 m) se usa para proyectar píxeles al suelo mediante `map_camera.py`. El renderizado del simulador está acelerado con Numba (`fast_render.py`). La ejecución es determinista: los mismos comandos producen los mismos resultados.

## Capacidades

- Exploración autónoma de interiores sin mapa previo, usando una única cámara monocular.
- Construcción incremental de un mapa de ocupación en rejilla de 0,25 m con tres estados por celda (desconocido, suelo, pared).
- Detección de obstáculos por looming mediante el modelo LPLC2, con giro evasivo hacia el lado opuesto a la expansión visual.
- Selección de rumbo sobre el suelo basada en color y flujo óptico, con desaceleración cuando disminuye la superficie transitable visible.
- Exploración dirigida por fronteras (límites suelo/desconocido) con planificación de ruta que evita paredes.
- Recuperación ante bloqueos: si no avanza durante 1 s, gira ±35° y reintenta; abandona objetivos agrupando fronteras en un radio de 3 celdas.
- Seguridad podal: retiene puntos no-suelo vistos dentro de 1,5 m y detiene el avance si hay uno a menos de 0,35 m delante.
- Control de giro basado en el modelo del complejo central de la mosca (Mussells Pires et al., 2024).
- Ejecución determinista y reproducible en simulación.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, ni capacidades multilingües en el sentido de procesamiento de lenguaje natural.

## Casos de uso

- Investigación en robótica bioinspirada: reproducción de experimentos de navegación con circuitos de insectos, usando `run.py --seconds 480 --out run` para generar vídeo, mapa y puntuación de forma determinista.
- Benchmark de algoritmos de mapeo monoculares: el sistema sirve como línea base reproducible (95,9 % y 96,4 % de cobertura de suelo en dos habitaciones de 16×12 m) contra la que comparar métodos basados en aprendizaje.
- Docencia en sistemas autónomos: el código modular (percepción, mapeo, planificación, seguridad) permite diseccionar cada componente en asignaturas de robótica.
- Prototipado de robots de bajo coste: al requerir solo una cámara de 320×180 px y cómputo en CPU (Python + Numba), es viable en plataformas sin GPU.
- Validación de modelos de looming para evitación de colisiones: `loom_fast.py` puede aislarse para probar detección de expansión visual en otros dominios.
- Exploración de interiores en simulación antes de trasladar la lógica a un robot real, con la advertencia de que la odometría por integración de comandos no acumula error en simulación pero sí en hardware real.
- Estudio de estrategias de exploración por fronteras: el módulo de selección de fronteras y la política de abandono de objetivos son reutilizables en otros planificadores.

## Benchmarks y rendimiento

Resultados reportados por el autor en simulación (habitaciones de 16×12 m, rejilla de 0,25 m, recorridos de 480 s):

| Metrica | Habitacion 1 | Habitacion 2 (distinta configuracion, colores y posicion inicial) |
|---|---|---|
| Cobertura de suelo transitable mapeado | 95,9 % | 96,4 % |
| Celdas de pared a ≤2 celdas (50 cm) del objeto real | 100 % (maximo 1,4 celdas) | 100 % (maximo 1,2 celdas) |
| Celdas de interior de objeto erroneamente marcadas como suelo | 0 | 0 |
| Contactos con obstaculos | 0 | 0 |
| Distancia recorrida | 115 m | 97 m |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el sistema no es un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU: la ejecución de referencia usa Python 3.11, NumPy 2.4, OpenCV 5.1 y Numba 0.68 sobre CPU.
- Una ejecución de 480 s de simulación tarda aproximadamente 10 minutos en tiempo real en el entorno del autor; la mayor parte del cómputo corresponde al modelo del circuito LPLC2.
- VRAM estimada: 0 GB (no hay pesos ni inferencia de red neuronal entrenada).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente. Numba acelera el renderizado (`fast_render.py`).
- Cabe en cualquier equipo de consumo; no se requieren A100, H100 ni RTX 4090.
- Opciones de despliegue: ejecución directa con `pip install -r requirements.txt` y `python run.py --seconds 480 --out run`. No soporta vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles más allá del dato de ~10 minutos por 480 s de simulación en el entorno de referencia.

## Comparativa con modelos similares

| Sistema | Enfoque | Sensores | Aprendizaje | Licencia | Resultado reportado |
|---|---|---|---|---|---|
| Ino (Yakimask) | Circuitos de insectos (LPLC2, complejo central) + heurísticas geométricas | 1 cámara 320×180 | Ninguno (determinista) | Apache 2.0 | 95,9–96,4 % cobertura de suelo, 0 colisiones en simulación |
| SLAM monocular clásico (p. ej. ORB-SLAM) | Odometría visual + mapeo de puntos | 1 cámara | Ninguno | Varía (GPL, BSD) | No disponible en la información proporcionada |
| Métodos de exploración con aprendizaje por refuerzo | Políticas entrenadas para exploración | Típicamente LiDAR o_depth | RL | Varía | No disponible en la información proporcionada |

No se dispone de datos comparativos directos publicados en la información proporcionada; la comparación con ORB-SLAM y métodos de RL es cualitativa y basada en categorías generales, no en mediciones conjuntas.

## Limitaciones y advertencias

- Resultados exclusivamente en simulación: las habitaciones son combinaciones de cajas, el suelo es de color uniforme y no hay cambios de iluminación ni ruido de imagen.
- La posición del robot se estima integrando los comandos de velocidad y giro; en simulación el error es cero por ausencia de deslizamiento, pero en un robot real la deriva acumulada degradará el mapa.
- Solo se han probado dos habitaciones, ambas construidas con cajas; objetos del mismo color que el suelo, suelos con patrones o configuraciones muy distintas pueden requerir reajuste de umbrales de color.
- La evitación y la selección de rumbo sobre el suelo se diseñaron originalmente para cámara horizontal; en esta versión se trasladan a coordenadas del suelo con cámara descendente, manteniendo reglas y valores numéricos, lo que puede limitar su generalidad.
- Riesgo de falsos positivos de pared en bordes superiores de cajas bajas; se mitiga revirtiendo a suelo si se observa desde cerca (≤1,5 m) repetidamente, pero no se elimina por completo.
- Dependencia del color del suelo memorizado al inicio: si el color de arranque no es representativo, la segmentación de suelo puede fallar.
- No es un modelo de lenguaje: no procesa ni genera texto, no soporta tool calling ni agentes conversacionales.
- Documentación únicamente en japonés, lo que puede dificultar su adopción por parte de equipos no japoneses.
- Licencia Apache 2.0 permite uso comercial, pero el código de terceros incluido (`third_party/fly-steering`) está bajo MIT y sujeto a su propio NOTICE.
- Sin descargas ni validación externa en el momento de la consulta (0 descargas, 0 likes): no hay evidencia de replicación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Yakimask/ino
- Paper de detección de looming: Zhao & Xi, *A fly inspired solution to looming detection for collision avoidance* (modelo EMD-LPLC2-GF)
- Paper de steering: Mussells Pires et al., *Converting an allocentric goal into an egocentric steering signal*, Nature (2024): https://doi.org/10.1038/s41586-023-07006-3
- Código de steering de terceros (MIT): `third_party/fly-steering` dentro del repositorio
- Archivos de reproducción: `run.py`, `grid_map4.py`, `down_safety.py`, `robot_loom_trial.py`, `loom_fast.py`, `check_steering.py`, `map_camera.py`, `fast_render.py`, `sim.py`, `score_map.py`, `room_boxes.json`, `rooms/room2/`
- Medios: `media/first-2min.gif`, `media/map-vs-truth.png`, `media/explore-small.mp4`, `media/frame-005s.png`, `media/frame-060s.png`, `media/frame-180s.png`, `media/frame-300s.png`, `media/room2-map-vs-truth.png`, `media/room2-frame-240s.png`
