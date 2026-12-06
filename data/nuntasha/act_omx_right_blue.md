# nuntasha/act_omx_right_blue

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo `act_omx_right_blue` es una política concreta entrenada con LeRobot sobre el dataset `nuntasha/omx_right_blue`, presumiblemente correspondiente a una tarea de manipulación con un brazo robótico (el sufijo "right" sugiere un efector derecho y "blue" un objeto o color objetivo).

El autor es el usuario de Hugging Face `nuntasha` y el modelo se distribuye bajo licencia Apache 2.0. Con 51.668.614 parámetros y un tamaño de repositorio de 0,4 GB, es una política compacta orientada a inferencia en tiempo real sobre hardware modesto. No es un modelo de lenguaje: no procesa texto ni genera lenguaje natural, sino que mapea observaciones visuales y de estado del robot a comandos de actuación.

Su relevancia radica en que ejemplifica el flujo actual de entrenamiento y despliegue de políticas robóticas con LeRobot, la librería de Hugging Face para aprendizaje por imitación. Al estar publicada en el Hub con el formato y las etiquetas estándar de LeRobot, puede cargarse directamente con `lerobot-record` y evaluarse sobre un robot SO-100 seguidor, lo que la hace útil como referencia reproducible para investigadores y desarrolladores que trabajan en manipulación robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador visual (típicamente una CNN o un backbone tipo ResNet) que procesa las imágenes de las cámaras del robot, un codificador de estado que incorpora la propriocepción (posiciones articulares, pinza) y un decodificador transformer que genera un chunk de acciones futuras en lugar de una sola acción. Esta predicción por chunks reduce el horizonte efectivo de decisión y mitiga el error compounding típico de las políticas paso a paso. El modelo emplea además una técnica de temporal ensembling durante la inferencia para suavizar las predicciones entre chunks solapados.

El entrenamiento se realiza por imitación supervisada sobre el dataset `nuntasha/omx_right_blue`, compuesto por demostraciones teleoperadas. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens (no aplica) ni si se aplicaron técnicas de RLHF o DPO (no aplica en este paradigma). La model card únicamente documenta el flujo de entrenamiento con `lerobot-train` usando `--policy.type=act`, sin detallar hiperparámetros, aumentos de datos ni configuración de cámaras.

## Capacidades

- Generación de comandos de actuación para robots manipuladores a partir de observaciones visuales y de estado.
- Predicción de chunks de acciones, lo que permite movimientos más suaves y coherentes que las políticas de un solo paso.
- Aprendizaje por imitación a partir de demostraciones teleoperadas, sin necesidad de recompensas ni entorno simulado.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train`, evaluación con `lerobot-record` y carga desde el Hub.
- Despliegue sobre robots de bajo coste tipo SO-100 (el ejemplo de la model card usa `so100_follower`).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües, visión general, audio ni modo de razonamiento explícito. Es una política específica de una tarea.

## Casos de uso

- Manipulación robótica de laboratorio: la política puede ejecutar la tarea concreta para la que fue entrenada (recogida o colocación de un objeto azul con el efector derecho) sobre un brazo SO-100, sirviendo como base reproducible para experimentos de aprendizaje por imitación.
- Evaluación comparativa de métodos de imitación: al estar publicada con el formato estándar de LeRobot, puede usarse como referencia para comparar ACT frente a otros métodos (Diffusion Policy, VQ-BeT) en el mismo dataset y robot.
- Prototipado rápido de pipelines de robótica: un desarrollador puede clonar el flujo `lerobot-train` / `lerobot-record` y sustituir el dataset para adaptar la política a una nueva tarea en horas, no semanas.
- Docencia y formación: el modelo y su dataset asociado permiten ilustrar el ciclo completo de teleoperación, entrenamiento y despliegue en un curso de robótica o aprendizaje automático.
- Investigación en generalización visual: al tratarse de una política entrenada sobre un objeto y color concretos, es útil para estudiar la sensibilidad a cambios de iluminación, fondo o posición del objeto.
- Despliegue en entornos de bajo presupuesto: con 51,7 M de parámetros y 0,4 GB de pesos, la inferencia cabe en GPUs de consumo e incluso en CPU para evaluaciones no críticas, lo que facilita réplicas en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, curvas de aprendizaje ni comparaciones numéricas con otras políticas sobre el dataset `nuntasha/omx_right_blue`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precisión completa (51,7 M de parámetros en fp32 ocupan aproximadamente 207 MB, más activaciones y buffers de imagen). Cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, pero válidas para entrenamiento y evaluación por lotes.
- Cabe en GPU de consumo: sí, en todas las GPU NVIDIA de consumo recientes e incluso en iGPU con suficiente memoria compartida para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de PyTorch y CUDA; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp (no aplica).
- Latencia y throughput: no disponibles en la información proporcionada; dependerán de la frecuencia de control del robot y del hardware, pero el tamaño del modelo sugiere inferencia en tiempo real en GPU modesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_omx_right_blue (este) | 51,7 M | no aplica | no disponible | Apache 2.0 | Hugging Face Hub |
| Diffusion Policy (referencia metodológica) | variable, típicamente decenas de millones | no aplica | no disponible en esta ficha | MIT (implementación original) | Repositorios públicos |
| VQ-BeT (referencia metodológica) | variable | no aplica | no disponible en esta ficha | MIT (implementación original) | Repositorios públicos |

No se dispone de datos numéricos comparativos entre estas políticas sobre el mismo dataset, por lo que la comparación se limita a categoría, licencia y disponibilidad. Cualquier afirmación de superioridad de ACT frente a Diffusion Policy o VQ-BeT requeriría una evaluación empírica que no está publicada en la información disponible.

## Limitaciones y advertencias

- Política específica de tarea: entrenada únicamente sobre `nuntasha/omx_right_blue`; no generaliza a otras tareas, objetos, colores o configuraciones de robot sin reentrenamiento.
- Riesgo de sobreajuste al entorno de demostración: cambios en iluminación, fondo de la escena, posición inicial del objeto o calibración del robot pueden degradar el rendimiento de forma significativa.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas que permitan estimar su fiabilidad en producción.
- Sesgos: al derivarse de demostraciones teleoperadas de un operador concreto, la política puede heredar sesgos de estilo de manipulación y no cubrir variaciones no presentes en el dataset.
- Alucinación en sentido estricto no aplica (no genera texto), pero sí puede producir acciones erróneas o inseguras ante observaciones fuera de distribución.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el usuario debe verificar las licencias del dataset y de las dependencias de LeRobot.
- Caveat para producción: requiere un robot compatible y calibrado, y supervisión humana durante las primeras ejecuciones; no debe desplegarse en entornos donde un fallo de manipulación implique riesgo físico sin medidas de seguridad adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nuntasha/act_omx_right_blue
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset asociado: https://huggingface.co/datasets/nuntasha/omx_right_blue
