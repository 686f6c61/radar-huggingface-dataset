# WY1007/smolvla_so101_green_cube

## Resumen

SmolVLA es un modelo compacto de tipo vision-language-action (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot. Resuelve el problema de controlar robots manipuladores a partir de observaciones visuales y de estado, traduciendo instrucciones en lenguaje natural y percepcion visual en acciones motoras de bajo nivel. Su relevancia radica en que acerca la robotica basada en aprendizaje a hardware de consumo, al reducir drasticamente el coste computacional frente a VLA de gran escala.

Esta ficha concreta, `WY1007/smolvla_so101_green_cube`, es un fine-tuning de `lerobot/smolvla_base` sobre un dataset propio de 50 episodios para la tarea especifica "Pick up and place the green cube" (coger y colocar el cubo verde) con un robot SO-101. El modelo tiene 450.046.176 parametros y un tamano de repositorio de 0,9 GB, lo que lo hace desplegable en GPUs de consumo.

Se trata de una politica de imitacion entrenada con LeRobot 0.7.1, no de un modelo de lenguaje general. Su utilidad esta acotada a la tarea y al robot para los que fue entrenado, y no se han publicado resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, segun SmolVLA (paper arXiv:2506.01844) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como texto; el modelo card no detalla cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones, disenada para lograr un rendimiento competitivo con un coste computacional reducido y poder desplegarse en hardware de consumo. La model card no detalla la composicion interna exacta ni el numero de tokens de entrenamiento del modelo base.

Este fine-tuning se entreno sobre el dataset `WY1007/so101_cube_green_v1_20261204_003922`, con 50 episodios, 21.762 frames a 30 FPS y una unica tarea: "Pick up and place the green cube". La configuracion de entrenamiento fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000, usando LeRobot 0.7.1. El modelo consume `observation.state` de forma `(6,)` y tres camaras visuales de `(3, 256, 256)`, y produce una accion de forma `(6,)`. El robot objetivo es `so_follower` con camaras `top` y `wrist`.

## Capacidades

- Control robotico de manipulacion: genera acciones de 6 dimensiones a partir de estado del robot e imagenes.
- Percepcion visual multi-camara: procesa tres flujos visuales de 256x256 (camara superior y de muneca, segun la model card).
- Ejecucion de tareas guiadas por lenguaje: acepta una instruccion textual de tarea ("Pick up and place the green cube") para condicionar la politica.
- Aprendizaje por imitacion: politica entrenada a partir de demostraciones humanas teleoperadas.
- Despliegue en hardware de consumo: tamano reducido (450 M parametros, 0,9 GB) apto para GPUs asequibles.
- Integracion con LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable con `lerobot-train`.
- No soporta tool calling, agentes multi-paso, vision general, audio ni razonamiento conversacional; es una politica de accion, no un asistente.

## Casos de uso

- Recogida y colocacion de objetos en linea de montaje: el modelo ejecuta la tarea "Pick up and place the green cube" sobre un SO-101, adecuado para demostrar pick-and-place automatizado con una politica entrenada especificamente para ese objeto.
- Prototipado rapido de robotica de imitacion: sirve como referencia de fine-tuning de SmolVLA sobre un dataset propio de 50 episodios, util para equipos que quieran replicar el flujo completo con LeRobot.
- Investigacion en aprendizaje por imitacion: permite estudiar el comportamiento de una VLA compacta en tareas de manipulacion con multiples camaras y estado de 6 dimensiones.
- Educacion y docencia en robotica: su bajo requisito de hardware y su licencia Apache 2.0 lo hacen apto para laboratorios y cursos donde se ensena a entrenar y desplegar politicas VLA.
- Benchmarking de politicas en SO-101: util como linea base para comparar variantes de SmolVLA o de otras politicas sobre el mismo robot y tarea.
- Demostraciones de robotica en ferias y presentaciones: la ejecucion en tiempo real con `lerobot-rollout` y `--duration` permite montar demos controladas de pick-and-place.
- Generacion de datos sinteticos o aumentados: la politica puede emplearse para explorar variaciones de posicion del cubo antes de recoger mas demostraciones reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M parametros y pesos en safetensors (repo de 0,9 GB), la inferencia en precision completa cabe holgadamente en GPUs de consumo, aunque no se especifica el consumo exacto.
- GPU recomendadas: no disponible en la model card; por tamano, una GPU de consumo moderna es suficiente, y el modelo base SmolVLA esta pensado para hardware de consumo.
- Cabe en GPU de consumo: si, segun el diseno de SmolVLA orientado a hardware de consumo; no se detalla el modelo minimo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para reentrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput estimados: no disponibles. La captura de camaras se configura a 30 FPS en el ejemplo de rollout, pero no se garantiza que la politica alcance esa frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WY1007/smolvla_so101_green_cube | 450 M | no disponible | Pick-and-place cubo verde en SO-101 | Apache 2.0 | Hugging Face (0 descargas) |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para fine-tuning | no disponible en la informacion | Hugging Face |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulacion por imitacion | no disponible | Ecosistema LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad de tarea: entrenado unicamente para "Pick up and place the green cube"; no generaliza a otras tareas sin reentrenamiento.
- Especificidad de robot y camaras: disenado para `so_follower` con camaras `top` y `wrist`; los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento.
- Sin evaluacion publicada: no hay tasas de exito ni resultados en robot real, por lo que se desconoce su fiabilidad.
- Dataset pequeno: 50 episodios y 21.762 frames; riesgo de sobreajuste y baja robustez ante cambios de iluminacion, posicion del objeto o distractores.
- Sin datos de sesgos: no se han documentado sesgos conocidos, pero al ser una politica de imitacion puede heredar sesgos de las demostraciones.
- Riesgo de alucinacion no aplica en el sentido conversacional, pero si puede generar acciones incorrectas o inseguras ante observaciones fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin descargas ni likes: modelo recien publicado y sin validacion por la comunidad.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo ni conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/smolvla_so101_green_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_green_v1_20261204_003922
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_green_v1_20261204_003922
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
