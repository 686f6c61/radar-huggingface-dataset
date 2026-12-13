# Superstar111/pour_once20clean_rerun_meascam_h20_s6k_1cmd_zedaug_5k

## Resumen

Este repositorio contiene un checkpoint intermedio (paso 5.000 de 6.000) de una política de visión-lenguaje-acción (VLA) basada en π0.5, el modelo de robótica de Physical Intelligence, ajustada mediante la librería open source openpi. El modelo ejecuta tres habilidades encadenadas —coger la cuchara, llenarla de garbanzos y verterlos en una olla— bajo una única instrucción en lenguaje natural, sobre un brazo YAM Ultra 2 con mano Sharpa Wave de 22 articulaciones (28 en total). Lo publica el usuario Superstar111 y es una repetición de un entrenamiento anterior sobre una nueva sesión de datos simulados.

La relevancia es doble: por un lado, muestra el flujo de trabajo de fine-tuning de π0.5 sobre hardware concreto con openpi; por otro, documenta un caso de estudio sobre generación de datos de entrenamiento robótico mediante agentes autónomos de código, sin vídeos humanos. El modelo se ha entrenado exclusivamente en simulación y nunca se ha ejecutado sobre un robot real.

Es importante señalar que el checkpoint publicado (paso 5.000) nunca fue evaluado. Las cifras de éxito que reporta la model card corresponden al paso final 5.999 de la misma ejecución, que no está incluido en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, fine-tune completo desde el modelo base pi0.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: prompt de tarea, estado de 28 articulaciones y tres imágenes de 160 x 284) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en el formato de parámetros de openpi) |
| Idiomas soportados | no disponible (instrucciones en inglés en el ejemplo publicado) |
| Licencia | no disponible |
| Formato de pesos | parámetros openpi (`checkpoint/params/`), con `norm_stats.json` y `SHA256SUMS` |
| Horizonte de accion | 20 pasos a 10 Hz |
| Articulaciones | 28 (6 del brazo como offsets, 22 de la mano absolutas) |
| Vistas de camara | head, wrist y cam1 (284 x 160) |
| Tamano del repo | 12,4 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de π0.5, la política VLA de Physical Intelligence, sobre la configuración `pi05_..._2skill_hcw_openpiaug_cam1geo_h20` de una versión modificada de openpi (commit `50da1fe`). La entrada combina estado discreto de 28 articulaciones, tres vistas de cámara y una instrucción textual; la salida es un bloque de 20 acciones de 28 dimensiones a 10 Hz, donde las 6 articulaciones del brazo se predicen como offsets respecto a la orden anterior y las 22 de la mano de forma absoluta. El entrenamiento aplica color jitter en todas las vistas y recorte aleatorio del 95 % con rotación de hasta 5 grados en las vistas head y cam1, con sorteo independiente por vista.

Los datos de entrenamiento son 300 trayectorias simuladas generadas por un agente autónomo de código en una sesión de 24 horas, sin vídeos humanos, bajo las reglas "once20" (al menos 20 garbanzos recogidos y vertidos, cada habilidad exactamente una vez, cama entre 10 y 35 mm por debajo del borde de la bandeja, movimiento continuo y dentro de los límites del robot real). Cada trayectoria se re-renderizó en tres vistas y se empaquetó en 96.282 filas de entrenamiento, cada una con un bloque de 20 objetivos articulares. El entrenamiento usó 6.000 pasos, batch 64, schedule coseno (pico 5e-5 a 5e-6, warm-up 500), AdamW con clipping de gradiente 1.0, EMA 0.999 y semilla 43, sobre 4 NVIDIA H200.

## Capacidades

- Ejecución de políticas robóticas de manipulación: genera comandos articulares de 28 dimensiones a 10 Hz a partir de observaciones visuales y estado propioceptivo.
- Encadenamiento de habilidades: una sola instrucción ("pick up the spoon, scoop the beans and pour them into the pot") desencadena tres subtareas secuenciales.
- Control de mano diestra: 22 articulaciones de la mano Sharpa Wave con objetivos absolutos.
- Percepción multivista: procesa simultáneamente cámara de cabeza, cámara de muñeca y una cámara fija lateral.
- Seguimiento de instrucciones en lenguaje natural como condicionamiento de la política.
- Operación en bucle cerrado en simulación con imágenes renderizadas por las mismas cámaras que vio en entrenamiento.
- No soporta tool calling, agentes de texto, razonamiento multilingüe ni generación de texto general: es una política de acción, no un modelo conversacional.

## Casos de uso

