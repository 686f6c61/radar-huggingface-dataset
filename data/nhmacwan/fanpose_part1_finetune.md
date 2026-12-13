# nhmacwan/fanpose_part1_finetune

## Resumen

`nhmacwan/fanpose_part1_finetune` es una política de robótica entrenada con LeRobot y publicada en Hugging Face por el usuario nhmacwan. No se trata de un modelo de lenguaje: es un checkpoint de control motor destinado a un robot físico, concretamente una política del tipo ACT (Action Chunking Transformer) según la plantilla de entrenamiento referenciada en la model card, afinada sobre el dataset `nhmacwan/lerobot_fanpose_main_part_1_finetune_dagger_r2`.

El modelo resuelve el problema de mapear observaciones (típicamente imágenes de cámara y estado de las articulaciones) a acciones de control de un brazo robótico, en el contexto de una tarea concreta de manipulación denominada "fanpose" y "interact". El dataset de finetuning sugiere un proceso de entrenamiento iterativo con DAgger (Dataset Aggregation), una técnica de aprendizaje por imitación que corrige la distribución de estados visitados por la política durante la ejecución.

Es relevante para desarrolladores de robótica que quieran reproducir o reutilizar una política entrenada con el stack LeRobot, aunque su alcance es muy específico: no es un modelo generalista, no procesa lenguaje natural y su utilidad está ligada al robot y la tarea para los que fue entrenado. Cuenta con 90.285.516 parámetros (unos 90,3 millones) y un tamaño de repositorio de 0,4 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación tipo ACT (Action Chunking Transformer), según el tipo `act` referenciado en la model card |
| Parametros totales | 90.285.516 (aproximadamente 90,3 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre ventanas de observación de la política) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura corresponde a una política de imitación del tipo ACT (Action Chunking Transformer), el tipo de política por defecto en la plantilla de entrenamiento de LeRobot (`--policy.type=act`). ACT es un transformer que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas, lo que permite un control más suave y estable que la predicción acción a acción. El checkpoint tiene 90.285.516 parámetros, un tamaño coherente con una política ACT de tamaño medio con codificadores visuales.

El entrenamiento se realizó mediante el pipeline `lerobot-train` sobre el dataset `nhmacwan/lerobot_fanpose_main_part_1_finetune_dagger_r2`. El sufijo "dagger_r2" indica una segunda ronda de Dataset Aggregation (DAgger), un método de aprendizaje por imitación en el que se recogen nuevas demostraciones bajo la política aprendida para corregir sus errores y reducir el desajuste entre la distribución de entrenamiento y la de ejecución. No se dispone de información sobre el número de episodios, la composición exacta del dataset ni si se aplicaron técnicas adicionales de aumento de datos.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones (action chunks) para un brazo robótico a partir de observaciones visuales y de estado.
- Ejecución de la tarea "fanpose" / "interact" para la que fue entrenado, presumiblemente una manipulación física concreta.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` y evaluación/ejecución con `lerobot-record`.
- Compatible con robots del tipo `so100_follower` según el ejemplo de evaluación de la model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de imitación: cargar el checkpoint con `lerobot-record` y `--policy.path` para evaluar la política en el robot objetivo y comparar con otras rondas de entrenamiento.
- Punto de partida para finetuning adicional: usar este checkpoint como base para una tercera ronda de DAgger sobre el mismo dataset o uno ampliado, corrigiendo los fallos observados en la evaluación.
- Automatización de una tarea de manipulación concreta: desplegar la política en el robot `so100_follower` para ejecutar la tarea "fanpose" de forma autónoma tras validar su tasa de éxito.
- Docencia y formación en robótica: ejemplo práctico de un pipeline completo de aprendizaje por imitación con LeRobot, desde el dataset hasta la evaluación en hardware.
- Investigación en aprendizaje por imitación: analizar el efecto de las rondas de DAgger comparando este checkpoint con versiones anteriores o posteriores del mismo proyecto.
- Benchmark interno de políticas: servir como referencia de rendimiento para nuevas políticas entrenadas sobre el mismo dataset y robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de seguimiento ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 90,3 M de parámetros, el checkpoint en precisión completa ocupa aproximadamente 0,36 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente; una RTX 3060 o superior es más que adecuada. Para entrenamiento, se recomienda una GPU con al menos 8-12 GB de VRAM.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con dispositivo `cuda` o `cpu` según `--policy.device`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nhmacwan/fanpose_part1_finetune | ACT (LeRobot) | 90,3 M | No aplica | Apache 2.0 | Hugging Face |
| Políticas ACT de referencia de LeRobot | ACT (LeRobot) | Variable (decenas de M) | No aplica | Apache 2.0 | Hugging Face / GitHub |
| Políticas Diffusion Policy | Difusión para control | Variable | No aplica | Según implementación | Repositorios de investigación |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada, por lo que la comparación se limita a tipo, tamaño y licencia.

## Limitaciones y advertencias

- Modelo altamente específico: solo es válido para la tarea y el robot con los que fue entrenado; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento simbólico.
- Riesgo de fallo por desviación de la distribución: como toda política de imitación, puede degradarse ante condiciones no vistas durante el entrenamiento (iluminación, posiciones iniciales, objetos distintos).
- Sesgos: no se documentan sesgos, pero el dataset puede reflejar condiciones de captura limitadas (un único entorno, un único operador).
- Alucinación: no aplica en el sentido de generación de texto, pero sí existe el riesgo de generar acciones incorrectas o inseguras en estados fuera de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas que permitan valorar su fiabilidad en producción.
- Advertencia de seguridad: su uso en un robot físico requiere supervisión y mecanismos de parada de emergencia; no debe desplegarse sin validación previa en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhmacwan/fanpose_part1_finetune
- Dataset de entrenamiento: https://huggingface.co/datasets/nhmacwan/lerobot_fanpose_main_part_1_finetune_dagger_r2
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
