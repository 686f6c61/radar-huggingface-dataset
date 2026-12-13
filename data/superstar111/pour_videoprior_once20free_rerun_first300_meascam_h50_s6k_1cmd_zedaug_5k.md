# Superstar111/pour_videoprior_once20free_rerun_first300_meascam_h50_s6k_1cmd_zedaug_5k

## Resumen

Este repositorio contiene un checkpoint intermedio (paso 5.000 de un entrenamiento de 6.000 pasos) de una política de vision-lenguaje-acción (VLA) basada en π0.5, entrenada con la librería openpi de Physical Intelligence. El modelo está especializado en una tarea robótica concreta: con un brazo YAM Ultra 2 equipado con una mano Sharpa Wave de 28 articulaciones, ejecutar tres habilidades encadenadas en un solo episodio (coger la cuchara, recoger garbanzos de una bandeja y verterlos en una olla) bajo una única instrucción en lenguaje natural.

La relevancia de esta ficha es metodológica más que de rendimiento: se trata de un artefacto de investigación con un protocolo de evaluación explícito y reproducible, pero con un alcance muy acotado. El modelo se entrenó exclusivamente en simulación y no se ha ejecutado en un robot real. El checkpoint publicado (paso 5.000) no fue evaluado en ningún momento; los resultados que el autor reporta corresponden al checkpoint final del mismo entrenamiento (paso 5.999), que no está publicado en este repositorio.

El repositorio ocupa 12,4 GB y contiene los parámetros en formato openpi (EMA en el paso 5.000), las estadísticas de normalización del dataset y un fichero `RUN_INFO.txt` con el registro del trabajo de entrenamiento. No se declara licencia ni idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, fine-tune completo desde el modelo base pi0.5; entrada de estado discreta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados sin cuantizar en formato openpi) |
| Idiomas soportados | no disponible (instrucción de entrenamiento en inglés) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (`checkpoint/params/`), pesos EMA del paso 5.000; estadísticas de normalización en `norm_stats.json` |
| Horizonte de acción | 50 pasos a 10 Hz (chunks de 50 filas de objetivos articulares) |
| Articulaciones controladas | 28 (6 del brazo como offsets respecto al comando anterior, 22 de la mano en absoluto) |
| Vistas de cámara | head, wrist y cam1 (cámara fija en el borde lejano de la mesa); imágenes de 284 x 160 |
| Entrenamiento | 6.000 pasos, batch 64, AdamW, cosine 5e-5 a 5e-6, warm-up 500, EMA 0,999, seed 43, 4 x NVIDIA H200 |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de π0.5, la política VLA de Physical Intelligence, sobre una versión modificada de openpi (commit `8b72ad9`) que añade las configuraciones de vertido de este proyecto. La configuración, denominada `pi05_…_2skill_hcw_openpiaug_cam1geo_h50`, usa entrada de estado discreta, horizonte de acción de 50 pasos a 10 Hz y 28 articulaciones: las 6 del brazo se predicen como desplazamientos respecto al comando anterior y las 22 de la mano en valores absolutos. El entrenamiento parte del modelo base pi0.5 y ajusta todos los parámetros.

Los datos de entrenamiento son 300 trayectorias simuladas generadas por un agente de código autónomo en una sesión de 24 horas, con acceso al simulador, sus activos y tres clips cortos de demostración humana de scooping y pouring. Cada trayectoria se re-renderizó desde las articulaciones y poses de objeto registradas en tres vistas (head, wrist, cam1) a 284 x 160 píxeles, y se empaquetó en 75.615 filas de entrenamiento (una por instante de consulta, tras el filtro de inactividad del empaquetador), cada una con un chunk de 50 filas de objetivos articulares. Se aplicó aumento de datos de openpi: jitter de color en todas las vistas y recorte aleatorio del 95 % con rotación de hasta 5 grados en head y cam1, con sorteo independiente por vista. El modelo usa las estadísticas de normalización de este dataset concreto.

Una particularidad relevante del dataset: este modelo se entrenó con las primeras 300 trayectorias que entregó la sesión, copiadas cuando el dataset alcanzó ese tamaño. Posteriormente la sesión sustituyó 120 de esos 300 ficheros por trayectorias reverificadas; el modelo complementario "finalset" se entrenó sobre el conjunto final de 300 (180 trayectorias compartidas con este). Es un rerun de un modelo anterior con la misma receta y descripción de tarea, pero sobre una nueva sesión de vídeo.

## Capacidades

- Control robótico de manipulación: ejecuta tres habilidades encadenadas (coger cuchara, recoger garbanzos, verter en olla) en un episodio de 900 pasos (90 s) bajo una sola instrucción en lenguaje natural.
- Seguimiento de instrucciones compuestas: una única frase en inglés describe la secuencia completa de tres habilidades.
- Política de imitación condicionada por visión: consume tres vistas de cámara más el estado articular y emite chunks de 50 acciones a 10 Hz.
- Control de mano antropomórfica de 22 articulaciones combinado con brazo de 6 articulaciones.
- Restricciones de tarea incorporadas en el entrenamiento: al menos 20 garbanzos recogidos y vertidos, cada habilidad exactamente una vez, altura de la cama entre 10 y 35 mm bajo el borde de la bandeja, movimiento continuo y dentro de los límites del robot real.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento simbólico ni multimodalidad de audio.

