# winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_2cam_60eps_policy

## Resumen

Esta ficha describe una política de robotica de tipo vision-language-action (VLA) publicada en Hugging Face por el usuario winston-junjie-feng. Se trata de un fine-tuning de lerobot/smolvla_base, el modelo compacto de SmolVLA presentado en el articulo arXiv:2506.01844, orientado a ejecutar una unica tarea de manipulacion: colocar un stressball naranja dentro de una caja. El modelo consume el estado articular del robot y tres imagenes de camara, y produce un vector de accion de 6 dimensiones.

El interes practico reside en que SmolVLA esta disenado para inferencia en hardware de consumo, con unos 450 millones de parametros totales (segun los metadatos del Hub) y un repositorio de 0,9 GB en safetensors, lo que permite desplegarlo en GPUs de gama media para experimentos de imitacion robonica. Esta version concreta se entreno con 60 episodios y 45.034 frames a 30 FPS mediante LeRobot 0.7.0, por lo que su utilidad fuera de la tarea y del montaje de grabacion original es limitada.

Es relevante ahora porque ilustra el flujo completo de LeRobot para grabar datos, ajustar una política VLA y desplegarla sobre un robot so_follower, un patron cada vez mas habitual en laboratorios con presupuesto reducido. La licencia Apache 2.0 facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), derivada de un VLM compacto con modulo de acciones; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la ventana la fija la historia de observaciones que configure el entorno de inferencia) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible; la tarea esta definida mediante una instruccion en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,9 GB, libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action compacto que combina un backbone vision-lenguaje con un modulo de prediccion de acciones, segun la model card y el articulo arXiv:2506.01844. En esta ficha la informacion disponible no detalla el numero de capas, dimension del hidden state ni el mecanismo exacto de fusion entre las imagenes y el estado del robot; si se conocen las entradas y salidas: `observation.state` de forma (6,), tres imagenes `observation.images.camera1`, `camera2` y `camera3` de forma (3, 256, 256) y una accion de salida de forma (6,). El modelo parte de lerobot/smolvla_base y se ha ajustado por imitacion supervisada.

El entrenamiento se realizo con LeRobot 0.7.0 sobre el dataset winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130: 60 episodios, 45.034 frames a 30 FPS, con la instruccion "place the orange stressball into the box". La configuracion registrada es de 20.000 pasos, batch size 16, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. No consta uso de RLHF, DPO ni tecnicas de refuerzo; el proceso es de clonado de comportamiento sobre demostraciones. El robot de destino es de tipo `so_follower` y las camaras declaradas en la model card son `claw` y `birdeyes`, aunque las entradas del pipeline aparecen como camera1, camera2 y camera3, lo que conviene verificar al desplegar.

## Capacidades

- Generacion de acciones de robot de 6 dimensiones a partir de observaciones visuales y del estado articular.
- Control visuomotor condicionado por una instruccion textual en lenguaje natural.
- Procesamiento de tres flujos de imagen simultaneos a 256x256 píxeles cada uno.
- Ejecucion de una tarea concreta de manipulacion: colocar un objeto (stressball naranja) en una caja.
- Integracion con el ecosistema LeRobot mediante `lerobot-rollout` para despliegue y `lerobot-train` para fine-tuning adicional.
- No consta soporte de tool calling, razonamiento multi-paso, agentes, vision general fuera del bucle de control ni capacidades de audio.

## Casos de uso

- Reproduccion de la tarea de pick-and-place en un robot so_follower: el modelo ejecuta la politica entrenada con la instruccion "place the orange stressball into the box" mediante `lerobot-rollout`, siendo adecuado porque el dataset y las entradas coinciden exactamente con el montaje de grabacion.
- Linea base para investigacion en imitacion: sirve como referencia de partida al comparar nuevos metodos de aprendizaje por demostracion sobre el mismo dataset de 60 episodios.
- Prototipado de pipelines de robotica en laboratorio: al ocupar 0,9 GB en safetensors y unos 450 millones de parametros, se puede cargar en equipos modestos para validar el flujo completo de LeRobot antes de invertir en modelos mayores.
- Reentrenamiento y transferencia a nuevas tareas: partiendo de esta politica o de smolvla_base, se pueden grabar nuevos episodios con `lerobot-train` y ajustar el modelo a objetos o posiciones distintas.
- Demostraciones docentes de VLA: el repositorio permite mostrar de extremo a extremo como se graba un dataset, se entrena una politica y se despliega en hardware real con comandos de la CLI de LeRobot.
- Evaluacion de robustez con variaciones de camara o iluminacion: el modelo usa tres vistas, por lo que cambios controlados en `claw` y `birdeyes` permiten medir la sensibilidad de la politica a perturbaciones visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 millones de parametros en safetensors, en FP32 rondaria 1,8 GB solo de pesos; en BF16/FP16 aproximadamente 0,9 GB; a 8 bits, unos 0,45 GB. No hay cifras oficiales publicadas para esta politica.
- GPU recomendadas: la model card de SmolVLA indica despliegue en hardware de consumo; no se especifican modelos concretos para esta politica.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 4-8 GB de VRAM o mas, aunque no se han publicado requisitos verificados.
- Opciones de despliegue: LeRobot con `lerobot-rollout` (estrategia `base`) sobre el robot so_follower; el runtime exacto por debajo de LeRobot no esta detallado en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Como referencia de captura, el dataset se grabo a 30 FPS, pero no se ha medido la latencia de inferencia de la politica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta politica (smolvla, 60 eps) | 450.046.176 | 3 imagenes 256x256 + estado (6,) | Sin resultados de evaluacion | Apache 2.0 | Hugging Face, 0 descargas y 0 likes a fecha de creacion |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 segun el modelo base referenciado | Hugging Face, modelo base oficial de LeRobot |
| Otras politicas VLA de LeRobot (p. ej. variantes de OpenVLA) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no puede completarse con la informacion proporcionada; los datos de OpenVLA u otras politicas no aparecen en el material consultado.

## Limitaciones y advertencias

- El modelo esta ajustado a una unica tarea y a un montaje muy concreto: 60 episodios de una misma instruccion y un mismo objeto. Su generalizacion a otras tareas, objetos o escenas es previsiblemente muy limitada.
- No existen resultados de evaluacion real en robot, por lo que se desconoce su tasa de exito y su robustez ante cambios de iluminacion, posicion de objetos o distractores.
- Las camaras declaradas en la model card (`claw`, `birdeyes`) no coinciden literalmente con los nombres de entrada del pipeline (`camera1`, `camera2`, `camera3`); un error de correspondencia al desplegar degradara el comportamiento.
- El estado y la accion son vectores de 6 dimensiones, lo que ata la politica a una cinematica y a un tipo de robot (`so_follower`); no es trasladable sin reentrenamiento a robots con otra morfologia.
- No hay informacion sobre sesgos del modelo, manejo de idiomas distintos del de la instruccion ni comportamiento fuera de distribucion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset asociados deben revisarse por separado; no se dispone de detalles adicionales sobre el dataset en esta ficha.
- Al ser una politica de control, los fallos pueden provocar movimientos no deseados del robot; se recomienda ejecutar con limites de velocidad y supervision fisica durante las pruebas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_2cam_60eps_policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130
- Articulo SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
