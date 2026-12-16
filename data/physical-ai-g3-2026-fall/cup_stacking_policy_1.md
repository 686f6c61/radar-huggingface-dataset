# Physical-AI-G3-2026-Fall/cup_stacking_policy_1

## Resumen

`cup_stacking_policy_1` es una política de control visuomotor entrenada con Diffusion Policy y publicada en el Hub de Hugging Face bajo el identificador `Physical-AI-G3-2026-Fall/cup_stacking_policy_1`. El modelo pertenece a la familia de políticas robóticas de LeRobot y está diseñado para la tarea de apilar vasos, tal como indica el dataset de entrenamiento asociado (`Physical-AI-G3-2026-Fall/cup_stacking_1`). No es un modelo de lenguaje: es un modelo de acción que, a partir de observaciones visuales y de estado del robot, genera trayectorias de acción multi-paso.

La arquitectura sigue el enfoque Diffusion Policy (paper arXiv:2303.04137), que trata el control visuomotor como un proceso generativo de difusión. El modelo pesa aproximadamente 266,8 millones de parámetros y ocupa 1,1 GB en el repositorio, lo que refleja un modelo de tamaño medio con pesos en formato safetensors. Su relevancia radica en que ejemplifica el flujo de trabajo actual de LeRobot para entrenar y desplegar políticas de manipulación en robots de bajo coste como el SO-100.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor. La información sobre benchmarks, requisitos de hardware detallados y rendimiento no está publicada en la documentación disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (control visuomotor generativo por difusión) |
| Parametros totales | 266.802.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de acción, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo implementa una Diffusion Policy, un paradigma que formula el control visuomotor como un proceso generativo de difusión. En lugar de predecir una única acción de forma determinista, el modelo genera secuencias de acción multi-paso mediante un proceso de denoising iterativo, lo que produce trayectorias suaves y adecuadas para tareas de manipulación con contacto rico, como apilar vasos. El tamaño de 266,8 millones de parámetros corresponde al componente de red neuronal que parametriza el proceso de difusión condicionado por las observaciones.

El entrenamiento se ha realizado con la librería LeRobot sobre el dataset `Physical-AI-G3-2026-Fall/cup_stacking_1`, que contiene demostraciones de la tarea de apilado de vasos. La model card no detalla el número de episodios, la composición del dataset, el número de pasos de entrenamiento ni si se empleó algún tipo de ajuste fino posterior. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal, que no aplican a este tipo de política.

## Capacidades

- Generación de trayectorias de acción multi-paso para control robótico visuomotor.
- Manipulación con contacto rico, adecuada para tareas de apilado de objetos.
- Condicionamiento por observaciones visuales y de estado del robot (entrada típica de Diffusion Policy en LeRobot).
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) e inferencia/evaluación (`lerobot-record`).
- Compatible con robots de bajo coste como el SO-100 follower, según el ejemplo de la model card.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso textual ni capacidades multilingües.

## Casos de uso

- Apilado de vasos en entorno de laboratorio: el modelo ejecuta la tarea para la que fue entrenado sobre el robot SO-100 follower, usando `lerobot-record` con `--policy.path` apuntando al checkpoint.
- Evaluación de políticas de imitación: sirve como referencia para comparar el rendimiento de Diffusion Policy frente a otras políticas de LeRobot (ACT, etc.) en la misma tarea.
- Reproducción de experimentos docentes: el identificador `Physical-AI-G3-2026-Fall` sugiere un contexto académico; el modelo puede usarse como punto de partida para prácticas de entrenamiento de políticas robóticas.
- Desarrollo de pipelines de manipulación contact-rich: la naturaleza generativa de la difusión produce trayectorias suaves, útil para tareas donde el contacto físico es crítico.
- Base para ajuste fino en tareas relacionadas: al estar en formato safetensors y con licencia Apache 2.0, puede reentrenarse con nuevos datasets de manipulación.
- Integración en demostraciones de robótica de bajo coste: combinado con el SO-100, permite montar una celda de manipulación reproducible con hardware asequible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 266,8 millones de parámetros en safetensors (1,1 GB de repo), la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. El ejemplo de entrenamiento de la model card usa `--policy.device=cuda`, lo que indica soporte para GPU NVIDIA.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia/evaluación; `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la información proporcionada. Como referencia cualitativa, dentro del ecosistema LeRobot existen otras políticas de imitación como ACT, pero no hay datos publicados que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup_stacking_policy_1 | 266,8 M | no aplica | no disponible | Apache 2.0 | Hugging Face Hub |
| ACT (LeRobot) | no disponible | no aplica | no disponible | no disponible | LeRobot |
| Otras Diffusion Policy | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado específicamente para la tarea de apilar vasos del dataset `cup_stacking_1`; no se espera generalización a otras tareas sin reentrenamiento.
- No hay datos publicados sobre sesgos, tasa de éxito ni robustez ante variaciones de iluminación, posición de objetos o condiciones del entorno.
- Al ser una política de difusión, la inferencia implica múltiples pasos de denoising, lo que puede aumentar la latencia frente a políticas deterministas; no se han publicado mediciones.
- La model card no documenta el número de episodios de entrenamiento ni la composición del dataset, lo que dificulta evaluar la cobertura de la tarea.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del dataset y del hardware robótico asociados; conviene verificar las condiciones de uso del dataset.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Physical-AI-G3-2026-Fall/cup_stacking_policy_1
- Dataset asociado: https://huggingface.co/datasets/Physical-AI-G3-2026-Fall/cup_stacking_1
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
