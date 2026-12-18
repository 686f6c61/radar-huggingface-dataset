# YC58876/smolvla-lift-v1-sim20k-real2k

## Resumen

SmolVLA Lift-v1 (sim20k + real2k) es un modelo de política robótica basado en SmolVLA, desarrollado por el usuario YC58876 y publicado en Hugging Face bajo el pipeline `robotics` de la librería LeRobot. Se trata de un ajuste fino de `lerobot/smolvla_base` orientado a la tarea concreta de levantar un cubo rojo ("lift up the red cube") con un brazo robótico SO-101, un robot de bajo coste de 6 grados de libertad. El modelo parte de una arquitectura visión-lenguaje-acción (VLA) que combina un backbone SmolVLM2 con un decodificador de acciones, y ha sido entrenado en dos fases: 20.000 pasos sobre el dataset de simulación `Hammington/eai_sim_lift_v1_500` y 2.000 pasos adicionales sobre demostraciones reales grabadas con el SO-101.

El modelo cuenta con 450.046.176 parámetros en pesos completos y un repositorio de 1,4 GB que incluye los pesos de la política, los procesadores de preprocesado y postprocesado, el tokenizador y la configuración del backbone VLM. Es relevante como ejemplo de flujo completo de imitación robótica: sim-to-real con ajuste fino posterior sobre datos reales, y como referencia reproducible para quien quiera desplegar una política VLA en un SO-101. El autor advierte explícitamente de que esta versión no ha sido validada en hardware real y que el éxito en simulación fue nulo en las tres semillas de prueba documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA, con backbone SmolVLM2 y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de tarea es en ingles: "lift up the red cube") |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA de LeRobot: un backbone de visión-lenguaje SmolVLM2 (`smolvlm2_backbone`) que procesa las observaciones de imagen y el prompt textual, acoplado a una cabeza de política que predice secuencias de acciones. La política recibe dos cámaras RGB (`observation.images.front` y `observation.images.wrist`), redimensionadas de 640×480 a 320×240 con interpolación por área, y un vector `observation.state` de seis articulaciones normalizadas del brazo derecho (shoulder pan, shoulder lift, elbow flex, wrist flex, wrist roll y gripper). El postprocesador devuelve objetivos absolutos normalizados; el modelo predice 50 pasos y se ejecutan los 10 primeros a 30 Hz, con reinicio de política y procesadores entre episodios.

El entrenamiento se realizó en dos etapas. La primera, de 20.000 pasos sobre `Hammington/eai_sim_lift_v1_500`, usó 450 episodios de entrenamiento y 50 de validación en simulación. La segunda, de 2.000 pasos, se hizo sobre demostraciones reales del SO-101 con partición 40/5/5 de entrenamiento, validación y test, conservando las estadísticas de normalización de la simulación. Los pesos finales en `model.safetensors` corresponden a la política completa tras ambas fases; los archivos `simulation_train_config.json` y `train_config.json` documentan los ajustes de cada etapa. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de 6 grados de libertad para el brazo SO-101 a partir de observaciones visuales y de estado articular.
- Condicionamiento por prompt textual en inglés ("lift up the red cube") para seleccionar la tarea.
- Procesamiento multimodal con dos cámaras RGB simultáneas (vista frontal y vista de muñeca).
- Predicción de trayectorias de 50 pasos con ejecución de los 10 primeros a 30 Hz (control por chunking de acciones).
- Normalización y desnormalización integradas mediante procesadores pre/post de LeRobot.
- Imitación de demostraciones (imitation learning) con ajuste fino sim-to-real.
- No se documenta soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso

