# winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_2cam_policy

## Resumen

Este repositorio contiene una política de robotica entrenada con SmolVLA, un modelo de vision-lenguaje-accion (VLA) compacto desarrollado por Hugging Face y presentado en el articulo arXiv 2506.01844. La política es un ajuste fino de `lerobot/smolvla_base` sobre el conjunto de datos `winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130`, que cubre la tarea "place the orange stressball into the box" con 50 episodios y 36.742 fotogramas a 30 FPS.

El modelo toma como entrada el estado del robot (vector de 6 dimensiones) y tres imagenes de camara de 256x256 y produce un vector de accion de 6 dimensiones, lo que lo hace adecuado para control de imitacion en un robot `so_follower`. Con 450 millones de parametros y un repositorio de 0,9 GB, SmolVLA esta disenado para ejecutarse en hardware de consumo, lo que reduce la barrera de entrada para experimentar con politicas VLA en robotica real.

Es relevante ahora porque demuestra el flujo completo de LeRobot: grabar datos, ajustar una politica VLA y desplegarla en un robot fisico con comandos de linea de comandos, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (SmolVLA); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Camaras | claw, birdeyes (entradas de imagen de 3x256x256) |
| Entrada de estado | observation.state, forma (6,) |
| Salida de accion | action, forma (6,) |
| Libreria | lerobot (version 0.7.0) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion compacto que combina percepcion visual, comprension del lenguaje y generacion de acciones para control robotico. La model card no detalla la arquitectura interna (backbone de vision, modelo de lenguaje o cabeza de accion); solo indica que es un VLA eficiente y desplegable en hardware de consumo. La politica concreta de este repositorio consume tres imagenes de 256x256 y un vector de estado de 6 dimensiones, y emite un vector de accion de 6 dimensiones.

El ajuste fino se realizo sobre `lerobot/smolvla_base` con el conjunto de datos del autor: 50 episodios, 36.742 fotogramas a 30 FPS, para la tarea "place the orange stressball into the box". La configuracion de entrenamiento fue de 20.000 pasos, tamano de lote 16, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000, usando LeRobot 0.7.0. No se indica en la informacion disponible si hubo etapas de RLHF, DPO u otras tecnicas de alineacion, ni el numero de tokens o composicion del dataset de preentrenamiento del modelo base.

## Capacidades

- Generacion de acciones roboticas de 6 dimensiones a partir de observaciones visuales y de estado.
- Control de imitacion para la tarea especifica "place the orange stressball into the box".
- Procesamiento de tres flujos de imagen simultaneos (camaras claw y birdeyes, mas una tercera entrada visual).
- Integracion con el ecosistema LeRobot para entrenamiento, evaluacion y despliegue.
- Ejecucion en hardware de consumo segun la descripcion de SmolVLA.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingues: no disponible en la informacion proporcionada (es una politica robotica, no un asistente conversacional).
- Modo thinking, vision generativa o audio: no disponible.

## Casos de uso

- Manipulacion robotica de objetos en laboratorio: la politica ejecuta la tarea de colocar una pelota antiestres naranja en una caja usando las camaras claw y birdeyes, adecuada para validar pipelines de imitacion en un robot so_follower.
- Prototipado rapido de politicas VLA: sirve como referencia para equipos que quieren reproducir el flujo de LeRobot (grabar datos, ajustar y desplegar) antes de entrenar sus propias tareas.
- Evaluacion de hardware de consumo para robotica: al estar disenada para ejecutarse en equipos asequibles, permite medir latencia y viabilidad en GPUs no empresariales.
- Benchmark interno de recogida de datos: los 36.742 fotogramas a 30 FPS y 50 episodios sirven como ejemplo de volumen de datos necesario para una tarea de manipulacion sencilla.
- Educacion e investigacion en aprendizaje por imitacion: el repositorio y el dataset asociado permiten estudiar el efecto de la configuracion de entrenamiento (20.000 pasos, lote 16, LR 0,0001) en el exito de la tarea.
- Base para ajuste fino en tareas relacionadas: al partir de `lerobot/smolvla_base`, se puede reentrenar con nuevos objetos o posiciones manteniendo el mismo esquema de observaciones y acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que aun no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450 millones de parametros en safetensors y un repositorio de 0,9 GB, el modelo es manejable en GPUs de consumo, pero no se especifica la huella exacta.
- GPU recomendadas: no disponible; SmolVLA se describe como desplegable en hardware de consumo.
- Compatibilidad con GPU de consumo: si, segun la descripcion de SmolVLA, aunque no se enumeran modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`) y el flujo de entrenamiento `lerobot-train`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta politica (SmolVLA ajustada) | 450.046.176 | no disponible | Sin resultados de evaluacion publicados | Apache 2.0 | Hugging Face, libreria lerobot |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros modelos VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas como pi0, OpenVLA u otros modelos VLA.

## Limitaciones y advertencias

- La politica esta entrenada para una unica tarea ("place the orange stressball into the box"); no se espera generalizacion a otras tareas sin reentrenamiento.
- No hay resultados de evaluacion publicados, por lo que se desconoce la tasa de exito real en el robot.
- Las entradas de camara deben coincidir con los nombres y claves de observacion del entrenamiento (claw, birdeyes y una tercera camara); un desajuste en la configuracion de camaras invalida la inferencia.
- El conjunto de datos es pequeno (50 episodios), lo que puede limitar la robustez ante cambios de iluminacion, posiciones de objetos o distracciones.
- No se detallan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no es un modelo de lenguaje conversacional.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales no reflejadas en la informacion disponible.
- El modelo esta vinculado a la version 0.7.0 de LeRobot; cambios de version podrian afectar la compatibilidad de la politica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130_smolvla_2cam_policy
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130
- Articulo SmolVLA (arXiv 2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=winston-junjie-feng/orange-stressball_var_box_ball_2cam_50_20261217_171130
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
