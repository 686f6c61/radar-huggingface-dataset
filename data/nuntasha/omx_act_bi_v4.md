# nuntasha/omx_act_bi_v4

## Resumen

`nuntasha/omx_act_bi_v4` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. El modelo ha sido entrenado y publicado en Hugging Face mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica, y está asociado al dataset `nuntasha/omx_bi_v4`, presumiblemente compuesto por demostraciones de teleoperación.

El modelo resuelve el problema del control robótico de manipulación a partir de datos demostrados: en lugar de programar trayectorias a mano, aprende una política que mapea observaciones (típicamente imágenes de cámara y estado de las articulaciones) a comandos de acción. La predicción por chunks reduce el error de acumulación y mejora la estabilidad frente a políticas que predicen un único paso, lo que se traduce en tasas de éxito más altas en tareas de manipulación.

Con 51,68 millones de parámetros, es un modelo compacto orientado a inferencia en tiempo real sobre hardware modesto. Es relevante para quienes trabajan en robótica de bajo coste (por ejemplo, brazos SO-100/SO-101) y quieren desplegar políticas de imitación reproducibles con el ecosistema LeRobot, sin depender de modelos fundacionales de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.680.908 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación. Combina un codificador visual (típicamente ResNet) que procesa las imágenes de las cámaras, una proyección del estado de las articulaciones y un decodificador transformer que genera un chunk de acciones futuras de forma conjunta. La predicción por chunks, junto con el mecanismo de *temporal ensembling* propuesto en el paper original, suaviza las transiciones y mitiga el compounding error típico de las políticas paso a paso.

El entrenamiento se realiza sobre el dataset `nuntasha/omx_bi_v4` mediante `lerobot-train`, que ajusta la política por imitación supervisada a partir de episodios de teleoperación. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens o pasos de entrenamiento, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en este tipo de políticas). Tampoco se detalla la configuración de cámaras ni la morfología exacta del robot empleado.

## Capacidades

- Control robótico de manipulación por imitación: genera secuencias de acciones articulares a partir de observaciones visuales y de estado.
- Predicción de action chunks: emite varios pasos de acción de forma conjunta, lo que mejora la estabilidad del control.
- Aprendizaje a partir de demostraciones de teleoperación, sin necesidad de recompensas ni de un simulador.
- Integración nativa con LeRobot: entrenamiento con `lerobot-train` y evaluación/inferencia con `lerobot-record`.
- Compatible con robots del ecosistema LeRobot (por ejemplo, `so100_follower` en los ejemplos de la model card).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Manipulación con brazo robótico de bajo coste: desplegar la política en un SO-100/SO-101 para tareas de pick-and-place aprendidas de demostraciones, aprovechando su tamaño reducido (51,7 M de parámetros) para inferencia en tiempo real.
- Automatización de tareas repetitivas de laboratorio: recoger y colocar objetos en posiciones fijas a partir de episodios teleoperados, con la ventaja de que la predicción por chunks reduce las oscilaciones del efector final.
- Investigación en aprendizaje por imitación: usar el modelo como línea base reproducible para comparar variantes de ACT, datasets o configuraciones de cámaras dentro de LeRobot.
- Prototipado rápido de nuevas tareas: reentrenar la política con `lerobot-train` sobre un dataset propio y evaluar con `lerobot-record` en pocas iteraciones, gracias a la integración con el Hub.
- Evaluación comparativa de políticas: servir como referencia de ACT entrenada sobre `omx_bi_v4` para medir tasas de éxito frente a otras políticas (Diffusion Policy, VQ-BeT) en el mismo robot.
- Docencia y formación en robótica: ejemplo completo y ligero de pipeline de imitación (dataset, entrenamiento, evaluación) que cabe en una GPU de consumo.
- Despliegue en entornos con recursos limitados: al ocupar 0,2 GB el repositorio, puede ejecutarse en equipos de borde junto al robot sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión de entrenamiento para 51,7 M de parámetros; el cuello de botella real es el codificador visual y el bucle de control en tiempo real.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; RTX 3060/4060, RTX 4090, A100 o H100 funcionan sin problema, aunque las de gama alta están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch; no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplicables a este tipo de política).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nuntasha/omx_act_bi_v4 (ACT) | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (políticas LeRobot) | variable, típicamente decenas de millones | no aplica | no disponible en esta ficha | MIT/Apache según implementación | Hugging Face (LeRobot) |
| VQ-BeT (políticas LeRobot) | variable, típicamente decenas de millones | no aplica | no disponible en esta ficha | según implementación | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Política específica del dataset `nuntasha/omx_bi_v4`: generaliza mal fuera de la morfología del robot, la disposición de cámaras y las tareas demostradas.
- Riesgo de fallo ante cambios de iluminación, posición de objetos o fondo no representados en las demostraciones.
- No es un modelo de lenguaje: no procesa instrucciones en lenguaje natural ni mantiene conversaciones.
- Sin datos publicados sobre sesgos, composición del dataset ni cobertura de escenarios; no se puede evaluar su robustez fuera de las condiciones de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de la comunidad sobre su funcionamiento real.
- No se documentan requisitos de seguridad física: en despliegues reales debe preverse parada de emergencia y límites de par en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuntasha/omx_act_bi_v4
- Dataset asociado: https://huggingface.co/datasets/nuntasha/omx_bi_v4
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
