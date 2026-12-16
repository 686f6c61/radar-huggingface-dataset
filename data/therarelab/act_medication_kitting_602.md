# therarelab/act_medication_kitting_602

## Resumen

`act_medication_kitting_602` es un checkpoint de política visuomotora basada en ACT (Action Chunking Transformer) entrenado con LeRobot para un brazo robótico SO-101. El modelo ejecuta una tarea concreta de manipulación: mover dos botellas de medicación (una roja a la izquierda y una verde a la derecha) desde estanterías hasta una caja de paciente, en un escenario de colaboración humano-robot.

Lo desarrolla el laboratorio TheRARE Lab y se corresponde con la condición Human-ACT del estudio de usuario presentado en el paper *Human-Robot Collaboration Performance and Failure Taxonomy in Generative Visuomotor Models* (HRI 2027), en el que 32 participantes realizaron la tarea de kitting junto al robot. No es un modelo de lenguaje: es una política de imitación con unos 51,7 millones de parámetros, dos cámaras RGB de 480×640 como entrada y 6 objetivos de posición articular como salida.

Su relevancia es doble: por un lado, sirve como referencia reproducible para investigar fallos en políticas visuomotoras generativas en contextos de interacción humano-robot; por otro, demuestra un flujo completo de entrenamiento e inferencia con LeRobot sobre hardware de bajo coste (SO-101), con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer): backbone ResNet-18 compartido por dos cámaras + transformer de dimensión 512 con chunks de acción de 100 pasos |
| Parametros totales | 51.668.662 (aproximadamente 51,7 M; el encoder VAE de unos 17,3 M solo se usa en entrenamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación con ventana de observación fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT original (arXiv:2304.13705): un backbone ResNet-18 inicializado con ImageNet procesa las imágenes de dos cámaras (`observation.images.overhead` y `observation.images.wrist`, RGB 480×640), cuyas características se combinan con el estado articular (`observation.state`, 6 posiciones) y se pasan por un transformer de dimensión 512 que predice chunks de 100 acciones. La salida son 6 objetivos de posición articular. El encoder VAE (unos 17,3 M de parámetros) participa únicamente durante el entrenamiento.

El entrenamiento se realizó con LeRobot 0.3.4 durante 100.000 pasos, con batch size 8 y semilla 1000, sobre el dataset `therarelab/bottles_red_green`, compuesto por 50 episodios teleoperados con un SO-101 para la instrucción "Grab the left red bottle and the right green bottle". El laboratorio publica además un conjunto mayor de 602 episodios de kitting de medicación sobre brazos SO100 y SO101 (`therarelab/medication_kitting_so100_so101_602`). No se indica en la información disponible si hubo fases de RL, DPO u otros ajustes posteriores al entrenamiento por imitación.

## Capacidades

- Ejecución de una tarea de manipulación concreta: coger una botella roja a la izquierda y una verde a la derecha y depositarlas en una caja de paciente.
- Política visuomotora de imitación con entrada multimodal: dos cámaras RGB (vista cenital y de muñeca) más estado articular de 6 articulaciones.
- Predicción de chunks de acción de 100 pasos, lo que reduce el error de compounding típico de políticas paso a paso.
- Control de un brazo SO-101 mediante objetivos de posición articular.
- Diseñado para escenarios de colaboración humano-robot (HRI) y kitting de medicación.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en taxonomía de fallos de políticas visuomotoras: el checkpoint permite reproducir la condición Human-ACT del estudio HRI 2027 y analizar los modos de fallo del robot durante la tarea de kitting con participantes humanos.
- Evaluación comparativa de políticas de imitación: sirve como línea base ACT entrenada con 50 episodios para comparar frente a otros métodos (diffusion policy, VLA, etc.) en la misma tarea y dataset.
- Automatización de laboratorio de bajo coste: el modelo controla un SO-101 con dos cámaras RGB estándar, adecuado para prototipos de manipulación de objetos pequeños en entornos de farmacia o laboratorio.
- Kitting de medicación asistido: el robot puede trasladar botellas identificadas por color desde estanterías a una caja de paciente mientras un operario supervisa o colabora.
- Docencia y formación en robótica de imitación: el flujo completo (dataset teleoperado, entrenamiento con LeRobot, inferencia con `lerobot-record`) es reproducible y didáctico para cursos de aprendizaje por imitación.
- Banco de pruebas de HRI: permite estudiar la percepción y aceptación de un robot colaborativo en tareas sanitarias simuladas con usuarios reales.
- Integración en pipelines de evaluación de LeRobot: el checkpoint se carga directamente con `--policy.path=therarelab/act_medication_kitting_602` para grabar episodios de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con unos 51,7 M de parámetros en safetensors (repo de 0,2 GB), la inferencia cabe holgadamente en GPUs consumer de gama media.
- GPU recomendadas: no se especifican en la información disponible; por tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna (el dato concreto no está disponible).
- Opciones de despliegue: LeRobot 0.3.4 (entrenamiento e inferencia con `lerobot-record`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.
- Requisitos adicionales: robot SO-101 y dos cámaras nombradas `overhead` y `wrist`, tal como en los datos de entrenamiento.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia contextual, el propio autor cita la arquitectura ACT original (arXiv:2304.13705) y el ecosistema LeRobot, pero no se ofrecen métricas ni especificaciones de alternativas para comparar.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea y un único entorno ("Grab the left red bottle and the right green bottle"); no generaliza a otras instrucciones ni configuraciones sin reentrenamiento.
- Depende de que las cámaras se llamen exactamente `overhead` y `wrist` y de la configuración del SO-101; cambios en la disposición de cámaras o del robot degradan el rendimiento.
- El checkpoint se guardó con LeRobot 0.3.4; versiones más recientes pueden requerir migrar la configuración.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de fallos de manipulación (agarres fallidos, colisiones) propios de políticas de imitación entrenadas con solo 50 episodios.
- No se documentan sesgos ni evaluación de robustez ante variaciones de iluminación, posición de botellas o presencia de personas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo solo es funcional para la tarea específica descrita.
- No dispone de capacidades de lenguaje, razonamiento ni tool calling; no debe emplearse fuera de su dominio robótico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/therarelab/act_medication_kitting_602
- Dataset de entrenamiento: https://huggingface.co/datasets/therarelab/bottles_red_green
- Dataset completo de kitting (602 episodios): https://huggingface.co/datasets/therarelab/medication_kitting_so100_so101_602
- Project page: https://robot-learning-failure-analysis.therarelab.com/
- Paper (arXiv): https://arxiv.org/abs/2612.19197
- Paper ACT original: https://arxiv.org/abs/2304.13705
- Código: https://github.com/TheRARELab/robot-learning-failure-analysis
- Failure codebook (Space): https://huggingface.co/spaces/therarelab/hrc-failures
- Colección: https://huggingface.co/collections/therarelab/collaboration-failures-hri-2027-6b171997607c3c0b24aa9fb2
- LeRobot: https://github.com/huggingface/lerobot
