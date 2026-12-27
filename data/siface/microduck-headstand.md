# SiFace/microduck-headstand

## Resumen

SiFace/microduck-headstand es una política de control por refuerzo para el robot bípedo de bolsillo Microduck de Pollen Robotics, empaquetada como un archivo ONNX (`policy.onnx`) que se carga con la librería `microduck`. Su tarea es ejecutar una habilidad acrobática concreta: el robot, que parte de la posición de pie, se inclina, se equilibra sobre la cabeza con las patas en el aire y después vuelve a ponerse de pie. Es relevante para desarrolladores de robótica porque demuestra el flujo completo de entrenamiento y despliegue de políticas para hardware de bajo coste, integrando en un solo archivo la política de equilibrio entrenada por el autor y la política `velstand.onnx` de Pollen Robotics para la recuperación.

La política opera a 50 Hz con un espacio de observación de 61 dimensiones y 14 acciones, e incluye internamente el normalizador de observaciones. Está entrenada sobre el simulador de Microduck (MuJoCo) con variaciones de suelo, y el propio autor advierte de que nunca se ha probado en un robot físico: es exclusivamente una política de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por refuerzo (red neuronal entrenada con RL, exportada a ONNX); arquitectura interna concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; opera en tiempo real a 50 Hz con 61 observaciones y 14 acciones por paso |
| Tipos de cuantizacion | No disponible (solo se distribuye ONNX) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | Apache 2.0 (el vídeo de demostración usa modelos 3D de Pollen Robotics bajo CC BY-NC-SA 4.0) |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

Se trata de un modelo de robótica basado en reinforcement learning, no de un modelo de lenguaje: una política que mapea 61 observaciones a 14 acciones a 50 Hz. El normalizador de observaciones está embebido en el propio `policy.onnx`. El archivo combina dos políticas: la habilidad de *headstand* (voltereta y equilibrio sobre la cabeza) entrenada por SiFace, y `velstand.onnx` de `pollen-robotics/microduck-policies`, sin modificar, que se encarga de levantarse cuando la habilidad termina.

El entrenamiento se hizo en un Mac con `microduck-lab` de Jonathan Hawkins, partiendo de su lección de headstand y añadiendo el cuerpo y los motores de engranajes metálicos del Microduck de producción, mezcla de suelos (normal, baldosa, goma, moqueta, moqueta gruesa y blanda), un aterrizaje más suave y el suavizado de movimiento que aplica el software del robot. La ejecución sigue el perfil del robot real: ganancia completa de servos durante el headstand, 0,8 al levantarse y el suavizado por defecto.

## Capacidades

- Ejecución de una habilidad motora completa: inclinarse, equilibrarse sobre la cabeza con las patas en el aire y volver a la posición de pie.
- Equilibrio estático sobre la cabeza con una carga de aproximadamente 0,10 Nm en el servo de pitch del cuello (frente a 0,61 Nm de par a parada).
- Recuperación de la posición de pie mediante la política `velstand.onnx` de Pollen Robotics.
- Operación en tiempo real a 50 Hz con 61 entradas y 14 salidas.
- Aceptación de comando de «hacer el headstand» mediante `--command 1,0,0`.
- No dispone de capacidades de lenguaje, visión ni tool calling; es un modelo específico de control motor.

## Casos de uso

- Demostraciones de acrobacia robótica: el modelo ejecuta una secuencia coreografiada de equilibrio sobre la cabeza, útil para vídeos de producto, eventos y divulgación sobre robots de bajo coste.
- Investigación en aprendizaje por refuerzo para robótica: se puede usar como punto de partida y referencia de una política entrenada con `microduck-lab`, comparando resultados en distintos suelos.
- Pruebas de robustez frente a la superficie: con resultados medidos en simulación (98/100 en suelo normal, 68 en mojado, 23 en moqueta gruesa), sirve como banco de pruebas para estudiar sensibilidad al rozamiento y la deformabilidad del suelo.
- Integración en pipelines de desarrollo de habilidades: al ser un único archivo ONNX compatible con `robotctl`, permite probar el flujo `robotctl policy add ... --hold 6 --command 1,0,0` y validar la gestión de comandos y tiempos de retención.
- Evaluación de esfuerzos en actuadores: los datos de par (hasta 0,7–1,0 Nm en los servos de pitch, yaw y roll de la cabeza durante la transición) sirven para estimar consumo, calentamiento y fiabilidad de los motores.
- Formación y docencia: es un ejemplo didáctico de cómo combinar una política entrenada por terceros con otra de la comunidad para construir una habilidad compuesta.

