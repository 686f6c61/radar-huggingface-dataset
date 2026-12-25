# physicalai26-123/diffusion_cup_r2_wide_171

## Resumen

`diffusion_cup_r2_wide_171` es una política de control visuomotor entrenada con el método Diffusion Policy y publicada en el Hub por el usuario `physicalai26-123`. Está empaquetada con la librería LeRobot de Hugging Face y se distribuye en formato safetensors con el pipeline `robotics`. No es un modelo de lenguaje: su salida es una trayectoria de acciones para un robot, no texto.

El modelo se ha entrenado sobre el dataset `physicalai26-123/cup_r2_wide_171`, presumiblemente una colección de demostraciones teleoperadas para una tarea concreta de manipulación de una taza. Diffusion Policy formula el control como un proceso generativo de difusión que produce trayectorias de acción multimodales y suaves, lo que resulta adecuado en tareas con contacto rico. Los pesos completos ocupan 266.802.560 parámetros y el repositorio pesa 1,1 GB.

Su relevancia es la de un checkpoint de investigación reproducible: licencia Apache 2.0, integración nativa con el ecosistema LeRobot y un flujo de entrenamiento y evaluación documentado. Con 0 descargas y 0 likes en el momento de la consulta, se trata de un artefacto recién publicado, no de un modelo con validación externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotor generativa; backbone concreto no disponible) |
| Parámetros totales | 266.802.560 |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; horizonte de observación/acción no especificado) |
| Tipos de cuantización | no disponible (repositorio con safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica / no disponible (modelo robótico, sin modalidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, el método descrito en el artículo arXiv 2303.04137. El control visuomotor se modela como un proceso de difusión generativo: la política aprende a denoising una trayectoria de acciones condicionada en observaciones (imágenes y estado propioceptivo del robot, según el pipeline estándar de LeRobot), en lugar de predecir directamente una acción única. Esto permite representar distribuciones multimodales de comportamiento y genera trayectorias de acción suaves y coherentes en el tiempo, lo que el autor destaca como ventaja en manipulación con contacto rico.

El entrenamiento se ha realizado con LeRobot sobre el dataset `physicalai26-123/cup_r2_wide_171`. No se han publicado en la información disponible el número de episodios o demostraciones, la composición del dataset, el backbone visual ni si hubo etapas de ajuste posteriores. El número de pasos de difusión, el horizonte de predicción de acciones y la frecuencia de control tampoco están disponibles.

## Capacidades

- Control visuomotor: genera trayectorias de acción multi-paso a partir de observaciones del entorno, en lugar de una acción aislada.
- Manipulación con contacto rico: el enfoque de difusión favorece movimientos suaves y multimodales, adecuados para tareas de precisión.
- Ejecución multi-paso: produce secuencias de acciones, no decisiones puntuales.
- Integración con LeRobot: entrenamiento con `lerobot-train` e inferencia/evaluación con `lerobot-record`.
- Soporte de hardware tipo SO100 follower: el ejemplo de la model card usa `--robot.type=so100_follower`.
- No dispone de capacidades de texto, ni de tool calling, ni de visión generativa, ni de multilingüismo.

## Casos de uso

- Manipulación de objetos tipo taza en laboratorio: el modelo se usaría como política de agarre y transporte sobre un robot brazos con cámara, aprovechando la generación de trayectorias suaves de Diffusion Policy en tareas de contacto.
- Investigación reproducible en aprendizaje por imitación: punto de partida para replicar experimentos de Diffusion Policy con el flujo estándar de LeRobot y comparar configuraciones de entrenamiento.
- Evaluación de pipelines de imitation learning: el comando `lerobot-record` con `--policy.path` permite medir tasa de éxito en episodios reales y validar un pipeline antes de escalar.
- Fine-tuning sobre un dataset propio: al ser un checkpoint Apache 2.0 con formato safetensors, puede reentrenarse con `lerobot-train --policy.type=...` sobre nuevas demostraciones de una tarea análoga.
- Robots de bajo coste con brazo SO100: el ejemplo de la model card apunta a este tipo de hardware, por lo que encaja en prototipos académicos o educativos con presupuesto reducido.
- Automatización de tareas repetitivas de picking y colocación: en una celda de manipulación, la política puede gestionar el ciclo completo del objeto entrenado si la variabilidad de la escena es similar a la del dataset.
- Generación de conjuntos de evaluación: usar la política para grabar episodios de evaluación con el prefijo `eval_` y construir métricas comparativas frente a otros checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye tasas de éxito, métricas de evaluación ni comparativas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente. Con 266,8 M de parámetros en fp32, el peso de los parámetros ronda 1,07 GB, por lo que la inferencia cabe holgadamente en GPUs consumer; el pico real depende de la resolución de imagen y del número de pasos de difusión, datos no publicados.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, una RTX 4090 o similar resulta sobrada para inferencia; para entrenamiento con `--policy.device=cuda` conviene una GPU con al menos 16-24 GB si el batch y las imágenes son grandes.
- Cabe en GPU consumer: sí, por tamaño de parámetros; confirmación exacta no disponible.
- Despliegue: inferencia mediante `lerobot-record` con `--policy.path`; entrenamiento mediante `lerobot-train`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes de modelos de lenguaje, no aplicables).
- Latencia y throughput: no disponibles. La latencia vendrá condicionada por el número de pasos de difusión y la frecuencia de control del robot, ninguno especificado.

## Comparativa con modelos similares

| Modelo | Enfoque | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|
| `physicalai26-123/diffusion_cup_r2_wide_171` | Diffusion Policy (LeRobot) | 266.802.560 | Apache 2.0 | Hub, 0 descargas |
| Políticas ACT de LeRobot | Transformer de imitación (predicción directa de acciones) | no disponible en esta información | no disponible | LeRobot Hub |
| Otros checkpoints de Diffusion Policy en LeRobot | Diffusion Policy | variable | variable | LeRobot Hub |

No se dispone en la información proporcionada de resultados de benchmarks ni de métricas de éxito que permitan una comparación cuantitativa con alternativas como ACT. Cualquier comparación de rendimiento requeriría evaluar los checkpoints sobre el mismo dataset y hardware.

## Limitaciones y advertencias

- No hay evidencia de validación: el modelo no tiene descargas, likes ni evaluación publicada; no debe asumirse que funcione fuera del entorno del dataset de entrenamiento.
- Dependencia del dataset: se ha entrenado con `cup_r2_wide_171`, por lo que se espera un rendimiento limitado ante objetos, iluminación, posiciones o robots distintos.
- Ausencia de datos de entrenamiento: no se especifican número de episodios, diversidad de escenas, cámara utilizada ni frecuencia de control, lo que dificulta estimar su generalización.
- Riesgo de deriva y fallos en contacto: cualquier política de control robótico puede producir trayectorias inválidas; en producción debe acompañarse de límites de seguridad y parada de emergencia.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se debe mantener el aviso de licencia y atribución; no hay restricciones específicas de seguridad declaradas por el autor.
- Documentación escasa: la model card está personalizada solo parcialmente, con secciones aún no completadas, y mezcla referencias a `--policy.type=act` en el ejemplo de entrenamiento, por lo que conviene verificar la configuración real del checkpoint antes de reutilizar los comandos.
- Sin capacidades de texto ni de razonamiento lingüístico; cualquier integración debe tratar la salida como acciones, no como texto.
- Sesgos: no se dispone de análisis de sesgos sobre el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/physicalai26-123/diffusion_cup_r2_wide_171
- Dataset: https://huggingface.co/datasets/physicalai26-123/cup_r2_wide_171
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
