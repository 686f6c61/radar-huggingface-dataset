# rainbowrobotics/act_measure_tape_20k

## Resumen

`rainbowrobotics/act_measure_tape_20k` es una política de imitación basada en Action Chunking Transformer (ACT) entrenada para una tarea concreta de manipulación bimanual sobre el robot humanoide Rainbow Robotics RB-Y1: coger un metro de cinta amarillo con la mano izquierda, sujetar el extremo plateado con la derecha y desplegarlo. El modelo se publica en la librería LeRobot con formato safetensors y 51,6 millones de parámetros entrenables, con un backbone de visión ResNet-18.

Su relevancia es acotada y práctica: se trata de un artefacto de taller educativo que documenta de forma reproducible el ciclo completo de teleoperación, recogida de datos, entrenamiento de política y despliegue en robot real. No es un modelo de lenguaje ni un modelo generalista, sino una política visuomotora específica de tarea, entrenada con 21 episodios y 20.616 fotogramas grabados a 30 Hz.

El modelo predice fragmentos de acción (action chunks) de 100 pasos, lo que corresponde a un horizonte de 3,33 segundos a 30 Hz, y se ejecuta mediante un servidor de inferencia remoto con ejecución por chunks sobre el RB-Y1 en modo de posición articular con impedancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) con backbone de vision ResNet-18 |
| Parametros totales | 51.689.104 (51,6 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo consume observaciones de camara y estado del robot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que combina un codificador visual (en este caso ResNet-18) con un transformer encoder-decoder que predice una secuencia de acciones futuras en lugar de una única acción por paso. La innovación central de ACT, descrita en el paper arXiv:2304.13705, es el agrupamiento de acciones (action chunking) junto con una pérdida auxiliar de divergencia KL sobre una variable latente de estilo, que ayuda a modelar la variabilidad entre demostraciones humanas.

El entrenamiento se realizó con 20.000 pasos, tamaño de lote 56 y tasa de aprendizaje 1e-5, sobre una NVIDIA RTX PRO 6000 Blackwell, con una duración aproximada de 2 horas y LeRobot 0.7.0. El conjunto de datos, `rainbowrobotics/measure_tape_20261216_155035`, contiene 21 episodios y 20.616 fotogramas grabados a 30 Hz (unos 11,5 minutos) mediante teleoperación con brazos líder sobre el robot físico. No se documenta el uso de RLHF, DPO ni entrenamiento por refuerzo: es imitación supervisada pura.

Las métricas finales de entrenamiento son pérdida total 0,126, pérdida L1 de acción 0,066 y pérdida de divergencia KL 0,006. La propia model card advierte de que estas cifras son pérdidas de entrenamiento y no tasas de éxito en el mundo real.

## Capacidades

- Manipulación bimanual específica de tarea: recoger un metro de cinta amarillo con la mano izquierda, agarrar el extremo plateado con la derecha y extraer la cinta.
- Predicción de secuencias de acción (action chunks) de 100 pasos, equivalentes a 3,33 segundos a 30 Hz.
- Política visuomotora: consume observaciones de cámara procesadas por ResNet-18 junto con el estado del robot.
- Control en modo de posición articular con impedancia a 30 Hz sobre el RB-Y1.
- Ejecución mediante servidor de política remoto con ejecución por chunks.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Despliegue de referencia en el RB-Y1: el modelo sirve como política lista para ejecutar la tarea del metro de cinta en el robot físico, siempre que la configuración de articulaciones, la colocación de cámaras, la semántica de acciones y la postura inicial coincidan con las del entrenamiento.
- Talleres de aprendizaje robótico: reproduce de extremo a extremo el flujo de teleoperación con brazos líder, recogida de datos, entrenamiento con LeRobot y despliegue real, lo que lo convierte en material docente verificable.
- Línea base para comparación de políticas: al publicar configuración, hiperparámetros y pérdidas finales, permite comparar frente a nuevas políticas ACT entrenadas con más episodios o con otras arquitecturas en la misma tarea.
- Estudio de action chunking: el horizonte de 3,33 segundos y el tamaño de chunk de 100 permiten analizar el compromiso entre reactividad y suavidad en tareas de contacto bimanual.
- Validación de infraestructura de inferencia remota: útil para probar servidores de política con ejecución por chunks y medir latencia de extremo a extremo en un bucle de control a 30 Hz.
- Punto de partida para ampliación de datos: sirve como política inicial o como referencia para diseñar una recogida de demostraciones mayor (más de 21 episodios) en la misma tarea antes de reentrenar.
- Evaluación de seguridad en manipulación bimanual: escenario controlado para probar supervisión humana, paradas de emergencia y límites de impedancia antes de pasar a tareas de mayor riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de entrenamiento, que no equivalen a tasas de éxito reales:

| Metrica | Valor | Nota |
|---|---|---|
| Perdida de entrenamiento | 0,126 | Perdida total, no tasa de exito |
| Perdida L1 de accion | 0,066 | Perdida de entrenamiento |
| Divergencia KL | 0,006 | Perdida auxiliar de estilo |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y backbone ResNet-18, el peso en precisión completa ocupa del orden de 0,2 GB, coherente con el tamaño del repositorio (0,2 GB).
- GPU de entrenamiento documentada: NVIDIA RTX PRO 6000 Blackwell, con unas 2 horas para 20.000 pasos y lote 56.
- GPU recomendadas para inferencia: no disponible; por tamaño del modelo, cualquier GPU con unos pocos GB de VRAM libre debería ser suficiente, aunque la model card no especifica requisitos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,2 GB), pero no se documenta una lista de GPU verificadas.
- Opciones de despliegue: LeRobot 0.7.0 con servidor de política remoto y ejecución por chunks; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; el bucle de control opera a 30 Hz y el horizonte de ejecución es de 3,33 segundos por chunk.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Los datos disponibles solo permiten caracterizar este modelo:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rainbowrobotics/act_measure_tape_20k | 51,6 M | no aplica | solo perdidas de entrenamiento | no disponible | Hugging Face (LeRobot) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de tarea: solo ejecuta la secuencia de coger el metro de cinta y desplegarlo; no generaliza a otras tareas ni objetos.
- Dependencia estricta de la configuración: la configuración del robot, la colocación de cámaras, la semántica de acciones y la postura inicial deben coincidir con las del entrenamiento.
- Datos de entrenamiento muy reducidos: 21 episodios y unos 11,5 minutos de demostraciones, lo que limita la robustez frente a variaciones de posición, iluminación o fricción.
- Sin tasas de éxito publicadas: las métricas reportadas son pérdidas de entrenamiento; no hay evaluación en mundo real documentada.
- Licencia no disponible: no se especifican términos de uso comercial, por lo que no debe asumirse su viabilidad en producción sin consultar al autor.
- Uso previsto de investigación y educación: la model card lo declara explícitamente y exige supervisión de seguridad adecuada en la ejecución real.
- Riesgo de fallo en contacto bimanual: la tarea implica coordinación entre ambas manos y contacto físico; errores de la política pueden provocar colisiones o daños.
- Sin soporte lingüístico ni multilingüe: no es un modelo de texto y no debe evaluarse con benchmarks de lenguaje.
- Sin información sobre sesgos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rainbowrobotics/act_measure_tape_20k
- Dataset de entrenamiento: https://huggingface.co/datasets/rainbowrobotics/measure_tape_20261216_155035
- Repositorio RB-Y1 LeRobot: https://github.com/RainbowRobotics/rby1-lerobot
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Paper de ACT: https://arxiv.org/abs/2304.13705
