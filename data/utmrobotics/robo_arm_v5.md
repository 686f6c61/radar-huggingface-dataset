# utmRobotics/ROBO_ARM_v5

## Resumen

ROBO_ARM_v5 es una política de imitación robótica entrenada con ACT (Action Chunking with Transformers) y publicada por utmRobotics en el Hub de Hugging Face dentro del ecosistema LeRobot. No es un modelo de lenguaje: es un policy de control que consume el estado articular del robot (6 dimensiones) y una imagen de muñeca de 480x640 píxeles, y produce un vector de acción de 6 dimensiones. Su tarea concreta es clasificar cubos de colores (coral red, teal y royal blue) en sus zonas correspondientes.

El modelo se entrenó sobre el dataset utmRobotics/so101_color_sort_v5, con 300 episodios y 20.914 fotogramas a 30 FPS, en 25.000 pasos de entrenamiento con AdamW y un learning rate de 1e-05. El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51.668.614 parámetros en los pesos.

Su relevancia es acotada: se trata de un checkpoint de robótica de nicho, sin descargas ni likes, orientado a un robot concreto (so101_follower) con una única cámara de muñeca. Resulta útil como referencia reproducible de un pipeline LeRobot completo (grabación, entrenamiento y despliegue) y como punto de partida para tareas de sorting con el mismo hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parametros totales | 51.668.614 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control por observación; ventana de acción por chunk, valor no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot (v0.7.1 en entrenamiento) |
| Pipeline | robotics |
| Tipo de robot | so101_follower |
| Camaras | wrist |
| Entrada | observation.state (6,), observation.images.wrist (3, 480, 640) |
| Salida | action (6,) |
| Tarea | "Sort the coral red, teal, and royal blue cubes into their matching colored zones." |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acción (chunks) en lugar de pasos individuales, lo que reduce el error acumulado y la varianza en tareas de manipulación. La política combina un codificador visual sobre la imagen de muñeca con la observación del estado articular del robot, y un transformer que genera la secuencia de acciones. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.7.1 sobre 300 episodios y 20.914 fotogramas a 30 FPS del dataset so101_color_sort_v5. Configuración: 25.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF/DPO (no aplicables a una política de imitación).

## Capacidades

- Control robótico por imitación para manipulación de cubos de colores.
- Predicción de chunks de acción a partir de estado articular (6D) e imagen de muñeca.
- Percepción visual básica limitada a la cámara de muñeca (resolución 480x640).
- Ejecución de una tarea concreta: ordenar cubos coral red, teal y royal blue en sus zonas.
- Compatible con el flujo de despliegue de LeRobot (`lerobot-rollout`) y con el robot so101_follower.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de piezas por color en línea de montaje: la política toma la imagen de muñeca y el estado articular y produce acciones de agarre y colocación para separar cubos en zonas coloreadas, aprovechando que fue entrenada específicamente sobre esa tarea.
- Banco de pruebas de aprendizaje por imitación: sirve como ejemplo reproducible para validar un pipeline LeRobot completo (grabación con teleoperación, entrenamiento ACT y rollout) antes de escalar a tareas propias.
- Prototipado de robots de bajo coste con so101_follower: el checkpoint permite arrancar una demo funcional sin entrenar desde cero, usando la configuración de cámara y robot documentada.
- Investigación en chunking de acciones: útil para comparar el efecto de predecir chunks frente a pasos individuales en tareas de sorting con el mismo dataset y hardware.
- Generación de datos sintéticos de evaluación: ejecutando la política en bucle con `--duration` se pueden recoger trayectorias para analizar fallos y ajustar el dataset.
- Integración en cadenas de montaje educativas: adecuado para laboratorios y cursos de robótica que necesiten una política de referencia con instrucciones de despliegue claras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y una imagen de 480x640, el modelo es pequeño y cabe holgadamente en GPUs de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: previsiblemente sí por tamaño (51,7 M de parámetros y repo de 0,2 GB), pero sin dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=utmRobotics/ROBO_ARM_v5`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| utmRobotics/ROBO_ARM_v5 | 51,7 M | no aplica | sin evaluación publicada | no disponible | Hub de Hugging Face, 0 descargas |
| Políticas ACT de LeRobot (genéricas) | no disponible | no aplica | no disponible | no disponible | Hub de Hugging Face |
| Políticas Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | no disponible | Hub de Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real; el éxito de la política no está verificado.
- Entrenada para un robot concreto (so101_follower) y una única cámara de muñeca; no se garantiza transferencia a otro hardware o configuración de cámara.
- Tarea muy específica (sorting de tres colores); fuera de ese dominio el comportamiento no está documentado.
- Licencia no disponible: no se puede asumir uso comercial sin confirmación del autor.
- Sin datos de sesgos, alucinación o limitaciones de contexto porque no es un modelo de lenguaje; los riesgos son de generalización y de seguridad física en el robot.
- El repositorio no tiene descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- La model card incluye placeholders sin completar (licencia, evaluación, demo), lo que indica documentación incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utmRobotics/ROBO_ARM_v5
- Dataset de entrenamiento: https://huggingface.co/datasets/utmRobotics/so101_color_sort_v5
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=utmRobotics/so101_color_sort_v5
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
