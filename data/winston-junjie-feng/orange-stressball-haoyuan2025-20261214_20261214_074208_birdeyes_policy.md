# winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208_birdeyes_policy

## Resumen

Esta ficha describe una política de robótica entrenada con Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. El modelo ha sido desarrollado por el usuario winston-junjie-feng y publicado en Hugging Face mediante la librería LeRobot, el framework de Hugging Face para aprendizaje automático en robótica real.

Se trata de una política específica para un robot de tipo `so_follower` equipado con una cámara cenital (`birdeyes`). El modelo consume el estado de las articulaciones (vector de 6 dimensiones) y una imagen RGB de 1080x1920, y produce un vector de acción de 6 dimensiones. La tarea concreta para la que fue entrenado es "place the orange stressball into the box" (colocar la pelota antiestrés naranja en la caja).

El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB. Es relevante como ejemplo de política de imitación de código abierto para manipulación robótica de un solo brazo, aunque su alcance es muy acotado: una tarea única, un robot concreto y una configuración de cámara específica. No dispone de resultados de evaluación publicados ni de licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer para aprendizaje por imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower |
| Cámaras | birdeyes (1 cámara) |
| Entrada de estado | observation.state, shape (6,) |
| Entrada visual | observation.images.birdeyes, shape (3, 1080, 1920) |
| Salida de acción | action, shape (6,) |
| Tarea | "place the orange stressball into the box" |
| Dataset de entrenamiento | winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208 |
| Episodios de entrenamiento | 50 |
| Fotogramas de entrenamiento | 34.362 |
| Frecuencia de fotogramas | 30 FPS |
| Pasos de entrenamiento | 100.000 |
| Batch size | 2 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.0 |

## Arquitectura y entrenamiento

El modelo implementa ACT (Action Chunking with Transformers), presentado en el paper arXiv:2304.13705. ACT es un método de aprendizaje por imitación que, en lugar de predecir una única acción por paso de tiempo, predice un fragmento (chunk) de acciones futuras. Esta estrategia reduce el error de acumulación típico de las políticas paso a paso y permite alcanzar tasas de éxito elevadas con datos de teleoperación. La arquitectura combina un codificador visual (para procesar la imagen de la cámara cenital) con un transformer que modela la secuencia de estados y acciones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre un dataset de 50 episodios y 34.362 fotogramas a 30 FPS, es decir, aproximadamente 1.145 segundos de demostraciones teleoperadas. Se ejecutaron 100.000 pasos con batch size 2, optimizador AdamW y learning rate 1e-05, con semilla 1000. No se especifica en la información disponible si hubo aumento de datos, regularización adicional o técnicas de RLHF/DPO; ACT es un método puramente de imitación supervisada. No se detalla la composición del dataset más allá de la tarea única y el robot empleado.

## Capacidades

- Manipulación robótica de un solo brazo: genera comandos de acción de 6 dimensiones para el robot `so_follower`.
- Aprendizaje por imitación: reproduce la tarea "place the orange stressball into the box" a partir de demostraciones teleoperadas.
- Predicción de action chunks: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la estabilidad de la ejecución.
- Percepción visual monocámara: procesa una imagen RGB de 1080x1920 desde una cámara cenital (`birdeyes`).
- Condicionamiento por estado de articulaciones: utiliza un vector de estado de 6 dimensiones como entrada.
- No dispone de soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modo de razonamiento explícito; es una política motora especializada, no un modelo de lenguaje.

## Casos de uso

- Automatización de una tarea de pick-and-place en laboratorio: el modelo ejecuta la secuencia de recogida de la pelota antiestrés y su depósito en la caja, adecuado para validar pipelines de imitación con LeRobot en un robot `so_follower`.
- Reproducción de demostraciones teleoperadas: sirve como referencia para comparar la calidad de nuevas políticas entrenadas con el mismo dataset o con variaciones del mismo.
- Prototipado rápido de políticas robóticas: al estar integrado en LeRobot, permite lanzar el rollout con `lerobot-rollout` y evaluar el comportamiento en minutos.
- Docencia y formación en aprendizaje por imitación: ejemplo completo y reproducible de entrenamiento ACT con hiperparámetros documentados (100.000 pasos, batch 2, lr 1e-05).
- Base para fine-tuning en tareas similares: puede reentrenarse con nuevos datasets de la misma morfología de robot para adaptar la política a otras tareas de manipulación.
- Investigación en robustez visual: al depender de una única cámara cenital, es útil para estudiar sensibilidad a cambios de iluminación, posición de objetos y oclusiones en tareas de manipulación.
- Benchmark interno de infraestructura de entrenamiento: con 51,7 M de parámetros y 0,2 GB de pesos, es un caso ligero para probar pipelines de entrenamiento e inferencia en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en precisión completa (fp32) el peso ronda los 0,2 GB, por lo que la VRAM necesaria es modesta y dominada por el procesamiento de la imagen de 1080x1920.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para inferencia; para entrenamiento se recomienda una GPU con al menos 8-12 GB de VRAM por el batch pequeño y la resolución de imagen.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs consumer actuales, aunque el dato no está confirmado oficialmente.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot y `lerobot-train` para reentrenamiento), con soporte de dispositivo CUDA según la configuración de entrenamiento.
- Latencia y throughput estimados: no disponibles. La ejecución se realiza a 30 FPS según la frecuencia del dataset, pero no se documenta la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (ACT, winston-junjie-feng) | ACT | 51,7 M | no disponible | Tarea única pick-and-place | no disponible | Hugging Face |
| Políticas ACT genéricas de LeRobot | ACT | variable según entrenamiento | no disponible | Múltiples tareas de manipulación | según repositorio | Hugging Face / LeRobot |
| Políticas Diffusion Policy | Diffusion Policy | variable | no disponible | Manipulación visomotora | según repositorio | Hugging Face / LeRobot |
| Políticas VLA (p. ej. OpenVLA) | Transformer visión-lenguaje-acción | miles de millones | variable | Manipulación guiada por lenguaje | según modelo | Hugging Face |

No se dispone de datos de rendimiento comparables para este modelo concreto, por lo que la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 50 episodios de un único operador y entorno, la política probablemente hereda sesgos de las demostraciones (posiciones, iluminación y estilo de teleoperación).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero existe riesgo de generalización deficiente fuera de la distribución de entrenamiento (nuevas posiciones de objetos, cambios de iluminación, oclusiones).
- Limitaciones de contexto o idioma: no aplica contexto lingüístico; la política está condicionada por una imagen y un vector de estado, sin instrucciones en lenguaje natural.
- Restricciones de licencia para uso comercial: la licencia no está declarada ("More Information Needed" en la model card), por lo que no se puede asumir uso comercial sin consultar al autor.
- Especificidad de hardware: entrenada para un robot `so_follower` con una cámara `birdeyes`; no es portable directamente a otras morfologías o configuraciones de cámara sin reentrenamiento.
- Ausencia de evaluación: no hay resultados de éxito en robot real, lo que impide estimar su fiabilidad en producción.
- Tarea única: solo se ha entrenado para "place the orange stressball into the box"; no generaliza a otras tareas sin fine-tuning.
- Fecha de creación en el Hub (2026-12-14) y autoría individual: modelo de carácter experimental, sin mantenimiento ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208_birdeyes_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=winston-junjie-feng/orange-stressball-haoyuan2025-20261214_20261214_074208
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
