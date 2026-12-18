# wolfL/bimanual_smolvla_v6

## Resumen

`wolfL/bimanual_smolvla_v6` es un policy de vision-language-action (VLA) obtenido mediante fine-tuning de `lerobot/smolvla_base`, el modelo compacto de robotica presentado en el paper SmolVLA (arXiv:2506.01844). Lo publica el usuario wolfL en el Hub de Hugging Face y esta pensado para controlar un robot bimanual del tipo `bi_so_follower` con tres camaras (`left_wrist`, `top`, `right_wrist`) y un vector de estado de 12 dimensiones.

El modelo resuelve una tarea concreta de manipulacion: "Place a block in front, then stack another block on top of it", es decir, colocar un bloque delante y apilar otro encima. Se ha entrenado con 149 episodios y 70.570 frames a 30 FPS del dataset `wolfL/bimanual_block_stacking_v6`, durante 20.000 pasos con AdamW y learning rate 1e-4.

Su relevancia es la de un ejemplo reproducible de imitacion bimanual con un VLA pequeno (unos 450 millones de parametros) que, segun el paper base, puede desplegarse en hardware de consumo. No obstante, es un modelo de nicho, sin evaluaciones publicadas y con 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), derivada de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica / no disponible (policy de robotica, no LLM de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se pasan como texto, pero no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolVLA, un VLA compacto que combina un backbone de vision-lenguaje con un modulo de accion para producir comandos motores a partir de observaciones visuales y del estado del robot. La model card no detalla la composicion interna (backbone concreto, numero de capas, mecanismo de atencion) ni la innovacion tecnica exacta; remite al paper arXiv:2506.01844 para esos detalles.

El entrenamiento es un fine-tuning de `lerobot/smolvla_base` sobre el dataset `wolfL/bimanual_block_stacking_v6`: 149 episodios, 70.570 frames a 30 FPS, una unica tarea de apilado de bloques. La configuracion reportada es 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.7.0. No se menciona RLHF, DPO ni refuerzo; es imitacion supervisada pura.

## Capacidades

- Generacion de acciones de robotica: produce un vector `action` de forma `(12,)` a partir de observaciones.
- Entrada multimodal: tres imagenes de camara (`left_wrist` 640x480, `top` 480x640, `right_wrist` 640x480) mas `observation.state` de forma `(12,)`.
- Control bimanual: orientado a robots `bi_so_follower` con dos brazos.
- Condicionamiento por tarea en lenguaje natural: acepta un texto de tarea (por ejemplo, la instruccion de apilado) como prompt.
- Ejecucion en bucle cerrado: pensado para rollout continuo a 30 FPS sobre el robot.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo de pensamiento.

## Casos de uso

- Apilado de bloques en laboratorio: ejecutar la tarea exacta para la que fue entrenado ("Place a block in front, then stack another block on top of it") sobre un robot `bi_so_follower`, usando `lerobot-rollout` con las tres camaras configuradas.
- Punto de partida para fine-tuning bimanual: reutilizar este checkpoint o `lerobot/smolvla_base` como base para entrenar tareas bimanuales propias con `lerobot-train`, aprovechando la configuracion ya validada (AdamW, lr 1e-4, batch 32).
- Banco de pruebas de imitacion con LeRobot: servir como referencia reproducible de un pipeline completo (grabacion de dataset, entrenamiento, rollout) para equipos que evaluan LeRobot 0.7.0.
- Investigacion en VLA compactos: comparar el coste y el comportamiento de un VLA de ~450 M de parametros frente a modelos mayores en tareas de manipulacion acotadas.
- Demostraciones educativas: mostrar en un curso o tutorial como un policy entrenado con 149 episodios puede controlar dos brazos con tres vistas de camara.
- Prototipado de estaciones de ensamblaje simples: validar la viabilidad de una celda robotica que coloca y apila piezas antes de invertir en un dataset mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica: "No evaluation results have been provided for this policy yet." No hay tasas de exito en robot real, ni comparaciones con otros policies.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 450 M de parametros, el peso en precision completa ronda 1,8 GB y el repo ocupa 1,2 GB, pero no se indica la precision de los pesos ni el consumo real en inferencia.
- GPU recomendadas: no disponible. El paper base de SmolVLA afirma que puede desplegarse en hardware de consumo, pero la model card no da modelos concretos.
- Cabe en GPU de consumo: si, segun la afirmacion generica del paper base; no se especifica que tarjetas.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) para ejecucion en robot; `lerobot-train` con `--policy.device=cuda` para reentrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un policy de robotica.
- Latencia y throughput: no disponible; el dataset y el control se registran a 30 FPS, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `wolfL/bimanual_smolvla_v6` | 450.046.176 | no aplica | sin evaluacion publicada | apache-2.0 | Hugging Face (0 descargas) |
| `lerobot/smolvla_base` | no disponible | no aplica | resultados en el paper SmolVLA | no disponible en la informacion | Hugging Face |
| Otros policies bimanuales de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible en la informacion |

La unica comparacion solida es con su modelo base: `wolfL/bimanual_smolvla_v6` es un fine-tuning especializado en una tarea de apilado, mientras que `lerobot/smolvla_base` es el checkpoint general del que parte. No hay datos para comparar con alternativas de terceros.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay analisis de sesgo ni de robustez.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si existe riesgo de acciones erroneas o inseguras en el robot, agravado por la ausencia de evaluacion.
- Limitaciones de contexto o idioma: el modelo esta entrenado para una unica tarea y un unico tipo de robot (`bi_so_follower`) con tres camaras concretas; cambiar la configuracion de camaras o el robot invalida el uso previsto.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; no obstante, el modelo base y el paper deben citarse.
- Caveats para produccion: 0 descargas y 0 likes, sin resultados de evaluacion, 149 episodios es un dataset pequeno, y el checkpoint se publico en diciembre de 2026 segun los metadatos. No debe usarse en entornos fisicos sin validacion previa de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolfL/bimanual_smolvla_v6
- Dataset de entrenamiento: https://huggingface.co/datasets/wolfL/bimanual_block_stacking_v6
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wolfL/bimanual_block_stacking_v6
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
