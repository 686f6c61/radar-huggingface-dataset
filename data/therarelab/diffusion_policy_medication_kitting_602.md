# therarelab/diffusion_policy_medication_kitting_602

## Resumen

Diffusion Policy for medication kitting es un checkpoint de política visomotora basado en Diffusion Policy, desarrollado por The RARE Lab (autor: therarelab) para un brazo robótico SO-101. El modelo aprende, mediante imitación, a trasladar dos frascos de medicación desde unas estanterías hasta una caja de paciente, a partir de demostraciones teleoperadas. No es un modelo de lenguaje: es una política de control robótico que mapea observaciones (estado articular y dos cámaras RGB) a objetivos de posición de las seis articulaciones del brazo.

El modelo se entrenó con 50 episodios teleoperados del dataset therarelab/bottles_red_green con la instrucción "Grab the left red bottle and the right green bottle", usando LeRobot 0.3.4 durante 100.000 pasos con batch size 8 y semilla 1000. Emplea una arquitectura Diffusion Policy con backbone ResNet-18 compartido por las dos cámaras y una U-Net de difusión 512→1024→2048, con horizonte de predicción de 16 acciones y 8 acciones ejecutadas por inferencia. El checkpoint tiene unos 266,6 millones de parámetros y un tamaño de repositorio de 1,1 GB.

