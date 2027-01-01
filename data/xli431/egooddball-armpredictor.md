# xli431/EgoOddball-ArmPredictor

## Resumen

EgoOddball-ArmPredictor es un predictor de trayectorias de brazo robótico publicado por el usuario xli431 como material suplementario del artículo *EgoOddball: Watching or Waiting? Auditing Early Warning in Robot Failure Detection* (arXiv:2611.38981). No es una red neuronal: se trata de tres modelos de regresión ridge independientes, uno por tarea, implementados en NumPy y pensados para ejecutarse en CPU. La entrada es una historia de un segundo de posiciones del brazo (seis marcas temporales a 0,2 s de separación, tomadas a partir de grabaciones de 30 Hz) y la salida es una predicción puntual de las seis coordenadas registradas 0,5 s hacia delante.

El modelo resuelve un problema acotado: servir de línea base reproducible para evaluar si la predicción cinemática de corto plazo aporta señal útil en la detección temprana de fallos en robots manipuladores. Su relevancia es metodológica más que de rendimiento: es un artefacto ligero (0,0 GB de repo, solo coeficientes y código de inferencia) que permite reproducir exactamente los resultados del estudio sin GPU ni framework de deep learning, y que aporta una comparación explícita frente a un extrapolador de velocidad constante.

El entrenamiento se realizó sobre la partición PhysicalReasoning del dataset AgiBot World 2026 (120 episodios de tres tareas: recuperar una llave detrás de una caja, reponer artículos de aseo de habitación de invitado y limpiar el sofá de una habitación de invitado). Los pesos son coeficientes de regresión ridge con media, escala e intercepto, almacenados en ficheros NPZ. No hay arquitectura de transformer, ni tokenizador, ni ventana de contexto en el sentido habitual de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion ridge lineal (no neuronal); un modelo por tarea (3 en total) sobre vector de 36 caracteristicas (6 instantes x 6 coordenadas) |
| Parametros totales | No disponible (coeficientes de regresion ridge; el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1,0 s de historia (6 observaciones separadas 0,2 s) y horizonte de prediccion de 0,5 s |
| Tipos de cuantizacion | No aplica; los ficheros son NPZ con media, escala y coeficientes en punto flotante |
| Idiomas soportados | Ingles (documentacion y metadatos; el modelo no procesa texto) |
| Licencia | No disponible para los pesos (no se especifica licencia separada); los datos de origen AgiBot World 2026 son CC BY-NC-SA 4.0 |
| Formato de pesos | NPZ (NumPy), con hashes y puntuaciones en config.json; requiere arm_predictor.py |

## Arquitectura y entrenamiento

Cada uno de los tres modelos es una regresión ridge que mapea un tensor de forma `(..., 6 instantes, 6 coordenadas)` a un vector de 6 coordenadas. El procedimiento de inferencia centra y estandariza la historia usando la media y la escala de entrenamiento, aplica los coeficientes de regresión (incluido el intercepto) para obtener un desplazamiento y suma la posición más reciente para producir la predicción final. El muestreo de la historia toma la última observación disponible en cada uno de los seis offsets de −1,0 s a 0,0 s en pasos de 0,2 s, asumiendo historias densas comparables a las grabaciones originales a 30 Hz; el muestreador no comprueba si faltan fotogramas.

El estudio de AgiBot usó 120 episodios repartidos por tarea en 20 de entrenamiento, 6 de validación, 6 de calibración y 8 de test, agrupados por fichero de origen. El entrenamiento ponderaba los episodios por igual. La validación seleccionó una penalización ridge de 0,001 para los tres modelos dentro de la rejilla {0,001; 0,1; 10}. Los episodios de calibración se reservaron para análisis de fiabilidad independientes. El código de inferencia publicado reprodujo las medias registradas en los 24 episodios de test sin reajuste.

## Capacidades

- Predicción de trayectorias de brazo robótico: dada una historia de 1,0 s de seis coordenadas, estima las seis coordenadas 0,5 s hacia delante mediante predicción puntual.
- Selección de modelo por tarea: tres modelos específicos para tres tareas concretas de AgiBot World 2026 (identificadores 100347, 100448 y 104212).
- Ejecución en CPU: dependencia única de NumPy, sin requisitos de GPU ni de framework de deep learning.
- Interfaz programática: funciones `predict` y `sample_history` en `arm_predictor.py`, con soporte de lotes mediante dimensiones previas (`(...)`).
- Reproducibilidad: hashes de ficheros y puntuaciones exactas publicados en `config.json`.
- No soporta generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Línea base reproducible en estudios de detección temprana de fallos: se usa como comparador débil frente a modelos más complejos en el protocolo descrito en el artículo EgoOddball; su valor es que reproduce exactamente las cifras publicadas sin depender de GPU ni de instalar stack de deep learning.
- Auditoría de benchmarks robóticos: el toolkit egooddball-benchmark y el demo de auditoría en Hugging Face Spaces permiten verificar claims de predicción a corto plazo, comprobando si un método supera de forma consistente a un extrapolador de velocidad constante.
- Prototipado rápido de inferencia en el borde: al ejecutarse con NumPy en CPU, sirve para probar interfaces de predicción de trayectorias en dispositivos sin aceleración antes de invertir en un modelo neuronal.
- Preprocesado y alineación de series temporales: `sample_history` proporciona un sampler de referencia a 0,2 s sobre trazas a 30 Hz, útil para validar pipelines de ventanas temporales en otros datasets de manipulación.
- Evaluación de la métrica de error de endpoint: sus resultados por episodio permiten calibrar métricas como el error euclídeo medio por ventana frente al error agregado por episodio, un detalle metodológico habitual en robótica.
- Docencia y formación en robótica de datos: como ejemplo minimalista de regresión ridge sobre características espacio-temporales, es adecuado para explicar extracción de ventanas, centrado/estandarización y selección de hiperparámetro por validación.
- Análisis de fiabilidad con episodios de calibración: los 6 episodios de calibración reservados por tarea permiten ejercicios reproducibles de análisis de calibración de predicciones.

## Benchmarks y rendimiento

Cada fila promedia el error euclídeo de endpoint dentro de cada episodio y luego promedia las ocho medias por episodio. Menor es mejor. El comparador extrapola la velocidad a partir de las dos últimas observaciones consecutivas. Las reducciones se calculan con las medias sin redondear.

| Tarea | Ventanas de test | Velocidad constante | Ridge | Reduccion de error |
|---|---:|---:|---:|---:|
| 100347 · Recuperar una llave detras de una caja | 560 | 0,057982 | 0,048562 | 16,25% |
| 100448 · Reponer articulos de aseo de habitacion de invitado | 2.852 | 0,017676 | 0,017134 | 3,07% |
| 104212 · Limpiar el sofa de una habitacion de invitado | 1.960 | 0,039218 | 0,036499 | 6,93% |

El código de inferencia publicado reprodujo las medias registradas en los 24 episodios de test (8 por tarea) sin reajuste de parámetros. Las unidades de las coordenadas no están verificadas según el propio autor, por lo que los errores deben interpretarse en la representación nativa de seis dimensiones.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; no requiere GPU. Los ficheros de pesos son coeficientes ridge en NPZ y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no aplica. Funciona en cualquier CPU con Python y NumPy.
- Cabe en GPU de consumo: sí, y también en CPUs básicas; no hay dependencia de CUDA.
- Opciones de despliegue: llamada directa en Python con NumPy (`arm_predictor.py`, funciones `predict` y `sample_history`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI, porque el artefacto no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible. Se trata de una multiplicación matricial sobre 36 características, por lo que el coste dominante será el muestreo de la historia y la lectura de datos, no el cálculo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EgoOddball-ArmPredictor | Regresion ridge (3 modelos, uno por tarea) | No disponible (coeficientes NPZ) | 1,0 s de historia, horizonte 0,5 s | No especificada para pesos; datos de origen CC BY-NC-SA 4.0 | Hugging Face (0 descargas, 0 likes) |
| Extrapolador de velocidad constante | Basado en reglas (dos ultimas observaciones) | 0 | Dos observaciones consecutivas | No aplica | Implementado como comparador en el paper |
| Otros modelos de prediccion de trayectorias en robótica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican alternativas comparables publicadas en la información disponible más allá del comparador de velocidad constante y el propio artículo suplementario.

## Limitaciones y advertencias

- Cobertura exploratoria: los resultados cubren tres tareas conocidas; no hay validación fuera de la partición PhysicalReasoning de AgiBot World 2026.
- Solapamiento de ventanas: las ventanas de test se solapan y la independencia entre operadores, entornos y sesiones de recogida no está establecida, por lo que las métricas pueden estar sesgadas al alza.
- Semántica de las coordenadas no verificada: el autor indica que las unidades, el marco de coordenadas y el orden izquierda/derecha no están confirmados; los errores solo son interpretables en la representación nativa de seis dimensiones.
- Solo predicción puntual: no se ofrece incertidumbre, intervalo de confianza ni probabilidad de fallo.
- Sin utilidad validada para control robótico, evitación de colisiones ni decisiones de seguridad; no debe usarse en bucle de control.
- Licencia no especificada para los pesos. Los datos de entrenamiento se publican bajo CC BY-NC-SA 4.0, lo que introduce restricciones de uso comercial y de obra derivada sobre el material de origen, aunque este release solo contenga parámetros y código.
- Sampling frágil: `sample_history` no detecta fotogramas ausentes; historias dispersas degradarán la predicción sin aviso.
- Sin idiomas ni interfaz textual: el campo de idioma "en" se refiere a documentación y metadatos, no a capacidad multilingüe.
- Sesgos conocidos: no disponible; el autor no documenta análisis de sesgo por operador, entorno o tipo de tarea.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de extrapolación no acotada cuando la historia se sale de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xli431/EgoOddball-ArmPredictor
- Paper y suplemento (arXiv:2611.38981): https://arxiv.org/abs/2611.38981
- Evaluation toolkit (GitHub): https://github.com/xli431/egooddball-benchmark
- EgoOddball audit demo (Hugging Face Spaces): https://huggingface.co/spaces/xli431/EgoOddball
- Dataset AgiBot World 2026: https://huggingface.co/datasets/agibot-world/AgiBotWorld2026 (revisión `95b159a10305a0385f369aba5d4b16242526d17b`, subconjunto PhysicalReasoning)
- Licencia CC BY-NC-SA 4.0 de los datos de origen: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Fichero de configuración con hashes y puntuaciones: config.json en el repositorio del modelo
