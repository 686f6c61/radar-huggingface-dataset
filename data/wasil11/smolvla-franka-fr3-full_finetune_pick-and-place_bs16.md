# wasil11/smolvla-franka-fr3-full_finetune_pick-and-place_bs16

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. El modelo combina un codificador visual, un modelo de lenguaje y un decodificador de acciones, y esta pensado para ejecutarse en hardware de consumo, lo que lo diferencia de VLA de mayor tamano que requieren GPUs de datacenter. El paper asociado es arXiv:2506.01844.

La ficha que nos ocupa no es el modelo base, sino un fine-tuning concreto publicado por el usuario wasil11 sobre `lerobot/smolvla_base`. Se ha entrenado para una unica tarea de manipulacion: coger una pelota roja y colocarla sobre una plataforma verde. El entrenamiento se ha realizado en simulacion (Unity3D) con un robot Franka FR3, con 306 episodios y 45.922 frames a 15 FPS, durante 10.000 pasos con batch size 16 y learning rate 1e-4.

El interes de este checkpoint es acotado: sirve como referencia reproducible de un pipeline completo de imitacion con LeRobot (grabacion de datos, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`) y como ejemplo de fine-tuning de SmolVLA sobre una tarea concreta. No es un modelo de proposito general ni sustituye al modelo base para otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, base SmolVLA |
| Parametros totales | 450.046.176 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como texto; el modelo base esta orientado a instrucciones en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot (version 0.7.1 durante el entrenamiento) |
| Tipo de robot | franka_fr3 |
| Camaras | image, wrist_image (observation.images.camera1/2/3 y empty_camera_0) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (8,) |
| Tamano del repo | 0.9 GB |
| Modelo base | lerobot/smolvla_base |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que procesa conjuntamente imagenes de camaras, el estado proprioceptivo del robot y una instruccion textual de tarea, y emite un vector de accion de 8 dimensiones. La arquitectura sigue el diseno descrito en el paper arXiv:2506.01844, orientado a reducir el coste computacional frente a VLA de mayor tamano manteniendo un rendimiento competitivo, con el objetivo explicito de poder desplegarse en hardware de consumo. El modelo base `lerobot/smolvla_base` se ha preentrenado sobre datos de robot diversos y actua como punto de partida para fine-tunings por tarea.

Este checkpoint concreto se ha obtenido por fine-tuning completo del modelo base sobre el dataset `wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place`, compuesto por 306 episodios y 45.922 frames a 15 FPS en simulacion Unity3D con un Franka FR3. La tarea unica es "pick up the red ball and place it on the green platform". La configuracion de entrenamiento fue: 10.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de refuerzo adicionales; se trata de aprendizaje por imitacion supervisado.

## Capacidades

- Control de robot manipulador Franka FR3 a partir de observaciones visuales multicamara y una instruccion textual.
- Ejecucion de una tarea especifica de pick-and-place: coger una pelota roja y colocarla en una plataforma verde.
- Procesamiento de tres camaras de observacion a 256x256 y una camara adicional a 480x640, mas el estado del robot de 6 dimensiones.
- Generacion de acciones continuas de 8 dimensiones por paso de control.
- Integracion nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`, `lerobot-record`).
- Capacidad de servir como punto de partida para nuevos fine-tunings sobre el mismo modelo base.
- No dispone de tool calling, function calling, agentes multi-paso, modo thinking, vision general, audio ni capacidades multilingues en el sentido de un LLM de proposito general.

## Casos de uso

- Reproduccion de un pipeline de imitacion completo: sirve como referencia para validar la instalacion de LeRobot, la grabacion de datos y el entrenamiento de una politica desde cero en una tarea sencilla de manipulacion.
- Evaluacion de SmolVLA en simulacion: permite comparar el rendimiento de fine-tunings sobre el modelo base en entornos Unity3D sin necesidad de robot fisico, reduciendo coste y riesgo.
- Prototipado de tareas pick-and-place: el checkpoint puede adaptarse mediante nuevo fine-tuning a variantes de la tarea (otros objetos, otras posiciones de destino) reutilizando parte del conocimiento adquirido.
- Docencia y formacion en robotica: ejemplo concreto y reproducible de aprendizaje por imitacion con vision-lenguaje-accion para cursos o talleres.
- Benchmark interno de infraestructura: al ser un modelo pequeno (450 M parametros) y con pesos safetensors, es util para medir latencia y throughput de pipelines de inferencia robotica en GPUs de consumo.
- Base para experimentos de sim-to-real: permite entrenar en simulacion y transferir a un Franka FR3 real, evaluando la brecha de dominio con una tarea controlada.
- Integracion en entornos de investigacion con LeRobot: sirve como politica de referencia para comparar contra otras variantes de VLA o metodos de imitacion en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M parametros en safetensors (fp32) el peso ronda 1,8 GB, y en fp16/bf16 aproximadamente 0,9 GB, mas overhead de activaciones y vision.
- GPU recomendadas: no especificadas por el autor. Por tamano, es plausible ejecutarlo en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) si se busca mayor throughput.
- Cabe en GPU de consumo: si, segun el diseno de SmolVLA orientado a hardware de consumo; no se aporta una lista concreta de modelos validados.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de `--policy.device=cuda`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de accion robotica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wasil11/smolvla-franka-fr3-full_finetune_pick-and-place_bs16 | 450 M | no disponible | Pick-and-place Franka FR3 en simulacion | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA generalista base para fine-tuning | apache-2.0 (segun repo base) | Hugging Face |
| Otros VLA de mayor tamano (p. ej. familias tipo OpenVLA, pi0) | no disponible en la informacion | no disponible | Manipulacion generalista | variable | variable |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; los modelos citados se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Entrenado para una unica tarea y un unico entorno de simulacion (Unity3D); no generaliza a otras tareas ni a objetos o posiciones no vistas sin nuevo fine-tuning.
- No se han publicado evaluaciones: se desconoce la tasa de exito real de la politica, incluso en la tarea para la que fue entrenada.
- Riesgo de sobreajuste al dominio de simulacion: la transferencia a un Franka FR3 fisico no esta validada y puede degradarse por diferencias de iluminacion, calibracion de camaras o dinamica.
- Dependencia estricta de los nombres y formas de las observaciones (`observation.images.camera1/2/3`, `empty_camera_0`, `observation.state` de 6 dimensiones); un cambio en la configuracion de camaras invalida la politica.
- La instruccion de tarea debe coincidir con la usada en entrenamiento ("pick up the red ball and place it on the green platform"); no hay evidencia de robustez ante parafraseos.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y el dataset subyacentes deben verificarse por separado antes de un despliegue en produccion.
- Sin datos sobre sesgos, alucinacion o comportamiento fuera de distribucion; al ser un modelo de accion, el riesgo principal es ejecutar movimientos incorrectos, no generar texto erroneo.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasil11/smolvla-franka-fr3-full_finetune_pick-and-place_bs16
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
