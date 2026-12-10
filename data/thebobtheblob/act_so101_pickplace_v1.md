# TheBobTheBlob/act_so101_pickplace_v1

## Resumen

`act_so101_pickplace_v1` es una política de imitación para robótica basada en Action Chunking with Transformers (ACT), el método presentado en el paper arXiv 2304.13705. No es un modelo de lenguaje: es un controlador visuomotor entrenado para ejecutar una tarea concreta de manipulación (pick-and-place) sobre el robot SO-101, el brazo de bajo coste del ecosistema LeRobot de Hugging Face. Lo publica el usuario TheBobTheBlob junto con el dataset de demostraciones `so101_pickplace_v1`.

El modelo resuelve el problema de convertir observaciones visuales y el estado de las articulaciones en comandos de actuación, prediciendo trozos de acciones (action chunks) en lugar de pasos individuales. Esa predicción por bloques reduce el error de acumulación y la varianza temporal, lo que en la práctica se traduce en trayectorias más suaves y tasas de éxito superiores a las de políticas paso a paso en tareas de manipulación teleoperada.

Con 51.668.662 parámetros, un repositorio de 0,2 GB y licencia Apache 2.0, es un artefacto ligero y desplegable en GPU de consumo. Su relevancia es la de un ejemplo reproducible de entrenamiento de políticas con LeRobot: sirve como referencia para quien quiera entrenar su propio ACT sobre un SO-101 o adaptar el pipeline a otro robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con action chunking (ACT, arXiv 2304.13705) |
| Parametros totales | 51.668.662 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que recibe observaciones (imágenes de cámara y estado de las articulaciones) y emite secuencias de acciones de longitud fija, los llamados chunks. La innovación central del método es la tokenización de la dimensión temporal de las acciones y el uso de una CVAE (autoencoder variacional condicional) que modela la variabilidad de las demostraciones humanas; en inferencia se usa el prior del CVAE junto con la observación para generar el chunk completo de una sola pasada. Esto amortigua el ruido de las demostraciones teleoperadas y evita el sesgo de las políticas que condicionan cada paso en la acción anterior.

El entrenamiento es de imitación supervisada sobre el dataset `TheBobTheBlob/so101_pickplace_v1`, compuesto por episodios teleoperados del robot SO-101. No se dispone de información sobre el número de episodios, la composición exacta de las cámaras ni el número de tokens o pasos de entrenamiento. Tampoco consta uso de RLHF ni DPO, algo esperable en este tipo de políticas. El modelo se entrenó y publicó con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica.

## Capacidades

- Control visuomotor para manipulación robótica: genera comandos de articulación a partir de imágenes y estado del robot.
- Predicción de action chunks: emite secuencias de acciones de varios pasos por inferencia, lo que suaviza la trayectoria.
- Ejecución de tareas pick-and-place sobre el robot SO-101, presumiblemente recogida y colocación de objetos.
- Integración nativa con LeRobot: entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.
- Despliegue local en GPU mediante el stack de PyTorch de LeRobot.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, visión general ni capacidades multilingües: es una política específica de tarea, no un modelo fundacional.

## Casos de uso

- Automatización de una celda pick-and-place de laboratorio: el modelo ejecuta la secuencia de recogida y colocación sobre un SO-101, útil para prototipar flujos de manipulación sin programar cinemática inversa a mano.
- Base de referencia para entrenar políticas propias: sirve como punto de partida y comparación cuando se entrena un ACT nuevo con el mismo dataset o con uno ampliado, midiendo mejoras en tasa de éxito.
- Docencia y formación en aprendizaje por imitación: permite a estudiantes entrenar, evaluar y desplegar una política completa en hardware de bajo coste con LeRobot.
- Pruebas de integración del stack LeRobot: valida el pipeline `lerobot-train` / `lerobot-record` en un caso real antes de escalar a tareas más complejas.
- Investigación en action chunking: permite reproducir y analizar el efecto del tamaño de chunk y de la CVAE sobre la estabilidad de la política.
- Evaluación de hardware y cámaras: sirve para medir latencia de inferencia y calidad de observación en un SO-101 con GPU de consumo, informando decisiones de despliegue.
- Demostraciones reproducibles: al estar publicados pesos y dataset, facilita comparaciones entre laboratorios con el mismo robot y la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja por el tamaño del modelo (51,7 M de parámetros); cabe holgadamente en GPUs de 4-8 GB, aunque el consumo real depende de las cámaras y del preprocesado de imágenes.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluidas RTX 3060, RTX 4060 y RTX 4090; también es viable en CPU para inferencia a baja frecuencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no consta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponible; dependen del hardware, del número de cámaras y del tamaño de chunk configurado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_pickplace_v1 | 51,7 M | no aplica | Pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | no aplica | Manipulación ALOHA | no disponible | Paper y código de referencia |
| Diffusion Policy | no disponible | no aplica | Manipulación visuomotora | no disponible | Implementaciones públicas |
| Otras políticas LeRobot (p. ej. SmolVLA) | variable | no aplica | Manipulación generalista | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los modelos citados se incluyen por categoría y no por rendimiento medido en la misma tarea.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una tarea y un robot concretos (SO-101, pick-and-place); no generaliza a otros objetos, entornos o morfologías sin reentrenamiento.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas de robustez, por lo que su fiabilidad en producción es desconocida.
- Riesgo de fallo ante cambios de iluminación, posición de cámara u objetos distintos a los del dataset de entrenamiento.
- No es un modelo de lenguaje ni de propósito general: no admite prompts, tool calling ni razonamiento simbólico.
- Sesgos: al derivar de demostraciones teleoperadas humanas, hereda los sesgos de estilo y trayectoria del operador que grabó los datos.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad sobre la seguridad física de la operación robótica.
- Sin información sobre cuantización ni despliegue en hardware embebido; la latencia en tiempo real no está documentada.
- El repositorio es pequeño (0,2 GB) y tiene pocas descargas, lo que sugiere poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheBobTheBlob/act_so101_pickplace_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/TheBobTheBlob/so101_pickplace_v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
