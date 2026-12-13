# YoyoWu/diffusion_cup_v2

## Resumen

`YoyoWu/diffusion_cup_v2` es una política de control visuomotor para robótica entrenada con el framework LeRobot de Hugging Face. Implementa Diffusion Policy, un enfoque que modela el control motor como un proceso generativo de difusión: en lugar de predecir una única acción, el modelo genera trayectorias de acción multimodales y suaves, lo que resulta especialmente adecuado para tareas de manipulación con contacto rico (contact-rich manipulation) como apilar objetos.

El modelo está especializado en una tarea concreta: apilar vasos (cup stacking), según indica el dataset de entrenamiento `YoyoWu/cup_stacking_v2`. Con 266.802.560 parámetros (aproximadamente 267 millones) y un tamaño de repositorio de 1,1 GB, es un modelo compacto orientado a despliegue en entornos de robótica real, no a inferencia de propósito general.

Es relevante en el contexto actual de robótica basada en aprendizaje (robot learning) porque Diffusion Policy se ha consolidado como una de las arquitecturas de referencia para imitación visuomotora, y este checkpoint demuestra el flujo completo de entrenamiento y publicación con LeRobot, la librería de Hugging Face para políticas robóticas. No obstante, se trata de un modelo de nicho, sin descargas ni validación comunitaria en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 266.802.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Diffusion Policy descrita en el paper arXiv:2303.04137. Diffusion Policy formula el control visuomotor como un proceso de difusión condicionado por observaciones (típicamente imágenes de cámara y estado del robot), generando secuencias de acciones de forma iterativa. Este diseño produce trayectorias multimodales y suaves, y ha demostrado buenos resultados en tareas de manipulación con contacto, donde los enfoques de regresión directa tienden a promediar modos de acción incompatibles.

El entrenamiento se realizó con LeRobot sobre el dataset `YoyoWu/cup_stacking_v2`, un conjunto de demostraciones de apilamiento de vasos. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de pasos de entrenamiento ni si se aplicaron técnicas de refinamiento adicionales. La model card no detalla hiperparámetros de difusión (número de pasos de ruido, horizonte de predicción de acciones) ni la configuración de las cámaras de entrada.

## Capacidades

- Generación de trayectorias de acción para control visuomotor robótico mediante difusión.
- Manipulación con contacto rico: apilamiento de vasos, tarea para la que fue entrenado.
- Política de imitación (imitation learning) condicionada por observaciones visuales y de estado.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- Ejecución en robots compatibles con LeRobot, como el `so100_follower` mencionado en la documentación de ejemplo.
- No dispone de capacidades de lenguaje, tool calling, agentes ni razonamiento multi-paso; es un modelo puramente motor.

## Casos de uso

- Apilamiento automatizado de vasos en entornos de laboratorio: el modelo ejecuta la tarea exacta para la que fue entrenado, sirviendo como base reproducible para experimentos de manipulación.
- Investigación en imitation learning: permite comparar Diffusion Policy frente a otras políticas (ACT, VQ-BeT) dentro del mismo pipeline de LeRobot.
- Prototipado de estaciones robóticas de bajo coste: al ser un modelo de ~267 M de parámetros, puede desplegarse en hardware modesto junto a un robot tipo SO-100.
- Evaluación de robustez ante variaciones de iluminación y posición de objetos: útil para estudiar la generalización de políticas de difusión en tareas de contacto.
- Docencia y formación en robótica basada en aprendizaje: el flujo `lerobot-train` / `lerobot-record` documentado facilita reproducir el entrenamiento desde cero.
- Base para fine-tuning en tareas relacionadas de manipulación: el checkpoint puede servir de inicialización para tareas de ensamblaje o colocación con contacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~267 M de parámetros en precisión completa (fp32) el peso ronda 1,1 GB, por lo que la huella de memoria es moderada, pero no se confirma el consumo real durante la inferencia de difusión.
- GPU recomendadas: no disponible; la documentación de LeRobot emplea `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: probable por el tamaño del checkpoint, pero no confirmada en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoyoWu/diffusion_cup_v2 | 266.802.560 | no disponible | Apilamiento de vasos (Diffusion Policy) | apache-2.0 | Hugging Face, 0 descargas |
| ACT (Action Chunking Transformer, integrado en LeRobot) | no disponible | no disponible | Imitación visuomotora general | no disponible | LeRobot |
| VQ-BeT (integrado en LeRobot) | no disponible | no disponible | Imitación visuomotora general | no disponible | LeRobot |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (apilamiento de vasos); no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- Sin descargas ni likes en el momento de la consulta: no hay validación comunitaria de su rendimiento real.
- No se documentan sesgos, pero al entrenarse con un dataset concreto hereda las condiciones de ese dataset (posiciones, iluminación, tipo de robot).
- Riesgo de fallo en producción ante cambios de entorno no representados en las demostraciones.
- La licencia apache-2.0 permite uso comercial, pero la idoneidad para producción depende de la validación en el robot y entorno concretos.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- La model card incluye un ejemplo de entrenamiento con `--policy.type=act`, que no coincide con la política de difusión del checkpoint; conviene verificar la configuración antes de reutilizar los comandos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoyoWu/diffusion_cup_v2
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/YoyoWu/cup_stacking_v2