## Casos de uso

- Investigación en políticas VLA: punto de partida reproducible para estudiar el efecto del número de trayectorias y de la selección del dataset en el rendimiento de un fine-tune de π0.5, gracias al par de checkpoints (primeras 300 frente a conjunto final) y al registro `RUN_INFO.txt`.
- Evaluación de protocolos de simulación: sirve como referencia para replicar el protocolo del autor (25 inicios reservados x 2 muestras = 50 episodios de 900 pasos, renderizando las imágenes de la política con las mismas cámaras que en entrenamiento).
- Estudio de data augmentation en robótica: la configuración aplica jitter de color y recorte aleatorio con rotación por vista; el checkpoint permite medir la contribución de cada aumento comparando con variantes sin él.
- Benchmarking de manipulación de grano fino: la tarea exige contar garbanzos (mínimo 20) y verificar el vertido, lo que convierte al modelo en un banco de pruebas para métricas de éxito con verificación física, no solo de posición.
- Base para fine-tuning en un robot real: al ser un fine-tune completo de π0.5 con estadísticas de normalización incluidas, puede servir de inicialización para adaptar la política a hardware físico, aunque el autor advierte que no se ha probado en robot.
- Docencia y divulgación técnica: ejemplo documentado de extremo a extremo de un pipeline openpi (empaquetado de trayectorias, entrenamiento multi-GPU y empaquetado de checkpoints con sumas SHA256) para cursos de aprendizaje por imitación.

## Benchmarks y rendimiento

El autor reporta resultados únicamente del checkpoint final (paso 5.999) del mismo entrenamiento, no de este checkpoint (paso 5.000), que nunca fue evaluado. El protocolo es bucle cerrado en simulación, 50 filas ejecutadas por consulta, 25 inicios reservados x 2 muestras = 50 episodios de 900 pasos con la instrucción única.

| Metrica (paso 5.999, no este checkpoint) | Este entrenamiento (rerun, primeras 300) | Modelo anterior (sesion de video previa) |
|---|---|---|
| Coger la cuchara (de 50) | 45 | 48 |
| Recoger garbanzos (de 50) | 48 | 48 |
| Verter (de 50) | 48 | 48 |
| Superan todas las comprobaciones (de 50) | 18 | 33 |

No se han publicado resultados de benchmarks en la informacion disponible para el checkpoint paso 5.000 que contiene este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio de almacenamiento de los parámetros, pero el autor no publica requisitos de memoria en inferencia.
- GPU de entrenamiento: 4 x NVIDIA H200 según `RUN_INFO.txt`.
- GPU recomendadas para inferencia: no disponible; no se documenta perfil de despliegue.
- ¿Cabe en GPU de consumo? no disponible; sin datos de tamaño de parámetros ni de cuantizaciones soportadas no puede determinarse.
- Opciones de despliegue: el ecosistema es openpi (commit `8b72ad9` con configuraciones de vertido, no incluidas en el repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política VLA de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (paso 5.000, primeras 300) | no disponible | no disponible | no evaluado | no disponible | público en HF (12,4 GB) |
| `Superstar111/pour_videoprior_once20free_meascam_h50_s6k_1cmd_zedaug` (paso 5.999, sesión previa) | no disponible | no disponible | 33/50 éxito completo en simulación | no disponible | público en HF |
| Modelo "finalset" (conjunto final de 300 trayectorias, 180 compartidas) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no aplica (modelo generalista) | no disponible | vía openpi |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint publicado (paso 5.000) nunca fue evaluado, ni en simulación ni en robot; los resultados de la model card corresponden al paso 5.999, que no está publicado.
- Entrenado exclusivamente en simulación y nunca ejecutado en un robot real; el salto de simulación a realidad no está caracterizado.
- Especialización extrema: una sola tarea, un solo brazo (YAM Ultra 2) y una sola mano (Sharpa Wave, 28 articulaciones); no es un modelo de propósito general.
- Instrucción de entrenamiento en inglés y sin idiomas declarados en los metadatos; no hay evidencia de generalización a otras formulaciones.
- Dataset pequeño (300 trayectorias, 75.615 filas) y dependiente de un agente autónomo de generación de datos; el propio autor documenta que 120 de las 300 trayectorias fueron sustituidas después, lo que sugiere fragilidad en la selección de datos.
- El rendimiento del entrenamiento completo cayó respecto al modelo anterior (18/50 frente a 33/50 de éxito completo), lo que indica sensibilidad a la sesión de datos y riesgo de sobreajuste a artefactos del simulador.
- Licencia no declarada: no puede asumirse uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Dependencia de una versión modificada de openpi (commit `8b72ad9`) cuyas configuraciones no se incluyen en el repositorio, lo que complica la reproducción exacta.
- `RUN_INFO.txt` contiene rutas y nombres de máquinas del clúster de entrenamiento; revisar antes de publicar derivados.
- Riesgo de alucinación en el sentido de ejecutar acciones no válidas fuera de la distribución de entrenamiento; sin datos de robustez ante perturbaciones de iluminación, posición de objetos o cámaras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_once20free_rerun_first300_meascam_h50_s6k_1cmd_zedaug_5k
- Modelo anterior de referencia (sesión de vídeo previa): https://huggingface.co/Superstar111/pour_videoprior_once20free_meascam_h50_s6k_1cmd_zedaug
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
