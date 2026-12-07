# wego-mink/bacorde_dualarm_4cube_B_green_act

## Resumen

El modelo `bacorde_dualarm_4cube_B_green_act` es una política de aprendizaje por imitación entrenada con el método Action Chunking with Transformers (ACT), publicado por el usuario wego-mink en Hugging Face bajo la biblioteca LeRobot. ACT es un método de imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado y suele lograr tasas de éxito altas en tareas de manipulación robótica aprendidas a partir de datos de teleoperación.

El modelo está especializado en una tarea concreta de manipulación bimanual: el manejo de cuatro cubos en un escenario denominado "B_green", según se deduce del identificador y del dataset de entrenamiento `wego-mink/bacorde_dualarm_4cube_B_green`. No es un modelo de lenguaje ni un modelo fundacional de propósito general, sino un controlador de política (policy) que mapea observaciones visuales y de estado del robot a comandos de acción de las articulaciones.

Con 51.685.006 parámetros, es un modelo compacto orientado a inferencia en tiempo real sobre hardware robótico. Su relevancia radica en que ejemplifica el flujo de trabajo de LeRobot para entrenar y desplegar políticas de imitación reproducibles, con licencia Apache 2.0 y pesos en formato safetensors. No se dispone de información sobre idiomas, benchmarks publicados ni datos adicionales de entrenamiento más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT) para políticas de imitación |
| Parametros totales | 51.685.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea ACT (Action Chunking with Transformers), descrito en el artículo arXiv:2304.13705. ACT es un método de aprendizaje por imitación que, en lugar de predecir una única acción por paso de tiempo, predice un bloque o "chunk" de acciones futuras. Esta formulación reduce el horizonte efectivo de decisión y mitiga el problema del error acumulado típico de las políticas que actúan paso a paso. La arquitectura combina un codificador visual y de estado con un transformer que genera los chunks de acción, y se entrena de forma supervisada sobre demostraciones de teleoperación.

El entrenamiento se realizó con LeRobot sobre el dataset `wego-mink/bacorde_dualarm_4cube_B_green`, que contiene episodios de teleoperación para la tarea de manipulación de cuatro cubos con un brazo dual. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens o pasos de entrenamiento, ni sobre el uso de RLHF o DPO (técnicas no aplicables a este tipo de política de imitación). Tampoco se documentan innovaciones adicionales más allá de las propias del método ACT.

## Capacidades

- Control robótico de manipulación bimanual: genera comandos de acción para un robot de doble brazo en la tarea de manejo de cuatro cubos.
- Aprendizaje por imitación a partir de demostraciones de teleoperación.
- Predicción de chunks de acción, lo que permite movimientos más coherentes y menor acumulación de error.
- Inferencia en tiempo real sobre hardware robótico mediante el stack de LeRobot.
- Integración con el flujo de entrenamiento y evaluación de LeRobot (`lerobot-train`, `lerobot-record`).
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, código, matemáticas ni visión de propósito general; sus capacidades están acotadas a la tarea robótica para la que fue entrenado.

## Casos de uso

- Manipulación bimanual de cubos en entornos de laboratorio: el modelo controla un robot de doble brazo para recoger, mover y colocar cuatro cubos en la configuración "B_green", aprovechando la predicción de chunks de acción para secuencias de agarre y colocación estables.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de ACT, ajustar hiperparámetros o evaluar el efecto del tamaño del chunk de acción en la tasa de éxito.
- Prototipado rápido de políticas robóticas: con LeRobot, un equipo puede reentrenar o afinar el modelo sobre un dataset propio y desplegarlo con `lerobot-record` en pocas horas, gracias a su tamaño compacto de 51,7 M de parámetros.
- Evaluación de pipelines de teleoperación: el modelo permite validar la calidad de un dataset de demostraciones, ya que una política entrenada sobre él refleja directamente la coherencia y cobertura de las demostraciones.
- Docencia y formación en robótica: adecuado para prácticas donde se enseña el ciclo completo de recogida de datos, entrenamiento y evaluación de una política de imitación en un robot tipo SO-100.
- Benchmark interno de infraestructura de inferencia robótica: al ser un modelo pequeño, permite medir latencia y throughput de distintos backends de despliegue sin grandes requisitos de cómputo.
- Automatización de tareas de pick-and-place en cadenas de montaje ligeras: la política puede adaptarse a configuraciones similares de manipulación de piezas mediante reentrenamiento con datos específicos del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 51,7 M de parámetros en safetensors (aproximadamente 200 MB en FP32), la inferencia cabe holgadamente en GPUs de consumo; una estimación conservadora sitúa el uso por debajo de 1-2 GB incluyendo buffers y el codificador visual.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, desde una RTX 3060 en adelante; para entrenamiento se recomienda al menos una RTX 4090 o una A100/H100 si se trabaja con lotes grandes y múltiples cámaras.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que internamente usa PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware, del número de cámaras de entrada y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bacorde_dualarm_4cube_B_green_act | 51.685.006 | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | no disponible | variable (habitualmente apache-2.0) | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | no disponible | variable | Hugging Face |
| Políticas VQ-BeT (LeRobot) | variable | no aplica | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para este modelo concreto; la comparación se limita a la categoría de métodos disponibles en el ecosistema LeRobot (ACT, Diffusion Policy, VQ-BeT), sin cifras verificables.

## Limitaciones y advertencias

- El modelo está entrenado para una tarea y un entorno muy concretos (cuatro cubos, configuración "B_green", robot de doble brazo); su generalización a otras tareas, objetos o disposiciones es limitada sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; cualquier uso fuera del control robótico no es válido.
- Riesgo de sobreajuste a las condiciones de iluminación, posiciones de cámara y disposición física presentes en el dataset de entrenamiento.
- No se documentan sesgos específicos, pero al derivarse de demostraciones humanas puede heredar sesgos de los operadores (velocidad, trayectorias preferidas, estrategias de agarre).
- No se dispone de información sobre la variabilidad del dataset ni sobre evaluaciones de robustez ante perturbaciones.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Al ser un modelo con 0 descargas y 0 likes en el momento de la consulta, no existe validación comunitaria ni reportes independientes de uso.
- Es imprescindible validar la política en el robot real antes de cualquier despliegue, dado que los fallos en manipulación pueden dañar el equipo o el entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wego-mink/bacorde_dualarm_4cube_B_green_act
- Dataset de entrenamiento: https://huggingface.co/datasets/wego-mink/bacorde_dualarm_4cube_B_green
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
