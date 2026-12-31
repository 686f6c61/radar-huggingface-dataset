# rabbitvn/poca-SoccerTwos

## Resumen

POCA (Policy Optimization with Clipped Advantages) es un agente de aprendizaje por refuerzo entrenado con la librería ML-Agents de Unity para el entorno SoccerTwos, un escenario competitivo 2v2 de fútbol simulado en Unity. El modelo lo publica el usuario rabbitvn en Hugging Face bajo el identificador `rabbitvn/poca-SoccerTwos` y está etiquetado con el pipeline `reinforcement-learning`.

No es un modelo de lenguaje ni un transformer generativo: se trata de una política neuronal entrenada para controlar agentes dentro de un entorno de simulación. Su relevancia es acotada al ámbito de la investigación en RL multiagente y a la experimentación con ML-Agents; no tiene aplicación directa en tareas de NLP, visión o generación de código. La model card publicada es mínima (solo un título), por lo que la mayoría de especificaciones técnicas no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de ML-Agents (red fully-connected entrenada con POCA); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente de RL basado en observaciones del entorno, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de ML-Agents (`.onnx` / `.nn` / `.pt` según exportación); no confirmado en la información disponible |

## Arquitectura y entrenamiento

El agente se ha entrenado con el algoritmo POCA (Policy Optimization with Clipped Advantages), una variante de policy gradient implementada en el paquete `ml-agents` de Unity. El entorno de entrenamiento es SoccerTwos, un escenario de Unity ML-Agents donde dos equipos de dos agentes compiten por marcar goles en un campo reducido, con recompensas por gol y penalizaciones por salir del campo o por colisiones.

No se dispone de información sobre el número de pasos de entrenamiento, la composición de episodios, hiperparámetros (learning rate, clipping, tamaño de red, número de capas) ni sobre si se aplicaron técnicas adicionales como self-play, curricula o recompensas conformadas. La model card no incluye ninguna descripción del proceso de entrenamiento.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (2v2).
- Política de decisión basada en observaciones del entorno simulado.
- Aprendizaje por refuerzo multiagente (entrenamiento competitivo).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes basados en lenguaje ni multi-step reasoning textual.
- No tiene capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Investigación en RL multiagente: usar el agente como política preentrenada de referencia en SoccerTwos para comparar algoritmos (PPO, SAC, MADDPG) frente a POCA en el mismo entorno.
- Evaluación de entornos ML-Agents: cargar el agente en Unity para validar que el pipeline de inferencia (`ml-agents` / `mlagents-envs`) funciona correctamente antes de entrenar políticas propias.
- Baseline en experimentos de self-play: emplear la política como oponente fijo mientras se entrena un agente nuevo, midiendo la tasa de victoria como métrica de progreso.
- Docencia y demostraciones: mostrar en un curso o taller cómo se exporta e integra un agente entrenado con ML-Agents en una build de Unity.
- Estudio de comportamiento emergente: analizar trayectorias y decisiones del agente en SoccerTwos para estudiar coordinación y roles emergentes en equipos de dos agentes.
- Reproducción de experimentos: servir como punto de partida para reproducir resultados de POCA en SoccerTwos y comparar con políticas publicadas por otros autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política de ML-Agents de tamaño reducido (red fully-connected), la inferencia es viable en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte Unity es suficiente, y la inferencia puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: Unity ML-Agents (`mlagents-envs`), exportación a ONNX para Unity Barracuda/Sentis; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| rabbitvn/poca-SoccerTwos | Agente RL (POCA) | SoccerTwos (ML-Agents) | no disponible | Hugging Face |
| Políticas PPO de ML-Agents para SoccerTwos | Agente RL (PPO) | SoccerTwos (ML-Agents) | MIT (código ML-Agents) | Repositorio Unity ML-Agents |
| Políticas self-play de SoccerTwos (Unity) | Agente RL (self-play) | SoccerTwos (ML-Agents) | MIT (código ML-Agents) | Repositorio Unity ML-Agents |

No se dispone de datos comparativos de rendimiento (tasa de victoria, recompensa media) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card es mínima: no documenta hiperparámetros, arquitectura de red, ni resultados de entrenamiento.
- No se especifica la licencia, por lo que el uso comercial queda sin regularizar y debe consultarse con el autor.
- El agente está especializado exclusivamente en SoccerTwos; no generaliza a otros entornos ni tareas.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para generación de texto.
- Riesgo de sobreajuste al entorno de entrenamiento y a la versión concreta de ML-Agents/Unity empleada; la compatibilidad con versiones distintas no está garantizada.
- No hay información sobre sesgos, robustez frente a perturbaciones ni comportamiento en escenarios no vistos.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rabbitvn/poca-SoccerTwos
- Unity ML-Agents (repositorio oficial): https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/
