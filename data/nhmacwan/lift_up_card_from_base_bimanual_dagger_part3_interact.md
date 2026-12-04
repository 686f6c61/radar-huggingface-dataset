# nhmacwan/lift_up_card_from_base_bimanual_dagger_part3_interact

## Resumen

`interact` es una política de robótica entrenada con LeRobot y publicada en Hugging Face por el usuario nhmacwan. No es un modelo de lenguaje: es una política de control visuomotor para un robot bimanual (dos brazos) que ejecuta la tarea de levantar una tarjeta desde una base, entrenada mediante el paradigma DAgger (interactive imitation learning) a partir del conjunto de datos `nhmacwan/lift_up_card_from_base_bimanual_dagger_part3`. El identificador del repositorio incluye el sufijo `_interact`, lo que sugiere que corresponde a la fase de interacción/agregación de datos del proceso DAgger, no a una política final pulida.

El artefacto contiene 90.285.516 parámetros en formato safetensors (aproximadamente 90,3 M), un tamaño de repo de 0,4 GB y licencia Apache 2.0. La model card es una plantilla de LeRobot sin completar: no documenta arquitectura, datos de entrenamiento, benchmarks ni requisitos. La información disponible es, por tanto, mínima y muchos campos de esta ficha deben marcarse como no disponibles.

Es relevante para quienes trabajan en manipulación bimanual con LeRobot y quieren reutilizar o inspeccionar una política ACT entrenada sobre un dataset DAgger concreto, pero no debe tratarse como un modelo listo para producción: no hay métricas publicadas ni validación documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no la declara; el comando de entrenamiento de LeRobot sugiere política tipo ACT, sin confirmar) |
| Parametros totales | 90.285.516 (90,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | nhmacwan/lift_up_card_from_base_bimanual_dagger_part3 |
| Tamano del repo | 0,4 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura. El comando de ejemplo de la model card usa `--policy.type=act`, lo que apunta a una política Action Chunking Transformer (ACT), habitual en LeRobot para manipulación visuomotora; sin embargo, el autor no confirma que ese sea el tipo efectivamente usado. El número de parámetros (90,3 M) es coherente con una política ACT de tamaño medio con encoder visual, pero esto es una inferencia, no un dato documentado.

El entrenamiento se realizó con LeRobot sobre el dataset `lift_up_card_from_base_bimanual_dagger_part3`, que por su nombre corresponde a la tercera partición de un conjunto de datos DAgger para una tarea bimanual de levantar una tarjeta desde una base. DAgger implica recopilación iterativa de datos con intervención humana sobre las trayectorias de la política, pero no se documentan número de episodios, tokens, composición del dataset, ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de política). No hay información sobre innovaciones técnicas.

## Capacidades

- Control visuomotor para una tarea concreta: levantar una tarjeta desde una base con un robot bimanual.
- Ejecución de políticas de imitación entrenadas con LeRobot (inferencia vía `lerobot-record` con `--policy.path`).
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y registro de episodios.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No tiene modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en imitación interactiva: usar la política como punto de partida para inspeccionar cómo una política ACT entrenada con DAgger se comporta en la tarea de levantar una tarjeta, y comparar con políticas entrenadas sin intervención humana.
- Reentrenamiento sobre el mismo dataset: cargar el checkpoint y relanzar `lerobot-train` con `--dataset.repo_id=nhmacwan/lift_up_card_from_base_bimanual_dagger_part3` para reproducir o ajustar el entrenamiento.
- Evaluación en robot real: ejecutar `lerobot-record` con `--robot.type=so100_follower` y `--policy.path` apuntando al checkpoint para medir la tasa de éxito en la tarea, tal como indica la model card.
- Generación de nuevos datos DAgger: usar la política como agente base cuyas trayectorias se corrigen con intervención humana, alimentando la siguiente partición del dataset.
- Baseline para manipulación bimanual: servir como referencia de parámetros (90,3 M) y comportamiento para comparar con otras políticas bimanuales del ecosistema LeRobot.
- Docencia y prototipado en robótica: ejemplo reproducible de pipeline LeRobot completo (dataset, entrenamiento, evaluación) para cursos o laboratorios con robots SO-100/SO-101.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 90,3 M de parámetros en fp32 el peso ronda los 0,36 GB, por lo que en la práctica cabe en cualquier GPU consumer con al menos 4 GB, aunque el consumo real depende del encoder visual y del preprocesado.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060/4060 o superior sería suficiente para inferencia, y una RTX 4090 o A100 para reentrenamiento.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU con 4-8 GB o más.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Model card incompleta: es una plantilla de LeRobot sin completar ("Model type not recognized"), sin detalles de arquitectura, datos ni evaluación.
- Sin benchmarks ni métricas de éxito publicadas: no hay evidencia de que la política funcione correctamente en la tarea.
- Tarea y robot específicos: entrenada para levantar una tarjeta desde una base con un robot bimanual; no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Posible fase intermedia de DAgger: el sufijo `interact` sugiere que puede ser un checkpoint de recogida de datos, no una política final.
- Sin información sobre sesgos: al ser una política de control, los riesgos son de seguridad física (movimientos erróneos) más que de sesgo cognitivo.
- Riesgo de alucinación no aplicable en el sentido de modelos de lenguaje; sí existe riesgo de acciones incorrectas o inseguras en el robot.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes: no hay validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhmacwan/lift_up_card_from_base_bimanual_dagger_part3_interact
- Dataset de entrenamiento: https://huggingface.co/datasets/nhmacwan/lift_up_card_from_base_bimanual_dagger_part3
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
