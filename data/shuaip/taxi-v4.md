# shuaip/Taxi-v4

## Resumen

`shuaip/Taxi-v4` es un agente de aprendizaje por refuerzo entrenado con Q-Learning tabular para resolver el entorno clásico `Taxi-v4` de Gym/Gymnasium. No es un modelo de lenguaje ni una red neuronal profunda: se trata de una implementación personalizada de Q-Learning que aprende una tabla de valores Q sobre el espacio de estados discretos del entorno Taxi, donde un taxi debe recoger y dejar pasajeros en una cuadrícula de 5x5.

El repositorio lo publica el usuario `shuaip` en Hugging Face y contiene únicamente el fichero `q-learning.pkl` con la política entrenada. El autor declara una recompensa media de 7,54 ± 2,74 en el entorno `Taxi-v4` mediante el bloque `model-index` de la model card, sin verificación externa (`verified: false`).

Su relevancia es limitada y de carácter educativo o de referencia: sirve como ejemplo reproducible de un agente Q-Learning clásico cargado desde el Hub, útil para demostrar el flujo de carga y evaluación de políticas tabulares en entornos de Gym, pero no tiene aplicación en tareas de generación, visión, razonamiento o procesamiento de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (sin red neuronal) |
| Parametros totales | no disponible (tabla Q sobre estados discretos de Taxi-v4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de decision secuencial, no texto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | fichero pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El agente sigue Q-Learning tabular, un algoritmo off-policy de diferencias temporales que actualiza la función de valor-acción Q(s, a) mediante la regla de Bellman con tasa de aprendizaje y factor de descuento. El espacio de estados de `Taxi-v4` es discreto (500 estados) y el espacio de acciones también (6 acciones: norte, sur, este, oeste, recoger y dejar), por lo que la tabla Q es pequeña y cabe íntegramente en el fichero `q-learning.pkl`.

La model card no detalla hiperparámetros de entrenamiento (tasa de aprendizaje, factor de descuento, política epsilon-greedy, número de episodios, ni composición del dataset). Tampoco se indica si se empleó `is_slippery` u otras variantes del entorno; la propia model card advierte al usuario de que compruebe si necesita añadir atributos adicionales al crear el entorno con `gym.make`. No hay información sobre RLHF, DPO ni innovaciones técnicas destacables.

## Capacidades

- Resolución del entorno `Taxi-v4`: el agente aprende una política que mueve el taxi, recoge al pasajero y lo deja en la parada destino.
- Toma de decisiones secuenciales en espacios de estados y acciones discretos.
- Carga directa desde el Hub mediante `load_from_hub(repo_id="shuaip/Taxi-v4", filename="q-learning.pkl")`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle episódico del entorno Taxi.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar el agente como ejemplo mínimo de Q-Learning tabular para ilustrar la diferencia entre políticas tabulares y redes profundas, cargando el `.pkl` desde el Hub en un notebook.
- Evaluación reproducible de entornos Gym: integrar el agente en un script de evaluación que ejecute N episodios en `Taxi-v4` y verifique la recompensa media declarada (7,54 ± 2,74).
- Pruebas de infraestructura de carga de modelos: emplear el repositorio como caso de prueba para validar pipelines de descarga y carga de artefactos desde Hugging Face Hub.
- Referencia para comparativas de algoritmos: contrastar la política Q-Learning tabular frente a otros algoritmos (SARSA, DQN) sobre el mismo entorno Taxi-v4 en experimentos académicos.
- Prototipado de entornos de logística simplificados: adaptar la lógica de recogida y entrega del taxi a simulaciones discretas de rutas y asignación de tareas.
- Material de formación en entornos discretos: explicar espacios de estados, acciones y funciones de recompensa usando un entorno con 500 estados y 6 acciones como caso manejable.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados externamente):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7,54 ± 2,74 | no |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el agente es una tabla Q tabular almacenada en un `.pkl` de tamaño despreciable (el repositorio ocupa 0,0 GB).
- GPU recomendadas: ninguna; la inferencia es puramente tabular y se ejecuta en CPU.
- Cabe en cualquier equipo, incluidos portátiles sin GPU y entornos de CI.
- Opciones de despliegue: Python con `gym`/`gymnasium` y la función `load_from_hub` de Hugging Face; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del bucle de simulación del entorno `Taxi-v4`, no del modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shuaip/Taxi-v4 | Q-Learning tabular | Taxi-v4 | tabla Q discreta | no disponible | Hugging Face Hub |
| Agentes SARSA para Taxi-v4 | TD on-policy | Taxi-v4 | tabla Q discreta | no disponible | implementaciones de referencia en Gym |
| DQN para Taxi-v4 | Red neuronal profunda | Taxi-v4 | red pequeña (MLP) | no disponible | implementaciones de referencia en Gym |

No se dispone de datos comparativos verificados de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un agente tabular sobre un entorno sintético, no hay sesgos de datos lingüísticos, pero la política solo es válida para la dinámica exacta de `Taxi-v4`.
- Riesgo de alucinación: no aplica (no genera texto), pero la política puede fallar si el entorno se modifica (por ejemplo, cambiando `is_slippery` o la configuración de la cuadrícula).
- Limitaciones de contexto o idioma: no procesa lenguaje; el alcance se restringe a los 500 estados y 6 acciones de Taxi-v4.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para producción: el fichero `.pkl` requiere confiar en el origen del artefacto (los pickle pueden ejecutar código al deserializarse); el resultado declarado no está verificado y la model card no documenta hiperparámetros ni protocolo de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/shuaip/Taxi-v4
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de Hugging Face Hub para modelos de reinforcement learning: https://huggingface.co/docs/hub/models
