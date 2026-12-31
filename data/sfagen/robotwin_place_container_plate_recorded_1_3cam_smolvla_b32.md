# SFAgen/robotwin_place_container_plate_recorded_1_3cam_smolvla_b32

## Resumen

`SFAgen/robotwin_place_container_plate_recorded_1_3cam_smolvla_b32` es una política de vision-lenguaje-acción (VLA) obtenida mediante ajuste fino de `lerobot/smolvla_base`, el modelo compacto de SmolVLA publicado por Hugging Face. La política está entrenada con la librería LeRobot 0.6.2 para una única tarea robótica: centrar un cuenco sobre un plato llano de color gris verdoso, usando un brazo manipulador con tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).

El modelo recibe como entrada el estado propioceptivo de 6 dimensiones del brazo y tres imágenes RGB de 256x256 píxeles, y produce un vector de acción continua de 14 dimensiones. Con 450.046.176 parámetros en pesos (`safetensors`) y un repositorio de 0,9 GB, el checkpoint está pensado para ejecutarse en hardware de consumo, algo poco habitual en políticas VLA de este tipo.

Su relevancia es metodológica más que de rendimiento: se trata de una demostración reproducible de ajuste fino de un VLA pequeño sobre un conjunto de datos de imitación sintético (entorno RoboTwin, "recorded") con un único episodio de 158 fotogramas a 30 FPS y 20.000 pasos de entrenamiento con lote de 32. No hay métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (SmolVLA), no disponible el detalle interno en la información proporcionada |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de imitación con ventana corta de observaciones, no un LLM de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos en `safetensors` de precisión completa) |
| Idiomas soportados | no disponible; la instrucción de tarea se da en inglés (`--task="Center the bowl on top of the greenish-gray flat dinner plate."`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (librería `lerobot`) |

Otros parámetros relevantes: tipo de robot `arm`, tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), entrada `observation.state` de forma `(6,)`, tres entradas visuales de forma `(3, 256, 256)`, salida `action` de forma `(14,)`.

## Arquitectura y entrenamiento

El modelo pertenece a la familia SmolVLA (paper arXiv:2506.01844), una política VLA compacta y eficiente con decodificación de flujos de acción, diseñada para alcanzar rendimiento competitivo con un coste computacional reducido y poder desplegarse en hardware de consumo. Este checkpoint concreto se obtiene por ajuste fino de `lerobot/smolvla_base` con LeRobot 0.6.2 y no añade innovaciones arquitectónicas propias: es una destilación de una tarea específica sobre el modelo base.

El entrenamiento se realizó sobre el dataset `SFAgen/robotwin_place_container_plate_recorded_1_3cam`, con un único episodio de 158 fotogramas a 30 FPS (unos 5,3 segundos de datos). La configuración declarada es: 20.000 pasos, lote de 32, optimizador AdamW, tasa de aprendizaje 1e-4 y semilla 1000. No se indica en la información disponible si hubo fases de preentrenamiento adicionales, RLHF o DPO; en el contexto de un VLA de imitación, el entrenamiento es supervisado sobre las acciones del dataset y no se reporta refuerzo.

## Capacidades

- Generación de acciones continuas de 14 dimensiones para un brazo robótico a partir de observaciones visuales y propioceptivas.
- Percepción multimodal con tres cámaras simultáneas (vista superior y dos muñecas) a resolución 256x256.
- Condicionamiento por instrucción de lenguaje: la tarea se especifica como texto en el prompt (`--task`).
- Ejecución de imitación de una tarea concreta de manipulación: colocar y centrar un cuenco sobre un plato llano gris verdoso.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; es una política reactiva, no un agente de planificación.
- Capacidades multilingües: no disponibles; no hay evidencia de entrenamiento multilingüe.
- Capacidades especiales (modo pensamiento, visión general, audio): no disponibles.

## Casos de uso

