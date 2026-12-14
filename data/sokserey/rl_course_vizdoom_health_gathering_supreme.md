# Sokserey/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene una política de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de navegación y recogida de botiquines en un laberinto pseudo-3D. Lo publica el usuario Sokserey como artefacto de un curso de reinforcement learning, y no es un modelo de lenguaje: es un agente entrenado para resolver una tarea concreta de control a partir de observaciones visuales.

El modelo se ha producido con Sample-Factory 2.0, la librería de referencia para entrenamiento distribuido de agentes en entornos de alto rendimiento, y se distribuye con los artefactos necesarios para reanudar el entrenamiento o ejecutar la política en modo inferencia (`enjoy`). Su relevancia es, por tanto, formativa y reproducible: sirve como ejemplo canónico de pipeline de RL con ViZDoom y de integración con el Hugging Face Hub.

No se dispone de información sobre arquitectura de red, número de parámetros, contexto ni idiomas, porque no aplica en el sentido habitual de un modelo generativo. La model card únicamente declara una métrica de recompensa media en el entorno: 12,65 ± 7,49.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL entrenada con APPO sobre Sample-Factory 2.0; red neuronal no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el entorno ViZDoom opera por episodios con observaciones visuales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el agente no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefactos de Sample-Factory; el repo ocupa 0,1 GB) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory que desacopla los workers de recogida de experiencia del learner y permite escalar el entrenamiento en paralelo. La política consume observaciones del entorno `doom_health_gathering_supreme`, un escenario de ViZDoom en el que el agente debe navegar un laberinto, recoger botiquines y sobrevivir el máximo tiempo posible. La model card no detalla la topología de la red (capas convolucionales, tamaño del estado latente, función de valor compartida o separada), ni el número total de pasos de entorno empleados, ni la composición de datos, porque en RL no hay un dataset estático sino experiencia generada por interacción.

El flujo de trabajo documentado es el estándar de Sample-Factory: descarga del checkpoint con `sample_factory.huggingface.load_from_hub`, ejecución con el script `enjoy` correspondiente al entorno y reanudación del entrenamiento con el script `train` usando `--restart_behavior=resume` y un `--train_for_env_steps` suficientemente alto. No se mencionan innovaciones adicionales como decodificación especulativa, atención lineal ni mecanismos híbridos, que no aplican a este tipo de modelo.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: navegación por el laberinto y recogida de botiquines a partir de observaciones visuales.
- Política de acción entrenada con APPO, reutilizable para inferencia con el script `enjoy` de Sample-Factory.
- Reanudación de entrenamiento desde el checkpoint publicado (`--restart_behavior=resume`).
- Integración con el Hugging Face Hub mediante las utilidades de Sample-Factory (`load_from_hub`, `--push_to_hub`).
- Registro de métricas y curvas de entrenamiento en TensorBoard (etiqueta `tensorboard` del repo).
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, capacidades multilingües, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Docencia y cursos de reinforcement learning: el checkpoint sirve como punto de partida reproducible para que los alumnos comparen curvas de entrenamiento y entiendan el ciclo APPO en ViZDoom.
- Reproducción de experimentos: permite verificar la recompensa media declarada (12,65 ± 7,49) ejecutando el script `enjoy` sobre el mismo entorno y la misma versión de Sample-Factory.
- Ajuste fino y continuación de entrenamiento: reanudar desde el checkpoint con `--restart_behavior=resume` para explorar hiperparámetros (learning rate, número de workers, clipping de PPO) sin partir de cero.
- Baseline para comparación de algoritmos: usar esta política APPO como referencia frente a PPO síncrono, IMPALA u otros algoritmos sobre el mismo escenario de ViZDoom.
- Pruebas de infraestructura de entrenamiento distribuido: validar pipelines de Sample-Factory, gestión de checkpoints y registro en TensorBoard antes de escalar a entornos más costosos.
- Demostración de integración con el Hub: ejemplo mínimo de publicación y descarga de artefactos de RL usando las utilidades de Sample-Factory y el formato de model card con `model-index`.
- Evaluación de robustez visual: analizar el comportamiento del agente ante variaciones de textura o iluminación del laberinto, útil en investigación de generalización en RL visual.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,65 +/- 7,49 |

No se han publicado en la información disponible resultados adicionales (por ejemplo, recompensa máxima, longitud media de episodio o comparación con otros algoritmos) ni curvas de aprendizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,1 GB, lo que sugiere un checkpoint pequeño que probablemente quepa en cualquier GPU consumer, pero no se confirma en la model card.
- GPU recomendadas: no disponibles. Para entrenamiento con Sample-Factory se suele usar GPU dedicada (por ejemplo, RTX 3090/4090 o A100), pero el autor no especifica requisitos.
- Compatibilidad con GPU consumer: no confirmada; por el tamaño del repo es plausible, pero no hay dato oficial.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), descarga vía `sample_factory.huggingface.load_from_hub`. No se documentan exportaciones a ONNX, TorchScript ni otros runtimes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sokserey/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | mean_reward 12,65 +/- 7,49 | no disponible | Hugging Face Hub |
| Otros checkpoints de ViZDoom en Sample-Factory | APPO / PPO | distintos escenarios ViZDoom | no disponible | no disponible | Hugging Face Hub / Sample-Factory |
| Baselines de ViZDoom (paper original) | varios | doom_health_gathering_supreme | no disponible en esta ficha | no disponible | publicaciones académicas |

No se dispone de datos comparativos verificables en la información proporcionada; la comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- Es un agente específico para un único entorno (`doom_health_gathering_supreme`); no generaliza a otras tareas ni a otros escenarios de ViZDoom sin reentrenamiento.
- La métrica declarada (12,65 ± 7,49) tiene una desviación estándar muy alta en relación con la media, lo que indica una varianza considerable entre episodios; no debe interpretarse como rendimiento estable.
- El resultado está marcado como no verificado (`verified: false`) por el propio autor.
- No hay información sobre licencia, lo que impide evaluar su uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- No se documentan sesgos, pero al ser un agente entrenado en un entorno sintético, su comportamiento está acotado a las dinámicas de ViZDoom y a la distribución de observaciones vista durante el entrenamiento.
- No aplica el riesgo de alucinación en el sentido de modelos de lenguaje, pero sí el riesgo de sobreajuste al escenario y de colapso de política ante cambios en el entorno.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (14 de diciembre de 2026), lo que sugiere un artefacto de curso sin validación externa.
- No se especifican versiones de dependencias (Sample-Factory, ViZDoom, PyTorch), lo que puede complicar la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Sokserey/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face en Sample-Factory: https://www.samplefactory.dev/10-huggingface/huggingface/