- Manipulación robótica de pick-and-place en laboratorio: el modelo puede ejecutar la tarea de levantar un cubo rojo con el SO-101 usando las dos cámaras y el estado articular como entrada, siempre que se validen primero los límites articulares y la calibración real frente a la simulación.
- Investigación en sim-to-real para robótica de bajo coste: sirve como punto de partida reproducible para estudiar cómo el ajuste fino con 2.000 pasos de datos reales reduce el error de predicción de acciones (de 8,06 a 5,74 en unidades articulares normalizadas en las grabaciones de validación).
- Desarrollo de pipelines de imitación con LeRobot: el repositorio incluye configuración, procesadores y tokenizador, lo que permite integrarlo como referencia en flujos de entrenamiento y evaluación con la librería LeRobot y el entorno `revised_sim` del equipo.
- Benchmarking de políticas VLA en tareas de lift: al documentar métricas de error de acción y resultados de éxito en simulación (0 de 3 en layouts del lado lejano), permite comparar variantes de ajuste fino o de normalización.
- Control por chunking de acciones en tiempo real: la predicción de 50 pasos con ejecución de los 10 primeros a 30 Hz es adecuada para bucles de control que requieren reducir la frecuencia de inferencia del VLM.
- Docencia y prototipado de VLA: el tamaño moderado (450 M parámetros, 1,4 GB de repo) facilita el despliegue en entornos de investigación con una sola GPU consumer para experimentos de imitación.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error absoluto medio en 5 grabaciones reales retenidas (20 ventanas de 10 acciones) | 5,74 unidades articulares normalizadas (frente a 8,06 antes del ajuste fino real) |
| Exito en simulacion Lift-v1, layouts del lado lejano (semillas 7100300, 7100301, 7100302) | 0 de 3 |
| Validacion en robot fisico | no realizada (segun el autor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que se trata de un modelo de política robótica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M parámetros en precisión completa (fp32) el peso ronda 1,8 GB, y en fp16/bf16 aproximadamente 0,9 GB, a lo que hay que sumar el backbone SmolVLM2 y las activaciones de las dos cámaras.
- GPU recomendadas: no disponibles en la documentación; por tamaño, una GPU consumer con 8 GB o más debería ser suficiente para inferencia en fp16, aunque no hay cifras publicadas.
- Cabe en GPU consumer: previsiblemente sí por el tamaño del modelo, pero no hay confirmación oficial.
- Opciones de despliegue: LeRobot con `SmolVLAPolicy` (cargando con `local_files_only=True` y `cfg.load_vlm_weights = False`), usando el entorno `revised_sim` del repositorio `Sigma166/EAI_track_1`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles; la ejecución de acciones se especifica a 30 Hz con 10 de cada 50 pasos predichos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YC58876/smolvla-lift-v1-sim20k-real2k | 450.046.176 | no disponible | Lift con SO-101 (VLA) | no disponible | Hugging Face (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Base VLA de LeRobot | no disponible | Hugging Face (modelo base) |
| Otras politicas VLA de LeRobot (p. ej. pi0, ACT) | no disponible en la informacion | no disponible | Manipulacion robotica | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el único punto de referencia claro es `lerobot/smolvla_base`, del que este modelo es un ajuste fino.

## Limitaciones y advertencias

- El autor indica explícitamente que esta versión no ha sido validada en robot físico; las métricas de error de acción no demuestran éxito real en hardware.
- El éxito en simulación fue de 0 de 3 en los layouts del lado lejano (semillas 7100300, 7100301 y 7100302), lo que sugiere poca generalización a configuraciones alejadas de las de entrenamiento.
- Los límites articulares y la calibración de la simulación difieren de los datos reales grabados; es necesario verificar alineación y límites antes de cualquier prueba con hardware.
- La licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido.
- El prompt de tarea está fijado en inglés ("lift up the red cube") y no se documenta soporte multilingüe.
- El modelo está especializado en una única tarea (lift) y un único robot (SO-101); no es un modelo generalista.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni resultados independientes.
- Riesgo de alucinación en el sentido de predicciones de acción fuera de rango: el postprocesador devuelve objetivos normalizados, pero no se documentan mecanismos de seguridad ni saturación de límites articulares.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YC58876/smolvla-lift-v1-sim20k-real2k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de simulacion: https://huggingface.co/datasets/Hammington/eai_sim_lift_v1_500
- Entorno de evaluacion (repositorio del equipo): https://github.com/Sigma166/EAI_track_1/tree/ecefc3f9fee9ab588212b69e71612b8df4c773a2
- SHA-256 de los pesos completos: `933d5e08c3360bd02ad319cd8bf50388fc0662ef6dbf2e96c8496c56ee9b3cd5`
