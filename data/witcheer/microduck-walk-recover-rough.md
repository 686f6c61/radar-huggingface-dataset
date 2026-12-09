# witcheer/microduck-walk-recover-rough

## Resumen

`microduck-walk-recover-rough` es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo open source Microduck de Pollen Robotics. La desarrolla el usuario independiente witcheer y se publica bajo licencia Apache-2.0. No es un modelo de lenguaje: es una política perpetua que genera comandos de locomoción a 50 Hz a partir de observaciones propioceptivas del robot, empaquetada como grafo ONNX en un repositorio de 0,0 GB.

El modelo resuelve el problema de la marcha estable en terreno irregular. Parte de la política previa `walk-recover` (entrenada en suelo plano durante 20.000 iteraciones) y añade 3.000 iteraciones adicionales sobre un entorno de simulación con escaleras, pendientes y rejillas de bloques ordenados por dificultad. La observación tiene 61 dimensiones y la acción 14 dimensiones, con un bucle de control de 50 Hz.

Su relevancia es acotada pero concreta: es un ejemplo de entrenamiento de políticas robóticas con un presupuesto de cómputo modesto (unas 3 horas en una sola RTX 5090 con 4.096 entornos paralelos) y de publicación reproducible de artefactos (pesos ONNX, manifiesto de política, parches de código y registros de entrenamiento). No se ha probado en un robot físico y no dispone de resultados de benchmarks estándar de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (arquitectura de red no detallada en la model card) |
| Parametros totales | No disponible (el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; bucle de control a 50 Hz con observación de 61 dimensiones |
| Tipos de cuantizacion | No disponible (se distribuye como `policy.onnx` con normalizador de observaciones embebido) |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card no describe la topología interna de la red (número de capas, anchura, tipo de capa). Lo que sí se documenta es el pipeline de entrenamiento: el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `53b8971b6`, exportado desde un checkout con cambios sin commitear) y el entorno de simulación `Mjlab-VelStand-Rough-MicroDuck`. El entrenamiento parte de la política `walk-recover` v1 (20.000 iteraciones en suelo plano) y añade 3.000 iteraciones sobre un terreno organizado como una escalera ordenada de dificultad (filas 0 a 9) en lugar de la rejilla aleatoria estándar. Se usaron 4.096 entornos en paralelo, con unas 3,7 s por iteración y 183 minutos totales en una RTX 5090.

El autor aplicó cinco parches locales al código del entorno, todos incluidos en el dataset de registro: comprobaciones de caída y altura medidas contra el suelo bajo el robot en vez del centro del parche (`ground_height_patch.py`), un término de nivel de terreno basado en tracking (`terrain_tracking_patch*.py`), episodios que empiezan tumbados sin alterar el nivel de terreno (`terrain_prone_neutral_patch.py`), registro de la causa de bajada de nivel (`terrain_demote_arms_patch.py`) y modo currículo en el generador de terreno (`terrain_curriculum_mode_patch.py`). La recompensa media mediana en las iteraciones 22.800 a 22.900 fue de 38,1, con la fila media de terreno estabilizada en torno a 5,9 de 9 desde la iteración 21.000. Diez iteraciones registraron recompensas medias muy negativas (la mínima, -1.402.121,9 en la iteración 21.509) mientras la longitud media de episodio se mantenía en unos 660 pasos; el autor indica que la causa no está investigada.

## Capacidades

- Locomoción bípeda/cuadrúpeda perpetua: genera una marcha continua a 50 Hz hasta recibir orden de parada, sin límite de horizonte temporal.
- Recuperación parcial de la marcha tras perturbaciones (empujes) en suelo irregular, según los resultados en simulación.
- Marcha sobre escaleras, pendientes y rejillas de bloques dentro del entorno de simulación de entrenamiento.
- Integración con el daemon del robot mediante `robotctl policy load walk <repo>`; el normalizador de observaciones va embebido en el ONNX, de modo que se alimentan observaciones crudas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de pensamiento, visión ni audio.
- No se levanta desde el suelo: desde posición de panza o espalda el resultado fue 0 de 9 tomas, igual que la política v1.

## Casos de uso

- Locomoción base del Microduck en laboratorio: cargar la política en el daemon con `robotctl policy load walk witcheer/microduck-walk-recover-rough` y usar el robot como plataforma de experimentación en robótica con refuerzo, aprovechando que el artefacto es ONNX autocontenido.
- Evaluación comparativa de políticas de marcha: sirve como referencia intermedia entre `walk-recover` (suelo plano) y `walk-rough` (terreno irregular sin recuperación), lo que permite medir el efecto de añadir 3.000 iteraciones sobre un currículo de dificultad ordenado.
- Reproducción de experimentos de RL: el dataset `witcheer/microduck-skill-tree` incluye parches, curva de recompensa, registros de tomas y la entrada de cola, lo que permite reentrenar o auditar el pipeline en `microduck_rl`.
- Simulación de terrenos con obstáculos tipo escalera: el modelo está entrenado específicamente para escaleras y pendientes, por lo que es adecuado para pruebas de robustez en escenarios simulados antes de transferir a hardware.
- Docencia y divulgación de RL aplicado a robótica: el coste de entrenamiento (unas 3 horas en una RTX 5090) y la licencia Apache-2.0 lo hacen utilizable en cursos y talleres sin infraestructura de gran escala.
- Base para futuras políticas de recuperación desde el suelo: dado que el modelo actual falla 0 de 9 en levantarse, puede servir como punto de partida para un currículo específico de incorporación, reutilizando los parches de terreno ya publicados.

