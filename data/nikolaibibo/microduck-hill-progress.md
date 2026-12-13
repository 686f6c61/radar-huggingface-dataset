# Nikolaibibo/microduck-hill-progress

## Resumen

`microduck-hill-progress` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta de locomoción —ascender una pendiente de 1 metro y medio (`Mjlab-HillClimb1m5-MicroDuck`)— y se distribuye como un artefacto ONNX que se carga directamente en una ranura de política del daemon del robot. Lo publica el usuario Nikolaibibo en Hugging Face con fecha de diciembre de 2026.

A diferencia de un modelo de lenguaje, aquí no hay pesos de un transformer ni una ventana de contexto textual: es un controlador reactivo que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz, ejecutándose de forma continua hasta que se le indique lo contrario. La relevancia es doble: por un lado demuestra el flujo completo de entrenamiento y despliegue del ecosistema microduck (entorno `mjlab`, entrenamiento con GPU y exportación a ONNX); por otro, sirve como referencia reproducible de una política de locomoción en terreno inclinado para quien quiera entrenar sus propias variantes.

El repositorio es de tamaño prácticamente nulo (0.0 GB reportados) y no acumula descargas ni interacciones, lo que encaja con un artefacto experimental de nicho más que con un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política para control robótico (aprendizaje por refuerzo), exportada a ONNX; topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no aplica (modelo de control motor, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrena con el framework `mjlab` (versión base `mjlab-microduck 0.1.0`, commit `1efd853be`) sobre el repositorio `microduck-challenges` de Pollen Robotics, en la rama `main` y el commit `292f884eb`. La tarea es `Mjlab-HillClimb1m5-MicroDuck`: subir una pendiente de 1,5 metros. El entrenamiento se lanzó el 12 de diciembre de 2026 con 4096 entornos paralelos, un máximo de 3000 iteraciones, semilla 1 y registro en TensorBoard; el checkpoint publicado corresponde a la iteración 1000. El resultado es una política perpetua (se ejecuta de forma indefinida) que ocupa una ranura de política en el daemon del robot.

Un detalle técnico relevante es que el normalizador de observaciones va embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesar. El autor advierte explícitamente que el entrenamiento por refuerzo con GPU no es reproducible bit a bit entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no los mismos pesos. No se documenta la composición del dataset (en RL no hay dataset supervisado al uso), ni detalles de la red, ni si hubo fases de ajuste adicionales.

## Capacidades

- Locomoción cuadrúpeda continua sobre terreno inclinado: ejecuta una marcha (gait) que asciende pendientes de hasta 1,5 metros de desnivel en el entorno simulado de la tarea.
- Control reactivo a 50 Hz con observación de 61 dimensiones y 14 acciones, adaptado a la morfología del microduck.
- Ejecución perpetua: la política no tiene condición de parada propia; corre hasta que el operador la descargue o la sustituya.
- Integración directa con el daemon del robot mediante `robotctl policy load <slot> <repo>`.
- Autocontenida en un único archivo ONNX con normalización incluida, lo que simplifica el despliegue en el robot.
- No soporta tool calling, function calling, agentes, razonamiento multi-step, texto, visión ni audio: es exclusivamente un controlador motor.

## Casos de uso

- Locomoción en pendientes para el microduck: cargar la política en una ranura y dejar que el robot ascienda rampas de hasta 1,5 m en entornos de simulación o réplica física, aprovechando que la política está entrenada específicamente para esa tarea.
- Base de referencia para entrenar variantes: usar el comando de reproducción documentado (4096 entornos, 3000 iteraciones, semilla 1) como punto de partida para generar políticas propias con distintas semillas ocurrículums de terreno.
- Evaluación de robustez en simulación: comparar el comportamiento de esta política con otras del mismo repositorio de retos para medir el efecto de cambios en el terreno o en la recompensa.
- Demostración del pipeline completo microduck: sirve para validar de extremo a extremo el flujo entrenamiento en `mjlab` → exportación ONNX → carga con `robotctl` en el daemon.
- Pruebas de integración del daemon: al ser un artefacto pequeño y autocontenido, es útil para verificar el manejo de manifiestos de esquema 2 y la carga de políticas en ranuras.
- Docencia e investigación en RL aplicado a robótica: ejemplo reproducible de una tarea de locomoción con parámetros de entrenamiento y semilla publicados, adecuado para estudiar la variabilidad entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, tasa de éxito en la tarea ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un ONNX de tamaño reducido (el repositorio reporta 0.0 GB), por lo que la inferencia cabe holgadamente en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas para entrenamiento: no se especifica el modelo exacto; el comando usa 4096 entornos paralelos, lo que en la práctica exige una GPU de datacenter (A100, H100 o similar) para resultar viable en tiempos razonables.
- GPU de consumo: la inferencia es trivial para cualquier RTX; el entrenamiento con 4096 entornos probablemente no cabe en una GPU de consumo de 24 GB sin reducir `num-envs`.
- Opciones de despliegue: ONNX Runtime (formato nativo del artefacto) y el daemon microduck mediante `robotctl policy load`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la política está diseñada para operar a 50 Hz, pero no se publican mediciones de latencia real en el robot.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-hill-progress (este) | Política RL en ONNX | Ascenso de pendiente 1,5 m | 61-D obs, 14 acciones, 50 Hz | no disponible | Hugging Face, 0 descargas |
| Otras políticas del repo `microduck-challenges` | Políticas RL en ONNX | Distintas tareas de locomoción | Variable según tarea | no disponible | Repositorio de retos de Pollen Robotics |
| Políticas de locomoción para cuadrúpedos tipo Unitree (p. ej. legged_gym / Isaac Gym) | Políticas RL | Locomoción general | Variable | habitualmente MIT o similar | Repositorios públicos de investigación |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada para una única tarea (ascenso de pendiente de 1,5 m) y no se garantiza su comportamiento en otros terrenos, velocidades o configuraciones del robot.
- Sin datos de licencia: no se especifica licencia, por lo que el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento con GPU no es bit-reproducible; los pesos publicados no se pueden regenerar exactamente.
- Sin métricas publicadas: no hay benchmarks, tasas de éxito ni curvas de recompensa, lo que impide evaluar su calidad sin probarla.
- Dependencia del ecosistema microduck: solo es utilizable con el daemon y el manifiesto de políticas de ese robot; no es portable a otras plataformas sin adaptación.
- Riesgo de fallo en el mundo físico: como toda política entrenada en simulación, puede sufrir la brecha sim-to-real (dinámica, fricción, sensores) y provocar caídas; conviene validarla en entorno controlado.
- Sin soporte de texto, visión ni herramientas: no debe confundirse con un modelo de lenguaje pese a alojarse en Hugging Face.
- Artefacto sin tracción: cero descargas y cero likes en el momento de la consulta, sin evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nikolaibibo/microduck-hill-progress
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
