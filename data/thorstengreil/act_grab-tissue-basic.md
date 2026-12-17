# thorstengreil/act_grab-tissue-basic

## Resumen

`thorstengreil/act_grab-tissue-basic` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario thorstengreil en el Hub de Hugging Face utilizando la librería LeRobot de Hugging Face, y está entrenada específicamente para la tarea "Grab the tissue pack" sobre un robot `so_follower` con dos cámaras (muñeca y vista superior).

El modelo consume el estado articular (vector de 6 dimensiones) y dos imágenes RGB de 480x640 píxeles, y produce un vector de acción de 6 dimensiones. Se entrenó con 50 episodios y 23.649 fotogramas a 30 FPS procedentes del dataset `thorstengreil/grab-tissue-basic_20261216_205124`. Con 51,7 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto orientado a control robótico en tiempo real, no a generación de texto.

Su relevancia radica en que ejemplifica el flujo actual de LeRobot: políticas reproducibles, entrenables y desplegables con comandos CLI sobre hardware asequible (SO-100/SO-101), lo que facilita replicar tareas de manipulación en laboratorios y prototipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: entradas visuales y estado articular) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | so_follower |
| Camaras | wrist, top |
| Entrada observation.state | STATE (6,) |
| Entrada observation.images.wrist | VISUAL (3, 480, 640) |
| Entrada observation.images.top | VISUAL (3, 480, 640) |
| Salida action | ACTION (6,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv 2304.13705. En lugar de predecir una acción por paso, el modelo predice un fragmento (chunk) de acciones futuras a partir de la observación actual, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un codificador visual (procesa las dos cámaras de 480x640) con un transformer que fusiona las representaciones visuales con el estado articular de 6 dimensiones y decodifica el chunk de acciones.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `thorstengreil/grab-tissue-basic_20261216_205124`: 50 episodios, 23.649 fotogramas a 30 FPS, tarea "Grab the tissue pack". Configuración: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias; es aprendizaje por imitación supervisado a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico por imitación: predice chunks de acciones de 6 dimensiones a partir de observaciones visuales y de estado articular.
- Percepción visual dual: procesa simultáneamente las cámaras `wrist` y `top` a 480x640.
- Ejecución en tiempo real a 30 FPS sobre el robot `so_follower`.
- Especialización en una tarea concreta: "Grab the tissue pack".
- Integración con el ecosistema LeRobot: rollout y reentrenamiento mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Manipulación robótica de objetos blandos en laboratorio: el modelo ejecuta la tarea de agarrar un paquete de pañuelos sobre un SO-100/SO-101, útil como banco de pruebas para políticas de agarre.
- Replicación de experimentos de aprendizaje por imitación: sirve como referencia reproducible (dataset, hiperparámetros y semilla documentados) para comparar variantes de ACT.
- Punto de partida para fine-tuning en tareas similares: con 50 episodios y 100.000 pasos como base, se puede reentrenar con `lerobot-train` sobre nuevos datasets de agarre.
- Evaluación de pipelines de visión para robótica: permite medir el impacto de la resolución 480x640 y de la configuración de dos cámaras en la tasa de éxito.
- Demostraciones educativas de LeRobot: el flujo `lerobot-rollout` con `--strategy.type=base` facilita mostrar el ciclo completo observación-acción en documentación y cursos.
- Integración en células de pick-and-place de laboratorio: como política especializada en una única tarea, encaja en un pipeline donde un orquestador selecciona la política adecuada según el objeto.
- Prototipado de hardware: al ser un modelo de 0,2 GB y 51,7 M de parámetros, se puede desplegar en equipos con GPU de gama media junto al robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repo de 0,2 GB, la inferencia cabe holgadamente en GPUs consumer (estimación orientativa por debajo de 2 GB en fp32, sin contar buffers de visión).
- GPU recomendadas: no especificadas en la model card; el entrenamiento se documenta con `--policy.device=cuda`, por lo que se asume GPU NVIDIA para entrenar.
- Cabe en GPU consumer: sí, por tamaño de parámetros; no se indica un modelo concreto validado.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) sobre el robot `so_follower`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; la captura se realiza a 30 FPS según el dataset, pero no se publica latencia de inferencia medida.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de políticas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa del ecosistema LeRobot:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thorstengreil/act_grab-tissue-basic | ACT (imitacion) | 51,7 M | no aplica | no disponible | Hub HF |
| Otras politicas ACT en LeRobot | ACT (imitacion) | variable | no aplica | variable | Hub HF |
| Politicas Diffusion Policy en LeRobot | Diffusion (imitacion) | variable | no aplica | variable | Hub HF |

No se han encontrado en la información disponible métricas que permitan comparar tasas de éxito entre estas alternativas.

## Limitaciones y advertencias

- Entrenada para una única tarea ("Grab the tissue pack") y un único tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia documentada de tasa de éxito en robot real.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de utilizarla en producción.
- Dataset pequeño (50 episodios, 23.649 fotogramas): riesgo de sobreajuste a posiciones, iluminación y condiciones del entorno de captura.
- Depende de la configuración exacta de cámaras (`wrist`, `top`) y de la resolución 480x640; cambios en la disposición o calibración pueden degradar el rendimiento.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento simbólico.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras en el robot; se recomienda supervisión y límites de seguridad en el hardware.
- Los metadatos indican fechas de creación y actualización en diciembre de 2026; verificar la vigencia de los artefactos antes de reutilizarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thorstengreil/act_grab-tissue-basic
- Dataset de entrenamiento: https://huggingface.co/datasets/thorstengreil/grab-tissue-basic_20261216_205124
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=thorstengreil/grab-tissue-basic_20261216_205124
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
