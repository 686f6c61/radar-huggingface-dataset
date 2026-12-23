# rizamohamed/kinetic-so101

## Resumen

Kinetic SO-101 es un modelo de predicción de vídeo condicionado por acciones para el brazo robótico SO-101, publicado por el usuario rizamohamed. Su particularidad es que no contiene pesos entrenados: es un sistema determinista basado en geometría explícita y warps de imagen que proyecta la silueta de un brazo negro SO-101 sobre una mesa y estima cuándo se mueve un cubo azul, a partir de una única imagen fija de cámara y una secuencia de posiciones articulares comandadas a 30 Hz.

El modelo resuelve un problema acotado de robótica: previsualizar la trayectoria de un brazo a partir de comandos de articulación sin necesidad de entrenar una red neuronal. Se ejecuta íntegramente en CPU, no requiere GPU y está pensado para el pipeline `image-to-video` de Hugging Face con la librería `lerobot`.

Su relevancia actual es metodológica: demuestra que, en un dominio muy restringido (un brazo, una cámara, una mesa y un cubo), un modelo geométrico sin aprendizaje puede superar a una línea base estática en métricas de calidad de imagen (20,067 dB PSNR frente a 15,083 dB al repetir el primer fotograma en 34 episodios de evaluación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyección geométrica determinista con warps de imagen; sin pesos aprendidos |
| Parametros totales | 0 (sin pesos entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa secuencias de comandos articulares de longitud T (por ejemplo, 120 pasos a 30 Hz) |
| Tipos de cuantizacion | No aplica (no hay pesos) |
| Idiomas soportados | Inglés (documentación y etiquetas); el modelo no procesa lenguaje |
| Licencia | MIT |
| Formato de pesos | No disponible; el paquete incluye código Python (`run.py`, `projection.py`, `original.py`) y `config.json` |

## Arquitectura y entrenamiento

No hay entrenamiento. El modelo es un proyector geométrico que recibe la imagen inicial (`first_rgb`, 600 × 800 × 3, uint8) y una secuencia de comandos articulares (`actions`, T × 6, float32, a 30 Hz) con seis columnas: pan de hombro, elevación de hombro, flexión de codo, flexión de muñeca, rollo de muñeca y posición de pinza.

Para cada fotograma t, el proyector dispone como máximo de los comandos hasta t−1. Aplica un retardo de tres fotogramas adicionales al movimiento comandado y avanza un 42 % hacia cada objetivo retardado. Mezcla proyecciones de silueta nítidas y suavizadas, añade una sombra y preserva un anclaje fijo del brazo. La geometría subyacente aproxima la calibración de cámara, las posiciones de las articulaciones del robot y la región agarrada. El dataset describe los ángulos articulares en grados y el modelo aplica seis multiplicadores heurísticos motivados por el recorrido articular aproximado; ni la conversión ni la pose de cámara son calibraciones medidas.

La segmentación por color depende de este brazo negro, mesa clara, cubo azul y bandeja azul grande concretos. Si las regiones iniciales no se pueden identificar, la CLI repite la primera imagen reescalada e informa `fallback: true`.

## Capacidades

- Predicción de vídeo condicionada por acciones: genera T fotogramas futuros de 128 × 128 × 3 en RGB a partir de una imagen fija y comandos articulares.
- Proyección de silueta del brazo SO-101 con sombra y anclaje fijo.
- Estimación del momento en que se mueve un cubo azul mediante segmentación por color.
- Ejecución en CPU sin GPU, con inferencia offline una vez instaladas las dependencias.
- Interfaz de línea de comandos (`run.py`) y API Python (`demo_inputs`, `forecast`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Previsualización de trayectorias en robótica de laboratorio: dado un conjunto de comandos articulares grabados de un episodio SO-101, el modelo genera la secuencia visual esperada para inspeccionar si el movimiento comandado es coherente antes de ejecutarlo en hardware.
- Validación de datasets de demostraciones: comparar los fotogramas predichos con los grabados permite detectar episodios anómalos o comandos mal etiquetados en el dataset `so101_pick_blue_cube_into_tray`.
- Línea base para investigación en modelos de vídeo condicionados por acciones: al no tener pesos, sirve como referencia determinista frente a la que medir modelos aprendidos en el mismo dominio.
- Docencia y divulgación de robótica: el ejemplo `--demo` produce una tira de cinco fotogramas comparables en CPU, útil para explicar cinemática y proyección de siluetas sin infraestructura de GPU.
- Integración en pipelines de simulación ligera: generar vídeos sintéticos de un brazo SO-101 sobre mesa para aumentar datasets de visión en entornos controlados.
- Verificación de reproducibilidad: el paquete incluye `results.json` y `development_checks.csv`, de modo que un equipo puede reproducir las métricas de PSNR y edge F1 sobre los 40 episodios del dataset original.

## Benchmarks y rendimiento

Evaluación sobre los 40 episodios de una única tarea de colocación de cubo. Los episodios 0–5 se usaron para comparaciones de desarrollo y el método se congeló antes de evaluar en los episodios 6–39.

| Forecast | Development PSNR | Development edge F1 | Later PSNR | Later edge F1 |
|---|---:|---:|---:|---:|
| Repetir la primera imagen | 15,023 dB | 0,6626 | 15,083 dB | 0,6535 |
| Proyección original del brazo | 18,687 dB | 0,7124 | 18,238 dB | 0,6924 |
| Brazo y cubo originales | 18,856 dB | 0,7174 | 18,337 dB | 0,6955 |
| Kinetic SO-101 | 20,893 dB | 0,7199 | 20,067 dB | 0,6884 |

En los 34 episodios posteriores, el modelo redujo el error cuadrático medio RGB agrupado un 67,5 % frente a repetir el fotograma cero. Su PSNR mejoró sobre las tres líneas base en todos los episodios. El edge F1 superó a la línea base estática en 28 de 34 episodios posteriores, aunque el modelo original de brazo y cubo mantuvo un edge F1 medio ligeramente superior en esa partición. El informe cubre 12.800 fotogramas futuros (2.046 de desarrollo y 10.754 posteriores), con reescalado por área a 128 × 128.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: sí, al no haber pesos ni inferencia neuronal.
- Despliegue: Python 3.12 en un entorno virtual limpio, con `huggingface_hub` para descargar el paquete y `requirements.txt` para las dependencias; la demo funciona offline tras la instalación.
- Latencia y throughput: no disponibles en la información proporcionada; el procesamiento es geométrico y determinista, sin datos publicados de tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PSNR (later) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinetic SO-101 | 0 (sin pesos) | Secuencia de comandos T | 20,067 dB | MIT | Hugging Face, ejecución en CPU |
| Repetir la primera imagen (línea base) | 0 | No aplica | 15,083 dB | No aplica | Trivial |
| Proyección original del brazo | 0 (sin pesos) | Secuencia de comandos T | 18,238 dB | No disponible | Incluida en el paquete |
| Brazo y cubo originales | 0 (sin pesos) | Secuencia de comandos T | 18,337 dB | No disponible | Incluida en el paquete |

No se han identificado en la información disponible otros modelos comparables de predicción de vídeo condicionada por acciones para el SO-101.

## Limitaciones y advertencias

- El modelo no elige acciones: solo proyecta los comandos articulares que recibe como entrada.
- No verifica contacto físico ni recupera superficies ocultas.
- La segmentación por color está ajustada a un brazo negro, una mesa clara, un cubo azul y una bandeja azul grande; fuera de esa configuración devuelve `fallback: true` y repite la primera imagen.
- La conversión de ángulos a comandos usa seis multiplicadores heurísticos y la pose de cámara no es una calibración medida.
- Los resultados se limitan a una única configuración de cámara y a una sola tarea; no demuestran manipulación autónoma ni generalización a otro robot.
- Los comandos del teleoperador pueden codificar retroalimentación humana, pero el modelo no puede interpretarla.
- No hay sesgos de lenguaje que evaluar porque no procesa texto, pero sí un sesgo de dominio muy fuerte hacia el entorno de grabación concreto.
- Riesgo de alucinación visual en el sentido de que las siluetas proyectadas pueden no corresponder a la cinemática real del robot si los comandos no son coherentes.
- Licencia MIT: permite uso comercial, pero el paquete depende de código y datos de terceros (dataset de mohsinarf) cuyas condiciones deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rizamohamed/kinetic-so101
- Código fuente y evaluación: https://github.com/rizamohamedt/kinetic/tree/main/benchmark/pilots/robot_v2
- Colección Kinetic: https://huggingface.co/collections/rizamohamed/kinetic-6b24057713635b33e9981ee6
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/rizamohamed/kinetic
- Dataset de origen: https://huggingface.co/datasets/mohsinarf/so101_pick_blue_cube_into_tray
