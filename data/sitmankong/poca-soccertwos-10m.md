# sitmankong/poca-SoccerTwos-10M

## Resumen

MA-POCA SoccerTwos (10M steps) es una política de inferencia entrenada con refuerzo multiagente para el entorno SoccerTwos de Unity ML-Agents, publicado por el usuario sitmankong en Hugging Face. El modelo expone un archivo ONNX (`SoccerTwos.onnx`) que puede cargarse directamente en el ejecutable oficial de SoccerTwos para controlar a los agentes en el partido. Su entrenamiento se realizó como parte de la Unit 7 del curso de Deep RL de Hugging Face, usando Unity ML-Agents 1.1.0 y el algoritmo MA-POCA (Multi-Agent Posthumous Credit Assignment) con self-play.

Se trata de un experimento académico de tamaño reducido: 10 millones de pasos del trainer en una única instancia del ejecutable de Unity sobre una RTX 3080, con semilla 42. El interés práctico es limitado para producción, pero es útil como ejemplo reproducible de entrenamiento self-play multiagente, como referencia para estudiar MA-POCA y como política base para entornos SoccerTwos.

No hay datos publicados de idiomas, licencia ni cuantizaciones, y sus métricas declaradas son diagnósticos de entrenamiento (recompensa y Elo self-play), no evaluaciones independientes frente a oponentes fijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de refuerzo multiagente entrenada con MA-POCA (ML-Agents); estructura interna de la red no disponible |
| Parametros totales | no disponible (el sufijo "10M" hace referencia a pasos de entrenamiento, no a parámetros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entorno de simulación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportado en ONNX sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SoccerTwos.onnx`), más `configuration.yaml`, `config.json` y `training_scalars.csv` |

## Arquitectura y entrenamiento

El modelo emplea MA-POCA (Multi-Agent Posthumous Credit Assignment), el algoritmo de refuerzo multiagente de Unity ML-Agents diseñado para asignar crédito en entornos cooperativos y competitivos con agentes que actúan y desaparecen (por ejemplo, al ser eliminados en SoccerTwos). El entrenamiento se hizo con self-play sobre el entorno oficial SoccerTwos, sin modificar observaciones, acciones ni recompensas del entorno.

Detalles del entrenamiento según la model card: semilla 42, una única instancia del ejecutable de Unity, GPU RTX 3080 con CUDA, presupuesto de 10.000.000 pasos del trainer (checkpoint exportado en 10.000.018). El Elo inicial fue 1200 y el Elo final de self-play 1633,227. Se usó una ventana de oponentes de self-play de 10, intervalo de snapshot de 50.000 pasos y ratio de último oponente de 0,5. El checkpoint de 5 millones de pasos y los ficheros de optimizador/checkpoint de PyTorch no se publicaron; el repositorio contiene solo la política de inferencia final. No se reporta información sobre tamaño de red, capas, tokens de entrenamiento ni técnicas adicionales (RLHF, DPO, decodificación especulativa), que no aplican a este tipo de modelo.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents mediante política ONNX.
- Juego multiagente en equipo con comunicación implícita aprendida por self-play (dos equipos de dos agentes).
- Comportamiento competitivo derivado de crédito post-mortem entre agentes.
- Inferencia local en el ejecutable oficial de SoccerTwos; no requiere servidor externo.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión ni tool calling.
- No dispone de capacidades multilingües; no es un modelo de lenguaje.
- No incluye modo de pensamiento, audio ni otras modalidades.

## Casos de uso

- Reproducción de experimentos de la Unit 7 del curso de Deep RL de Hugging Face: sirve como referencia verificable del flujo de entrenamiento MA-POCA con self-play y de la exportación de políticas a ONNX.
- Estudio de MA-POCA en entornos competitivos: permite analizar cómo evoluciona el Elo self-play y la recompensa de grupo a lo largo de 10 millones de pasos usando `training_scalars.csv`.
- Base para fine-tuning en SoccerTwos: puede actuar como política inicial para continuar el entrenamiento con más pasos o con modificaciones del entorno.
- Pruebas de integración de políticas ONNX en Unity: útil para validar el pipeline de exportación/importación de ML-Agents a ONNX en proyectos propios.
- Benchmark interno de self-play: referencia cuantitativa (Elo 1633,227; recompensa 0,131543) para comparar contra políticas entrenadas con otros hiperparámetros.
- Docencia y demostraciones: ejemplo sencillo de entrenamiento multiagente con self-play, con configuración portable incluida en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las métricas declaradas por el autor en el model-index son diagnósticos de entrenamiento (no verificado, `verified: false`):

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| MA-POCA SoccerTwos 10M | Reinforcement Learning | ML-Agents-SoccerTwos | Final training mean group reward (self-play) | 0,1315428614616394 |
| MA-POCA SoccerTwos 10M | Reinforcement Learning | ML-Agents-SoccerTwos | Final training self-play Elo | 1633,227294921875 |

No se han publicado evaluaciones frente a oponentes fijos ni ratings de leaderboard.

## Requisitos de hardware

- Entrenamiento realizado en una NVIDIA RTX 3080 con CUDA; no se reporta el consumo de VRAM.
- Inferencia: el modelo se ejecuta dentro del ejecutable de Unity SoccerTwos con ONNX Runtime; los requisitos de VRAM no están publicados y son presumiblemente bajos dado el tamaño del entorno, pero no disponibles.
- Cabe en GPUs de consumo: el propio autor entrenó en una RTX 3080; para inferencia se espera que funcione también en CPU, aunque no está documentado.
- Opciones de despliegue: ejecutable oficial de SoccerTwos de Unity ML-Agents 1.1.0 con el archivo ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de modelos comparables con métricas publicadas en la información proporcionada. La única referencia implícita es el propio entorno SoccerTwos y la configuración del curso de Deep RL, sin resultados comparativos públicos en este repositorio.

## Limitaciones y advertencias

- Las métricas declaradas son diagnósticos de entrenamiento self-play, no una evaluación independiente frente a oponentes fijos; el Elo de 1633,227 es relativo al pool de oponentes de entrenamiento.
- El modelo se entrenó específicamente para el entorno SoccerTwos oficial; no generaliza a otros entornos sin reentrenamiento.
- No se publica licencia, lo que impide confirmar términos de uso comercial o redistribución.
- No se publica información sobre la arquitectura interna de la red ni sobre posibles sesgos del comportamiento aprendido.
- El repositorio no incluye el checkpoint completo de PyTorch ni el de 5 millones de pasos, solo la política de inferencia final.
- El número de descargas y likes es 0 en el momento de la consulta; no hay evidencia de uso o validación por la comunidad.
- Al ser un modelo de refuerzo sobre un entorno de simulación, no aplican riesgos de alucinación lingüística, pero sí un comportamiento errático fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitmankong/poca-SoccerTwos-10M
- Curso de Deep RL (Unit 7, hands-on): https://huggingface.co/learn/deep-rl-course/unit7/hands-on