## Benchmarks y rendimiento

Resultados en simulación proporcionados por el autor (100 intentos por suelo, con la ganancia de servos y el suavizado del robot real):

| Suelo | Equilibrado 3 s o más | De pie al final |
|---|---|---|
| Normal | 98 | 100 |
| Baldosa | 95 | 100 |
| Goma | 94 | 99 |
| Moqueta | 98 | 100 |
| Pendiente de 3° | 93 | 100 |
| Mojado | 68 | 86 |
| Pendiente de 6° | 54 | 92 |
| Moqueta gruesa y blanda | 23 | 95 |

Impacto de la cabeza: en suelo normal equivale a una caída de 2 cm típicamente y 9 cm en el peor caso; el peor caso en cualquier suelo fue de unos 54 cm, sobre moqueta gruesa. Esfuerzo motor: equilibrio a ~0,10 Nm en el servo de pitch del cuello; durante el vuelco y la incorporación los servos de pitch, yaw y roll de la cabeza alcanzan de forma breve 0,7–1,0 Nm, cerca de su límite. Los valores de suelo son estimaciones del autor, no mediciones.

No hay resultados de benchmarks de modelos de lenguaje ni comparativos frente a otros modelos.

## Requisitos de hardware

- Hardware objetivo: robot Microduck de Pollen Robotics; el modelo es una política de control y no requiere GPU para su inferencia.
- VRAM estimada: no disponible; el archivo se distribuye como ONNX y se ejecuta en el propio robot o en un host con `robotctl`.
- GPU recomendadas: no aplica; el entrenamiento se realizó en un Mac, según la model card.
- Despliegue: mediante `robotctl policy add headstand SiFace/microduck-headstand --hold 6 --command 1,0,0` y `robotctl robot do headstand`. La retención `--hold 6` incluye el vuelco, por lo que el equilibrio dura unos 4–5 segundos.
- Latencia y throughput: ejecución fija a 50 Hz (20 ms por paso).
- Nota: el simulador en línea de Pollen Robotics no puede mostrar esta habilidad, porque interpreta la posición invertida como caída y vuelve a levantar al robot.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| SiFace/microduck-headstand | Política RL (headstand + recuperación) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes | Solo simulación; nunca probada en robot físico |
| pollen-robotics/microduck-policies | Políticas oficiales de Microduck (incluye `velstand.onnx`) | Apache 2.0 | Hugging Face | Base del modelo actual; su `velstand.onnx` está embebido sin cambios |
| Otras políticas de Microduck (no disponibles en la información) | Políticas RL | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Nunca se ha probado en un robot Microduck físico; el propio autor indica que solo se ha simulado.
- La cabeza, con la cámara en su interior, impacta contra el suelo en cada ejecución y el cuerpo rueda por el suelo durante la transición: puede dañar el robot.
- No se ha comprobado la resistencia de la carcasa de la cabeza, la cámara, los engranajes ni los cables.
- La protección contra caídas del robot está desactivada mientras se ejecuta la habilidad.
- Rendimiento degradado en mocheta gruesa (23/100 de equilibrio estable) y en superficies mojadas o con pendiente (68 y 54/100 respectivamente).
- No se simulan calentamiento de servos, caída de tensión de la batería con el tiempo, holgura de engranajes ni desgaste.
- Recomendación del autor: empezar en suelo plano, firme y ligeramente acolchado, con espacio libre y preparación para sujetar el robot; evitar suelos mojados, pendientes y moqueta gruesa.
- La licencia Apache 2.0 cubre `policy.onnx`; el vídeo de demostración usa modelos 3D de Pollen Robotics bajo CC BY-NC-SA 4.0, por lo que no permite uso comercial del vídeo.
- No hay información sobre sesgos, alucinación ni idiomas por tratarse de una política de control motor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SiFace/microduck-headstand
- Vídeo de demostración: https://huggingface.co/SiFace/microduck-headstand/resolve/main/replay.mp4
- Proyecto Microduck de Pollen Robotics: https://github.com/pollen-robotics/microduck
- Políticas oficiales de Microduck: https://huggingface.co/pollen-robotics/microduck-policies
- Herramienta de entrenamiento microduck-lab: https://github.com/jonathanhawkins/microduck-lab
- Licencia CC BY-NC-SA 4.0 del vídeo: https://creativecommons.org/licenses/by-nc-sa/4.0/
