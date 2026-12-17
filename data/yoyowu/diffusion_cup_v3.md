# YoyoWu/diffusion_cup_v3

## Resumen

`YoyoWu/diffusion_cup_v3` es una política de control visuomotor basada en Diffusion Policy, entrenada con la librería LeRobot de Hugging Face para la tarea de apilado de vasos (cup stacking). El modelo trata el control visuomotor como un proceso generativo de difusión, produciendo trayectorias de acción suaves y multi-paso que funcionan especialmente bien en manipulación con contacto rico. Lo publica el usuario YoyoWu y se distribuye en formato safetensors con licencia Apache 2.0.

Con 266.802.560 parámetros de pesos completos y un tamaño de repositorio de 2,1 GB, no es un modelo de lenguaje sino un policy de robótica: su entrada son observaciones visuales y su salida son acciones motoras. Es relevante porque ejemplifica el flujo actual de entrenamiento y despliegue de políticas de imitación en robótica con LeRobot, permitiendo reproducir inferencia sobre un robot SO-100 follower con unos pocos comandos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política generativa de difusión para control visuomotor) |
| Parámetros totales | 266.802.560 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | YoyoWu/cup_stacking_v3 |
| Tamaño del repositorio | 2,1 GB |

## Arquitectura y entrenamiento

El modelo implementa Diffusion Policy, un enfoque que modela el control visuomotor como un proceso de difusión generativo. En lugar de predecir una acción única de forma determinista, la política genera trayectorias de acción multi-paso mediante denoising iterativo, lo que produce movimientos más suaves y robustos en tareas de manipulación con contacto físico intenso, como el apilado de vasos.

El entrenamiento se ha realizado con LeRobot sobre el dataset `YoyoWu/cup_stacking_v3`, siguiendo el flujo de aprendizaje por imitación de la librería. La model card no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). Tampoco se especifica la innovación técnica concreta más allá de la propia formulación de Diffusion Policy referenciada en el paper arXiv:2303.04137.

## Capacidades

- Generación de trayectorias de acción multi-paso para control robótico.
- Manipulación con contacto rico (apilado de vasos) a partir de observaciones visuales.
- Control visuomotor guiado por difusión, con movimientos suaves y coherentes.
- Integración con el ecosistema LeRobot para entrenamiento e inferencia.
- Ejecución de políticas sobre robots SO-100 follower mediante `lerobot-record`.
- Soporte de evaluación episódica con grabación de datasets de evaluación.
- No dispone de capacidades de lenguaje, tool calling, agentes ni multilingüismo.

## Casos de uso

- Apilado de vasos en entorno de laboratorio: el modelo ejecuta la política entrenada sobre un robot SO-100 follower para apilar vasos, aprovechando la generación de trayectorias suaves de Diffusion Policy en tareas de contacto.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar variantes de Diffusion Policy sobre el mismo dataset `cup_stacking_v3`.
- Evaluación de pipelines LeRobot: permite validar el flujo completo de `lerobot-record` con `--policy.path` apuntando a este checkpoint y grabar episodios de evaluación.
- Benchmarking de políticas robóticas: al tener pesos públicos en safetensors y licencia Apache 2.0, se puede usar como baseline en experimentos de manipulación.
- Prototipado de control visuomotor: útil para probar la formulación de difusión en tareas de contacto antes de escalar a tareas más complejas.
- Docencia y formación en robótica: ejemplo práctico de entrenamiento y despliegue de una política de imitación con LeRobot sobre un robot de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 266,8 M de parámetros y pesos en safetensors de 2,1 GB, el checkpoint completo requiere del orden de varios GB de memoria, pero no se especifica la cifra exacta.
- GPU recomendadas: no disponible; el flujo de LeRobot admite `--policy.device=cuda`.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento, `lerobot-record` para inferencia/evaluación sobre robot SO-100 follower).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, otras políticas de imitación del ecosistema LeRobot (por ejemplo, ACT) cubren tareas similares, pero no se aportan datos comparativos de parámetros, contexto ni rendimiento para este modelo concreto.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoyoWu/diffusion_cup_v3 | 266.802.560 | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Alternativas LeRobot (p. ej. ACT) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero la política puede generar trayectorias erróneas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; es un modelo de robótica sin capacidades lingüísticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos de la licencia.
- Caveat para producción: el modelo está entrenado específicamente para la tarea de apilado de vasos sobre el dataset `cup_stacking_v3`; su generalización a otras tareas, robots o entornos no está garantizada.
- La model card incluye un ejemplo de entrenamiento con `--policy.type=act`, que no corresponde a la arquitectura de difusión de este checkpoint; conviene verificar la configuración antes de reentrenar.
- No se documentan requisitos de hardware, latencias ni métricas de éxito, lo que dificulta planificar un despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoyoWu/diffusion_cup_v3
- Dataset: https://huggingface.co/datasets/YoyoWu/cup_stacking_v3
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
