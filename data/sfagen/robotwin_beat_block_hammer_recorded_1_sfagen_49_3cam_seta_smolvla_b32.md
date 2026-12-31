# SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setA_smolvla_b32

## Resumen

Este repositorio contiene una politica de imitacion entrenada con el framework LeRobot que implementa una variante de SmolVLA, un modelo compacto de vision-lenguaje-accion (VLA) disenado para controlar robots manipuladores de bajo coste computacional. El modelo parte del checkpoint base `lerobot/smolvla_base` y ha sido ajustado por el usuario SFAgen sobre un dataset de 50 episodios (6908 frames a 30 FPS) de una tarea de manipulacion concreta: coger un martillo con extremo en forma de garra y golpear un bloque.

La propuesta de SmolVLA es relevante porque reduce el coste de inferencia frente a los VLA grandes (tipo OpenVLA o RT-2) para que puedan ejecutarse en hardware de consumo, manteniendo una arquitectura de fusion de observaciones visuales, estado propioceptivo y comando textual en acciones continuas. Esta ficha concreta corresponde a un fine-tuning especifico para el robot `arm` con tres camaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y salida de 14 dimensiones de accion.

El modelo tiene 450.046.176 parametros, el repo ocupa aproximadamente 0,9 GB y se distribuye con licencia Apache 2.0. No se han publicado resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) compacta de tipo SmolVLA, derivada de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de control por observacion, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa) |
| Idiomas soportados | no disponible (el modelo recibe una instruccion textual pero no declara cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,9 GB) |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-lenguaje-accion que tokeniza la instruccion textual junto con las imagenes de camara y el estado propioceptivo, y produce un vector de accion continuo de 14 dimensiones. Esta variante concreta ha sido entrenada en el entorno LeRobot 0.6.2 con `adamw`, learning rate 0,0001, batch size 32, 20000 pasos y semilla 1000, partiendo del checkpoint preentrenado `lerobot/smolvla_base`. La configuracion de observaciones incluye estado de 6 dimensiones (`observation.state`) y tres camaras RGB de 256x256 (`observation.images.camera1`, `camera2`, `camera3`).

El dataset de entrenamiento es `SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setA`, con 50 episodios y 6908 frames a 30 FPS, todos correspondientes a la tarea "Take the hammer with claw-shaped end and beat the block". No se especifica en la informacion disponible cuantos tokens, episodios de preentrenamiento ni tecnicas de alineacion (RLHF/DPO) se usaron.

## Capacidades

- Generacion de acciones continuas de 14 dimensiones a partir de observaciones multimodales (estado + tres imagenes RGB).
- Control de un manipulador tipo `arm` con tres camaras sincronizadas.
- Seguimiento de una instruccion textual del tipo "Take the hammer with claw-shaped end and beat the block".
- Imitacion de politicas entrenadas por teleoperacion / demostracion (imitation learning).
- Integracion con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`, `lerobot-dataset-visualize`).
- No soporta tool calling, agentes multi-paso ni capacidades generativas de texto generales; es una politica especializada de robotica.

## Casos de uso

- **Automatizacion de tareas de martilleo en simulacion**: el modelo se desplegaria con `lerobot-rollout` sobre un entorno tipo RoboTTwin o equivalente, usando las tres camaras para localizar el martillo y el bloque y generar las acciones de agarre y golpeo.
- **Reproduccion de demostraciones de operario**: la politica puede ejecutar la tarea aprendida tras un proceso de teleoperacion de 50 episodios, sirviendo como base para comparar configuraciones de camaras (por ejemplo, variantes `setA` frente a otros sets).
- **Punto de partida para fine-tuning en nuevas variantes de tarea**: al derivar de `lerobot/smolvla_base`, este checkpoint puede servir como inicializacion para entrenar politicas sobre datasets propios con el mismo formato de observaciones y acciones.
- **Investigacion en politicas VLA de bajo coste**: permite experimentar con decodificacion de acciones continuas y fusion multimodal sin necesidad de GPUs de datacenter.
- **Validacion de pipelines de datos en LeRobot**: el dataset asociado y la politica permiten probar el flujo completo (visualizar dataset, entrenar, desplegar) antes de escalar a tareas mas complejas.
- **Benchmark interno de robustez frente a cambios de camaras**: al fijar tres camaras concretas, el modelo es un caso de estudio para medir sensibilidad a cambios de iluminacion, posicion de objetos o desalineacion de camaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada, pero por tamano (450 M parametros en safetensors de precision completa, ~0,9 GB de repo) es previsible que quepa en GPUs de consumo de 8-12 GB, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. El proyecto SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en consumer GPU: previsiblemente si (RTX 3060, RTX 4070, RTX 4090, Apple Silicon con MPS), pero no confirmado en la informacion disponible.
- Opciones de despliegue: `lerobot-rollout` (comando documentado en la model card), `lerobot-train` para reentrenamiento, integracion con el ecosistema LeRobot. vLLM, llama.cpp, Ollama o TGI no estan documentados para este tipo de politica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setA_smolvla_b32 | 450 M | no disponible | sin evaluacion publicada | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | 450 M (checkpoint base) | no disponible | reportado en el paper SmolVLA (2506.01844) | Apache 2.0 | Hugging Face |
| Otros VLA de gran tamano (p. ej. OpenVLA) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Politica muy especializada: entrenada exclusivamente para una tarea ("Take the hammer with claw-shaped end and beat the block") y un robot concreto (`arm`). No es un asistente generico ni un chatbot.
- Requiere que las tres camaras de entrada respeten los nombres y dimensiones esperadas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`; imagenes de 256x256) y que el estado tenga 6 dimensiones. Un desajuste provoca fallos de inferencia.
- Riesgo de alucinacion en el sentido de generalizacion a configuraciones no vistas: pequeña cantidad de datos (50 episodios) y sin evaluacion publicada, por lo que la robustez frente a cambios de iluminacion, posicion de objetos o variaciones del entorno no esta garantizada.
- Sin metricas de exito publicadas; no se puede afirmar fiabilidad en produccion sin una evaluacion propia.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige mantener avisos de copyright y la nota de licencia; conviene revisar los terminos del dataset asociado antes de reutilizarlo.
- Sesgos conocidos: no disponibles; al ser un modelo de robotica entrenado con un dataset pequeno y una unica tarea, es esperable sesgo hacia la distribucion de las demostraciones.
- Sin cobertura linguistica declarada; la instruccion textual debe coincidir con la tarea entrenada.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setA_smolvla_b32
- Hugging Face del modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setA
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_beat_block_hammer_recorded_1_sfagen_49_3cam_setA
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de imitacion: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
