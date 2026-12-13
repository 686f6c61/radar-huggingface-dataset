# Tayhill1/pyramids-rnd

## Resumen

`Tayhill1/pyramids-rnd` es un agente de aprendizaje por refuerzo profundo entrenado con ML-Agents 1.1.0 sobre el entorno Pyramids, un escenario de Unity utilizado en el curso de Deep RL de Hugging Face. El modelo combina PPO (Proximal Policy Optimization) con RND (Random Network Distillation) para fomentar la exploración durante el entrenamiento. No es un modelo de lenguaje: es una política de control exportada a ONNX que actúa como cerebro de un agente dentro de una escena concreta de Unity.

El entrenamiento se realizó desde cero durante 1.000.087 pasos con semilla 473, usando un entorno headless y actualizaciones en CPU. El resultado es una política que, en la evaluación del autor con 96 episodios, obtiene una recompensa media de 1,168 (desviación estándar 1,125) frente a -1,000 de un controlador aleatorio y de un checkpoint intermedio. La relevancia es limitada fuera del ámbito educativo: sirve como referencia reproducible de un pipeline completo de RL con ML-Agents, exportación ONNX e inferencia independiente.

El repositorio es de tamaño prácticamente nulo (0,0 GB) y no incluye build del simulador, estado del optimizador ni capturas de juego. La licencia no está declarada, lo que condiciona cualquier reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO con RND) exportada a ONNX; red neuronal interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observación depende de la escena de Unity) |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`Pyramids.onnx`) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, el algoritmo de gradiente de política habitual en ML-Agents, al que se añade RND como mecanismo de exploración. RND entrena una red predictora para imitar la salida de una red objetivo fija sobre las observaciones; el error de predicción actúa como recompensa intrínseca y empuja al agente hacia estados novedosos. En inferencia, según la model card, solo se usan recompensas externas: ni la novedad de la red ni el reward shaping se aplican al desplegar la política.

El entrenamiento se ejecutó con ML-Agents 1.1.0 durante 1.000.087 pasos, semilla 473, un único entorno headless y actualizaciones en CPU. Los ficheros YAML y JSON del repositorio contienen la configuración resuelta del entrenador y los retornos brutos por episodio junto con resúmenes de entrenamiento. No se publican detalles sobre el tamaño de las redes, la composición exacta de las observaciones ni hiperparámetros concretos más allá de lo que reflejen esos ficheros. La evaluación se realizó con procesos de jugador nuevos, ONNX Runtime 1.17.3 y salidas deterministas cuando estaban disponibles, comparando dos checkpoints y un controlador aleatorio con la misma semilla por lado.

## Capacidades

- Control de agente en el entorno Pyramids de ML-Agents: selecciona acciones discretas a partir de observaciones de la escena.
- Exploración guiada por RND durante el entrenamiento (no en inferencia).
- Exportación ONNX compatible con ONNX Runtime 1.17.3 para inferencia independiente del entrenador.
- Evaluación reproducible mediante `score.py` con semilla fija y comparación contra política aleatoria.
- Capacidad de resolver parcialmente la tarea: 20 de 96 episodios terminan por límite de tiempo frente a 96 de 96 del controlador aleatorio.
- No soporta tool calling, function calling, agentes multi-paso, multilingüismo, visión general ni modo de razonamiento: es una política específica de una tarea.

## Casos de uso

- Reproducción educativa del curso de Deep RL de Hugging Face: cargar `Pyramids.onnx` como modelo de comportamiento en la escena de ML-Agents correspondiente para verificar el pipeline completo de entrenamiento, exportación e inferencia.
- Evaluación comparativa de algoritmos de exploración: usar el par PPO+RND frente a PPO sin RND en Pyramids como banco de pruebas para medir el efecto de la recompensa intrínseca en tareas con recompensa dispersa.
- Referencia de exportación ONNX en RL: servir de ejemplo de cómo empaquetar una política de ML-Agents y ejecutarla con ONNX Runtime fuera del entrenador, útil para integraciones en producción de agentes Unity.
- Docencia de evaluación rigurosa: el harness `score.py` con semilla fija, procesos de jugador nuevos y comparación contra controlador aleatorio sirve como plantilla para evaluar políticas sin fugas de información.
- Punto de partida para fine-tuning o currículos: reutilizar la configuración YAML/JSON resuelta como base para experimentos con otras semillas o variantes del entorno Pyramids.
- Verificación de reproducibilidad: contrastar los retornos brutos del fichero de resultados con una ejecución propia para validar que el pipeline de ML-Agents 1.1.0 produce resultados consistentes.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Política | Lado | Episodios | Retorno | SD | Decisiones medias | Límites de tiempo |
|---|---|---:|---:|---:|---:|---:|
| uniform (aleatoria) | – | 96 | -1,000 | 0,000 | 1000,0 | 96 |
| Pyramids-399959 (checkpoint) | – | 96 | -1,000 | 0,000 | 1000,0 | 96 |
| final (PPO+RND) | – | 96 | 1,168 | 1,125 | 415,7 | 20 |

