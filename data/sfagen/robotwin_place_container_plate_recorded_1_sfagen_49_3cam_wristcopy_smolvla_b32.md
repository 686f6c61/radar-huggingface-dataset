# SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32

## Resumen

`SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32` es una política de visión-lenguaje-acción (VLA) compacta basada en SmolVLA, entrenada mediante aprendizaje por imitación con la librería LeRobot. El autor SFAgen la ha ajustado a partir del modelo base `lerobot/smolvla_base` sobre un conjunto propio de demostraciones en simulación de RoboTwin para una única tarea: centrar un bol sobre un plato llano de color gris verdoso.

El modelo consume el estado articular del brazo (vector de 6 dimensiones) y tres cámaras RGB de 256x256 (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), y produce un vector de acción de 14 dimensiones a 30 FPS. Con 450.046.176 parámetros y un tamaño de repositorio de 0,9 GB en safetensors, su interés principal es que demuestra cómo una política VLA de escala pequeña puede ajustarse con 50 episodios (9.573 fotogramas) en hardware de consumo, sin necesidad de infraestructura de entrenamiento de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (modelo visión-lenguaje-acción, transformer multimodal con experto de flujo de acciones de SmolVLA) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; sin ventana lingüística declarada) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors en precisión completa) |
| Idiomas soportados | no disponibles (el condicionamiento lingüístico es una instrucción fija de tarea en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

SmolVLA es un modelo VLA compacto que combina un codificador visual y lingüístico con un módulo de generación de acciones, siguiendo el paper arXiv:2506.01844. En esta ficha concreta los pesos proceden de un ajuste fino de `lerobot/smolvla_base`. Las entradas son `observation.state` con forma `(6,)`, tres flujos visuales `(3, 256, 256)` —`cam_high`, `cam_left_wrist` y `cam_right_wrist`— y una instrucción en lenguaje natural; la salida es un vector `action` de forma `(14,)` por paso.

El entrenamiento se realizó con LeRobot 0.6.2: 20.000 pasos, batch de 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000, sobre 50 episodios y 9.573 fotogramas a 30 FPS del dataset `SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristcopy`. La tarea descrita es "Center the bowl on top of the greenish-gray flat dinner plate.". No se documenta uso de RLHF, DPO ni otra técnica de alineación, algo esperable en aprendizaje por imitación supervisado.

## Capacidades

- Predicción de acciones robóticas continuas (14 dimensiones) a partir de observación visual multi-cámara y estado articular.
- Condicionamiento por instrucción textual fija ("Center the bowl on top of the greenish-gray flat dinner plate.").
- Percepción visual con tres cámaras simultáneas: alta, muñeca izquierda y muñeca derecha, a resolución 256x256.
- Fusión de estado propioceptivo de 6 dimensiones con información visual.
- Ejecución de trayectorias de manipulación aprendidas por imitación en bucle cerrado a 30 FPS.
- No dispone de tool calling, function calling, razonamiento multi-paso autónomo ni generación de texto libre como capacidades explícitas del modelo.

## Casos de uso

- Recogida y colocación de vajilla en simulación: la política está entrenada para una tarea concreta, por lo que puede integrarse en entornos RoboTwin para validar la tarea de centrar el bol sobre el plato con tres cámaras y estado articular.
- Benchmark de imitación en robótica de bajo coste: sirve como línea base reproducible (20.000 pasos, batch 32, LR 1e-4, semilla 1000) para comparar con otras políticas ajustadas sobre el mismo dataset.
- Prototipado en hardware de consumo: al ajustarse a partir de `lerobot/smolvla_base` con 0,9 GB de pesos, puede ejecutarse en GPUs de gama media para validar pipelines de roll-out antes de escalar.
- Simulación de tareas de manipulación para generación de datos: el modelo puede ejecutarse con `lerobot-rollout` para generar trayectorias adicionales que amplíen el dataset de entrenamiento.
- Pruebas de transferencia sim-a-real: la configuración de tres cámaras (alta y dos de muñeca) es habitual en brazos duales, por lo que puede servir de punto de partida para experimentos de despliegue en un brazo físico con el mismo layout de sensores.
- Investigación en VLA de talla pequeña: con 450 M de parámetros y licencia Apache 2.0, es adecuado para estudios comparativos de arquitecturas VLA y para investigaciones reproducibles en entornos académicos.

## Benchmarks y rendimientos

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia en la precisión de publicación: aproximadamente 0,9 GB de pesos más activaciones y búferes de las tres cámaras de 256x256, lo que sitúa el consumo total en un rango de pocos gigabytes; el dato exacto no está publicado.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente en la práctica; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentación.
- Cabe holgadamente en GPUs de consumo (RTX 3050, RTX 4060, RTX 4090, entre otras) al tratarse de una política de 450 M de parámetros; no se publican cifras medidas.
- Opciones de despliegue: LeRobot (comandos `lerobot-rollout` y `lerobot-train`, versión de referencia 0.6.2); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la tasa de referencia del dataset es de 30 FPS, pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen robotwin_place_container_plate_recorded_1 (este modelo) | 450 M | 3 cámaras 256x256 + estado (6,) | Sin evaluación publicada | Apache 2.0 | Hugging Face Hub |
| lerobot/smolvla_base | no disponible en la información proporcionada | multimodal VLA | resultado competitivo a bajo coste según el paper (sin cifras en la información) | no disponible en la información proporcionada | Hugging Face Hub |
| Otras políticas ajustadas de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar cifras de parámetros, contexto o rendimiento con alternativas concretas más allá del modelo base declarado.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea y un único conjunto de observaciones; no generaliza a otras instrucciones ni a otras configuraciones de cámara/brazo.
- La instrucción textual de condicionamiento es fija; el modelo no es un asistente conversacional ni genera texto.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones incorrectas o inestables fuera de la distribución de entrenamiento (posiciones de objetos no vistas, iluminación distinta, distractores).
- Requiere que los nombres e índices de cámara coincidan exactamente con los usados en entrenamiento (`cam_high`, `cam_left_wrist`, `cam_right_wrist`); en caso contrario, las observaciones no coincidirán con lo esperado.
- No se han publicado resultados de éxito en robot real; no hay evidencia cuantitativa de fiabilidad en producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de terceros pueden imponer condiciones adicionales que conviene verificar.
- Solo se documentan 50 episodios de entrenamiento; la cobertura de variabilidad (posiciones, texturas, objetos) es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristcopy
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristcopy
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Aprendizaje por imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
