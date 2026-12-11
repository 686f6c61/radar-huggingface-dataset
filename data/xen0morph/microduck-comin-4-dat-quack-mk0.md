# xen0morph/microduck-comin-4-dat-quack-mk0

## Resumen

`microduck-comin-4-dat-quack-mk0` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es un controlador neuronal que traduce observaciones del robot (61 dimensiones a 50 Hz) en acciones de actuación (14 dimensiones), ejecutando una marcha perpetua hasta que se le indique lo contrario. Lo publica el usuario xen0morph en Hugging Face con el pipeline `robotics` y la librería `microduck`.

La relevancia del artefacto es doble. Por un lado, demuestra el flujo de trabajo completo de entrenamiento de políticas para robótica de bajo coste usando simulación masiva (4096 entornos paralelos) con el stack mjlab, un framework de RL basado en MuJoCo. Por otro lado, su empaquetado en ONNX con el normalizador de observaciones embebido y un manifiesto de política versionado (schema 2) lo convierte en un ejemplo de despliegue reproducible en hardware real mediante el daemon `robotctl`.

La model card es extremadamente escueta y con tono humorístico; no documenta arquitectura de red, número de parámetros, composición del dataset ni métricas de rendimiento. Toda la información técnica disponible procede de los metadatos de entrenamiento (task_id, commit, checkpoint, semilla) y del repositorio de desafíos referenciado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal entrenada con RL; red no documentada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos distribuidos en ONNX |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de politica | perpetua (se ejecuta hasta recibir orden de parada) |
| Libreria / runtime | microduck (daemon `robotctl`) |

## Arquitectura y entrenamiento

La model card no describe la topología de la red neuronal (capas, anchuras, función de activación ni tipo de política, p. ej. MLP o red recurrente). Lo que sí documenta es el proceso de entrenamiento: la tarea se identifica como `Mjlab-Sprint2m-MicroDuck`, ejecutada sobre el stack mjlab en su versión 0.1.0 (commit base `1efd853be`), con 4096 entornos simulados en paralelo, un máximo de 1000 iteraciones del agente y semilla 69. El checkpoint final es el 999, lo que sugiere que el entrenamiento agotó el presupuesto de iteraciones configurado.

El entrenamiento se realizó sobre el repositorio `AdityaVersion34/microduck-challenges`, rama `main`, commit `8dd6034b4`. La model card advierte explícitamente que el proceso no es bit-reproducible entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política comparable, pero no idéntica. El normalizador de observaciones está embebido dentro del propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones crudas sin preprocesar.

## Capacidades

- Control locomotor del robot microduck: genera una marcha perpetua a partir de observaciones de 61 dimensiones y produce 14 acciones de actuación a 50 Hz.
- Ejecución continua: la política está diseñada para correr indefinidamente hasta que el daemon reciba una orden de parada o sustitución.
- Despliegue directo en hardware mediante `robotctl policy load <slot> <repo>`.
- Autocontenida en inferencia: el normalizador de observaciones va incluido en el ONNX, lo que elimina la necesidad de un pipeline de preprocesado externo.
- Compatible con el manifiesto de políticas schema 2 del ecosistema microduck, lo que facilita su carga en slots de política del daemon.
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades de texto, visión o audio: es exclusivamente un controlador motor.

## Casos de uso

- Investigación en locomoción de bajo coste: usar la política como línea base para comparar nuevas marchas entrenadas con mjlab sobre el mismo robot y la misma tarea `Mjlab-Sprint2m-MicroDuck`.
- Docencia en RL aplicado a robótica: el flujo completo (clonar repo, `uv sync`, lanzar entrenamiento con 4096 entornos, exportar a ONNX y cargar con `robotctl`) sirve como ejercicio reproducible de extremo a extremo.
- Pruebas de integración del daemon microduck: cargar la política en un slot permite validar el pipeline de manifiestos schema 2, la inyección del normalizador y la frecuencia de control de 50 Hz en un robot real o simulado.
- Benchmark de simulación a realidad: medir la degradación de la marcha al transferir la política del simulador mjlab al hardware físico, un problema clásico de sim-to-real en robótica.
- Demostraciones y divulgación: una marcha perpetua lista para cargar en el robot resulta útil para exhibiciones donde se quiere mostrar locomoción autónoma sin entrenar nada in situ.
- Base para fine-tuning o currículos de RL: partir del checkpoint 999 como inicialización y aplicar currículos de dificultad creciente (terrenos, perturbaciones) en el mismo entorno de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, velocidad de marcha, tasa de caídas ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño (probablemente del orden de kilobytes a pocos megabytes), aunque no se confirma.
- GPU recomendadas para entrenamiento: no especificadas; el entrenamiento usó 4096 entornos paralelos, lo que en la práctica requiere una GPU de datacenter (A100, H100 o similar) para ejecutarse con esa configuración.
- GPU para inferencia: no disponible; por el tamaño aparente del artefacto, cualquier acelerador modesto o incluso CPU debería bastar para ejecutar el ONNX, pero no hay datos confirmados.
- Despliegue: runtime microduck mediante el daemon `robotctl`; el artefacto se carga en un slot de política con `sudo robotctl policy load <slot> xen0morph/microduck-comin-4-dat-quack-mk0`.
- Latencia y throughput: no disponibles; el único dato temporal es la frecuencia de control objetivo de 50 Hz (periodo de 20 ms por ciclo de inferencia).

## Comparativa con modelos similares

No disponible. La model card no referencia políticas comparables y no se dispone de información sobre otros modelos de la misma tarea (`Mjlab-Sprint2m-MicroDuck`) ni de sus métricas.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe la arquitectura de red, el número de parámetros, la composición del dataset de entrenamiento ni las métricas de recompensa, lo que dificulta evaluar su calidad antes de desplegarla.
- Licencia no disponible: no se puede asumir permiso para uso comercial ni para redistribución; conviene contactar con el autor antes de integrarla en un producto.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento no es bit-reproducible; los pesos publicados no pueden regenerarse de forma idéntica.
- Sin garantías de transferencia sim-to-real: no hay datos de validación en hardware físico, por lo que el rendimiento en el robot real es incierto.
- Ámbito de uso restringido: es una política de locomoción para un robot concreto (microduck); no es reutilizable en otros robots ni en tareas distintas sin reentrenamiento.
- Riesgo de comportamiento inseguro en hardware: una marcha perpetua sin mecanismos documentados de parada de emergencia más allá de la orden del daemon exige supervisión durante las pruebas.
- Idiomas y sesgos: no aplica en el sentido habitual, pero no hay evaluación de robustez ante perturbaciones, terrenos irregulares o fallos de sensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xen0morph/microduck-comin-4-dat-quack-mk0
- Repositorio de entrenamiento (microduck-challenges): https://github.com/AdityaVersion34/microduck-challenges
- Repositorio del robot microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