## Benchmarks y rendimiento

Los únicos resultados disponibles son las pruebas en simulación con `headless_play` en `Mjlab-VelStand-Rough-MicroDuck`, 20 s por toma, con empujes, el robot situado a 1,6 m del centro del parche y la fila de terreno forzada (fila 9, la más difícil). Se considera caída cuando el cuerpo supera 60° de inclinación (gravedad en el marco del cuerpo con z por encima de -0,5).

| Escenario (fila 9) | Esta política | walk-recover v1 |
|---|---|---|
| De pie, en pie los 20 s completos | 7 de 9 | 6 de 9 |
| Escaleras | 2 de 3 | 0 de 3 (caídas a 5,3 s, 15,2 s y 17,7 s) |
| Pendientes | 3 de 3 | 3 de 3 |
| Rejilla de bloques | 2 de 3 | 3 de 3 |
| Tumbado de panza o espalda (fila 6, tres tipos de terreno) | 0 de 9 | 0 de 9 |
| Comprobación previa del checkpoint 22.900 frente a reentrenamiento con rejilla aleatoria estándar | 16 de 18 sin caída | 13 de 18 |

El propio autor advierte que las muestras son pequeñas y que la ventaja en escaleras debe leerse como indicio, no como ganancia medida. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (0,0 GB) y el formato ONNX, la política es de muy pequeño tamaño y cabe holgadamente en cualquier GPU consumer.
- GPU de entrenamiento documentada: una RTX 5090, con 4.096 entornos paralelos, 3,7 s por iteración y 183 minutos para las 3.000 iteraciones adicionales.
- GPU recomendadas para inferencia: cualquier GPU con soporte ONNX Runtime; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del artefacto; no se detalla el mínimo exacto.
- Opciones de despliegue: ONNX Runtime a través del daemon de microduck (`robotctl`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el bucle de control opera a 50 Hz (20 ms por paso); no se publican medidas de latencia por inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrenamiento | Terreno | Resultado clave | Licencia |
|---|---|---|---|---|---|
| `witcheer/microduck-walk-recover-rough` | Política RL (ONNX) | 20.000 + 3.000 iteraciones | Escaleras, pendientes, bloques | 7 de 9 de pie en fila 9; 2 de 3 en escaleras | Apache-2.0 |
| `witcheer/microduck-walk-recover` | Política RL (ONNX) | 20.000 iteraciones | Suelo plano | 6 de 9 de pie en fila 9; 0 de 3 en escaleras | Apache-2.0 (según repo) |
| `witcheer/microduck-walk-rough` | Política RL (ONNX) | No detallado | Terreno irregular sin recuperación | No disponible | Apache-2.0 (según repo) |

No se dispone de datos de benchmarks comparables con políticas de otros autores para el mismo robot en la información proporcionada.

## Limitaciones y advertencias

- Entrenada y validada únicamente en simulación; no se ha probado en un Microduck físico.
- No se levanta desde el suelo: 0 de 9 tomas tanto desde panza como desde espalda, con reinicio por el temporizador de caída a los 8 s.
- La ventaja sobre la política v1 se concentra en escaleras con una muestra muy pequeña (2 de 3 frente a 0 de 3); el autor la califica de indicio, no de ganancia medida.
- No evaluada con empujes en terreno irregular, ni en seguimiento de comandos de velocidad en ese terreno, ni en hardware real.
- Diez iteraciones de entrenamiento registraron recompensas medias muy negativas (hasta -1.402.121,9 en la iteración 21.509) sin causa investigada; conviene auditar la curva de recompensa antes de reutilizar el pipeline.
- Exportada desde un checkout con cambios sin commitear del repositorio `microduck_rl`; la reproducibilidad exacta depende de los parches publicados en el dataset.
- Riesgo de alucinación y sesgos lingüísticos: no aplica, al no ser un modelo de lenguaje.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no se identifican restricciones adicionales en la información disponible.
- Para producción en robot físico sería necesario validar la transferencia sim-to-real, no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/witcheer/microduck-walk-recover-rough
- Dataset de registro (parches, curva de recompensa, tomas): https://huggingface.co/datasets/witcheer/microduck-skill-tree (carpeta `level-05c-walk-recover-rough`)
- Política previa en suelo plano: https://huggingface.co/witcheer/microduck-walk-recover
- Política de terreno irregular simple: https://huggingface.co/witcheer/microduck-walk-rough
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl
