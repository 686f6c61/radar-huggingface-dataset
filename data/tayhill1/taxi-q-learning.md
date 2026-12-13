# Tayhill1/taxi-q-learning

## Resumen

`Tayhill1/taxi-q-learning` es un artefacto de aprendizaje por refuerzo publicado en Hugging Face por el usuario Tayhill1. No se trata de un modelo de lenguaje ni de una red neuronal profunda, sino de una tabla Q aprendida mediante Q-learning tabular sobre el entorno `Taxi-v3` de Gymnasium. El autor lo describe explicitamente como un ejercicio local del curso de Deep RL de Hugging Face, sin puntuacion oficial emitida para esta instantanea.

El modelo resuelve el problema clasico de Taxi-v3: un agente debe recoger y dejar pasajeros en una cuadricula de 5x5 con cuatro ubicaciones de recogida y entrega. El espacio de estados es discreto y finito (500 estados) y el de acciones tambien (6 acciones), por lo que una tabla Q es suficiente y no requiere parametros neuronales. El repositorio ocupa 0.0 GB, lo que confirma que los pesos son una matriz numerica de pequeno tamano.

Su relevancia es exclusivamente educativa y de referencia: sirve para reproducir un experimento de Q-learning con semillas fijas y para comparar el rendimiento de una politica determinista frente a acciones aleatorias. No es un modelo apto para produccion ni para tareas de generacion, razonamiento o vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (tabla Q sobre espacio de estados discreto) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones, sin pesos neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de un solo paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tabla numerica serializada, presumiblemente pickle o array; el autor menciona "numeric array with pickle disabled") |

## Arquitectura y entrenamiento

La arquitectura es Q-learning tabular clasico. El agente mantiene una tabla Q indexada por estado y accion, actualizada con la regla de Bellman a partir de transiciones muestreadas del entorno. El factor de descuento es 0.95 y el entrenamiento se realizo durante 30.000 episodios con la configuracion por defecto de `Taxi-v3`. No hay red neuronal, ni funcion de aproximacion, ni proceso de RLHF, DPO o ajuste supervisado.

El autor indica que la tabla se aprende de transiciones muestreadas y que el planificador se usa unicamente en la auditoria. La inferencia lee el array numerico con pickle deshabilitado, lo que sugiere una precaucion de seguridad al cargar el artefacto. La reproducibilidad depende de Python 3.12, NumPy y Gymnasium 0.29.1; el autor advierte que cambios en las librerias pueden alterar la simulacion y la replicacion exacta.

## Capacidades

- Resolucion del entorno `Taxi-v3` mediante politica determinista derivada de la tabla Q.
- Seleccion de accion discreta entre las 6 acciones del entorno (movimiento en cuatro direcciones, recoger y dejar pasajero).
- Reproduccion de trayectorias con semillas fijas mediante el script `replay.py`.
- Comparacion de retornos almacenados con el flag `--test`.
- Auditoria de politica con planificador separado del aprendizaje.
- No dispone de generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Docencia de Q-learning tabular: el artefacto sirve como ejemplo reproducible de un agente que aprende una tabla Q en un entorno discreto, util en cursos introductorios de RL.
- Verificacion de pipelines de evaluacion: los scripts `replay.py` y `metrics.json` permiten comprobar que un entorno Gymnasium produce los mismos retornos con las mismas semillas.
- Comparacion de politicas: el retorno de la politica determinista (7.8620) frente a acciones aleatorias (-771.6620) sirve para ilustrar la diferencia entre aprendizaje y aleatoriedad en un mismo conjunto de semillas.
- Pruebas de carga segura de artefactos: la carga del array numerico con pickle deshabilitado puede usarse como ejemplo de practica defensiva al deserializar pesos.
- Auditoria de agentes con planificador: el uso del planificador solo en la fase de auditoria ejemplifica la separacion entre entrenamiento y evaluacion.
- Reproduccion de experimentos con semillas fijas: util para validar que cambios de version en Gymnasium o NumPy rompen la replicacion exacta, como advierte el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | Taxi-v3 | mean_reward | 7.8620 +/- 2.5509 |
| Reinforcement Learning | Taxi-v3 | retorno de accion aleatoria (referencia) | -771.6620 |
| Reinforcement Learning | Taxi-v3 | retorno de trayectoria de replay (seed 90000) | 7.000 |

La evaluacion se realizo sobre 500 episodios retenidos con semilla 61000. El autor indica que la diferencia frente a acciones aleatorias es de 5.3111 y que estas estadisticas describen una unica politica entrenada, sin medir variacion entre ejecuciones de entrenamiento. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; la tabla Q es un array de 500 x 6 valores, del orden de kilobytes.
- GPU recomendadas: no aplica; la inferencia es CPU-only.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: ejecucion local con Python 3.12, NumPy y Gymnasium 0.29.1 mediante `python replay.py`; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen de la simulacion de Gymnasium, no del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tayhill1/taxi-q-learning | Tabla Q (500 x 6) | no aplica | mean_reward 7.8620 en Taxi-v3 | no disponible | Hugging Face, 0 descargas |
| Politica aleatoria en Taxi-v3 | no aplica | no aplica | retorno -771.6620 en las mismas semillas | no aplica | referencia del propio autor |
| Otros agentes tabulares de Taxi-v3 | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso en ese sentido es inadecuado.
- El propio autor indica que no hay puntuacion oficial emitida para esta instantanea y que se trata de un ejercicio local del curso.
- La evaluacion cubre una unica politica entrenada; no mide variacion entre ejecuciones de entrenamiento, por lo que la robustez del resultado es limitada.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial o redistribucion.
- La replicacion exacta depende de Python 3.12, NumPy y Gymnasium 0.29.1; cambios de version pueden alterar la simulacion.
- El autor advierte de cargar solo archivos locales y de normalizacion de confianza, y de mantener el entorno y sus recursos separados.
- El artefacto se carga con pickle deshabilitado, lo que implica que el formato de serializacion debe tratarse con precaucion.
- No hay datos sobre sesgos, alucinacion o limitaciones idiomaticas porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/taxi-q-learning
- Curso de Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course/unit0/introduction
- Replay de trayectoria: replay.mp4 (referenciado en la model card)
- Trayectoria detallada: trajectory.json (referenciado en la model card)
- Codigo de entrenamiento: tables.py (referenciado en la model card)
- Mediciones con semillas: metrics.json (referenciado en la model card)
- Script de reproduccion: replay.py (referenciado en la model card)
