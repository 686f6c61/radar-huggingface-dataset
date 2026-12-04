# PINlab/pi05-so101-lerobot

## Resumen

pi05-so101-lerobot es un conjunto de políticas robóticas pi0.5 afinadas con LeRobot (PyTorch) para un brazo robotico SO-101 equipado con dos camaras (fija y handeye) y sin piel tactil. Lo publica PINlab como archivo historico de dos ejecuciones de entrenamiento concretas orientadas a la tarea de recoger una taza blanca. El modelo parte de `lerobot/pi05_base` y se especializa mediante fine-tuning sobre dos datasets propios alojados en el mismo ecosistema (`PINlab/so101_2cam`).

Se trata de un modelo de politica visomotora (vision-language-action), no de un modelo de lenguaje generativo. Su funcion es mapear observaciones visuales y una instruccion textual corta a secuencias de acciones de control del brazo robotico. La relevancia actual radica en que demuestra el flujo completo de entrenamiento y despliegue de pi0.5 sobre hardware accesible (SO-101) usando el stack LeRobot, con checkpoints listos para inferencia.

El repositorio ocupa 18,7 GB y contiene dos carpetas correspondientes a dos configuraciones de datos y pasos de entrenamiento distintos. Segun la model card, estos checkpoints estan superados por ejecuciones posteriores con piel tactil y tres camaras, por lo que se conservan como archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (politica vision-language-action), implementacion LeRobot en PyTorch |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (prompts en ingles, p. ej. "Grab the white cup") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (estructura LeRobot `pretrained_model/`) |

## Arquitectura y entrenamiento

El modelo se basa en pi0.5, una politica visomotora que combina un backbone de vision-lenguaje con un cabezal de generacion de acciones. La implementacion publicada es la de LeRobot en PyTorch, con `chunk_size=50` y `n_action_steps=50`, es decir, predice bloques de 50 acciones por inferencia. Los pesos estan en bfloat16 y el fine-tuning parte de `lerobot/pi05_base`.

El entrenamiento se realizo sobre dos datasets del proyecto `PINlab/so101_2cam`. La primera ejecucion (`grab_cup_2cam_v2`) uso 147 episodios y 82.451 fotogramas, entrenando hasta el paso 20.000. La segunda (`grab_cup_2cam_v4`) uso 146 episodios y 104.819 fotogramas, hasta el paso 30.000. Se empleo batch de 1 por proceso en 2 procesos y semilla 1000. El preprocesador y postprocesador incluyen estadisticas de normalizacion por cuantiles. No se incluye el estado del optimizador (`training_state/`, aproximadamente 15 GB por checkpoint), por lo que los checkpoints sirven para inferencia pero no para reanudar entrenamiento.

## Capacidades

- Generacion de acciones de control para un brazo robotico SO-101 de un solo brazo.
- Percepcion visual con dos camaras: fija (`fixed`) y en la mano (`handeye`).
- Condicionamiento por instruccion textual corta en ingles (por ejemplo, "Grab the white cup").
- Ejecucion de tareas de manipulacion tipo pick-and-place sobre objetos concretos (taza blanca).
- Inferencia en bloques de 50 acciones (`chunk_size=50`, `n_action_steps=50`).
- Integracion con el ecosistema LeRobot para carga y despliegue de politicas.
- No dispone de soporte de tool calling, agentes multi-paso ni capacidades de audio o vision general fuera del dominio robotico entrenado.

## Casos de uso

- Recogida de objetos en laboratorio: el modelo ejecuta la tarea "Grab the white cup" sobre el brazo SO-101, adecuado para validar pipelines de manipulacion con dos camaras.
- Reproduccion de experimentos de investigacion: sirve como checkpoint de referencia para comparar configuraciones de datos (`v2` frente a `v4`) y pasos de entrenamiento (20.000 frente a 30.000).
- Base para fine-tuning posterior: al partir de `lerobot/pi05_base` y estar en formato LeRobot, se puede reutilizar como punto de partida para nuevas tareas, aunque sin estado del optimizador no permite reanudar el entrenamiento original.
- Evaluacion de infraestructura de despliegue: util para probar el flujo `hf download` mas `--policy.path` de LeRobot en un entorno controlado antes de escalar a configuraciones con mas camaras o piel tactil.
- Docencia y demostraciones de VLA: ejemplo concreto de politica visomotora entrenada sobre hardware SO-101 de bajo coste para ilustrar el ciclo completo de datos, entrenamiento e inferencia.
- Benchmark interno de latencia y throughput: al tener dos checkpoints con distinto numero de pasos, permite medir el coste de inferencia en funcion de la configuracion sin variar la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 18,7 GB e incluye dos checkpoints en bfloat16, por lo que cada uno requiere un espacio de pesos del orden de varios GB.
- GPU recomendadas: no especificadas por el autor; al ser una politica pi0.5 en bfloat16, se requiere una GPU con soporte de bfloat16 (serie A100, H100 o RTX 30/40 en adelante) para inferencia comoda.
- Cabe en GPU de consumo: no confirmado; depende del tamano real de los pesos, que no se detalla. La ejecucion original uso 2 procesos con batch 1.
- Opciones de despliegue: LeRobot (PyTorch) mediante `--policy.path`; los checkpoints equivalentes en JAX/openpi estan en `PINlab/pi05-so101`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PINlab/pi05-so101-lerobot | no disponible | no disponible | Politica VLA para SO-101, 2 camaras | Apache 2.0 | Hugging Face (LeRobot) |
| PINlab/pi05-so101 | no disponible | no disponible | Misma politica en formato openpi (JAX) | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | Politica base pi0.5 previa al fine-tuning | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado en una unica tarea ("Grab the white cup") y un unico robot (SO-101); no generaliza a otras tareas sin reentrenamiento.
- No incluye estado del optimizador, por lo que no se puede reanudar el entrenamiento desde estos checkpoints.
- Segun la model card, esta version queda superada por ejecuciones con piel tactil y tres camaras; su uso en produccion deberia considerar esas alternativas.
- No dispone de datos publicados de benchmarks, sesgos ni evaluacion cuantitativa de exito de la tarea.
- Los prompts estan en ingles; no hay informacion sobre soporte multilingue.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datos y del modelo base `lerobot/pi05_base`.
- Al ser una politica robotica, existe riesgo de fallo fisico en la manipulacion; requiere supervision y protocolos de seguridad en el entorno real.

## Enlaces

- Hugging Face: https://huggingface.co/PINlab/pi05-so101-lerobot
- Checkpoints openpi (JAX): https://huggingface.co/PINlab/pi05-so101
- Dataset: https://huggingface.co/datasets/PINlab/so101_2cam
- Modelo base: https://huggingface.co/lerobot/pi05_base