- Prototipado de manipulación en pinza con un brazo: ejecutar la política con `lerobot-rollout --strategy.type=base` sobre un brazo físico para reproducir la tarea de colocar el cuenco sobre el plato, usando las tres cámaras en las posiciones entrenadas.
- Investigación en imitación con muy pocos datos: el modelo sirve para estudiar hasta qué punto un VLA de 450 M de parámetros puede sobreajustarse a un único episodio de 158 fotogramas y generalizar, o no, a posiciones nuevas de los objetos.
- Evaluación de simulación a Real (Sim2Real): al proceder de RoboTwin con 158 fotogramas sintéticos, es un caso de estudio directo sobre el salto entre datos simulados y hardware real.
- Base para reentrenamiento de tareas similares: el checkpoint puede usarse como punto de partida para ajustar políticas de "pick and place" de objetos sobre superficies llanas, cambiando el dataset y manteniendo el formato de observaciones.
- Pruebas de integración de LeRobot: validar pipelines de despliegue (rollout, backends de cámara, formatos de features) con un checkpoint real de 0,9 GB antes de abordar políticas mayores.
- Recopilación de datos y benchmarking interno: usar la política como referencia de comportamiento para comparar tasas de éxito con otros VLA ajustados a la misma tarea, dado que no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación vacía con la nota explícita: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni en simulación, ni métricas de pérdida o comparativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450 M de parámetros en `safetensors` (precisión completa) la memoria de pesos ronda los 1,8 GB; el repositorio de 0,9 GB sugiere pesos en precisión reducida (fp16/bf16), lo que situaría los pesos en torno a 1 GB. A esto hay que sumar los buffers de las tres cámaras de 256x256 y el codificador visual.
- GPU recomendadas: no disponibles en la documentación; por tamaño, cualquier GPU con 4-8 GB de VRAM es suficiente, aunque el rendimiento real no está medido.
- Cabida en GPU de consumo: sí, previsiblemente en tarjetas consumer con 4 GB o más (RTX 3060, RTX 4090, etc.), si bien no hay cifras publicadas de latencia ni de FPS en estas GPUs.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), más el ecosistema de `lerobot` para entrenamiento (`lerobot-train`). No se documentan exportaciones a vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles. La política se ha grabado a 30 FPS de frecuencia de datos, pero no se reporta el tiempo de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SFAgen/robotwin_place_container_plate_recorded_1_3cam_smolvla_b32` | 450.046.176 | 3 cámaras 256x256 + estado (6,); salida (14,) | Sin evaluación publicada | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `lerobot/smolvla_base` | no disponible en la información proporcionada | Modelo base multimodal; entradas dependen de la configuración | no disponible | Apache 2.0 (según el repositorio base) | Hugging Face, base de este checkpoint |
| Otros VLA de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks ni de comparativas con otros VLA de tamaño similar en la información proporcionada; la única relación verificable es la de este checkpoint con su modelo base `lerobot/smolvla_base`.

## Limitaciones y advertencias

- Entrenado con un único episodio (158 fotogramas, ~5,3 s a 30 FPS): el riesgo de sobreajuste es muy alto y no hay evidencia de generalización a nuevas posiciones, iluminación o distractores.
- Sin tasa de éxito publicada: no se puede afirmar que la política funcione correctamente en robot real ni en simulación.
- Dependencia fuerte del formato de observación: las claves de cámara deben coincidir exactamente con `cam_high`, `cam_left_wrist` y `cam_right_wrist` en la resolución 256x256; cámaras con otros nombres, índices o resoluciones rompen la inferencia.
- Tarea única y específica: está condicionada a la instrucción "Center the bowl on top of the greenish-gray flat dinner plate."; no debe esperarse comportamiento fuera de esa tarea.
- Idioma del condicionamiento: no hay evidencia de funcionamiento con instrucciones en castellano; el ejemplo oficial usa inglés.
- Sesgos: no disponibles en la información proporcionada; en un VLA de imitación sobre RoboTwin los sesgos provienen de los datos sintéticos y del equipo de captura.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con atribución y conservación del aviso de licencia; al derivar de `lerobot/smolvla_base` conviene verificar y mantener las condiciones de la licencia del modelo base.
- Cita obligatoria: la model card pide citar el método (arXiv:2506.01844) y LeRobot (Cadene et al., 2024) si se usa la política.
- Repo sin tracción: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el checkpoint.
- Advertencia de trazabilidad: el checkpoint se actualizó segundos después de su creación, lo que sugiere un proceso automatizado de subida; conviene revisar los ficheros antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_container_plate_recorded_1_3cam_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_container_plate_recorded_1_3cam
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_container_plate_recorded_1_3cam
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