El checkpoint intermedio no mejora al controlador aleatorio, mientras que el modelo final reduce las decisiones medias a 415,7 y los límites de tiempo a 20 de 96 episodios, lo que indica que completa la tarea en una fracción de los casos. La dispersión (desviación estándar poblacional de 1,125) es alta en relación con la media, y el autor advierte que los episodios dentro de una misma simulación pueden estar correlacionados. No se declara una puntuación oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la red es presumiblemente pequeña, pero no se publica el número de parámetros.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en CPU y la inferencia usa ONNX Runtime 1.17.3, que funciona en CPU.
- Compatibilidad con GPU de consumo: probable en cualquier GPU con soporte ONNX Runtime, pero no confirmada por el autor.
- Opciones de despliegue: ONNX Runtime (versión 1.17.3 usada en la evaluación), el propio player de ML-Agents y el harness `score.py` del repositorio.
- Latencia y throughput: no disponibles. La evaluación reporta decisiones medias por episodio (415,7 en el modelo final) pero no tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Retorno medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tayhill1/pyramids-rnd (PPO+RND) | Política RL (ONNX) | Pyramids (ML-Agents) | 1,168 ± 1,125 (96 episodios) | no disponible | Hugging Face, 0 descargas |
| Pyramids-399959 (mismo repo) | Checkpoint PPO+RND | Pyramids | -1,000 ± 0,000 | no disponible | Incluido en el mismo repo |
| Controlador uniforme (aleatorio) | Baseline | Pyramids | -1,000 ± 0,000 | no disponible | Referencia del harness |

No se dispone de información sobre otras políticas públicas entrenadas en Pyramids con las que comparar parámetros, contexto o rendimiento. Los tres elementos de la tabla proceden de la misma model card y del mismo harness de evaluación, por lo que la comparación es interna al proyecto.

## Limitaciones y advertencias

- Específico de una única tarea: la política solo funciona en la escena Pyramids de ML-Agents y con la configuración de observaciones y acciones con la que se entrenó.
- Rendimiento moderado: retorno medio de 1,168 con desviación estándar de 1,125 y 20 de 96 episodios terminados por límite de tiempo; no resuelve la tarea de forma fiable.
- Checkpoint intermedio inútil: el modelo Pyramids-399959 obtiene el mismo retorno que el controlador aleatorio (-1,000), lo que sugiere inestabilidad en el entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución; hay que consultar los términos del autor antes de compartir.
- Sin build del simulador: el repositorio no incluye el ejecutable de Unity; el evaluador espera la build del autor en `/tmp/course` y la variable `TASK=Pyramids`, por lo que hay que adaptar rutas para reproducir.
- Sin estado del optimizador ni capturas: no es posible reanudar el entrenamiento desde el repositorio tal cual.
- Correlación entre episodios: el autor advierte que los episodios de una misma simulación pueden estar correlacionados, lo que reduce la fiabilidad de la desviación estándar reportada.
- Sin verificación independiente: los resultados del model-index están marcados como no verificados (`verified: false`).
- Riesgo de sobreinterpretación: al ser un proyecto de curso, no debe tratarse como referencia de estado del arte en RL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/pyramids-rnd
- Curso de Deep RL de Hugging Face, unidad 5 (hands-on): https://huggingface.co/learn/deep-rl-course/unit5/hands-on
- Documentación de ML-Agents: no disponible en la información proporcionada
- Paper de PPO: no disponible en la información proporcionada
- Paper de RND (Random Network Distillation): no disponible en la información proporcionada
- Repositorio de código o demo: no disponible en la información proporcionada
