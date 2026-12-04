# rbtrprjkt/Short_tape_cut_pi05

## Resumen

Short_tape_cut_pi05 es un modelo de visión-lenguaje-acción (VLA) especializado, obtenido por ajuste fino del modelo base lerobot/pi05_base de Physical Intelligence. Lo publica el usuario rbtrprjkt en Hugging Face bajo la librería LeRobot y está entrenado para una única tarea robótica concreta: coger una herramienta de corte y cortar cinta negra sobre una caja. Se trata, por tanto, de una política de imitación (imitation learning) más que de un modelo de lenguaje generativo de propósito general.

El modelo parte de π₀.₅ (Pi05), la evolución de π₀ diseñada por Physical Intelligence para generalizar a entornos y situaciones no vistos durante el entrenamiento. La implementación utilizada es la adaptación de LeRobot del repositorio OpenPI. El resultado es una política que consume observaciones multimodales (tres cámaras RGB, estado del robot) y emite comandos de acción de 7 dimensiones para un robot WidowX AI follower.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de ajuste fino de un VLA de última generación sobre un dataset pequeño (81 episodios, 55.104 fotogramas a 30 FPS) usando el ecosistema LeRobot, y permite evaluar el flujo completo de entrenamiento, despliegue e inferencia en un robot real con hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), adaptación LeRobot de OpenPI |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de imitación, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas, no a texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo es una política VLA derivada de π₀.₅, que combina percepción visual, comprensión de la instrucción de tarea y generación de acciones motrices. La implementación concreta es la de LeRobot, adaptada desde OpenPI. La política consume tres cámaras RGB de 224×224 píxeles (base, muñeca izquierda y muñeca derecha) y un vector de estado de 32 dimensiones, y produce una acción de 7 dimensiones. La model card menciona además cámaras de profundidad en la definición del robot (cam_high_depth, cam_low_depth y las de muñeca), aunque las entradas declaradas de la política son únicamente las tres RGB.

El ajuste fino se realizó sobre el dataset rbtrprjkt/Short_tape_cut_2, con 81 episodios y 55.104 fotogramas a 30 FPS para la tarea "Pick the custom knife tool, and cut black tape on box". La configuración de entrenamiento fue de 50.000 pasos, batch de 16, optimizador AdamW, learning rate 1e-4 y semilla 1000, con LeRobot 0.6.2. No se documentan detalles sobre el dataset de preentrenamiento del modelo base, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de las propias de π₀.₅.

## Capacidades

- Control robótico de imitación para una tarea específica de manipulación (corte de cinta con herramienta).
- Percepción visual multimodal a partir de tres cámaras RGB (vista base y dos muñecas).
- Fusión de estado propioceptivo del robot (vector de 32 dimensiones) con observaciones visuales.
- Generación de acciones continuas de 7 dimensiones para un robot WidowX AI follower.
- Ejecución de políticas de extremo a extremo mediante el comando `lerobot-rollout`.
- Reentrenamiento y ajuste fino sobre nuevos datasets mediante `lerobot-train`.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, tool calling ni agentes multi-paso.

## Casos de uso

- Automatización de una celda de corte de cinta: el modelo ejecuta de forma autónoma la secuencia de coger la herramienta y cortar la cinta negra sobre una caja, adecuado porque ha sido entrenado específicamente sobre esa tarea y ese robot.
- Reproducción de experiments de investigación en VLA: sirve como referencia para estudiar cómo se comporta π₀.₅ ajustado con un dataset pequeño (81 episodios), útil para comparar curvas de aprendizaje y estabilidad.
- Base para ajuste fino en tareas de corte similares: al partir de lerobot/pi05_base y estar bajo licencia Apache 2.0, puede reentrenarse con nuevos datasets de manipulación con herramienta.
- Validación de pipelines LeRobot de extremo a extremo: permite probar grabación de datos, entrenamiento, publicación en el Hub y despliegue con `lerobot-rollout` en un robot WidowX AI.
- Docencia y formación en robótica de imitación: ejemplo real y reproducible de política VLA con configuración de entrenamiento documentada (pasos, batch, optimizador, learning rate).
- Pruebas de integración hardware-software: útil para verificar la calibración de cámaras, la correspondencia de claves de observación y la latencia de inferencia en un robot físico antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de pesos ocupa 0,1 GB, lo que sugiere un modelo compacto, pero no se documenta el consumo real en GPU.
- GPU recomendadas: no disponible; la model card no especifica requisitos de GPU.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del repositorio es plausible que quepa en GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento); el modelo base se entrena con `--policy.device=cuda`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Short_tape_cut_pi05 | no disponible | no aplica | Corte de cinta con herramienta (WidowX AI) | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/pi05_base | no disponible | no aplica | VLA base de propósito general | no disponible en la informacion | Hugging Face (LeRobot) |
| π₀ (Pi0) | no disponible | no aplica | VLA de propósito general | no disponible en la informacion | OpenPI (Physical Intelligence) |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política solo se ha entrenado para la tarea "Pick the custom knife tool, and cut black tape on box"; fuera de ese contexto su comportamiento no está validado.
- Sin evaluación publicada: no hay tasas de éxito ni número de ensayos, por lo que se desconoce su fiabilidad real.
- Dependencia del hardware: requiere un robot WidowX AI follower y una configuración de cámaras concreta; las claves de observación deben coincidir exactamente con las de entrenamiento.
- Dataset pequeño: 81 episodios pueden provocar sobreajuste al entorno, iluminación y posiciones de los objetos del dataset original.
- Riesgo de alucinación motriz: como toda política de imitación, puede generar acciones erráticas ante situaciones fuera de distribución.
- Sesgos: no documentados, pero inherentes a los datos de demostración recogidos por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base lerobot/pi05_base y el ecosistema OpenPI pueden tener condiciones adicionales que conviene revisar.
- Idiomas: no aplica; el modelo no procesa lenguaje natural como entrada principal más allá de la instrucción de tarea.
- Fecha de creación futura (2026-12-03) en los metadatos del Hub, lo que conviene verificar antes de citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbtrprjkt/Short_tape_cut_pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/rbtrprjkt/Short_tape_cut_2
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rbtrprjkt/Short_tape_cut_2
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
