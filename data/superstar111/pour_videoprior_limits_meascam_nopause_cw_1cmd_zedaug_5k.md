# Superstar111/pour_videoprior_limits_meascam_nopause_cw_1cmd_zedaug_5k

## Resumen

Este repositorio contiene un checkpoint de política robótica basado en π0.5 (pi0.5), el modelo vision-language-action (VLA) de Physical Intelligence, ajustado mediante la librería open source openpi. El autor del ajuste es el usuario de Hugging Face Superstar111. El modelo resuelve una tarea concreta de manipulación: coger una cuchara, recoger garbanzos y verterlos en una olla, todo bajo una única instrucción en lenguaje natural durante el episodio completo. Se trata de un ajuste fino (full fine-tune) sobre el brazo YAM Ultra 2 con la mano Sharpa Wave de 28 articulaciones.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación de un único entrenamiento, en simulación y sin evaluar. El repositorio ocupa 12,4 GB y contiene los pesos EMA en el paso 5.000 de un plan de 17.000 pasos que se detuvo tras guardar el checkpoint de 10.000, por lo que la tasa de aprendizaje no había terminado su decaimiento. No hay métricas de éxito publicadas ni validación en robot real.

La variante aquí publicada es de dos vistas (cámara fija cam1 y cámara de muñeca), frente a la variante de tres vistas del mismo autor. Comparte con ella las 299 trayectorias y las 133.343 filas de entrenamiento, pero descarta la imagen de la cámara de cabeza. El contexto de este modelo no es textual en el sentido habitual: la arquitectura π0.5 procesa instrucciones e imágenes y emite acciones a 10 Hz con horizonte de 10 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) π0.5, transformer con entrada de estado discreto y salida de acciones |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de openpi) |
| Idiomas soportados | no disponible (instrucciones en inglés en el entrenamiento) |
| Licencia | no disponible (sujeta a los terminos de openpi y pi05_base) |
| Formato de pesos | parametros openpi en `checkpoint/params/` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de π0.5 con entrada de estado discreto, horizonte de acción de 10 pasos a 10 Hz y 28 articulaciones: 6 articulaciones del brazo como desplazamientos respecto al comando anterior y 22 articulaciones de la mano en valor absoluto. La configuración de entrenamiento es `pi05_maggie_2skill_cw_openpiaug` sobre el commit `5eaae0d` de openpi, una versión modificada que añade las configuraciones de vertido y que no se incluye en el repositorio.

El entrenamiento usó 299 trayectorias y 133.343 filas, lote de 64, AdamW con recorte de gradiente a 1,0, EMA de 0,999, semilla 43 y estadísticas de normalización propias del conjunto de datos. El plan era un schedule coseno de 17.000 pasos (pico de 5e-5 a 5e-6, calentamiento de 500 pasos) sobre 2 NVIDIA H200, pero se detuvo tras guardar el checkpoint de 10.000. La aumentación de imagen aplica color jitter a cada vista y, solo en la ranura base (cam1), un recorte aleatorio del 95 % con rotación de hasta 5 grados; la vista de muñeca recibe únicamente el color jitter. La ranura de muñeca derecha se rellena con ceros y máscara desactivada, según la convención de un solo brazo de openpi.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de instrucciones en lenguaje natural e imágenes, con horizonte de 10 pasos a 10 Hz.
- Ejecución de una secuencia de tres habilidades en un solo episodio: coger la cuchara, recoger garbanzos y verterlos en la olla.
- Control de una mano diestra de 22 articulaciones (Sharpa Wave) junto con 6 articulaciones de brazo.
- Procesamiento de dos vistas de cámara: cámara fija cam1 y cámara de muñeca.
- Seguimiento de una única instrucción para todo el episodio, sin cambio de comando a mitad de tarea.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: es una política de control, no un modelo conversacional.
- Capacidades multilingües: no disponible; la instrucción de entrenamiento está en inglés.
- No dispone de modo de pensamiento, visión general, audio ni otras capacidades fuera del dominio de la manipulación entrenada.

## Casos de uso

