# Nikolaibibo/microduck-sprint-progress

## Resumen

`microduck-sprint-progress` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de un controlador neuronal que mapea observaciones del robot (61 dimensiones) a acciones de los actuadores (14 dimensiones) a una frecuencia de control de 50 Hz. El autor del artefacto es el usuario Nikolaibibo y el modelo se distribuye en formato ONNX con la librería `microduck`.

La política se presenta como un comportamiento continuo ("perpetual"): una vez cargada en una ranura de política del robot, ejecuta una marcha de forma indefinida hasta que se le indique lo contrario. El entrenamiento se realizó con el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges`, usando 4096 entornos paralelos, un máximo de 3000 iteraciones y el checkpoint 1500 como artefacto final.

Su relevancia es acotada pero concreta: demuestra el flujo completo de entrenamiento, empaquetado y despliegue de políticas de locomoción para un robot educativo de bajo coste, con la normalización de observaciones embebida en el propio ONNX para simplificar la integración en el daemon del robot. No hay información sobre licencia, idiomas ni métricas de rendimiento publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de control entrenada con RL; red feed-forward empaquetada en ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (control reactivo a 50 Hz, sin ventana de contexto) |
| Tipos de cuantización | no disponible (se distribuye directamente como `policy.onnx`) |
| Idiomas soportados | no aplica (modelo de control robótico, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, función de activación ni si emplea memoria recurrente). Lo que sí se especifica es la interfaz: 61 dimensiones de observación como entrada y 14 acciones como salida, operando a 50 Hz. La normalización de las observaciones está incluida dentro del propio grafo ONNX, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesado adicional.

El entrenamiento se realizó con `mjlab-microduck 0.1.0` (commit `1efd853be`) sobre el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges` (commit `ad50da8b7`), con semilla 1, 4096 entornos paralelos y hasta 3000 iteraciones, tomando el checkpoint 1500. El autor advierte explícitamente que el entrenamiento con RL en GPU no es bit-reproducible entre máquinas: repetir el proceso con el mismo código, `uv.lock`, comando y semilla produce una política comparable, no idéntica. No se documentan detalles sobre recompensas, currículo de entrenamiento ni composición del dataset (generado por simulación).

## Capacidades

- Locomoción continua de tipo "sprint" para el robot microduck: la política ejecuta una marcha indefinida hasta que se detiene externamente.
- Control reactivo a 50 Hz con 61 entradas de observación y 14 salidas de acción.
- Integración directa con el daemon del robot mediante `robotctl policy load <slot> Nikolaibibo/microduck-sprint-progress`.
- Normalización de observaciones embebida en el ONNX, lo que elimina pasos de preprocesado en el lado del robot.
- Empaquetado conforme al esquema 2 del manifiesto de políticas microduck (`manifest.json`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un controlador motor, no un modelo generativo.

## Casos de uso

- Locomoción autónoma en el robot microduck: cargar la política en una ranura y dejar que el robot avance de forma continua en entornos de laboratorio o aula, sin necesidad de reentrenar.
- Docencia e investigación en robótica con RL: sirve como referencia funcional de un pipeline completo (entorno mjlab, entrenamiento masivo en paralelo, exportación a ONNX y despliegue en hardware real) para estudiantes que replican el flujo con la semilla y el commit documentados.
- Pruebas de integración del daemon: al seguir el esquema 2 del manifiesto, es útil para validar el cargador de políticas, la ranura de despliegue y el bucle de control a 50 Hz del robot.
- Comparación de políticas en la misma tarea: al existir un `task_id` y un comando de reproducción reproducibles, permite contrastar variantes de entrenamiento (distintas semillas o checkpoints) sobre la misma marcha.
- Demostraciones de bajo coste: para divulgación o ferias donde se necesita un robot cuadrúpedo económico caminando de forma estable y continua sin infraestructura de cómputo pesada.
- Base para ajuste fino o continuación de entrenamiento: el checkpoint 1500 y el repositorio de desafíos permiten partir de esta configuración para explorar otras marchas o velocidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al ejecutarse como ONNX sobre el propio robot, la inferencia se realiza en la computadora del microduck; no se especifican requisitos de VRAM ni GPU para el despliegue.
- No se dispone de tamaño del fichero `policy.onnx` (el repositorio figura con 0.0 GB, dato no fiable para estimar el modelo).
- Para reentrenar: el comando documentado usa 4096 entornos paralelos en GPU, lo que implica una GPU de gama alta (no se especifica modelo concreto; por el volumen de entornos, se requiere habitualmente una GPU de datacenter tipo A100/H100 o similar).
- Opciones de despliegue: runtime `microduck` con `robotctl`; el ONNX es portable a otros runtimes compatibles con ONNX Runtime, aunque no se documenta soporte oficial.
- Latencia y throughput: el bucle de control opera a 50 Hz (20 ms por paso); no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado políticas comparables de la misma categoría (locomoción para microduck) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor.
- Ausencia total de métricas: no hay benchmarks, curvas de recompensa ni evaluación de robustez, por lo que el rendimiento real en hardware no está validado públicamente.
- Entrenado en simulación (mjlab): existe brecha sim-to-real no cuantificada; el comportamiento en el robot físico puede degradarse.
- Comportamiento "perpetuo": la política no incluye lógica de parada; la detención debe gestionarse externamente.
- No reproducible bit a bit: el propio autor advierte que reentrenar produce pesos distintos.
- Sin información sobre sesgos, alucinación o multilingüismo: no aplica a un controlador motor, pero tampoco hay documentación sobre modos de fallo.
- Artefacto con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Dependencia de un stack concreto (`microduck`, esquema 2 del manifiesto): cambios de versión del daemon pueden romper la compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nikolaibibo/microduck-sprint-progress
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de desafíos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
