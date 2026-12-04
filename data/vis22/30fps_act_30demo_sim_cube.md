# vis22/30fps_act_30demo_sim_cube

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion que predice fragmentos cortos de acciones en lugar de pasos individuales. Este repositorio concreto, `vis22/30fps_act_30demo_sim_cube`, es una politica entrenada con LeRobot sobre el robot simulado `piper_mujoco` para la tarea "pick the cube and place it in the bin". El modelo consume el estado del robot (7 dimensiones) y dos flujos de imagen de 480x640 (camara global y de pinza), y produce una accion de 7 dimensiones.

La politica se ha entrenado a partir de 30 episodios de teleoperacion (17.832 frames a 30 FPS) durante 100.000 pasos con batch de 8 y learning rate de 1e-5. Es un artefacto de investigacion y demostracion, no un modelo de lenguaje: no procesa texto ni genera contenido linguistico, sino que mapea observaciones sensoriales a comandos motores.

Su relevancia radica en que ejemplifica el flujo completo de LeRobot para politicas de robotica: dataset publico, entrenamiento reproducible, pesos en safetensors y un comando `lerobot-rollout` para desplegar en el robot. La licencia Apache 2.0 permite reutilizacion comercial, aunque el modelo esta especializado en una unica tarea y un unico tipo de robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica de imitacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (7,), `observation.images.cam_global` (3, 480, 640), `observation.images.cam_gripper` (3, 480, 640) |
| Salidas | `action` (7,) |
| Tipo de robot | `piper_mujoco` (simulado) |
| Tamano del repositorio | 0,2 GB |
| Libreria | lerobot |
| Version de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

ACT es un transformer que, en lugar de predecir una accion por paso, predice un chunk de acciones futuras. Esta formulacion reduce el error de compounding y mejora la estabilidad en tareas de manipulacion. El modelo combina un encoder visual (para las dos camaras) con un transformer que fusiona estado y representaciones visuales para emitir el vector de accion de 7 dimensiones. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizo con 30 episodios (17.832 frames a 30 FPS) del dataset `vis22/30fps_30demo_sim_cube`, durante 100.000 pasos, batch size 8, optimizador AdamW y learning rate 1e-5, con semilla 1000. No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo; es aprendizaje supervisado por imitacion puro sobre teleoperacion. No se especifica la composicion exacta del dataset mas alla del numero de episodios y frames.

## Capacidades

- Manipulacion robotica: ejecuta la tarea "pick the cube and place it in the bin" sobre el robot simulado `piper_mujoco`.
- Fusion multimodal: integra estado proprioceptivo (7 dimensiones) con dos flujos visuales RGB de 480x640.
- Prediccion de chunks de accion: emite secuencias cortas de acciones en lugar de pasos aislados, lo que mejora la suavidad y reduce el error acumulado.
- Aprendizaje por imitacion: reproduce comportamientos aprendidos de 30 demostraciones teleoperadas.
- Despliegue via LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues: es una politica motora, no un modelo generativo de proposito general.

## Casos de uso

- Demostracion de pipeline de imitacion en robotica: sirve como referencia reproducible para entender el flujo completo dataset -> entrenamiento -> rollout con LeRobot, usando el comando `lerobot-rollout` documentado en la model card.
- Pick-and-place en simulacion: la tarea concreta de recoger un cubo y depositarlo en un contenedor se puede ejecutar en el simulador `piper_mujoco` para validar la politica antes de transferir a hardware.
- Base para fine-tuning en tareas de recogida: al estar entrenada con 30 episodios y licencia Apache 2.0, puede servir como punto de partida para reentrenar con datos propios de tareas similares.
- Benchmark interno de politicas ACT: util como linea base para comparar variaciones de arquitectura, hiperparametros o cantidad de demostraciones en el mismo entorno simulado.
- Docencia y formacion: ejemplo didactico de aprendizaje por imitacion con vision y estado, adecuado para cursos de robotica o ML aplicado.
- Pruebas de integracion de LeRobot: permite verificar la instalacion, la configuracion de camaras y el pipeline de inferencia antes de abordar proyectos mas complejos.
- Investigacion en chunking de acciones: permite experimentar con el tamano de chunk y su efecto en la estabilidad de la politica, dado que el modelo es pequeno (51,7 M de parametros) y entrenable en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 M de parametros en safetensors y dos imagenes de 480x640, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente para inferencia; para entrenamiento con batch 8 y dos camaras se recomienda una GPU de gama media-alta (RTX 3060/4070 o superior).
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs modernas; no se especifica el minimo exacto.
- Opciones de despliegue: `lerobot-rollout` (documentado en la model card) y el ecosistema LeRobot; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_act_30demo_sim_cube (ACT) | 51,7 M | no aplica | Pick-and-place simulado | Apache 2.0 | Hugging Face |
| Otras politicas ACT en LeRobot Hub | variable | no aplica | Manipulacion diversa | variable (frecuentemente Apache 2.0) | Hugging Face |
| Diffusion Policy (referencia) | variable | no aplica | Manipulacion | variable | Repositorios de investigacion |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparativa se limita a aspectos estructurales.

## Limitaciones y advertencias

- Especializacion extrema: entrenada unicamente para la tarea "pick the cube and place it in the bin" sobre el robot `piper_mujoco`; no generaliza a otras tareas, objetos o robots sin reentrenamiento.
- Dataset pequeno: solo 30 episodios y 17.832 frames, lo que limita la robustez frente a variaciones de posicion, iluminacion o distractores.
- Sin evaluacion publicada: no hay tasas de exito reportadas, por lo que se desconoce su fiabilidad real.
- Dependencia del entorno: requiere que las camaras y el robot coincidan con la configuracion de entrenamiento (`cam_global`, `cam_gripper`, resolucion 480x640, 30 FPS).
- Riesgo de sobreajuste a la simulacion: al entrenarse en `piper_mujoco`, el comportamiento en hardware real puede degradarse.
- Sin capacidades linguisticas ni de razonamiento: no debe evaluarse como un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de validar el comportamiento en su propio entorno.
- Sin garantias de seguridad: no se documentan limites de fuerza, paradas de emergencia ni protocolos de seguridad para despliegue fisico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_act_30demo_sim_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/30fps_30demo_sim_cube
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/30fps_30demo_sim_cube
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
