# tmu-physicalai26/act-cup-stacking-r1

## Resumen

`act-cup-stacking-r1` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario `tmu-physicalai26` en Hugging Face y entrenada con la librería LeRobot. No es un modelo de lenguaje: es un policy de control robótico que, a partir de observaciones (imágenes y estado del robot), predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora las tasas de éxito en tareas de manipulación.

El modelo está especializado en la tarea de apilar vasos ("cup stacking"), según indica el identificador del repositorio y el dataset asociado `tmu-physicalai26/cup-stacking-r1`. Cuenta con aproximadamente 51,7 millones de parámetros en pesos safetensors, un tamaño de repositorio de 0,8 GB y licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas.

Su relevancia radica en que ejemplifica el flujo actual de entrenamiento y despliegue de políticas robóticas con LeRobot: entrenamiento desde teleoperación, evaluación con `lerobot-record` y compatibilidad con robots como el SO-100 follower. Al ser un modelo de nicho con 0 descargas y 0 likes en el momento de la consulta, debe considerarse un artefacto experimental o de demostración más que una política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación basada en transformer |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la configuración de la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice "chunks" de acciones de varios pasos en lugar de una sola acción por inferencia. La arquitectura combina un codificador visual (típicamente un backbone tipo ResNet) con un transformer que fusiona observaciones visuales y propioceptivas y genera secuencias de acciones. Este enfoque, descrito en el paper arXiv:2304.13705, mitiga el problema de compounding error típico de las políticas paso a paso y suele alcanzar tasas de éxito altas con datos de teleoperación.

El entrenamiento se realizó con LeRobot sobre el dataset `tmu-physicalai26/cup-stacking-r1`, que contiene episodios teleoperados de la tarea de apilar vasos. No se dispone de información sobre el número de episodios, la composición exacta del dataset, la resolución de las cámaras ni si se aplicaron técnicas de aumento de datos. Tampoco se documenta el uso de RLHF, DPO ni fine-tuning posterior; en ACT el paradigma es puramente supervisado por imitación.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones (action chunks) para ejecutar la tarea de apilar vasos.
- Entrada multimodal: combina observaciones visuales (cámaras) y estado propioceptivo del robot, según la configuración estándar de ACT en LeRobot.
- Predicción de chunks de acción: reduce la frecuencia de inferencia necesaria y mejora la estabilidad del control.
- Integración con LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Compatibilidad con robots de bajo coste: la documentación de LeRobot muestra el ejemplo con `so100_follower`.
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento simbólico ni multilingüismo.

## Casos de uso

- Apilado de vasos en laboratorio: el modelo ejecuta la política entrenada sobre el dataset `cup-stacking-r1` para reproducir la tarea de apilar vasos con un robot SO-100 o similar, sirviendo como banco de pruebas de manipulación.
- Investigación en aprendizaje por imitación: uso como referencia para comparar ACT frente a otras políticas (diffusion policy, VLA) en tareas de manipulación con datos teleoperados.
- Reproducción de experimentos: el repositorio incluye comandos de entrenamiento y evaluación, lo que permite reproducir el pipeline completo con LeRobot y verificar tasas de éxito.
- Prototipado de robots de bajo coste: al estar pensado para el ecosistema SO-100, es adecuado para validar hardware económico antes de escalar a plataformas más caras.
- Generación de datos sintéticos de evaluación: ejecutar la política en simulación o en banco físico para recopilar trayectorias y comparar con las teleoperadas.
- Docencia y formación: ejemplo didáctico de cómo se entrena y despliega una política ACT con LeRobot, desde el dataset hasta la inferencia.
- Base para fine-tuning: punto de partida para adaptar la política a variantes de la tarea (distintos vasos, alturas o posiciones iniciales) con nuevos episodios teleoperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de evaluación ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en fp32 el modelo ocupa aproximadamente 0,2 GB en pesos, más el coste del codificador visual y los buffers de inferencia. En la práctica, cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; para entrenamiento se recomienda una GPU con 8-16 GB o superior (por ejemplo, RTX 3060/4070 o A100/H100 si se entrena con lotes grandes).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4070 o superiores.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA o CPU; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La inferencia se ejecuta en bucle de control robótico y la latencia depende del hardware, la resolución de cámara y la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-cup-stacking-r1 | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (referencia) | no disponible | no aplica | no disponible | variable según implementación | múltiples repositorios |
| Políticas VLA (p. ej. OpenVLA) | miles de millones | variable | no disponible en esta ficha | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada. La comparación se limita a categoría (políticas de imitación para manipulación) y a la disponibilidad de cada modelo.

## Limitaciones y advertencias

- Modelo de nicho con 0 descargas y 0 likes: no hay evidencia pública de validación por terceros.
- Especialización extrema: entrenado únicamente para la tarea de apilar vasos; no generaliza a otras tareas sin fine-tuning.
- Sin métricas publicadas: no se conocen tasas de éxito ni condiciones de evaluación, lo que impide valorar su fiabilidad en producción.
- Dependencia del dataset y del hardware: el rendimiento depende de la configuración de cámaras, del robot (SO-100 u otro) y de las condiciones de iluminación del entorno de entrenamiento.
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como modelo de lenguaje ni para tareas fuera de la robótica.
- Riesgo de sobreajuste al entorno de entrenamiento: las políticas de imitación suelen degradarse ante cambios de posición de objetos, fondos o iluminación no vistos en el dataset.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Fecha de creación en el Hub (2026-12-15): conviene verificar la vigencia y posibles actualizaciones del repositorio antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmu-physicalai26/act-cup-stacking-r1
- Dataset asociado: https://huggingface.co/datasets/tmu-physicalai26/cup-stacking-r1
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
