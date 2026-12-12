# RulOfficial/poca-SoccerTwos

## Resumen

poca-SoccerTwos es una política neuronal entrenada con el algoritmo MA-POCA (Multi-Agent POsthumous Credit Assignment) mediante self-play en el entorno SoccerTwos 2v2 de Unity ML-Agents. Lo publica el usuario RulOfficial en Hugging Face como artefacto de un curso de aprendizaje por refuerzo, no como modelo de lenguaje: se trata de una red neuronal exportada a ONNX que controla agentes que juegan al fútbol en un entorno simulado.

El modelo se entrenó durante 1.000.000 de pasos de entorno en aproximadamente 32 minutos (1.945 segundos), con una recompensa media de grupo final de -0,273 y un ELO de 1.193,864. Estas cifras son métricas de entrenamiento, no de una evaluación independiente en partidos, y el propio autor advierte que no reclama ningún resultado de torneo.

Su relevancia es limitada y acotada al ámbito educativo: sirve como ejemplo reproducible de un pipeline completo de ML-Agents (entrenamiento multiagente con self-play, exportación a ONNX y publicación en el Hub). No es un modelo de propósito general, no procesa lenguaje natural y su licencia no está declarada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para ML-Agents (MA-POCA), exportada a ONNX |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SoccerTwos.onnx`), con `configuration.yaml` de entrenamiento |

## Arquitectura y entrenamiento

La política se entrena con MA-POCA, un algoritmo de aprendizaje por refuerzo multiagente de Unity ML-Agents que asigna crédito a nivel de grupo (recompensa de equipo) además de la individual, lo que permite aprender comportamientos cooperativos en entornos con varios agentes. El entrenamiento combina self-play: los agentes aprenden enfrentándose a versiones de sí mismos, lo que produce una curva de dificultad adaptativa.

La ejecución documentada es `SoccerTwos-MAPOCA-1M`, con 1.000.000 de pasos de entorno y unos 32 minutos de cómputo. El repositorio incluye también la configuración recomendada por el curso de 5 millones de pasos, conservada aparte en el espacio de trabajo del autor. No se detallan hiperparámetros, tamaño de red, número de capas ni composición del buffer de experiencias en la información disponible.

## Capacidades

- Control de agentes en el entorno SoccerTwos 2v2 de Unity ML-Agents (movimiento, orientación y acciones de fútbol definidas por el entorno).
- Comportamiento cooperativo multiagente aprendido mediante MA-POCA y self-play.
- Inferencia exportada a ONNX, ejecutable fuera del entrenador de ML-Agents.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducción de un pipeline de ML-Agents: el repositorio permite cargar la política ONNX y verificar el flujo completo de entrenamiento, exportación e inferencia en SoccerTwos.
- Docencia y tutoriales de aprendizaje por refuerzo multiagente: sirve como ejemplo tangible de MA-POCA y self-play para explicar asignación de crédito en equipos.
- Punto de partida para experimentos propios: el `configuration.yaml` de 1M pasos permite reanudar o escalar el entrenamiento hacia la configuración de 5M pasos.
- Evaluación comparativa de algoritmos: útil para contrastar MA-POCA con PPO u otros algoritmos en el mismo entorno 2v2.
- Pruebas de integración de ONNX Runtime en Unity: valida el despliegue de una política entrenada dentro de un proyecto de Unity con Barracuda o Sentis.
- Benchmark interno de infraestructura de entrenamiento: las métricas de tiempo (1.945 segundos para 1M de pasos) permiten calibrar el rendimiento de una máquina concreta con ML-Agents.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas son de entrenamiento: recompensa media de grupo final de -0,273 y ELO de 1.193,864 tras 1.000.000 de pasos. El autor indica explícitamente que no son una evaluación independiente y que no hay resultados de torneo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,1 GB, por lo que la política es pequeña y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera compatible con ONNX Runtime o Unity Barracuda/Sentis; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no se documenta el consumo exacto.
- Opciones de despliegue: ONNX Runtime, Unity ML-Agents con Barracuda o Sentis; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Pasos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poca-SoccerTwos | SoccerTwos 2v2 | MA-POCA + self-play | 1.000.000 | no disponible | Hugging Face |
| Políticas de referencia de ML-Agents | SoccerTwos 2v2 | PPO / MA-POCA | no disponible | según Unity ML-Agents | Repositorio oficial de Unity |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con otras políticas publicadas en el Hub.

## Limitaciones y advertencias

- Es una política específica del entorno SoccerTwos 2v2; no es transferible a otras tareas sin reentrenamiento.
- Las métricas publicadas son de entrenamiento, no de evaluación independiente; el ELO de 1.193,864 no procede de un torneo.
- El autor indica que la evaluación AI-vs-AI y la clasificación del leaderboard no están disponibles.
- La licencia no está declarada, lo que impide determinar si se permite el uso comercial.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución más allá de lo que implica un agente entrenado con self-play.
- El entrenamiento de 1M de pasos es inferior a la configuración recomendada de 5M, por lo que el rendimiento puede ser subóptimo.
- No se documentan hiperparámetros ni arquitectura de la red, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RulOfficial/poca-SoccerTwos
- Documentación de MA-POCA en Unity ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Training-Methods/
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación de Unity Sentis: https://docs.unity3d.com/Packages/com.unity.sentis@latest
- ONNX Runtime: https://onnxruntime.ai/