- Investigación en VLA: servir de punto de partida para estudiar cómo se comporta un checkpoint intermedio frente al final en tareas de manipulación encadenadas.
- Reproducción de experimentos con openpi: el repositorio incluye `RUN_INFO.txt`, estadísticas de normalización y sumas de verificación, lo que permite reproducir la inferencia en simulación con la misma configuración.
- Generación sintética de datos robóticos: el pipeline de 300 trayectorias producidas por un agente autónomo es un ejemplo replicable para crear datasets de manipulación sin teleoperación humana.
- Evaluación de robustez a checkpoints no evaluados: útil para comparar el rendimiento del paso 5.000 frente al 5.999 y estudiar la dinámica de convergencia del fine-tune.
- Benchmarking de políticas de vertido: la tarea once20 (recoger, llenar y verter con recuento de garbanzos) ofrece una métrica de éxito verificable y objetiva.
- Transferencia sim-a-real como línea de trabajo: aunque no se ha probado en hardware, el modelo respeta los límites articulares del robot real y puede emplearse como base para experimentos de transferencia.
- Docencia y divulgación: caso concreto de fine-tuning de π0.5 con openpi sobre un brazo y una mano específicos, con todos los hiperparámetros documentados.

## Benchmarks y rendimiento

Las únicas cifras publicadas corresponden al paso final 5.999 de la misma ejecución, no al checkpoint de este repositorio (paso 5.000, sin evaluar). Protocolo: bucle cerrado en simulación, 25 inicios reservados x 2 muestras = 50 episodios de 900 pasos, dos ajustes de filas ejecutadas por consulta.

| Metrica | Paso 5.999, 20 filas/consulta | Paso 5.999, 10 filas/consulta | Modelo anterior (5.999), 20 filas | Modelo anterior (5.999), 10 filas |
|---|---|---|---|---|
| Coger la cuchara | 50/50 | 50/50 | 24/50 | 29/50 |
| Llenar de garbanzos | 47/50 | 47/50 | 23/50 | 28/50 |
| Verter en la olla | 47/50 | 47/50 | 23/50 | 28/50 |
| Supera todas las comprobaciones | 30/50 | 35/50 | 20/50 | 22/50 |

No se han publicado resultados de benchmarks del checkpoint del paso 5.000 incluido en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 12,4 GB, lo que da una cota inferior del espacio necesario para cargar los pesos.
- GPU de entrenamiento utilizadas: 4 NVIDIA H200.
- GPU recomendadas para inferencia: no especificadas; por el tamaño del checkpoint, se requiere una GPU con al menos 16-24 GB de VRAM, aunque el dato no está confirmado.
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí en tarjetas de 24 GB como la RTX 4090, pero no hay datos publicados.
- Opciones de despliegue: el repositorio no incluye bundle de servicio (a diferencia del modelo anterior); la inferencia requiere la pila de openpi con la configuración modificada del autor.
- Latencia y throughput: no disponibles; el control se emite a 10 Hz y cada consulta devuelve 20 acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (π0.5 student, paso 5.000) | no disponible | no disponible | Manipulación VLA, 3 habilidades | no disponible | Hugging Face, sin evaluar |
| Superstar111/pour_once20clean_meascam_h20_s6k_1cmd_zedaug (paso 5.999) | no disponible | no disponible | Misma tarea, sesión anterior | no disponible | Hugging Face, evaluado en simulación |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | A través de openpi |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- El checkpoint publicado (paso 5.000) nunca fue evaluado, ni en simulación ni en robot; las cifras de éxito de la model card pertenecen a otro checkpoint (paso 5.999) que no se distribuye.
- Entrenado exclusivamente en simulación: no se ha ejecutado sobre el robot real, por lo que el gap sim-a-real es completamente desconocido.
- Licencia no especificada: no hay autorización explícita para uso comercial ni condiciones de redistribución.
- Idiomas no declarados: la única instrucción documentada está en inglés; no hay evidencia de generalización a otras formulaciones.
- Especialización extrema: la política está ajustada a una tarea, un brazo, una mano y un conjunto de cámaras concretos; no es un modelo generalista.
- Dependencia de una versión modificada de openpi (commit `50da1fe`) que no se incluye en el repositorio, lo que complica la reproducción.
- No incluye bundle de servicio; el despliegue exige reconstruir la configuración de inferencia.
- Riesgo de sobreajuste a las condiciones de renderizado del simulador (color jitter y recortes aleatorios durante el entrenamiento mitigan parcialmente este efecto).
- `RUN_INFO.txt` contiene rutas y nombres de máquinas del clúster de entrenamiento, un detalle a tener en cuenta antes de redistribuir el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_once20clean_rerun_meascam_h20_s6k_1cmd_zedaug_5k
- Modelo anterior (paso 5.999, evaluado): https://huggingface.co/Superstar111/pour_once20clean_meascam_h20_s6k_1cmd_zedaug
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
