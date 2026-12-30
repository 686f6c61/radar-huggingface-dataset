# utmRobotics/ROBO_ARM_v10

## Resumen

ROBO_ARM_v10 es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot por utmRobotics para el robot manipulador `so101_follower`. El modelo resuelve una tarea concreta de clasificación por color: ordenar cubos coral, verde azulado y azul real en sus zonas correspondientes. ACT predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele lograr tasas de éxito altas en robots reales.

El modelo pesa 51.671.686 parámetros (unos 0,2 GB en el repositorio del Hub) y consume observaciones del estado articular (9 dimensiones) más una imagen de muñeca de 240x320 píxeles, produciendo acciones de 6 dimensiones. Se entrenó durante 35.000 pasos con batch 32 sobre 480 episodios y 35.244 fotogramas a 30 FPS del dataset `utmRobotics/so101_color_sort_v10`. Es relevante como ejemplo reproducible de un pipeline completo de aprendizaje por imitación en robótica de bajo coste con hardware SO-101.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con chunking de acciones |
| Parametros totales | 51.671.686 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación por chunk, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se indican cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones futuras (chunks) condicionadas por observaciones visuales y de estado. La entrada del modelo son `observation.state` con forma `(9,)` y `observation.images.wrist` con forma `(3, 240, 320)`; la salida es `action` con forma `(6,)`. El modelo se entrenó con el framework LeRobot 0.7.1 sobre datos de teleoperación del dataset `utmRobotics/so101_color_sort_v10`: 480 episodios, 35.244 fotogramas a 30 FPS, con la tarea "Sort the coral red, teal, and royal blue cubes into their matching colored zones".

La configuración de entrenamiento fue de 35.000 pasos, batch size 32, optimizador AdamW, tasa de aprendizaje 1e-5 y semilla 1000. No se indica si se usó RLHF, DPO u otras fases de ajuste; en ACT el entrenamiento es supervisado sobre demostraciones de teleoperación. El robot objetivo es `so101_follower` con cámara de muñeca.

## Capacidades

- Control robótico por imitación para la tarea de clasificación por color de cubos.
- Generación de chunks de acciones de 6 dimensiones a partir de estado articular e imagen de muñeca.
- Ejecución de políticas en robots SO-101 mediante LeRobot (`lerobot-rollout`).
- Reentrenamiento y ajuste sobre datasets propios con `lerobot-train`.
- Integración con el pipeline de visualización y gestión de datasets de LeRobot.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión general ni tool calling; es una política específica de robótica.

## Casos de uso

- Clasificación automática de piezas por color en líneas de laboratorio: el modelo ejecuta la tarea de ordenar cubos coral, verde azulado y azul real en sus zonas, adecuado por estar entrenado exactly para ese escenario con 480 episodios de teleoperación.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un entrenamiento ACT completo con LeRobot, configuración y dataset públicos.
- Prototipado rápido con hardware SO-101: permite desplegar una política en un robot de bajo coste mediante `lerobot-rollout` sin infraestructura de servidores de inferencia.
- Recolección de datos y comparación de métodos: al estar asociado a un dataset documentado (480 episodios, 35.244 fotogramas), facilita comparar ACT frente a otras políticas sobre la misma tarea.
- Automatización de tareas de pick-and-place con objetos de colores conocidos en entornos controlados, usando la cámara de muñeca para localizar los cubos.
- Base para ajuste fino en tareas de manipulación similares: se puede reentrenar con `lerobot-train` sobre nuevos datasets de la misma familia de robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros en safetensors de 0,2 GB, el modelo es de tamaño reducido y cabe previsiblemente en GPUs consumer, aunque no se publican cifras oficiales.
- GPUs recomendadas: no disponible. La documentación de LeRobot contempla `--policy.device=cuda` para entrenamiento; no se especifica modelo de GPU.
- Cabe en GPU consumer: no confirmado en la información disponible, aunque el tamaño del checkpoint (0,2 GB) sugiere que sí.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento). No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la misma tarea o categoría.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| utmRobotics/ROBO_ARM_v10 | 51.671.686 | no disponible | sin evaluación publicada | no disponible | Hugging Face Hub, LeRobot |
| Alternativas ACT en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una política especializada en una única tarea y robot (`so101_follower` con cámara de muñeca); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- No hay resultados de evaluación en robot real, por lo que la tasa de éxito en producción es desconocida.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo.
- El rendimiento puede degradarse ante cambios de iluminación, posiciones de objetos, distractores o variaciones del robot no presentes en el dataset de entrenamiento.
- Las observaciones requieren que los nombres y dimensiones de las cámaras coincidan exactamente con los del entrenamiento (`observation.images.wrist`).
- Riesgo de alucinación no aplica en el sentido de texto; el riesgo equivalente es la ejecución errónea de acciones fuera de distribución.
- No dispone de capacidades lingüísticas ni de tool calling; no debe usarse como modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/utmRobotics/ROBO_ARM_v10
- Dataset de entrenamiento: https://huggingface.co/datasets/utmRobotics/so101_color_sort_v10
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Aprendizaje por imitación en LeRobot: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
