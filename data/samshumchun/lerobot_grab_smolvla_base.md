# SamShumChun/lerobot_grab_smolvla_base

## Resumen

`SamShumChun/lerobot_grab_smolvla_base` es un policy de robotica entrenado con LeRobot y derivado por fine-tuning del modelo base `lerobot/smolvla_base`, una arquitectura vision-language-action (VLA) compacta de SmolVLA. El modelo recibe observaciones multimodales (estado del robot y tres camaras) y produce una accion de 6 dimensiones para un robot `so_follower`, resolviendo una tarea concreta de recogida y colocacion: "Grab the drink and put it on the shelf".

El checkpoint tiene 450.046.176 parametros y un tamano de repositorio de 1,3 GB en formato safetensors, con licencia Apache 2.0. Es relevante por dos motivos: demuestra el flujo completo de imitation learning con LeRobot (registro de datos, entrenamiento y despliegue en hardware de consumo) y sirve como ejemplo de fine-tuning especifico de tarea sobre un VLA base reducido.

La ficha se centra en las caracteristicas declaradas en el Hub y la model card; no hay resultados de evaluacion publicados ni idiomas declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), policy de robotica basada en `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion robotica, no orientado a texto libre) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`; tamano del repo 1,3 GB) |

Especificaciones de entrada y salida declaradas en la model card:

| Feature | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | `(6,)` |
| `observation.images.camera1` | VISUAL | `(3, 256, 256)` |
| `observation.images.camera2` | VISUAL | `(3, 256, 256)` |
| `observation.images.camera3` | VISUAL | `(3, 256, 256)` |
| `action` | ACTION | `(6,)` |

Configuracion de entrenamiento declarada:

| Ajuste | Valor |
|---|---|
| Pasos de entrenamiento | 200.000 |
| Batch size | 2 |
| Optimizador | adamw |
| Learning rate | 5e-05 |
| Seed | 1000 |
| Version de LeRobot | 0.7.2 |
| Robot | `so_follower` |
| Camaras | `front`, `side`, `top` |
| Dataset | `SamShumChun/lerobot_grab_a_20261221_171650` (20 episodios, 10.499 frames, 30 FPS) |
| Tarea | "Grab the drink and put it on the shelf" |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia SmolVLA, descrito en el paper arXiv:2506.01844 como un modelo vision-language-action compacto y eficiente para despliegue en hardware de consumo. La arquitectura combina procesamiento visual de tres camaras a 256x256 px y estado del robot (vector de 6 elementos) para generar un vector de accion de 6 dimensiones; no se han publicado en la informacion disponible detalles internos sobre el backbone concreto, el numero de capas o la composicion del dataset de pretraining.

El entrenamiento es un fine-tuning de `lerobot/smolvla_base` sobre el dataset `SamShumChun/lerobot_grab_a_20261221_171650`, con 20 episodios y 10.499 frames grabados a 30 FPS para la tarea de coger una bebida y colocarla en una estanteria. La model card no indica si hubo RLHF, DPO u otras fases de optimizacion adicionales, ni innovaciones tecnicas especificas mas alla de las del SmolVLA base.

## Capacidades

- Generacion de acciones de robotica: produce vectores `action` de 6 dimensiones a partir de observaciones de estado y tres camaras.
- Imitation learning: policy entrenado por comportamiento demostrado (20 episodios) para la tarea "Grab the drink and put it on the shelf".
- Entrada multimodal: procesa tres vistas visuales (front, side, top) a 256x256 y el estado del robot.
- Compatible con el ecosistema LeRobot: inferencia via `lerobot-rollout` y entrenamiento via `lerobot-train`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): vision si (entrada visual); audio y thinking mode no disponibles.

## Casos de uso

- Automatizacion de tareas pick-and-place en laboratorio: el policy ejecuta la secuencia de coger la bebida y colocarla en la estanteria sobre un robot `so_follower`, usando las tres camaras a 256x256 para localizar el objeto y controlar la accion.
- Prototipado de imitation learning: sirve de referencia para reproducir el pipeline completo de LeRobot (grabacion de 20 episodios, entrenamiento de 200.000 pasos y despliegue) antes de escalar a tareas propias.
- Benchmark interno de hardware de consumo: al ser un SmolVLA diseñado para consumer hardware, permite medir latencia y exito de un policy compacto en una estacion de trabajo.
- Investigacion en generalizacion de VLA: util para comparar el rendimiento de un fine-tuning especifico de tarea frente al modelo base `lerobot/smolvla_base` en condiciones controladas.
- Evaluacion de sensibilidad a camaras: al depender de tres vistas (front, side, top), permite estudiar como afecta la calidad o la colocacion de las camaras a la tasa de exito.
- Demostraciones educativas: la model card incluye los comandos `lerobot-rollout` y `lerobot-train`, lo que facilita usar el modelo como ejemplo didactico de despliegue e inferencia robotica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay resultados de evaluacion para este policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (1,3 GB de repo) y precision de 16 bits, el peso ocupa aproximadamente 0,9 GB, por lo que la inferencia cabe en GPUs de consumo actuales si se dispone del entorno LeRobot adecuado.
- GPU recomendadas: no disponibles en la informacion proporcionada. SmolVLA se describe como apto para hardware de consumo, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabida en consumer GPU: probablemente si por tamano de pesos, aunque no hay datos oficiales publicados.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para fine-tuning). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El dataset y las camaras operan a 30 FPS, pero no se publica la latencia de inferencia del policy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SamShumChun/lerobot_grab_smolvla_base` | 450.046.176 | no disponible | sin evaluacion publicada | apache-2.0 | Hugging Face Hub |
| `lerobot/smolvla_base` | no disponible en esta informacion | no disponible | no disponible | no disponible en esta informacion (modelo base enlazado) | Hugging Face Hub |
| Otros policies LeRobot del mismo tipo | no disponible | no disponible | no disponible | no disponible | Hugging Face Hub |

No se dispone de datos de rendimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia de evaluacion: la model card declara que no hay resultados de evaluacion publicados, por lo que no se conoce la tasa de exito real en robot.
- Dataset muy reducido: solo 20 episodios y 10.499 frames para una tarea concreta, lo que limita la generalizacion a posiciones de objeto, iluminacion o distractores distintos a los de grabacion.
- Dependencia del hardware: el policy esta entrenado para un robot `so_follower` con tres camaras denominadas `front`, `side` y `top`; usar otro robot o distinta configuracion de camaras invalida la policy.
- Tarea unica: solo esta entrenado para "Grab the drink and put it on the shelf"; no es un modelo de proposito general.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo relevante es fallo de ejecucion fisica no documentado.
- Limitaciones de contexto o idioma: no disponible (no es un modelo de lenguaje).
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no obstante, el modelo base y las dependencias de LeRobot deben verificarse por separado.
- Caveat de produccion: el comando de ejemplo usa `--policy.path=SamShumChun/lerobot_grab_a_smolvla`, mientras que el ID del repositorio es `SamShumChun/lerobot_grab_smolvla_base`; conviene confirmar la ruta correcta antes de desplegar.
- Repositorio nuevo: 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que respalde su robustez.

## Enlaces

- Hugging Face: https://huggingface.co/SamShumChun/lerobot_grab_smolvla_base
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/SamShumChun/lerobot_grab_a_20261221_171650
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_grab_a_20261221_171650
