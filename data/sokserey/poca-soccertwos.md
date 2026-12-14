# Sokserey/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente entrenado con aprendizaje por refuerzo profundo (deep reinforcement learning) para el entorno SoccerTwos de Unity ML-Agents. Lo publica el usuario Sokserey en Hugging Face y emplea el algoritmo POCA (Policy Optimization with Clipped Advantage, una variante de PPO orientada a entornos multijugador cooperativo-competitivo). El problema que aborda es el control de agentes en un partido de futbol 2 contra 2 simulado, donde dos equipos de dos jugadores cada uno compiten por marcar goles en un campo reducido.

El modelo no es un modelo de lenguaje: es una politica neuronal entrenada especificamente para ese entorno de simulacion. Se distribuye como pesos de ML-Agents (archivos .nn y .onnx) y se ejecuta dentro del motor Unity o mediante el visor web de Hugging Face. El repositorio ocupa aproximadamente 0,1 GB y no incluye model card tecnica detallada, hiperparametros de entrenamiento ni curvas de recompensa.

Su relevancia es acotada: sirve como ejemplo reproducible de entrenamiento multiagente con ML-Agents y como punto de partida para experimentar con POCA en entornos de cooperacion y competicion mixtas. No debe confundirse con un modelo generativo ni con un sistema de proposito general; su utilidad esta limitada al entorno SoccerTwos y a tareas de investigacion en RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica y valor para ML-Agents (algoritmo POCA, variante de PPO para entornos multijugador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; observaciones por paso del entorno) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo ML-Agents y ONNX) |
| Idiomas soportados | no aplica (agente de control, no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | .nn (ML-Agents) y .onnx |
| Tamano del repositorio | 0,1 GB |
| Entorno | SoccerTwos (Unity ML-Agents) |
| Algoritmo | POCA |
| Libreria | ml-agents |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal de politica y funcion de valor propia del toolkit ML-Agents, entrenada con el algoritmo POCA. POCA es una extension de PPO disenada para entornos con multiples agentes que combinan cooperacion y competicion, como SoccerTwos, donde dos agentes del mismo equipo comparten recompensa y compiten contra el equipo rival. La red procesa observaciones vectoriales del entorno (posiciones, velocidades y estado del balon) y emite acciones discretas de movimiento y patada.

No se dispone de informacion sobre el numero de tokens de entrenamiento (no aplica), la composicion del dataset (el entrenamiento es por interaccion con el simulador), el numero de pasos, los hiperparametros de POCA ni si se aplicaron tecnicas adicionales como recompensas moldeadas o curriculum learning. La model card unicamente indica el algoritmo, el entorno y las instrucciones para reanudar el entrenamiento con `mlagents-learn --resume` y para visualizar el agente en el navegador.

## Capacidades

- Control de agentes en el entorno SoccerTwos: movimiento, orientacion y patada del balon en un partido 2 contra 2.
- Aprendizaje multiagente cooperativo-competitivo: los dos agentes del equipo comparten politica y recompensa.
- Ejecucion en Unity mediante ML-Agents y visualizacion en el navegador a traves del visor de Hugging Face.
- Exportacion a ONNX para inferencia fuera de Unity.
- Reanudacion del entrenamiento desde el checkpoint publicado.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en RL multiagente: usar el checkpoint como linea base para comparar POCA con PPO, MADDPG u otros algoritmos en SoccerTwos.
- Reproduccion de experimentos: reanudar el entrenamiento con `mlagents-learn --resume` para estudiar la evolucion de la recompensa y la estabilidad del aprendizaje.
- Docencia y formacion: demostrar en clase como un agente aprende un juego competitivo 2 contra 2 y como se visualiza en el navegador.
- Evaluacion de robustez: enfrentar el agente a oponentes con distintas politicas para medir su generalizacion dentro del mismo entorno.
- Pruebas de infraestructura de simulacion: validar pipelines de Unity ML-Agents, exportacion ONNX y despliegue en el visor de Hugging Face.
- Punto de partida para fine-tuning: adaptar la politica a variantes del entorno (campos mayores, mas agentes) como base inicial en lugar de entrenar desde cero.
- Demostraciones interactivas: integrar el agente en una demo web o de escritorio con Unity para mostrar comportamiento emergente en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye curvas de recompensa, tasa de victorias, Elo ni comparaciones con otros agentes de SoccerTwos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio ocupa 0,1 GB y la red es de pequeno tamano, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la mayoria de configuraciones).
- GPU recomendadas: no requiere GPU dedicada para inferencia; una GTX 1050 o superior es suficiente. Para reentrenar, se recomienda una RTX 3060 o superior.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en CPU para inferencia puntual.
- Opciones de despliegue: Unity ML-Agents (runtime nativo), ONNX Runtime, visor web de Hugging Face (https://huggingface.co/unity).
- Latencia y throughput: no disponibles; dependen del motor Unity y del hardware, no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poca-SoccerTwos (Sokserey) | SoccerTwos | POCA | no disponible | no disponible | Hugging Face |
| Agentes oficiales de Unity ML-Agents | SoccerTwos | PPO | no disponible | Licencia de Unity ML-Agents | Repositorio oficial de Unity |
| Checkpoints comunitarios de SoccerTwos | SoccerTwos | PPO / POCA | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico del entorno SoccerTwos: no generaliza a otros entornos ni a tareas de lenguaje, vision o codigo.
- Sin model card tecnica: no se documentan hiperparametros, numero de pasos, curvas de recompensa ni tasa de exito, lo que dificulta evaluar su calidad.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de reutilizarlo en produccion.
- Riesgo de sobreajuste al entorno: el agente puede comportarse de forma suboptima frente a oponentes distintos de los vistos durante el entrenamiento.
- Sin garantias de robustez: al no publicarse evaluaciones, no hay evidencia de estabilidad del comportamiento.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni informes de terceros sobre su funcionamiento.
- Fecha de creacion futura (2026-12-14) en los metadatos: conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sokserey/poca-SoccerTwos
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes de Hugging Face: https://huggingface.co/unity