Su relevancia es fundamentalmente académica: este checkpoint fue el que ejecutó el robot en la condición "Human-Diffusion" del estudio de usuario presentado en HRI 2027 sobre taxonomía de fallos en modelos visomotores generativos, con 32 participantes realizando la tarea de kitting junto al robot. Por tanto, es un artefacto de investigación reproducible y no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (policy de difusión condicionada por observación) con backbone ResNet-18 compartido y U-Net de ruido 512→1024→2048 |
| Parametros totales | 266.622.824 (~266,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; 2 pasos de observación (observation steps) y horizonte de predicción de 16 acciones |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la formulación de Diffusion Policy: una política que genera trayectorias de acción mediante un proceso de difusión condicionado por las observaciones. La parte de percepción es una ResNet-18 entrenada desde cero que procesa dos cámaras (overhead y wrist, 480×640 RGB) y comparte pesos entre ambas. Las características visuales y el estado articular (6 posiciones) se combinan en una U-Net de difusión con canales 512→1024→2048 que predice secuencias de acciones. La configuración usa 2 pasos de observación, un horizonte de 16 acciones y ejecuta 8 acciones por cada inferencia.

El entrenamiento se realizó con LeRobot 0.3.4 sobre 50 episodios teleoperados de un brazo SO-101, con 100.000 pasos de optimización, batch size 8 y semilla 1000. No se documentan en la información disponible fases de RLHF, DPO ni ajuste por refuerzo; se trata de aprendizaje por imitación puro (behavior cloning con difusión). La innovación técnica principal es el uso de políticas de difusión para modelar distribuciones multimodales de acciones, lo que permite manejar la ambigüedad de trayectorias en tareas de manipulación, junto con la compartición del backbone visual entre cámaras para reducir parámetros.

## Capacidades

- Control robótico de manipulación: mueve dos frascos de medicación desde estanterías a una caja de paciente con un brazo SO-101 de 6 grados de libertad.
- Aprendizaje por imitación: reproduce la tarea a partir de demostraciones teleoperadas, sin programación explícita de trayectorias.
- Percepción multimodal: integra dos vistas RGB (overhead y wrist) con el estado articular para generar acciones.
- Generación de secuencias de acción: predice 16 acciones y ejecuta 8 por inferencia, lo que aporta suavidad y consistencia temporal.
- Colaboración humano-robot: diseñado y validado en un estudio de usuario HRI donde el robot opera junto a personas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento. Es exclusivamente una política de control.

## Casos de uso

- Investigación en taxonomía de fallos: reproducir la condición Human-Diffusion del estudio HRI 2027 para analizar modos de fallo de políticas visomotoras generativas en tareas colaborativas.
- Kitting farmacéutico en laboratorio: automatizar la selección y traslado de frascos de medicación en un entorno controlado con estanterías y caja de paciente, usando el brazo SO-101 y las cámaras overhead y wrist.
- Benchmark de políticas de imitación: servir como referencia de Diffusion Policy entrenada con 50 episodios para comparar con otras políticas (ACT, VQ-BeT, etc.) en la misma tarea y dataset.
- Estudio de interacción humano-robot: emplear el checkpoint en experimentos donde personas trabajan junto al robot en tareas de recogida, midiendo rendimiento y fallos.
- Reproducibilidad académica: replicar los resultados del paper de HRI 2027 con el comando lerobot-record documentado y el dataset público bottles_red_green.
- Docencia en robótica de imitación: ilustrar un pipeline completo de LeRobot (grabación, entrenamiento, evaluación) con un caso real de manipulación de objetos.
- Pruebas de despliegue en SO-101: validar la integración de políticas de difusión en hardware de bajo coste y cámaras estándar antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de éxito, tasas de fallo ni comparaciones numéricas con otras políticas; solo referencia el estudio de usuario de HRI 2027, cuyos resultados no se detallan en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1-2 GB en precisión de entrenamiento para los 266,6 M de parámetros, más el coste de las activaciones de la U-Net y la ResNet-18; no hay cifras oficiales publicadas.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia; para entrenamiento o evaluación intensiva se recomiendan RTX 3090/4090, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1660, RTX 2060, RTX 3060 y superiores; no confirmado por el autor.
- Opciones de despliegue: LeRobot 0.3.4 (lerobot-record con --policy.path), con posible necesidad de migrar la configuración en versiones más recientes; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles; dependen del hardware y del bucle de control del SO-101. La política ejecuta 8 acciones por inferencia, lo que reduce la frecuencia de cómputo de difusión necesaria.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diffusion_policy_medication_kitting_602 (este) | Diffusion Policy, SO-101, kitting | ~266,6 M | 2 obs., horizonte 16, 8 acciones/inferencia | Apache 2.0 | Hugging Face, LeRobot |
| Otras políticas LeRobot del mismo laboratorio (p. ej. sobre el dataset medication_kitting_so100_so101_602) | Políticas de imitación (ACT, Diffusion, etc.) | no disponible | no disponible | no disponible | Hugging Face |
| Diffusion Policy original (Chi et al., 2023) | Política de difusión genérica | según implementación | configurable | MIT (implementación de referencia) | Repositorio público |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a tipo de modelo, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una política específica para una tarea y un robot concretos (SO-101, dos frascos rojo y verde, estanterías y caja de paciente); no generaliza a otras tareas, objetos o brazos sin reentrenamiento.
- Requiere que las cámaras se llamen exactamente overhead y wrist, como en los datos de entrenamiento; un cambio de nombres o de montaje invalida la política.
- Entrenada con solo 50 episodios teleoperados, lo que limita la robustez frente a variaciones de iluminación, posiciones de objetos o distracciones.
- El checkpoint se guardó con LeRobot 0.3.4; versiones más recientes pueden necesitar migración de la configuración.
- Riesgo de fallos en manipulación (agarres fallidos, colisiones, omisiones de objetos) documentado en el propio estudio de taxonomía de fallos del laboratorio; no es un sistema con garantías de seguridad para entornos clínicos reales.
- No apta para uso clínico ni para manipulación real de medicación sin supervisión y validación adicionales; el contexto es de investigación.
- No tiene capacidades lingüísticas, de razonamiento ni de tool calling; no debe evaluarse con benchmarks de texto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el despliegue y la seguridad recae en el usuario.
- No se documentan sesgos de género, raza o idioma porque el modelo no procesa lenguaje ni personas; los sesgos relevantes serían de distribución visual y de configuración física del entorno de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/therarelab/diffusion_policy_medication_kitting_602
- Dataset de entrenamiento: https://huggingface.co/datasets/therarelab/bottles_red_green
- Dataset completo de kitting (602 episodios, SO100 y SO101): https://huggingface.co/datasets/therarelab/medication_kitting_so100_so101_602
- Página del proyecto: https://robot-learning-failure-analysis.therarelab.com/
- Paper (HRI 2027): https://robot-learning-failure-analysis.therarelab.com/paper.pdf
- Código: https://github.com/TheRARELab/robot-learning-failure-analysis
- Codebook de fallos: https://huggingface.co/spaces/therarelab/hrc-failures
- Colección de la taxonomía de fallos: https://huggingface.co/collections/therarelab/hr-failure-taxonomy-in-visuomotor-models-hri-2027-6b171997607c3c0b24aa9fb2
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- LeRobot: https://github.com/huggingface/lerobot
