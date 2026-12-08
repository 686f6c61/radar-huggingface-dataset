# wego-mink/bacorde_dualarm_4cube_A_v2_act

## Resumen

`wego-mink/bacorde_dualarm_4cube_A_v2_act` es una política de robótica entrenada mediante aprendizaje por imitación con el método Action Chunking with Transformers (ACT), publicado por el autor wego-mink y distribuido a través de la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador neuronal que traduce observaciones visuales y propioceptivas de un robot de doble brazo en secuencias cortas de acciones motoras, pensado para tareas de manipulación de cubos.

El modelo se ha entrenado sobre el dataset `wego-mink/bacorde_dualarm_4cube_A_v2`, presumiblemente compuesto por demostraciones teleoperadas de un robot de dos brazos manipulando cuatro cubos en el escenario A, versión 2. Con 51.685.006 parámetros (unos 51,7 millones) y un tamaño de repositorio de 0,2 GB, es un modelo compacto que puede ejecutarse en hardware modesto, lo que lo hace adecuado para experimentación en laboratorio y despliegue en robots de bajo coste tipo SO-100.

Su relevancia radica en que ejemplifica el flujo actual de LeRobot: políticas de imitación listas para el Hub, con licencia Apache 2.0, que cualquier investigador puede descargar, evaluar y reentrenar con su propio robot. La ficha se basa únicamente en la información disponible en el repositorio; los detalles de entrenamiento no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.685.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Biblioteca | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | wego-mink/bacorde_dualarm_4cube_A_v2 |
| Tamano del repositorio | 0,2 GB |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política combina un backbone transformer que procesa las observaciones (imágenes de cámaras y estado de las articulaciones) con un decodificador que predice *chunks* de acciones, es decir, bloques de varios pasos de control de una sola vez en lugar de una acción por inferencia. Esta predicción por trozos reduce el error de acumulación típico de las políticas paso a paso y suaviza el comportamiento del robot. El modelo se entrena con aprendizaje supervisado sobre demostraciones teleoperadas, sin refuerzo ni RLHF.

En cuanto a los detalles concretos de este checkpoint (número de tokens de entrenamiento, composición exacta del dataset, número de episodios, resolución de las cámaras, configuración del robot), la model card no los especifica y se marcan como no disponibles. El modelo se ha entrenado y publicado con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica, y el flujo documentado permite reentrenarlo desde cero con `lerobot-train` o evaluarlo con `lerobot-record`.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones articulares para un robot de doble brazo a partir de observaciones visuales y de estado.
- Predicción por chunks de acciones: emite bloques de acciones en cada inferencia, lo que mejora la estabilidad del control.
- Manipulación de objetos: entrenado específicamente para tareas con cuatro cubos en el escenario A (versión 2) del dataset asociado.
- Ejecución en tiempo real sobre robots compatibles con LeRobot (por ejemplo, configuraciones `so100_follower` en los ejemplos de la documentación).
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y registro de episodios mediante CLI.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No se documentan capacidades de visión general más allá del uso de imágenes como entrada de la política.

## Casos de uso

- Manipulación de cubos en laboratorio: el modelo ejecuta la tarea de apilar o mover cuatro cubos con un robot de doble brazo, replicando las demostraciones del dataset; es su caso de uso directo y principal.
- Investigación en aprendizaje por imitación: sirve como línea base reproducible para comparar variantes de ACT, cambios en el dataset o configuraciones de cámara.
- Reentrenamiento con datos propios: partiendo de este checkpoint o del mismo pipeline, un equipo puede grabar sus propias demostraciones teleoperadas y ajustar la política a una tarea nueva con `lerobot-train`.
- Evaluación comparativa de políticas: al ser un checkpoint público con licencia permisiva, permite medir tasas de éxito en entornos estandarizados y compararlas con otras políticas de LeRobot.
- Prototipado en robots de bajo coste: sus 51,7 millones de parámetros y 0,2 GB permiten inferencia en GPUs de consumo, lo que facilita montar una celda de robot asequible tipo SO-100 para docencia o demostraciones.
- Automatización de tareas repetitivas de pick-and-place: en entornos controlados, la política puede encadenar la recogida y colocación de piezas con la estabilidad que aporta la predicción por chunks.
- Generación de datos de evaluación: ejecutando el modelo con `lerobot-record` se pueden grabar episodios etiquetados que alimenten análisis posteriores o nuevos ciclos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 millones de parámetros en precisión FP32 los pesos ocupan aproximadamente 0,2 GB, por lo que cualquier GPU con 2 GB o más de VRAM es suficiente.
- GPU recomendadas: cualquier GPU NVIDIA moderna (RTX 3060, RTX 4090, A100, H100); para entrenamiento se recomienda al menos una RTX 3090 o superior, aunque no se documentan requisitos oficiales.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 2 GB de VRAM; incluso es viable en CPU para inferencia, aunque con mayor latencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de inferencia en CUDA o CPU según la configuración `--policy.device`. No se documenta soporte para vLLM, llama.cpp u Ollama, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wego-mink/bacorde_dualarm_4cube_A_v2_act | 51,7 M | ACT (imitación) | no aplica | apache-2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | variable | ACT (imitación) | no aplica | variable (habitualmente apache-2.0) | Hugging Face |
| Políticas Diffusion Policy en LeRobot | variable | difusión para control | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento de alternativas concretas en la información proporcionada, por lo que la comparación cuantitativa se marca como no disponible. La comparación cualitativa se limita al tipo de método (ACT frente a difusión) y al ecosistema de despliegue (LeRobot en ambos casos).

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una tarea y un robot concretos (doble brazo, cuatro cubos, escenario A v2); su rendimiento fuera de esa configuración no está garantizado.
- Riesgo de sobreajuste al entorno: cambios en iluminación, posición de cámara, fondo o disposición de los objetos pueden degradar la tasa de éxito.
- Sin datos de evaluación publicados: no hay métricas de éxito ni comparaciones que permitan estimar su fiabilidad antes de desplegarlo.
- Sesgos: no se documentan sesgos específicos, pero al derivarse de demostraciones teleoperadas humanas puede heredar sesgos de estilo y trayectoria del operador.
- Alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras cuando la observación se sale de la distribución de entrenamiento.
- Limitaciones de idioma: no aplica; el modelo no procesa texto.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- Para producción: requiere supervisión, paradas de seguridad y validación en el robot real antes de operar sin intervención.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wego-mink/bacorde_dualarm_4cube_A_v2_act
- Dataset de entrenamiento: https://huggingface.co/datasets/wego-mink/bacorde_dualarm_4cube_A_v2
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
