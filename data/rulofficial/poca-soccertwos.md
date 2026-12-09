# RulOfficial/poca-SoccerTwos

## Resumen

`RulOfficial/poca-SoccerTwos` es un artefacto de aprendizaje por refuerzo multiagente publicado en Hugging Face por el usuario RulOfficial. No se trata de un modelo de lenguaje, sino de una política entrenada con ML-Agents de Unity para el entorno `SoccerTwos`, un escenario de fútbol 2 contra 2 en el que dos equipos de agentes compiten por marcar goles. La política se ha exportado en formato ONNX (`SoccerTwos.onnx`) para poder ejecutarse fuera del entrenamiento, y el repositorio incluye material de TensorBoard de la ejecución de entrenamiento.

El algoritmo empleado es MA-POCA (Multi-Agent POsthumous Credit Assignment), una variante de PPO diseñada por Unity para asignar crédito en entornos cooperativos multiagente con número variable de agentes. La ejecución de entrenamiento se identifica como `SoccerTwos-MAPOCA-1M`, lo que sugiere aproximadamente un millón de pasos de entrenamiento, aunque este dato no se confirma de forma explícita en la model card. El tamaño del repositorio es de 0,1 GB, coherente con una política neuronal pequeña más los registros de TensorBoard.

La relevancia de esta ficha es acotada: se trata de un experimento de refuerzo multiagente, no de un modelo fundacional, y no cuenta con descargas ni interacciones en el momento de la consulta. Resulta útil como ejemplo reproducible de entrenamiento con ML-Agents y como política jugable en el entorno SoccerTwos, pero no ofrece capacidades de generación de texto, código ni razonamiento lingüístico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para RL multiagente (MA-POCA sobre ML-Agents); topología concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de observación por pasos, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SoccerTwos.onnx`); logs de TensorBoard |
| Libreria | ml-agents |
| Entorno | ML-Agents-SoccerTwos |
| Algoritmo | MA-POCA (self-play) |
| Ejecucion de entrenamiento | `SoccerTwos-MAPOCA-1M` |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La política se entrena con MA-POCA, un algoritmo de aprendizaje por refuerzo multiagente basado en PPO que incorpora un mecanismo de asignación de crédito póstuma para agentes que abandonan el episodio antes de su finalización (por ejemplo, agentes eliminados en el entorno). Está pensado para escenarios cooperativos y competitivos con equipos, como es el caso de SoccerTwos, donde dos agentes por bando deben coordinarse para marcar y defender. El entrenamiento se realiza mediante self-play, de modo que la política mejora enfrentándose a versiones de sí misma.

La model card no detalla la arquitectura exacta de la red (número de capas, unidades por capa, tipo de observaciones ni recompensas), ni el número exacto de pasos, la composición de episodios o si hubo fases adicionales de ajuste. El identificador `SoccerTwos-MAPOCA-1M` apunta a una ejecución de aproximadamente un millón de pasos, pero no se confirma en el texto. No se documentan innovaciones técnicas adicionales más allá del propio uso de MA-POCA y de la exportación a ONNX para inferencia.

## Capacidades

- Control de agentes en el entorno `SoccerTwos` de ML-Agents: la política genera acciones motrices y de interacción para los agentes del equipo.
- Juego cooperativo multiagente: coordinación entre dos agentes por equipo mediante asignación de crédito de MA-POCA.
- Self-play competitivo: comportamiento entrenado contra versiones previas de la propia política.
- Inferencia exportada a ONNX: puede ejecutarse fuera del entorno de entrenamiento de Unity ML-Agents.
- Registro de entrenamiento en TensorBoard: permite inspeccionar curvas de recompensa y métricas de la ejecución.
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Reproducción de experimentos de RL multiagente: cargar la política ONNX en el entorno SoccerTwos de ML-Agents para reproducir el comportamiento entrenado y comparar curvas con los logs de TensorBoard incluidos.
- Docencia y divulgación de MA-POCA: usar el artefacto como ejemplo práctico de asignación de crédito en equipos con agentes que pueden ser eliminados durante el episodio.
- Punto de partida para fine-tuning con self-play: reanudar el entrenamiento desde esta política como oponente inicial o como inicialización en variantes del entorno SoccerTwos.
- Evaluación de robustez frente a oponentes: enfrentar la política exportada a políticas heurísticas o a otras ejecuciones de ML-Agents para medir su tasa de victoria.
- Integración en demos interactivas de Unity: desplegar el ONNX dentro de una build de Unity para mostrar comportamiento multiagente en tiempo real.
- Estudio de transferencia de políticas: analizar hasta qué punto una política entrenada en SoccerTwos generaliza a variantes del escenario (número de agentes, tamaño del campo, recompensas).
- Referencia para pipelines de exportación ONNX en ML-Agents: usar el artefacto como plantilla para verificar el flujo de entrenamiento, exportación y despliegue de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,1 GB y una política de ML-Agents de este tipo suele ser de pocos megabytes, pero no se confirma el tamaño exacto del ONNX.
- GPU recomendadas: no disponible; para inferencia de políticas pequeñas de ML-Agents suele bastar CPU, pero no se documenta.
- Compatibilidad con GPU de consumo: probable en cualquier GPU moderna por el reducido tamaño del artefacto, aunque no se aporta confirmación.
- Opciones de despliegue: runtime ONNX (ONNX Runtime, Barracuda de Unity) y el propio entorno ML-Agents; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RulOfficial/poca-SoccerTwos | Política RL multiagente | SoccerTwos | MA-POCA + self-play | no disponible | Hugging Face, 0 descargas |
| Políticas oficiales de ML-Agents (Unity) | Políticas RL de referencia | SoccerTwos y otros | PPO / MA-POCA | según repositorio de Unity | Repositorio de ML-Agents |
| Otras ejecuciones comunitarias de SoccerTwos | Políticas RL multiagente | SoccerTwos | PPO / MA-POCA | variable | Hugging Face (búsqueda por `ML-Agents-SoccerTwos`) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni respuestas; cualquier uso en ese sentido es inadecuado.
- Sesgos: al entrenarse con self-play en un entorno concreto, la política puede explotar estrategias específicas del escenario y no generalizar fuera de él.
- Alucinación: no aplica en el sentido lingüístico, pero la política puede adoptar comportamientos degenerados o no previstos ante observaciones fuera de distribución.
- Contexto e idioma: no aplica; el entorno es visual/físico, no lingüístico.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución del ONNX; conviene contactar con el autor antes de integrarlo en productos.
- Documentación escasa: no se detallan arquitectura, hiperparámetros, número exacto de pasos ni métricas de evaluación, lo que dificulta la reproducibilidad.
- Sin validación externa: cero descargas y cero interacciones en el momento de la consulta; no hay evidencia de que la política haya sido evaluada por terceros.
- Fecha de creación futura en los metadatos (2026-12-09): conviene verificar la integridad y el origen del repositorio antes de confiar en él en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RulOfficial/poca-SoccerTwos
- Documentación de ML-Agents (Unity): https://github.com/Unity-Technologies/ml-agents
- Documentación de MA-POCA: https://github.com/Unity-Technologies/ml-agents/blob/main/docs/Learning-Environment-Design-Agents.md
- Entorno SoccerTwos en ML-Agents: https://github.com/Unity-Technologies/ml-agents/tree/main/Project/Assets/ML-Agents/Examples/Soccer
- ONNX Runtime: https://onnxruntime.ai/
