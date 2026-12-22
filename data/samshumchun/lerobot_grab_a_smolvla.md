# SamShumChun/lerobot_grab_a_smolvla

## Resumen

`SamShumChun/lerobot_grab_a_smolvla` es un policy de vision-language-action (VLA) para robotica obtenido mediante fine-tuning del modelo base `lerobot/smolvla_base` (SmolVLA). Lo publica el usuario SamShumChun en el Hub de Hugging Face como policy de LeRobot y esta especializado en una unica tarea de manipulacion: "Grab the drink and put it on the shelf", ejecutada sobre un robot `so_follower` con tres camaras (`front`, `side`, `top`).

SmolVLA, el modelo del que deriva, es un VLA compacto disenado para alcanzar rendimiento competitivo con un coste computacional reducido y poder desplegarse en hardware de consumo. Esta ficha concreta corresponde a un ajuste fino sobre un dataset propio de 20 episodios y 10.499 frames a 30 FPS, con 450 millones de parametros totales y pesos en formato safetensors.

Su relevancia es practica: demuestra el flujo completo de imitacion de bajo coste con LeRobot (grabacion de datos, entrenamiento y despliegue con `lerobot-rollout`) sobre hardware de tipo consumidor. La licencia Apache 2.0 y la ausencia de resultados de evaluacion publicados son datos clave para valorar su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de accion robotica, no de generacion de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base (fine-tuning) |
| Libreria | lerobot (version 0.7.2 en entrenamiento) |
| Tipo de robot | so_follower |
| Camaras | front, side, top |
| Tamano del repositorio | 12,8 GB |

## Arquitectura y entrenamiento

El modelo es un VLA compacto de SmolVLA, una familia de policies de vision-language-action orientada a bajo coste computacional y despliegue en hardware de consumo. La informacion disponible no detalla la arquitectura interna (backbone visual, backbone de lenguaje ni cabeza de acciones), por lo que esos datos se consideran no disponibles.

El ajuste fino se realizo con LeRobot 0.7.2 sobre el dataset `SamShumChun/lerobot_grab_a_20261221_171650`: 20 episodios, 10.499 frames a 30 FPS, con la tarea "Grab the drink and put it on the shelf". La configuracion de entrenamiento fue de 40.000 pasos, batch size 2, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se informa de tecnicas de RLHF, DPO ni de decodificacion especulativa.

Las entradas del policy son `observation.state` (vector de 6 dimensiones) y tres imagenes de 3x256x256 (`observation.images.camera1`, `camera2` y `camera3`); la salida es un vector `action` de 6 dimensiones.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones visuales y de estado.
- Control de un robot `so_follower` con espacio de accion de 6 dimensiones (efector final y orientacion).
- Fusion de tres vistas de camara simultaneas (`front`, `side`, `top`) a 256x256.
- Ejecucion de una tarea concreta de pick-and-place: coger una bebida y colocarla en una estanteria.
- Integracion nativa con LeRobot para inferencia (`lerobot-rollout`) y reentrenamiento (`lerobot-train`).
- No es un modelo de lenguaje: no soporta tool calling, function calling, agentes, razonamiento multi-step ni generacion de texto.
- Capacidades multilingues: no aplicables; la instruccion de tarea es una cadena de texto fija ("Grab the drink and put it on the shelf").

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el policy recibe el estado del robot y tres vistas de camara y emite acciones de 6 dimensiones para coger una bebida y colocarla en una estanteria, replicando la tarea del dataset de entrenamiento.
- Prototipado rapido de imitacion con LeRobot: sirve como referencia de un pipeline completo (grabacion de 20 episodios, entrenamiento de 40.000 pasos y despliegue con `lerobot-rollout`) para validar hardware y camaras antes de escalar el dataset.
- Base para fine-tuning adicional: al estar ajustado sobre `lerobot/smolvla_base` y publicarse con licencia Apache 2.0, puede reentrenarse con `lerobot-train` sobre nuevos datasets de tareas similares.
- Demostracion en hardware de consumo: con 450 millones de parametros y pesos safetensors, es adecuado para talleres y entornos educativos donde no hay GPUs de datacenter.
- Evaluacion de robustez de policies VLA: permite medir exito en condiciones variadas (posiciones nuevas, iluminacion, distractores) usando el mismo robot `so_follower` y la misma configuracion de camaras.
- Banco de pruebas de integracion robotica: util para verificar puertos, indices de camara y calibracion del robot antes de desplegar policies mas complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450 millones de parametros en safetensors, el peso bruto ocupa aproximadamente 0,9 GB en fp16 (calculo derivado del numero de parametros, no reportado por el autor).
- GPU recomendadas: no disponible. El modelo base SmolVLA se describe como desplegable en hardware de consumo, pero no se indican modelos concretos.
- Cabe en GPU de consumo: si, segun la descripcion de SmolVLA como modelo compacto para hardware de consumo; no se especifican tarjetas concretas (RTX 4090, etc.).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=SamShumChun/lerobot_grab_a_smolvla`) y `lerobot-train` para reentrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Latencia y throughput: no disponibles. El entrenamiento uso 40.000 pasos con batch size 2 y dispositivo CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamShumChun/lerobot_grab_a_smolvla | 450.046.176 | no disponible | sin evaluacion publicada | apache-2.0 | Hub de Hugging Face, 16 descargas |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hub de Hugging Face |
| Otras policies LeRobot para so_follower | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con `lerobot/smolvla_base`, del que este modelo es un fine-tuning: mismo tamano de modelo base y misma libreria, pero especializado en una tarea y un dataset concretos. No se dispone de datos de otros VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un policy de robotica, el "sesgo" relevante es la sobreajuste al dataset de 20 episodios y a la configuracion concreta de camaras y robot.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; el riesgo equivalente es ejecutar acciones erroneas fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: la tarea esta fijada a la cadena "Grab the drink and put it on the shelf"; no hay soporte multilingue ni de instrucciones arbitrarias.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se identifican restricciones adicionales.
- Caveats para produccion: no hay resultados de evaluacion publicados; el dataset es muy pequeno (20 episodios, 10.499 frames); el modelo depende de tres camaras y de un robot `so_follower` concretos; los nombres de camara deben coincidir con las claves de observacion del entrenamiento; el repositorio ocupa 12,8 GB.
- El modelo se publico en 2026-12-21 y tiene 16 descargas y 0 likes, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamShumChun/lerobot_grab_a_smolvla
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SamShumChun/lerobot_grab_a_20261221_171650
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamShumChun/lerobot_grab_a_20261221_171650
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
