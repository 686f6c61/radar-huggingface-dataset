# tushgaurav/cube-stacking-policy

## Resumen

`tushgaurav/cube-stacking-policy` es una política de robótica basada en ACT (Action Chunking with Transformers) publicada en Hugging Face por el usuario tushgaurav y entrenada con la librería LeRobot. Su propósito es ejecutar una tarea concreta de manipulación: apilar un cubo negro sobre un cubo de color, a partir de observaciones visuales (dos cámaras, `side` y `top`) y del estado articular del robot `so_follower`.

El modelo resuelve el problema de generar comandos de acción continuos en robots manipuladores mediante aprendizaje por imitación a partir de datos de teleoperación. ACT predice fragmentos de acciones (chunks) en lugar de pasos individuales, lo que mejora la estabilidad y la tasa de éxito en tareas de precisión.

Es relevante ahora porque forma parte del ecosistema LeRobot de Hugging Face, que estandariza el entrenamiento y despliegue de políticas robóticas en PyTorch. El modelo tiene 51.668.614 parámetros, ocupa 0,2 GB en el repositorio y se entrenó sobre 100 episodios (43.591 fotogramas a 30 FPS). No dispone de datos de evaluación publicados ni de licencia declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación propia de ACT) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones cortas en lugar de un único paso por inferencia. La política consume `observation.state` (vector de 6 componentes) y dos imágenes RGB de 480×640 desde las cámaras `side` y `top`, y produce un vector de acción de 6 dimensiones. Está entrenada para el robot tipo `so_follower` de LeRobot.

El entrenamiento se realizó sobre el dataset `tushgaurav/cube-stacking`: 100 episodios, 43.591 fotogramas a 30 FPS, con la tarea "Stack the black cube on top of the colored cube". La configuración fue de 50.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000 y LeRobot 0.7.1. No se documentan detalles adicionales sobre datos de entrenamiento (número de tokens, composición del dataset) ni procesos de RLHF o DPO, que no aplican a este tipo de política.

## Capacidades

- Generación de acciones robóticas continuas en 6 dimensiones para tareas de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación (ACT).
- Predicción de chunks de acciones para mayor estabilidad en la ejecución.
- Percepción visual con dos cámaras RGB (`side` y `top`).
- Integración con el pipeline de inferencia de LeRobot (`lerobot-rollout`).
- Tarea especializada: apilar un cubo negro sobre un cubo de color.
- No soporta tool calling, ni agentes, ni capacidades multilingües, ni visión general fuera del dominio robótico.

## Casos de uso

- Automatización de tareas de pick-and-place en laboratorio: el modelo genera acciones continuas a partir de las cámaras `side` y `top` para apilar cubos, lo que sirve como base reproducible para validar políticas de imitación en un robot `so_follower`.
- Investigación en aprendizaje por imitación: permite comparar ACT frente a otros métodos con un dataset y una configuración documentados (100 episodios, 50.000 pasos).
- Benchmark de hardware robótico: al ser una política ligera (51,6 M de parámetros y 0,2 GB), se puede ejecutar en equipos con GPU consumer para medir latencia de inferencia en bucle cerrado.
- Reproducción de experimentos con LeRobot: el modelo y su dataset asociado permiten reproducir el flujo completo de entrenamiento e inferencia con los comandos `lerobot-train` y `lerobot-rollout`.
- Desarrollo de pipelines de evaluación de políticas robóticas: aunque no hay resultados de éxito publicados, el modelo puede servir como punto de partida para crear un protocolo de evaluación propio en tareas de apilamiento.
- Formación y prototipado en robótica: ejemplo didáctico de extremo a extremo (grabación de datos, entrenamiento, despliegue) con dos cámaras y un robot de bajo coste.
- Base para fine-tuning en tareas similares de manipulación: al ser una política pequeña y con pesos en safetensors, se puede adaptar a otras tareas de apilamiento con datasets adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada, pero el tamaño del repositorio (0,2 GB) y los 51,6 M de parámetros indican que debería caber en GPUs consumer del rango de 4-8 GB en precisión completa.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí, por el tamaño reducido del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=tushgaurav/cube-stacking-policy`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tushgaurav/cube-stacking-policy | 51,6 M | no aplica (política robótica) | no disponible | no disponible | Hugging Face (lerobot) |
| Políticas ACT estándar de LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face (lerobot) |
| Otros modelos de imitación robótica | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos detallados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No hay licencia declarada, por lo que el uso comercial no está autorizado explícitamente y requiere consultar con el autor.
- No se han publicado resultados de evaluación, por lo que no se conoce la tasa de éxito real de la política.
- El modelo está entrenado para una única tarea ("Stack the black cube on top of the colored cube") y un único robot (`so_follower`), por lo que no generaliza fuera de ese dominio.
- Depende de dos cámaras en posiciones específicas (`side` y `top`) y de un vector de estado de 6 componentes; variaciones de cámara, iluminación o robot pueden degradar el rendimiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es que la política produzca acciones incorrectas fuera de la distribución de entrenamiento.
- No se documentan sesgos ni limitaciones idiomáticas, ya que no es un modelo de lenguaje.
- Para producción se recomienda validar en robot real con un protocolo de evaluación propio antes de desplegar.

## Enlaces

- [Hugging Face: tushgaurav/cube-stacking-policy](https://huggingface.co/tushgaurav/cube-stacking-policy)
- [Dataset: tushgaurav/cube-stacking](https://huggingface.co/datasets/tushgaurav/cube-stacking)
- [Paper ACT (arXiv:2304.13705)](https://huggingface.co/papers/2304.13705)
- [Repositorio LeRobot](https://github.com/huggingface/lerobot)
- [Guía de ACT en LeRobot](https://huggingface.co/docs/lerobot/main/en/act)
- [Documentación de LeRobot](https://huggingface.co/docs/lerobot/index)
- [Visualizar el dataset](https://huggingface.co/spaces/lerobot/visualize_dataset?path=tushgaurav/cube-stacking)
