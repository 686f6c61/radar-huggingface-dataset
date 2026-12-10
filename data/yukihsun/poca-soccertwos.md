# YukiHSun/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con la libreria Unity ML-Agents para el entorno SoccerTwos, una tarea de futbol 2 contra 2 en la que dos equipos de agentes compiten por marcar goles. El modelo lo publica el usuario YukiHSun en Hugging Face y emplea el algoritmo POCA (Policy Optimization with Clipped Advantages, una variante de PPO desarrollada por Unity). No se trata de un modelo de lenguaje: es una politica neuronal que mapea observaciones del entorno a acciones de movimiento y patada.

El repositorio es de tipo ml-agents e incluye pesos en formato ONNX y checkpoints de TensorBoard, con un tamano aproximado de 0,1 GB. La model card no documenta la arquitectura exacta de la red, el numero de pasos de entrenamiento ni los hiperparametros utilizados, por lo que la informacion tecnica disponible es muy limitada. El modelo se creo y actualizo en diciembre de 2026 y acumula cero descargas y cero likes en el momento de redactar esta ficha.

Su relevancia es acotada: sirve como ejemplo reproducible de entrenamiento de agentes multiagente cooperativos y competitivos en ML-Agents, y como artefacto jugable en el visor web de Hugging Face para entornos Unity. No debe confundirse con un modelo fundacional ni con un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para ML-Agents (detalles no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de refuerzo, no secuencial de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precision original) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX y checkpoints ML-Agents (.nn / .onnx) |

## Arquitectura y entrenamiento

El agente se entrena con la libreria Unity ML-Agents usando el algoritmo POCA, una implementacion de policy gradient con ventaja recortada que Unity distribuye como uno de sus entrenadores por defecto para tareas de control continuo y discreto. En SoccerTwos cada agente recibe observaciones vectoriales y visuales del campo (posicion de balon, companero y rivales) y emite acciones de movimiento y patada. La red suele combinar una torre convolucional para la camara y capas densas para las observaciones vectoriales, aunque la model card no confirma esta configuracion ni el numero de pasos, el tamano del buffer o la composicion del curriculum.

No se documenta el numero de tokens ni de episodios de entrenamiento, la presencia de recompensas shaping, el uso de self-play o el numero de entornos paralelos. Tampoco se especifica si se aplico alguna fase de ajuste fino o de evaluacion contra heuristicas. Toda esta informacion figura como no disponible.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (movimiento y patada).
- Juego cooperativo y competitivo en equipos de dos agentes.
- Inferencia en el visor web de Hugging Face para entornos Unity oficiales.
- Reanudacion del entrenamiento mediante `mlagents-learn` con el flag `--resume`.
- Exportacion a ONNX para integracion en builds de Unity o en pipelines de inferencia propios.
- No soporta generacion de texto, codigo, vision general, tool calling ni razonamiento multi-paso fuera del entorno de simulacion.

## Casos de uso

- Evaluacion de algoritmos de RL multiagente: el agente sirve como baseline POCA en SoccerTwos para comparar con PPO, SAC u otras variantes en experimentos academicos.
- Demostracion interactiva en el navegador: se puede cargar el archivo ONNX en el visor de Hugging Face y observar al agente jugando sin instalar Unity.
- Punto de partida para ajuste fino: reanudar el entrenamiento con `--resume` permite continuar el aprendizaje con un curriculum distinto o con recompensas modificadas.
- Integracion en builds de Unity: el ONNX se importa como asset Sentis y se ejecuta en tiempo real dentro de un juego o simulador.
- Docencia de ML-Agents: sirve como ejemplo practico de como se publica un agente entrenado en el Hub y como se reanuda su entrenamiento.
- Investigacion en self-play: permite estudiar la estabilidad de POCA frente a oponentes heuristicos o frente a versiones anteriores del propio agente.
- Pruebas de robustez de entornos: util para validar que una simulacion de futbol 2v2 se comporta de forma consistente con una politica preentrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en la mayoria de configuraciones, dado el tamano del repositorio (0,1 GB) y la naturaleza de la politica.
- GPU recomendadas: cualquier GPU con soporte CUDA o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: Unity ML-Agents (runtime Python), Unity Sentis (runtime nativo), ONNX Runtime y el visor web de Hugging Face.
- Latencia y throughput: no disponibles; dependen del numero de agentes y de la frecuencia de decision del entorno.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YukiHSun/poca-SoccerTwos | SoccerTwos | POCA | ONNX | no disponible | Hugging Face |
| Agentes oficiales de Unity en huggingface.co/unity | SoccerTwos y otros | PPO/POCA | ONNX | generalmente permisiva (segun repositorio) | Hugging Face |
| Modelos de la deep-rl-class (Hugging Face) | Varios entornos ML-Agents | PPO | ONNX | segun autor | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no especifica licencia; el uso comercial queda en un limbo legal hasta que el autor la declare.
- No hay informacion sobre sesgos, pero al ser un agente entrenado en un entorno sintetico puede explotar comportamientos degenerados (p. ej., quedarse quieto o patadas repetitivas).
- El agente esta especializado exclusivamente en SoccerTwos; no generaliza a otros entornos ni a tareas de lenguaje.
- No se documentan los hiperparametros ni el numero de pasos, lo que dificulta reproducir el entrenamiento.
- El repositorio tiene cero descargas y cero likes, por lo que no ha sido validado por la comunidad.
- No se garantiza compatibilidad con versiones futuras de ML-Agents o Unity Sentis.
- El rendimiento en el visor web depende de la disponibilidad del entorno oficial de Unity en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiHSun/poca-SoccerTwos
- Documentacion de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio de ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto de la deep-rl-course: https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de la deep-rl-course: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes de Unity en Hugging Face: https://huggingface.co/unity
