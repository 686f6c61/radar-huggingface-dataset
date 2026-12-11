# rohitkalyan619/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un agente de aprendizaje por refuerzo entrenado con el algoritmo MA-POCA (Multi-Agent POsthumous Credit Assignment) sobre el entorno SoccerTwos de Unity ML-Agents, un escenario de fútbol 2 contra 2 donde cuatro agentes compiten y cooperan simultáneamente. El repositorio `rohitkalyan619/poca-SoccerTwos` es una copia atribuida del modelo original de Vlad Kolomiiets (`Vladprime`), publicada bajo licencia Apache 2.0 sin que el autor de esta copia haya entrenado los pesos.

El modelo se entrenó desde inicialización aleatoria con Unity ML-Agents 1.1.0, 30.000 pasos de entorno configurados y semilla 20261101. Es una ejecución de entrenamiento inicial que el autor original no reclama como convergida. Se distribuye como exportación ONNX genuina de ML-Agents junto con checkpoint de PyTorch y configuración del entrenador, y es compatible con el visor Unity del curso Deep RL de Hugging Face.

Su relevancia es fundamentalmente didáctica: sirve como ejemplo reproducible de entrenamiento multiagente con self-play offline y de exportación a ONNX para su visualización en navegador. No es un modelo de lenguaje ni un sistema de propósito general; su único dominio es el entorno SoccerTwos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política y valor para RL multiagente (ML-Agents, algoritmo MA-POCA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar; sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, checkpoint de PyTorch y configuración del entrenador (config.yaml) |

## Arquitectura y entrenamiento

El modelo emplea MA-POCA, un algoritmo de aprendizaje por refuerzo multiagente con asignación póstuma de crédito, implementado en Unity ML-Agents 1.1.0. El entrenamiento se realizó mediante self-play offline sobre el entorno oficial SoccerTwos del curso Deep RL de Hugging Face, partiendo de inicialización aleatoria y sin pesos preentrenados. La configuración exacta del run está en `config.yaml` y el código de entrenamiento y evaluación en `train-unity.py`.

Los hiperparámetros registrados son 30.000 pasos de entorno configurados y semilla 20261101. La evaluación se realizó en un proceso ONNX separado con semilla 1000000, completando 40 episodios de agente, con recompensa media de -0.1039 y desviación estándar de 0.5858. Los espacios de observación y acción originales del entorno se mantuvieron intactos. El autor original advierte que es una ejecución inicial no convergida y que los episodios de jugador dentro de un mismo partido están correlacionados, lo que limita la interpretación estadística de la media.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (fútbol 2 contra 2).
- Política multiagente entrenada con MA-POCA, con asignación de crédito entre agentes cooperativos y competitivos.
- Exportación ONNX compatible con el visor Unity en navegador del curso Deep RL.
- Inferencia local offline mediante el runtime de ML-Agents o cualquier runtime ONNX compatible.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en lenguaje natural ni planificación simbólica.
- No tiene capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión, audio ni otras modalidades fuera de las observaciones del entorno SoccerTwos.

## Casos de uso

- Reproducción didáctica de entrenamiento multiagente: sirve para estudiar cómo MA-POCA distribuye crédito entre agentes en un entorno cooperativo-competitivo, usando `config.yaml` y `train-unity.py` como referencia reproducible.
- Evaluación de exportaciones ONNX de ML-Agents: permite verificar el pipeline de exportación de una política entrenada a ONNX y su carga en un runtime independiente, con el proceso de evaluación documentado (semilla 1000000, 40 episodios).
- Visualización en navegador: el archivo `.onnx` es compatible con el visor Unity del curso, lo que facilita demostraciones interactivas sin infraestructura adicional.
- Punto de partida para fine-tuning o continuación del entrenamiento: al incluir checkpoint de PyTorch y configuración, se puede reanudar el entrenamiento con más pasos o variar hiperparámetros para intentar la convergencia.
- Comparación de algoritmos de RL multiagente: útil como baseline de MA-POCA frente a PPO u otros algoritmos en el mismo entorno SoccerTwos.
- Docencia y ejercicios de evaluación estadística: la advertencia sobre correlación de episodios dentro de un partido permite trabajar conceptos de independencia de muestras y varianza en evaluaciones de RL.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente para esta copia):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Reinforcement Learning | ML-Agents-SoccerTwos | mean_reward | -0.1039 +/- 0.5858 |

La evaluación corresponde a 40 episodios de agente completados con semilla 1000000 en un proceso ONNX separado. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo es una política de RL de tamaño reducido y cabe holgadamente en cualquier GPU consumer, aunque no se dispone de cifra exacta de parámetros.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, GTX 1650 o superior) es más que suficiente.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer y también en CPU.
- Opciones de despliegue: runtime de ML-Agents, ONNX Runtime, visor Unity del curso Deep RL en navegador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|
| poca-SoccerTwos (esta copia) | SoccerTwos | MA-POCA | Apache 2.0 | Hugging Face |
| Vladprime/poca-SoccerTwos (original) | SoccerTwos | MA-POCA | Apache 2.0 | Hugging Face |
| Otros agentes del curso Deep RL | SoccerTwos u otros entornos | PPO / MA-POCA | según autor | Hugging Face |

No se dispone de datos de rendimiento de modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- El autor de esta copia no entrenó los pesos; son una reutilización atribuida del modelo de Vladprime en la revisión `f3e645bc18798cd19fd266b098f2e1147c651e29`.
- Las estadísticas de recompensa son reportadas por la fuente original y no han sido reproducidas de forma independiente para esta copia.
- Entrenamiento inicial no convergido: 30.000 pasos configurados no garantizan una política competitiva.
- Episodios de jugador correlacionados dentro de un mismo partido, lo que reduce la fiabilidad de la media y la desviación estándar reportadas.
- No se reclama ningún resultado en la clasificación AI-vs-AI del curso; la tabla online no estaba disponible.
- Dominio único: solo funciona en el entorno SoccerTwos con sus espacios de observación y acción originales.
- Sin capacidades de lenguaje, visión general, tool calling ni agentes multi-paso fuera del entorno.
- La aceptación técnica por un servicio de certificación no implica que la reutilización de pesos preentrenados cumpla las expectativas de autoría de la asignatura del curso.
- Licencia Apache 2.0 permite uso comercial, pero el valor práctico fuera del ámbito didáctico es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohitkalyan619/poca-SoccerTwos
- Modelo original: https://huggingface.co/Vladprime/poca-SoccerTwos
- Curso Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course
- Documentación de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
