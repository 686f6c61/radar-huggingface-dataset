# SathyarajMedipalli/smolvla_annotated_v1

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) disenado para control de robots manipuladores mediante aprendizaje por imitacion. La version `smolvla_annotated_v1` es un ajuste fino del modelo base `lerobot/smolvla_base`, entrenado por SathyarajMedipalli sobre un dataset propio de 50 episodios y 20.127 fotogramas para la tarea concreta de recoger un objeto y colocarlo en una caja. El modelo consume observaciones visuales de varias camaras junto con el estado de las articulaciones y emite acciones de 6 dimensiones para un robot tipo `so_follower`.

El modelo tiene 450 millones de parametros y se distribuye en formato safetensors dentro del ecosistema LeRobot, lo que permite entrenarlo y desplegarlo con las herramientas estandar de Hugging Face para robotica. Su interes radica en que demuestra el flujo completo de ajuste fino de un VLA sobre hardware de consumo, con un repositorio de menos de 1 GB y una licencia Apache 2.0 que facilita su reutilizacion.

Esta ficha describe una politica concreta entrenada para una tarea especifica, no un modelo de proposito general: sus capacidades estan acotadas al dominio de la tarea de pick-and-place para la que fue ajustada y al robot y camaras con los que se grabo el dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA, sobre LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Entradas | observation.state (6,), 3 camaras visuales (3, 256, 256) y 1 camara (3, 480, 640) |
| Salidas | action (6,) |
| Tamano del repositorio | 0,9 GB |
| Dataset de entrenamiento | SathyarajMedipalli/object_pnp_D_50ep_20261130_214534_annotated |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un componente de lenguaje y una cabeza de accion para producir comandos motores directamente a partir de observaciones. La politica ajustada consume el estado articular de 6 dimensiones y hasta cuatro flujos de imagen (tres a 256x256 y una a 480x640) y genera un vector de accion de 6 dimensiones por paso de control. El modelo base se describe en el paper arXiv:2506.01844.

El ajuste fino se realizo con LeRobot 0.6.2 durante 50.000 pasos, con tamano de lote de 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El dataset contiene 50 episodios grabados a 30 FPS (20.127 fotogramas) de la tarea "Pickup object and place in the box". No se documentan detalles sobre composicion del dataset, uso de RLHF/DPO ni innovaciones adicionales de decodificacion en la informacion disponible.

## Capacidades

- Generacion de acciones de control de 6 dimensiones para un robot manipulador tipo `so_follower`.
- Percepcion visual multimodal a partir de varias camaras simultaneas (gripper y vision general, entre otras).
- Ejecucion de la tarea de pick-and-place: recoger un objeto y depositarlo en una caja.
- Aprendizaje por imitacion: reproduce comportamientos derivados de las demostraciones del dataset.
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento mediante CLI.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no es un modelo de lenguaje conversacional).
- Modo thinking, vision general o audio fuera del control robotico: no disponible.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un objeto y colocarlo en una caja sobre un robot `so_follower`, usando las camaras de agarre y vision general para localizar el objeto y planificar la accion.
- Prototipado rapido de politicas de imitacion: sirve como punto de partida para equipos que quieran validar el flujo de LeRobot (grabacion, entrenamiento y rollout) antes de escalar a tareas mas complejas.
- Investigacion en aprendizaje por imitacion: con 50 episodios y 20.127 fotogramas, es un ejemplo reproducible para estudiar el efecto del numero de demostraciones en el exito de la politica.
- Docencia y formacion en robotica: el repositorio de 0,9 GB y la licencia Apache 2.0 permiten desplegarlo en aulas y talleres con hardware de consumo.
- Benchmark interno de VLA compactos: al tener 450 millones de parametros, permite comparar coste computacional frente a VLA de mayor tamano en una tarea acotada.
- Base para ajuste fino en tareas similares: al derivar de `lerobot/smolvla_base`, se puede reentrenar con `lerobot-train` sobre nuevos datasets de pick-and-place manteniendo la misma interfaz de observacion y accion.
- Demostraciones de robotica en ferias o videos: el comando `lerobot-rollout` permite ejecutar la politica durante un tiempo acotado (`--duration`) para grabar demos sin registrar episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors, el peso en precision completa ronda los 1,8 GB, por lo que en FP16 cabria en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- Compatibilidad con GPU de consumo: probable segun el diseno del modelo base, aunque no se confirma en la model card de esta politica concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI para este tipo de politica robotica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SathyarajMedipalli/smolvla_annotated_v1 | 450 M | no disponible | Pick-and-place sobre so_follower | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para ajuste fino | no disponible | Hugging Face |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Politica especifica de tarea: solo se ha entrenado para "Pickup object and place in the box"; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del hardware: las observaciones esperadas incluyen claves de camara y un robot `so_follower` concretos; cambiar camaras, nombres o calibracion puede degradar el comportamiento.
- Sin resultados de evaluacion: no hay tasas de exito publicadas, por lo que se desconoce su fiabilidad real en produccion.
- Dataset pequeno: 50 episodios y 20.127 fotogramas limitan la robustez frente a variaciones de iluminacion, posiciones de objetos o distractores.
- Riesgo de sobreajuste al entorno de grabacion: cambios en la mesa, los objetos o la iluminacion pueden provocar fallos no documentados.
- Sin informacion sobre sesgos: no se documentan sesgos conocidos, pero al ser un modelo de robotica el concepto aplica de forma distinta a los modelos de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias de dependencias (LeRobot, modelo base) y de los datos utilizados.
- Sin soporte documentado de cuantizacion ni de despliegue fuera del ecosistema LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SathyarajMedipalli/smolvla_annotated_v1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SathyarajMedipalli/object_pnp_D_50ep_20261130_214534_annotated
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SathyarajMedipalli/object_pnp_D_50ep_20261130_214534_annotated