- Investigación en VLA de manipulación con múltiples habilidades: sirve como punto de partida reproducible para estudiar cómo una política π0.5 encadena coger, recoger y verter bajo un solo comando, comparando variantes de vistas (dos frente a tres).
- Comparación de configuraciones de cámara: al compartir datos con la variante de tres vistas, permite aislar el efecto de eliminar la cámara de cabeza sobre el aprendizaje, útil en estudios de ablación de percepción.
- Reentrenamiento y ajuste fino: los pesos y las estadísticas de normalización incluidos permiten continuar el entrenamiento desde el paso 5.000 con la misma receta (semilla 43, lote 64) y corregir el schedule truncado.
- Desarrollo de pipelines de simulación a real: como el modelo se entrenó solo en simulación, es un caso de estudio para medir la brecha sim-to-real en tareas de vertido con mano articulada.
- Docencia y divulgación sobre openpi: el repositorio incluye `RUN_INFO.txt` y sumas SHA256, lo que lo hace útil como ejemplo documentado de un trabajo de entrenamiento con openpi, aunque el job no tenga línea de salida por haber sido detenido.
- Pruebas de infraestructura de inferencia robótica: permite validar el despliegue de políticas openpi con dos vistas y 28 articulaciones en un entorno controlado antes de invertir en entrenamientos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el modelo no fue evaluado, ni en simulación ni en robot, y que no consta evaluación de esta ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,4 GB, pero el tamaño exacto de los pesos y su huella en memoria no se detallan.
- GPU de entrenamiento documentadas: 2 NVIDIA H200.
- GPU recomendadas para inferencia: no disponible; por el tamaño del artefacto, se requiere una GPU de datacenter con memoria suficiente para cargar los parámetros completos, aunque la cifra concreta no se especifica.
- ¿Cabe en GPU de consumo? no disponible; no se documenta ninguna cuantización ni despliegue en RTX 4090 u otras tarjetas de consumo.
- Opciones de despliegue: inferencia mediante openpi (commit `5eaae0d` o compatible); este repositorio no incluye bundle de serving ni comprobación de consultas grabadas, a diferencia de la variante de tres vistas.
- Latencia y throughput estimados: no disponible; la política opera a 10 Hz con horizonte de 10 pasos, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (π0.5, 2 vistas, paso 5.000) | no disponible | no disponible | sin evaluar | no disponible | pesos openpi en HF, 12,4 GB |
| `Superstar111/pour_videoprior_limits_meascam_nopause_1cmd_zedaug_10k` (3 vistas, paso 10.000) | mismos datos y receta | no disponible | sin evaluar | no disponible | pesos openpi en HF, con bundle de serving |
| `Superstar111/pour_videoprior_limits_meascam_nopause_cw_1cmd_zedaug_10k` (2 vistas, paso 10.000) | mismos datos y receta | no disponible | sin evaluar | no disponible | pesos openpi en HF |
| π0.5 base (`pi05_base`, Physical Intelligence) | no disponible | no disponible | no disponible en esta informacion | terminos de openpi | disponible via openpi |

## Limitaciones y advertencias

- Modelo sin evaluar: no hay ninguna métrica de éxito, ni en simulación ni en robot real, por lo que no puede afirmarse que la tarea funcione.
- Entrenamiento truncado: el schedule coseno estaba planificado a 17.000 pasos y se detuvo tras el checkpoint de 10.000; la tasa de aprendizaje no completó su decaimiento, lo que puede degradar la convergencia.
- Solo simulación: los datos provienen exclusivamente de simulación y no se ha validado la transferencia al robot físico.
- Dominio muy estrecho: una única tarea (coger cuchara, recoger garbanzos, verter en olla), un único brazo (YAM Ultra 2) y una única mano (Sharpa Wave de 28 articulaciones); no generaliza a otras tareas ni morfologías.
- Dependencia de una instrucción fija en inglés y de un episodio de un solo comando; no hay soporte multi-turno ni cambio de instrucción.
- Configuración de openpi modificada no incluida: el commit `5eaae0d` con las configuraciones de vertido no se distribuye en el repositorio, lo que dificulta la reproducción exacta.
- Sin bundle de serving ni comprobación de consultas grabadas, a diferencia de la variante de tres vistas; el despliegue requiere montar la inferencia desde cero.
- Licencia no disponible: el uso comercial queda sujeto a los términos de openpi y del modelo base `pi05_base`, que deben consultarse por separado.
- Riesgo de alucinación en el sentido de acciones no válidas o fuera de distribución: al ser una política de control, puede emitir comandos articulares incoherentes ante entradas visuales distintas de las de entrenamiento.
- Sesgos conocidos: no disponible; no se documenta ningún análisis de sesgo.
- `RUN_INFO.txt` contiene rutas del clúster de entrenamiento y no tiene línea de salida por haber sido detenido el job.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_limits_meascam_nopause_cw_1cmd_zedaug_5k
- Checkpoint del mismo entrenamiento en el paso 10.000: https://huggingface.co/Superstar111/pour_videoprior_limits_meascam_nopause_cw_1cmd_zedaug_10k
- Variante de tres vistas (paso 10.000): https://huggingface.co/Superstar111/pour_videoprior_limits_meascam_nopause_1cmd_zedaug_10k
- openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
