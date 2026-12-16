# WY1007/smolvla_so101_cubes_v2

## Resumen

`WY1007/smolvla_so101_cubes_v2` es una política de vision-language-action (VLA) basada en SmolVLA, un modelo compacto orientado a robótica que combina percepción visual y generación de acciones motrices. Lo publica el usuario WY1007 en Hugging Face como un adaptador (fine-tuning) de `lerobot/smolvla_base`, entrenado con la librería LeRobot sobre el dataset propio `WY1007/so101_cube_red_green_blue_v2`.

La política está especializada en una tarea concreta de manipulación con el robot `so_follower`: recoger y colocar cubos de color rojo, verde o azul. Consume el estado articular del robot (vector de 6 dimensiones) y tres cámaras de 256x256 píxeles, y produce un vector de acción de 6 dimensiones a 30 FPS. Es relevante porque demuestra el flujo completo de imitación robótica de bajo coste con SmolVLA, un modelo diseñado para ejecutarse en hardware de consumo, y sirve como ejemplo reproducible de fine-tuning con LeRobot 0.7.1.

El repositorio ocupa 0,9 GB y se distribuye en formato safetensors bajo licencia Apache 2.0. No se han publicado resultados de evaluación en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), adaptador sobre `lerobot/smolvla_base` |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no se debe inferir de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

Especificaciones de la politica:

| Parametro | Valor |
|---|---|
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `top`, `wrist` (segun model card; la tabla de entradas lista tres camaras de 256x256) |
| Entrada de estado | `observation.state`, shape `(6,)` |
| Entradas visuales | `observation.images.camera1/2/3`, shape `(3, 256, 256)` |
| Salida | `action`, shape `(6,)` |
| Frecuencia de datos | 30 FPS |
| Tamano del repositorio | 0,9 GB |
| Descargas / likes | 69 / 0 |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-language-action compacto que procesa observaciones multimodales (imagenes de camaras e estado del robot) y genera acciones motrices de forma directa. La model card remite al paper arXiv:2506.01844 para los detalles de arquitectura; esta ficha no dispone de informacion adicional sobre el backbone concreto, el numero de capas o el mecanismo de atencion empleado en la politica.

El adaptador se ha entrenado con LeRobot 0.7.1 sobre el dataset `WY1007/so101_cube_red_green_blue_v2`, compuesto por 170 episodios y 70.153 frames a 30 FPS. Las tareas cubiertas son tres: "Pick up and place the red cube", "Pick up and place the green cube" y "Pick up and place the blue cube". La configuracion de entrenamiento fue: 40.000 pasos, batch size 4, optimizador AdamW, learning rate 0,001 y semilla 1000. No se indica en la informacion disponible si hubo aumento de datos, RLHF/DPO ni tecnicas de regularizacion adicionales.

## Capacidades

- Generacion de acciones motrices de 6 dimensiones para el robot `so_follower` a partir de observaciones visuales y del estado articular.
- Percepcion visual multimodal con hasta tres camaras de 256x256 píxeles (configuracion de dos camaras `top` y `wrist` segun la model card).
- Ejecucion de tres tareas de manipulacion: recoger y colocar cubos rojo, verde y azul.
- Inferencia en bucle cerrado mediante `lerobot-rollout` con la estrategia `base`.
- Soporte de inferencia continua (sin limite de duracion si no se especifica `--duration`).
- No dispone de tool calling, agentes multi-paso, razonamiento textual ni capacidades multilingues: es una politica robotica, no un modelo de lenguaje general.

## Casos de uso

- **Recogida y colocacion de cubos en laboratorio de robotica**: ejecutar la politica sobre un SO-101 con camaras `top` y `wrist` para completar las tres tareas entrenadas. Es adecuado porque el adaptador ha sido ajustado especificamente sobre 170 episodios de esas tres tareas.
- **Punto de partida para fine-tuning propio**: usar `lerobot/smolvla_base` y el pipeline `lerobot-train` documentado para entrenar una politica nueva sobre un dataset propio. El modelo sirve como referencia de configuracion (40.000 pasos, batch 4, AdamW con lr 0,001).
- **Validacion de pipelines de imitacion robótica**: integrar la politica en un flujo LeRobot completo (grabacion de datos, entrenamiento, rollout) para comprobar la infraestructura antes de escalar a tareas mas complejas.
- **Benchmarking de politicas VLA compactas**: comparar el rendimiento de SmolVLA fine-tuneado frente a otras politicas sobre el mismo dataset de cubos y el mismo robot SO-101.
- **Demostraciones de robotica de bajo coste**: ejecutar la politica en hardware de consumo (la model card de SmolVLA indica que esta disenada para hardware de consumo) en talleres, aulas o demos.
- **Generacion de datos sinteticos de evaluacion**: usar el rollout para recolectar trayectorias adicionales y analizar el comportamiento de la politica en condiciones controladas (posiciones de cubos, iluminacion, distractorios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de exito por tarea, ni de comparativas con otras politicas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. La model card no proporciona cifras y el recuento de parametros del Hub no esta verificado; no se debe inferir a partir del tamano de los pesos (0,9 GB en el repositorio).
- **GPU recomendadas**: no disponible. La model card de SmolVLA indica que el modelo esta disenado para hardware de consumo, pero no se especifican modelos concretos.
- **GPU de consumo**: no se detalla compatibilidad con GPU concretas (RTX 4090, etc.).
- **Opciones de despliegue**: LeRobot (`lerobot-rollout` con `--strategy.type=base`, `--policy.path=WY1007/smolvla_so101_cubes_v2`). No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) porque no aplican a una politica robotica.
- **Latencia y throughput**: no disponibles. La politica opera a 30 FPS en el dataset de entrenamiento, pero no se reporta latencia de inferencia medida.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `WY1007/smolvla_so101_cubes_v2` | Politica VLA (adaptador SmolVLA) | no disponible | no aplica | sin evaluacion publicada | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` | Modelo base VLA | no disponible | no aplica | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otras politicas LeRobot | Politicas de imitacion | no disponible | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos comparativos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- **Sin evaluacion publicada**: no hay tasas de exito ni validacion en robot real; el rendimiento en produccion es desconocido.
- **Especializacion estrecha**: la politica solo cubre tres tareas (cubos rojo, verde y azul) con el robot `so_follower`; no generaliza a otros objetos, robots ni tareas sin reentrenamiento.
- **Dependencia de la configuracion de camaras**: las claves de observacion (`observation.images.camera1/2/3`) deben coincidir exactamente con las usadas en entrenamiento; una configuracion distinta invalida la politica.
- **Dataset pequeno**: 170 episodios y 70.153 frames; puede haber sobreajuste a posiciones, iluminacion y condiciones del entorno de grabacion.
- **Riesgo de alucinacion motriz**: como toda politica de imitacion, puede producir acciones fuera de distribucion ante objetos o escenas no vistas.
- **Licencia Apache 2.0**: permite uso comercial con atribucion; no obstante, la responsabilidad de seguridad en robotica real recae en el operador.
- **Sin soporte de texto ni idiomas**: no es un modelo de lenguaje; no debe usarse para tareas de generacion textual, razonamiento o atencion al cliente.

## Enlaces

- Hugging Face: https://huggingface.co/WY1007/smolvla_so101_cubes_v2
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/WY1007/so101_cube_red_green_blue_v2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_red_green_blue_v2
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
