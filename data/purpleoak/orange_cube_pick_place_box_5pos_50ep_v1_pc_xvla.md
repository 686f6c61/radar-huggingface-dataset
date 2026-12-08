# purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_xvla

## Resumen

orange_cube_pick_place_box_5pos_50ep_v1_pc_xvla es una política de visión-lenguaje-acción (VLA) entrenada mediante imitación para una tarea robótica concreta: recoger un cubo naranja y depositarlo en una caja. El modelo parte del checkpoint base lerobot/xvla-base y ha sido ajustado por el usuario purpleoak con 50 episodios de demostración (14.936 frames a 30 FPS) sobre un robot de tipo so_follower con dos cámaras (muñeca y frontal). Se distribuye a través de la librería LeRobot de Hugging Face con licencia Apache 2.0.

La arquitectura subyacente es X-VLA, un framework VLA con flow matching y soft prompting que codifica cada configuración de robot o hardware como una "tarea" mediante un pequeño conjunto de embeddings de soft prompt aprendibles. Esto permite que un mismo modelo base reconcilie morfologías, sensores y espacios de acción diversos. El ajuste fino especializa ese modelo general en una única tarea de pick-and-place con un espacio de acción de 6 dimensiones.

El modelo es relevante como ejemplo práctico de ajuste fino de políticas VLA en el ecosistema LeRobot: demuestra el flujo completo desde la captura de datos hasta el despliegue en robot real, con un tamaño de 879,7 millones de parámetros que cabe en GPUs de consumo para inferencia. No obstante, es un modelo de nicho, sin métricas de evaluación publicadas y con cero descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | X-VLA: Vision-Language-Action con flow matching y soft prompting |
| Parametros totales | 879.687.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/xvla-base |
| Tipo de robot | so_follower |
| Camaras | wrist, front (entradas visuales de 256x256 y 224x224) |
| Entrada de estado | observation.state, shape (8,) |
| Salida de accion | action, shape (6,) |
| Tamano del repositorio | 1,8 GB |
| Libreria | lerobot 0.7.1 |

## Arquitectura y entrenamiento

X-VLA es un framework VLA basado en flow matching que combina un codificador visual, un modelo de lenguaje y un cabezal de acción generativo. Su innovación principal es el uso de soft prompts: cada configuración de robot, conjunto de sensores y espacio de acción se representa mediante un conjunto reducido de embeddings aprendibles, de modo que un único modelo puede adaptarse a múltiples morfologías sin cambiar la arquitectura. El modelo consume cuatro entradas visuales (dos a 256x256 y dos a 224x224), un vector de estado de 8 dimensiones y produce un vector de acción de 6 dimensiones.

El ajuste fino se realizó sobre el dataset purpleoak/orange_cube_pick_place_box_5pos_v1_pc, compuesto por 50 episodios y 14.936 frames grabados a 30 FPS, todos correspondientes a la tarea "Pick up the orange cube and place it in the box". La configuración de entrenamiento emplea 20.000 pasos, batch size de 16, optimizador xvla-adamw, learning rate de 0,0001 y semilla 1000. No se especifica en la información disponible si hubo RLHF, DPO ni la composición detallada del dataset más allá de los episodios citados.

## Capacidades

- Generación de acciones robóticas de 6 dimensiones condicionadas a observaciones visuales y de estado, mediante imitación de demostraciones.
- Percepción visual multi-cámara: procesa simultáneamente imágenes de muñeca y frontales, además de dos flujos visuales adicionales de 224x224.
- Ejecución de la tarea específica de pick-and-place de un cubo naranja en una caja, con cinco posiciones de colocación según el nombre del dataset.
- Control de un robot so_follower a 30 FPS, alineado con la frecuencia de grabación del dataset.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue mediante comandos CLI (lerobot-rollout, lerobot-train).
- No se ha documentado soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento explícito, dado que es un modelo de política robótica y no un modelo de lenguaje conversacional.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la secuencia de recogida y colocación del cubo naranja en la caja sobre un robot so_follower, adecuado para tareas repetitivas de manipulación con objetos de geometría y color conocidos.
- Prototipado rápido de políticas VLA: sirve como referencia para equipos que quieran reproducir el flujo completo de LeRobot (grabación de datos, entrenamiento con xvla-base y despliegue con lerobot-rollout) antes de escalar a tareas propias.
- Investigación en imitación robótica: útil como baseline para comparar estrategias de ajuste fino con pocos episodios (50) y evaluar la transferencia de un modelo VLA generalista a una tarea concreta.
- Docencia y formación en robótica: el modelo y su dataset asociado permiten demostrar el ciclo de aprendizaje por imitación con hardware asequible tipo so_follower y cámaras convencionales.
- Benchmark interno de despliegue: al tener 879,7 millones de parámetros y pesos safetensors, puede emplearse para medir latencia y throughput de políticas VLA en GPUs de consumo dentro de un pipeline LeRobot.
- Base para ajuste fino en tareas de manipulación similares: partiendo de este checkpoint o del propio xvla-base, un equipo puede adaptar la política a nuevas posiciones de objeto o variantes de la tarea con datasets propios.
- Validación de pipelines de datos: el dataset de 14.936 frames a 30 FPS y el modelo entrenado permiten verificar herramientas de visualización y curación de datos del ecosistema LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: con 879,7 millones de parámetros en safetensors, la inferencia en precisión nativa requiere aproximadamente 3,5 GB para los pesos (2 bytes por parámetro), más el overhead de activaciones y buffers visuales; en fp32 ascendería a unos 7 GB. No se dispone de cifras oficiales de cuantización.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería poder ejecutar la política; se recomiendan RTX 3090, RTX 4090, A100 o H100 para mayor margen y throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB, RTX 4070, RTX 4090 y similares, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: LeRobot (lerobot-rollout para ejecución en robot, lerobot-train para reentrenamiento); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el modelo opera a 30 FPS según la frecuencia del dataset, pero no se han publicado mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orange_cube_pick_place_box_5pos_50ep_v1_pc_xvla | 879,7 M | no disponible | Pick-and-place de cubo naranja en caja | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/xvla-base | no disponible | no disponible | VLA generalista multi-robot | no disponible | Hugging Face (LeRobot) |
| Otras políticas LeRobot ajustadas | variable | no disponible | Tareas de manipulación específicas | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de nicho: entrenado exclusivamente para una tarea ("Pick up the orange cube and place it in the box") y un robot concreto (so_follower); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: la model card declara que no hay resultados de éxito en robot real, por lo que se desconoce la tasa de acierto.
- Dataset pequeño: 50 episodios y 14.936 frames son una base limitada; la política puede ser frágil ante cambios de iluminación, posiciones de objeto no vistas o distracciones.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento (wrist, front y las dos entradas de 224x224), lo que complica la reproducibilidad en otro hardware.
- Sin datos de sesgos, alucinación o multilingüismo aplicables: al ser un modelo de acción robótica, estas categorías no se han documentado.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo base lerobot/xvla-base debe verificarse por separado.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia de uso comunitario ni de validación externa.
- Fecha de creación futura (2026-12-08) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_xvla
- Modelo base: https://huggingface.co/lerobot/xvla-base
- Paper de X-VLA: https://huggingface.co/papers/2510.10274
- Dataset de entrenamiento: https://huggingface.co/datasets/purpleoak/orange_cube_pick_place_box_5pos_v1_pc
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=purpleoak/orange_cube_pick_place_box_5pos_v1_pc
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía X-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/xvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
