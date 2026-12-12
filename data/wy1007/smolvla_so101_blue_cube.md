# WY1007/smolvla_so101_blue_cube

## Resumen

SmolVLA es un modelo vision-lenguaje-accion (VLA) compacto desarrollado originalmente por Hugging Face y publicado en el paper arXiv:2506.01844. Esta ficha concreta, `WY1007/smolvla_so101_blue_cube`, es un ajuste fino del modelo base `lerobot/smolvla_base` realizado por el usuario WY1007 mediante la libreria LeRobot. El modelo resuelve una tarea de manipulacion robotica concreta: recoger y colocar un cubo azul con un brazo robotico SO-101 (SO follower).

El modelo consume observaciones multimodales (estado de las articulaciones y tres camaras visuales) y produce comandos de accion de 6 dimensiones para el robot. Con 450 millones de parametros, esta disenado para desplegarse en hardware de consumo, lo que lo hace accesible para laboratorios y aficionados que no disponen de GPUs de datacenter. Es relevante como ejemplo de ajuste fino de politicas VLA para tareas de imitacion en robotica de bajo coste.

La licencia Apache 2.0 y su integracion con el ecosistema LeRobot facilitan su reproducibilidad y su uso como punto de partida para otros ajustes finos sobre el mismo brazo robotico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica; instrucciones en ingles en el dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Tamano del repo | 0,9 GB |
| Tipo de robot | so_follower (SO-101) |
| Camaras | top, wrist (3 entradas visuales de 3x256x256) |
| Dimension de estado | (6,) |
| Dimension de accion | (6,) |

## Arquitectura y entrenamiento

SmolVLA es una politica VLA que combina un codificador visual, un modelo de lenguaje compacto y un cabezal de acciones, disenada para inferencia de bajo coste en robotica. El modelo base procede de `lerobot/smolvla_base` y esta pensado para ejecutarse en hardware de consumo. Esta version concreta es un ajuste fino supervisado (imitacion) sobre el dataset `WY1007/so101_cube_blue_v1_20261210_090909`.

El entrenamiento se realizo con LeRobot 0.7.1 durante 20.000 pasos, con batch size 32, optimizador AdamW, learning rate 1e-4 y semilla 1000. El dataset consta de 60 episodios y 24.527 fotogramas a 30 FPS, con las tareas "Pick up and placethe blue cube" y "Pick up and place the blue cube". No se documenta el uso de RLHF ni DPO; se trata de aprendizaje por imitacion a partir de demostraciones teleoperadas.

## Capacidades

- Generacion de acciones de control de 6 dimensiones para el brazo SO-101 a partir de observaciones visuales y de estado.
- Percepcion visual multimodal mediante tres camaras (top y wrist) a resolucion 3x256x256.
- Ejecucion de una tarea de manipulacion concreta: recoger y colocar un cubo azul.
- Aprendizaje por imitacion: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Integracion nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- Despliegue en hardware de consumo segun la model card del modelo base.
- No soporta tool calling, function calling ni razonamiento multi-paso general; es una politica robotica, no un asistente conversacional.
- Capacidades multilingues: no disponibles; las instrucciones de tarea estan en ingles.

## Casos de uso

- Recogida y colocacion de objetos en linea de montaje: el modelo ejecuta la tarea de pick-and-place del cubo azul sobre el SO-101, adecuado para prototipos de automatizacion de bajo coste.
- Investigacion en aprendizaje por imitacion: sirve como referencia reproducible de un ajuste fino VLA con 60 episodios y 20.000 pasos para comparar hiperparametros y estrategias de recogida de datos.
- Educacion y docencia en robotica: al desplegarse en hardware de consumo, permite montar practicas de VLA con un brazo SO-101 y camaras estandar.
- Base para ajustes finos adicionales: punto de partida para entrenar nuevas tareas sobre el mismo robot reutilizando la configuracion de LeRobot documentada.
- Pruebas de pipeline de datos: el dataset asociado (24.527 fotogramas, 30 FPS) permite validar flujos de grabacion, curacion y entrenamiento en LeRobot.
- Demostraciones de manipulacion visual: las tres camaras permiten evaluar la robustez de la politica ante cambios de punto de vista en el brazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros y pesos safetensors de 0,9 GB, la huella en memoria es reducida y compatible con GPUs de consumo.
- GPU recomendadas: no especificadas en la informacion; el modelo base se describe como desplegable en hardware de consumo.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de dispositivo CUDA en entrenamiento (`--policy.device=cuda`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| WY1007/smolvla_so101_blue_cube | 450 M | VLA (ajuste fino) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | VLA (base) | no disponible | Hugging Face |
| Otros ajustes SmolVLA para SO-101 | no disponible | VLA | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sin resultados de evaluacion publicados: no hay evidencia cuantitativa de tasa de exito en la tarea.
- Dataset muy reducido (60 episodios, 24.527 fotogramas): riesgo elevado de sobreajuste y baja generalizacion a posiciones, iluminacion o distractores distintos.
- Especifico de un robot y una configuracion de camaras concretos (so_follower, camaras top y wrist); no es transferible directamente a otro hardware.
- Tarea unica: solo recoge y coloca el cubo azul; no generaliza a otras instrucciones.
- Riesgo de fallo ante cambios en el entorno no representados en las demostraciones.
- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no aplica en el sentido conversacional, pero la politica puede generar acciones incorrectas fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El nombre de la tarea en el dataset contiene una errata ("placethe") que debe respetarse tal cual al invocar `--task`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/smolvla_so101_blue_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_blue_v1_20261210_090909
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_blue_v1_20261210_090909
