# wego-mink/bacorde_dualarm_4cube_B_yellow_act

## Resumen

`wego-mink/bacorde_dualarm_4cube_B_yellow_act` es una política de control robótico entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. El modelo ha sido entrenado y publicado con LeRobot, el framework de Hugging Face para aprendizaje por imitación en robótica, y está pensado para ejecutar tareas de manipulación bimanual sobre un entorno con cuatro cubos (según indica el identificador del dataset asociado).

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y permite un control más estable en tareas de manipulación de precisión. El modelo aprende de datos de teleoperación y suele alcanzar tasas de éxito elevadas en tareas acotadas.

Con 51.685.006 parámetros (unos 51,7 millones) y un tamaño de repositorio de 0,2 GB, se trata de una política compacta y ligera, adecuada para inferencia en tiempo real sobre hardware modesto. La licencia es Apache 2.0, lo que facilita su uso comercial y su modificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con action chunking (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.685.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | wego-mink/bacorde_dualarm_4cube_B_yellow |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo implementa ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que combina un codificador visual, un transformer y un decodificador que predice secuencias de acciones (chunks) en lugar de acciones individuales. Esta formulación mitiga el problema de compounding error típico de las políticas paso a paso y permite movimientos más suaves y coordinados. La arquitectura concreta (número de capas, dimensiones de atención, resolución de entrada) no está detallada en la información disponible.

El entrenamiento se ha realizado con LeRobot sobre el dataset `wego-mink/bacorde_dualarm_4cube_B_yellow`, que presumiblemente contiene episodios de teleoperación de una tarea bimanual con cuatro cubos. No se especifican en la información disponible el número de episodios, la composición del dataset, ni si se aplicaron técnicas de aumento de datos o regularización adicionales. Tampoco se documentan detalles sobre el proceso de entrenamiento (número de pasos, hiperparámetros, hardware empleado).

## Capacidades

- Control robótico de manipulación bimanual: genera secuencias de acciones para dos brazos coordinados.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Predicción de action chunks: emite bloques de acciones de horizonte corto, lo que favorece la estabilidad del control.
- Integración con el ecosistema LeRobot: entrenamiento, evaluación e inferencia mediante las herramientas `lerobot-train` y `lerobot-record`.
- Ejecución de tareas específicas del dataset de entrenamiento (manipulación de cuatro cubos en una configuración concreta).
- No se documentan capacidades de tool calling, razonamiento multi-paso, multilingüismo ni modalidades adicionales (visión general, audio), ya que se trata de una política de robótica y no de un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de pick-and-place bimanual: el modelo puede ejecutar la secuencia de recogida y colocación de cubos en el entorno para el que fue entrenado, aprovechando la predicción de chunks para movimientos coordinados entre ambos brazos.
- Investigación en aprendizaje por imitación: sirve como punto de partida para experimentar con ACT y LeRobot, permitiendo reproducir el pipeline de entrenamiento y evaluar variaciones en el dataset o en los hiperparámetros.
- Prototipado rápido de políticas robóticas: al ser un modelo compacto (51,7 M de parámetros, 0,2 GB), se puede desplegar en estaciones de trabajo con GPU de gama media para validar conceptos antes de escalar a modelos mayores.
- Benchmarking de métodos de imitación: puede utilizarse como referencia base para comparar ACT con otras políticas (diffusion policies, VLA, etc.) en tareas de manipulación con múltiples objetos.
- Educación y formación en robótica: el modelo y su pipeline de LeRobot permiten a estudiantes y desarrolladores entender el ciclo completo de teleoperación, entrenamiento y evaluación de una política.
- Integración en líneas de montaje o celdas de fabricación flexibles: para tareas repetitivas de manipulación de piezas pequeñas donde la coordinación bimanual sea necesaria, siempre que el entorno coincida con el de entrenamiento.
- Evaluación de robustez y generalización: sirve para estudiar cómo se comporta una política de imitación ante variaciones de posición, iluminación o disposición de los objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 51,7 M de parámetros (aproximadamente 0,2 GB en precisión FP32), la inferencia requiere muy poca memoria; se estima por debajo de 1 GB de VRAM en FP32 y aún menos en FP16, aunque no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; se puede ejecutar en tarjetas de gama media como RTX 3060, RTX 4060 o superiores, así como en A100/H100 si se dispone de ellas.
- Cabe en GPU de consumo: sí, con amplio margen, dado el reducido tamaño del modelo.
- Opciones de despliegue: LeRobot (comandos `lerobot-train` y `lerobot-record`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wego-mink/bacorde_dualarm_4cube_B_yellow_act (ACT) | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Diffusion Policy (referencia) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otras políticas LeRobot (p. ej. TDMPC, VQ-BeT) | no disponible | no aplica | no disponible | no disponible | Hugging Face (LeRobot) |

No se dispone de datos comparativos de rendimiento entre este modelo y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse con un dataset concreto, la política puede sobreajustarse a las condiciones específicas del entorno de teleoperación (posiciones, iluminación, objetos).
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización deficiente ante situaciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se mantenga el aviso de copyright y la licencia.
- Caveats para producción: el modelo está entrenado para una tarea y un entorno muy específicos (brazos duales, cuatro cubos, configuración "B yellow"); su uso en producción requeriría validación exhaustiva en el entorno real y posiblemente reentrenamiento con datos propios. No se documentan métricas de éxito ni robustez.
- El pipeline de LeRobot asume un robot concreto (por ejemplo, `so100_follower` en los ejemplos de la model card); la compatibilidad con otros robots no está garantizada.

## Enlaces

- [Hugging Face: wego-mink/bacorde_dualarm_4cube_B_yellow_act](https://huggingface.co/wego-mink/bacorde_dualarm_4cube_B_yellow_act)
- [Paper ACT (arXiv:2304.13705)](https://huggingface.co/papers/2304.13705)
- [Documentación de LeRobot](https://huggingface.co/docs/lerobot/index)
- [Guía de entrenamiento de LeRobot](https://huggingface.co/docs/lerobot/il_robots#train-a-policy)
- [Repositorio LeRobot en GitHub](https://github.com/huggingface/lerobot)
- [Dataset de entrenamiento: wego-mink/bacorde_dualarm_4cube_B_yellow](https://huggingface.co/datasets/wego-mink/bacorde_dualarm_4cube_B_yellow)
