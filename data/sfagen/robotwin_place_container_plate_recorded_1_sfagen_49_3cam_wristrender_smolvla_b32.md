# SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32

## Resumen

Este repositorio contiene una política robótica de tipo vision-language-action (VLA) derivada de SmolVLA, finada por el usuario SFAgen a partir del modelo base `lerobot/smolvla_base`. Se trata de un ajuste fino sobre el conjunto de datos sintético `robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristrender`, orientado a la tarea concreta de centrar un cuenco sobre un plato llano de color gris verdoso. El modelo consume el estado articular del brazo (vector de 6 dimensiones) y tres cámaras RGB de 256x256 píxeles (cámara alta y dos cámaras de muñeca) y produce un vector de acción de 14 dimensiones.

SmolVLA es una arquitectura compacta de VLA diseñada para reducir el coste computacional y permitir su despliegue en hardware de consumo, según el paper asociado (arXiv:2506.01844). Este ajuste concreto cuenta con 450.046.176 parámetros totales, un tamaño de repositorio de 0,9 GB en formato safetensors y se distribuye bajo licencia Apache 2.0. Su relevancia radica en demostrar el flujo completo de imitación con LeRobot sobre datos sintéticos de RoboTwin generados con renderizado de muñeca.

Al ser una política de imitación específica de tarea y entrenada con solo 50 episodios (9.573 fotogramas a 30 FPS), no debe interpretarse como un modelo generalista de razonamiento ni de generación de texto: su utilidad se limita al control del brazo robótico en el entorno y la tarea para los que fue entrenada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, política de imitación) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, una política VLA compacta que combina un codificador visual y de lenguaje con un módulo de predicción de acciones. La entrada está compuesta por `observation.state` con forma `(6,)` y tres imágenes `observation.images.camera1`, `camera2` y `camera3` con forma `(3, 256, 256)`; la salida es `action` con forma `(14,)`. El tipo de robot declarado es `arm` y las cámaras nominales son `cam_high`, `cam_left_wrist` y `cam_right_wrist`.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristrender`, que contiene 50 episodios y 9.573 fotogramas a 30 FPS para la tarea "Center the bowl on top of the greenish-gray flat dinner plate.". La configuración fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Control de un brazo robótico mediante imitación condicionada por tres cámaras RGB y el estado articular.
- Predicción de vectores de acción de 14 dimensiones a partir de observaciones multimodales.
- Ejecución de una única tarea específica: centrar el cuenco sobre el plato llano gris verdoso.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- Condicionamiento por instrucción textual de tarea (`--task`), aunque sin capacidades generativas de texto verificadas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Automatización de tareas de pick-and-place en laboratorio: la política puede ejecutarse con `lerobot-rollout` sobre un brazo real para colocar el cuenco en el plato, aprovechando las tres cámaras para percibir la posición relativa de ambos objetos.
- Validación de pipelines de imitación sintética: sirve como referencia para comprobar que datos generados en RoboTwin (con renderizado de muñeca) transferidos mediante LeRobot producen políticas ejecutables.
- Banco de pruebas de ajuste fino: al partir de `lerobot/smolvla_base`, permite comparar hiperparámetros (20.000 pasos, batch 32, AdamW, lr 0,0001, semilla 1000) frente a otros ajustes sobre el mismo dataset.
- Despliegue en hardware de consumo: con 450 millones de parámetros y 0,9 GB de pesos en safetensors, es viable en GPU de gama de consumo, adecuado para demostraciones docentes.
- Recolección de episodios de evaluación: el comando de rollout con `--strategy.type=base` permite ejecutar la política de forma continua (`--duration=60`) para medir tasa de éxito empírica en un brazo físico.
- Base para fine-tuning posterior en tareas de manipulación de mesa: el modelo puede reentrenarse con nuevos datasets de LeRobot manteniendo la misma interfaz de observaciones y acciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que aún no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño de pesos (0,9 GB en safetensors, 450 millones de parámetros) sugiere que cabe en GPUs de consumo, aunque no se documenta la huella exacta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: plausible por tamaño, pero no confirmada en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA finetune) | 450.046.176 | no disponible | Sin evaluación publicada | apache-2.0 | Hugging Face, vía LeRobot |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otros VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Tarea única y muy específica: el modelo está entrenado solo para centrar el cuenco sobre el plato gris verdoso; fuera de ese contexto su comportamiento no está garantizado.
- Dataset reducido: 50 episodios y 9.573 fotogramas limitan la generalización frente a variaciones de iluminación, posiciones iniciales o distractores.
- Sin resultados de evaluación publicados: no hay tasa de éxito medida en robot real.
- Idiomas: no disponibles; la instrucción textual de tarea está en inglés y no se documenta soporte multilingüe.
- Riesgo de alucinación motora: como política de imitación, puede producir trayectorias incorrectas ante observaciones fuera de distribución; no hay mecanismo de verificación documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `lerobot/smolvla_base` y del dataset sintético de RoboTwin.
- Hardware: la configuración de cámaras (nombres e índices) debe coincidir exactamente con las claves de observación del entrenamiento; cualquier discrepancia invalida la inferencia.
- Sin cuantizaciones documentadas: no se ofrece información sobre formatos GGUF u otras variantes para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristrender
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_container_plate_recorded_1_sfagen_49_3cam_wristrender
