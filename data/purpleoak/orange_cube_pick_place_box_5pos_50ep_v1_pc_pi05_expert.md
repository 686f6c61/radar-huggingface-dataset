# purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_pi05_expert

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) denominada pi05, desarrollada por Physical Intelligence y adaptada a LeRobot por Hugging Face. El autor del repositorio, purpleoak, ha realizado un fine-tuning del modelo base `lerobot/pi05_base` sobre un dataset propio de demostraciones robóticas para una tarea concreta: coger un cubo naranja y colocarlo en una caja. El modelo resuelve el problema de control robótico de manipulación mediante imitación, generando acciones de 6 dimensiones a partir de observaciones visuales y del estado del robot.

La arquitectura subyacente es un modelo VLA que evoluciona pi0 para generalizar a entornos y situaciones nuevas que no se vieron durante el entrenamiento. El fine-tuning se ha realizado con 50 episodios y 14.936 fotogramas a 30 FPS, durante 15.000 pasos con un batch de 32 y una tasa de aprendizaje de 2,5e-05. El modelo tiene 4.143.404.816 parámetros y un tamaño de repositorio de 9,4 GB.

Es relevante porque ejemplifica el flujo completo de LeRobot para entrenar políticas de manipulación con hardware asequible (tipo `so_follower`) y dos cámaras (muñeca y frontal), sirviendo como referencia práctica para quien quiera replicar el pipeline de imitación en robots reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), basada en pi05 de Physical Intelligence |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | so_follower |
| Camaras | wrist, front |
| Entrada de estado | observation.state, shape (6,) |
| Entrada visual | observation.images.wrist (3, 480, 640); observation.images.front (3, 480, 640) |
| Salida de accion | action, shape (6,) |
| Tamano del repositorio | 9,4 GB |
| Tarea entrenada | "Pick up the orange cube and place it in the box" |

## Arquitectura y entrenamiento

El modelo es una política VLA pi05, adaptada desde el repositorio OpenPI de Physical Intelligence e integrada en LeRobot. Consume dos flujos visuales de resolución 480x640 (cámara de muñeca y cámara frontal) junto con un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones. La arquitectura concreta (transformer, mezcla de expertos, etc.) no se detalla en la información proporcionada más allá de su naturaleza VLA; el número total de parámetros es de 4.143.404.816.

El fine-tuning se realizó sobre el dataset `purpleoak/orange_cube_pick_place_box_5pos_v1_pc`, compuesto por 50 episodios y 14.936 fotogramas a 30 FPS, con una única tarea. La configuración de entrenamiento incluye 15.000 pasos, batch de 32, optimizador AdamW, tasa de aprendizaje 2,5e-05 y semilla 1000, usando LeRobot 0.7.1. No se especifica en la información disponible si hubo RLHF, DPO ni detalles sobre la composición del dataset más allá del número de episodios y fotogramas.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Percepción visual multimodal: procesa simultáneamente imágenes de cámara de muñeca y frontal a 480x640.
- Ejecución de tareas de pick-and-place: entrenado específicamente para coger un cubo naranja y colocarlo en una caja.
- Política de imitación: aprende de demostraciones teleoperadas (50 episodios).
- Integración con LeRobot: se ejecuta mediante `lerobot-rollout` y se entrena con `lerobot-train`.
- No se dispone de información sobre tool calling, function calling, agentes multi-paso, capacidades multilingües, modo thinking, visión general, audio u otras capacidades de propósito general.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la tarea de coger un cubo naranja y depositarlo en una caja sobre un robot `so_follower`, usando las cámaras de muñeca y frontal para localizar el objeto y guiar la acción.
- Prototipado rápido de políticas de manipulación: sirve como punto de partida para equipos que quieran validar el pipeline de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Investigación en imitación robótica: permite estudiar el efecto del número de episodios (50) y pasos de entrenamiento (15.000) sobre el éxito en una tarea acotada.
- Base para fine-tuning con nuevos objetos o posiciones: al estar construido sobre `lerobot/pi05_base`, se puede reentrenar con datasets propios manteniendo la misma interfaz de observación y acción.
- Demostraciones educativas de VLA: útil para talleres y cursos que expliquen cómo un modelo visión-lenguaje-acción traduce imágenes y estado en comandos motores.
- Evaluación comparativa de configuraciones de cámara: al depender de dos vistas (muñeca y frontal), permite analizar la contribución de cada cámara al rendimiento de la política.
- Pruebas de robustez ante variaciones de iluminación o posición del objeto: aunque no se han publicado evaluaciones, el modelo puede usarse para medir la sensibilidad a cambios en el entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.143.404.816 parámetros en safetensors, una estimación en precisión completa rondaría los 16 GB, y en fp16/bf16 unos 8-9 GB, aunque no se confirma en la información.
- GPU recomendadas: no disponible; no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 12-16 GB o más en fp16, pero no se confirma.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con `--policy.path` apuntando al repositorio; el entrenamiento se realiza con `lerobot-train` y `--policy.device=cuda`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_pi05_expert | 4.143.404.816 | no disponible | Pick-and-place de cubo naranja en caja | gemma | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista de Physical Intelligence | gemma | Hugging Face |
| Otros fine-tunes de pi05 en LeRobot | no disponible | no disponible | Tareas específicas de manipulación | gemma | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para una única tarea y un único robot (`so_follower`): no se espera generalización a otras tareas, objetos o morfologías sin reentrenamiento.
- Dataset pequeño: 50 episodios y 14.936 fotogramas, lo que limita la robustez ante variaciones de iluminación, posición o distractores.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Dependencia de dos cámaras concretas (muñeca y frontal) con nombres de observación específicos; un cambio de configuración invalida la política.
- Licencia `gemma`: conviene revisar los términos de la licencia Gemma para uso comercial y redistribución antes de desplegar en producción.
- Riesgo de alucinación y de acciones erráticas fuera de la distribución de entrenamiento; se recomienda supervisión y paradas de seguridad en el robot.
- Idiomas soportados no disponibles; la tarea se define mediante una instrucción en inglés ("Pick up the orange cube and place it in the box").
- No se especifican limitaciones de contexto ni de cuantización en la información disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_pi05_expert
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/purpleoak/orange_cube_pick_place_box_5pos_v1_pc
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=purpleoak/orange_cube_pick_place_box_5pos_v1_pc
- Blog de pi05: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
