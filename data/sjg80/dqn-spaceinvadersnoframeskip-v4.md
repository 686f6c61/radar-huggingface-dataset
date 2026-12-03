# sjg80/dqn-SpaceInvadersNoFrameskip-v4

## Resumen

El modelo `sjg80/dqn-SpaceInvadersNoFrameskip-v4` es un agente de aprendizaje por refuerzo profundo (Deep Q-Network, DQN) entrenado para jugar al clasico de Atari Space Invaders dentro del entorno `SpaceInvadersNoFrameskip-v4` de Gymnasium/ALE. Lo desarrolla Simon Gant (usuario `sjg80`) como parte de la Unidad 3 del curso de Deep RL de Hugging Face, utilizando la libreria Stable-Baselines3 y entrenando el agente desde cero, sin checkpoints preentrenados.

No es un modelo de lenguaje: no procesa ni genera texto, no tiene ventana de contexto y no soporta tool calling. Es una politica convolucional que recibe fotogramas del juego apilados y emite acciones discretas (movimiento y disparo). Su relevancia es didactica y de referencia: demuestra que es posible superar el umbral del curso (puntuacion media menos desviacion tipica >= 200) entrenando en hardware muy limitado.

El entrenamiento se ejecuto en una maquina gratuita de Kaggle sin GPU, con 4 CPUs, durante 3,2 horas de tiempo real y 1.000.000 de pasos. Alcanzo una recompensa media de 556,00 +/- 26,91 sobre 10 partidas completas con politica determinista. El repositorio ocupa 0,0 GB (solo contiene el archivo `.zip` de pesos), lo que lo hace trivial de descargar y desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DQN con `CnnPolicy` (red convolucional + cabezal de valores Q) sobre Stable-Baselines3 |
| Parametros totales | no disponible (no se publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: pila de 4 fotogramas de 84x84) |
| Tipos de cuantizacion | no disponible (pesos PyTorch estandar, sin cuantizacion publicada) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `.zip` de Stable-Baselines3 (PyTorch) |
| Entorno | `SpaceInvadersNoFrameskip-v4` (Gymnasium + ale-py 0.11.2) |
| Version de librerias | stable-baselines3 2.7.1, gymnasium 1.2.0, torch 2.11.0+cpu |
| Espacio de acciones | discreto (acciones de Atari) |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El agente emplea la `CnnPolicy` de Stable-Baselines3, una red neuronal convolucional que procesa la pila de 4 fotogramas del entorno Atari (preprocesados por los wrappers estandar de Atari) y produce los valores Q para cada accion discreta disponible. Se trata de un DQN clasico con red objetivo (target network) y buffer de repeticion de experiencias, sin innovaciones como atencion lineal o decodificacion especulativa, que no aplican a este tipo de modelo.

Los hiperparametros siguen el conjunto Atari de rl_zoo3 usado en el curso: `buffer_size` 100.000, `learning_rate` 1e-4, `batch_size` 32, `learning_starts` 100.000, `target_update_interval` 1.000, `train_freq` 4, `gradient_steps` 1, `exploration_fraction` 0.1 y `exploration_final_eps` 0.01. El entrenamiento se ejecuto en trozos (1M de pasos y luego +500k) con una regla de parada basada en una comprobacion de 10 partidas con semilla 42, deteniendose al alcanzar media menos desviacion tipica >= 240, a los 4M de pasos o a las 10 horas. La ejecucion finalizo a los 1.000.000 de pasos en 3,2 horas. No se uso RLHF ni DPO (no aplican); el aprendizaje es puramente por refuerzo con recompensa del entorno.

## Capacidades

- Jugar al entorno `SpaceInvadersNoFrameskip-v4` de Atari emitiendo acciones discretas a partir de fotogramas.
- Politica determinista evaluable con `evaluate_policy(..., deterministic=True)`.
- Entrenamiento y evaluacion reproducibles con Stable-Baselines3 y los wrappers de Atari.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general ni audio.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera del bucle del propio entorno de RL.
- Sin capacidades multilingues (no es un modelo de lenguaje).
- Sin modo thinking ni capacidades especiales mas alla de la politica de juego.

## Casos de uso

- Docencia de aprendizaje por refuerzo: sirve como ejemplo funcional de DQN con `CnnPolicy` para ilustrar el flujo completo de entrenamiento, evaluacion y publicacion en el Hub en cursos de RL.
- Referencia de linea base en Atari: permite comparar nuevas variantes (Double DQN, Dueling DQN, PPO) contra una politica ya entrenada con recompensa media conocida de 556,00.
- Reproduccion de experimentos en hardware modesto: el agente demuestra que se puede entrenar en 4 CPUs sin GPU en 3,2 horas, util para entornos con recursos limitados.
- Pruebas de integracion de `huggingface_sb3`: valida el ciclo de carga desde el Hub con `load_from_hub` y la evaluacion con `evaluate_policy` en pipelines de CI.
- Benchmark de wrappers de Atari: sirve para verificar que la configuracion de `make_atari_env` y `VecFrameStack(n_stack=4)` funciona correctamente en una instalacion dada.
- Demostracion de agentes jugando en tiempo real: se puede cargar el `.zip` y renderizar partidas para visualizaciones o demos educativas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados por un tercero):

| Metrica | Valor |
|---|---|
| Tarea | reinforcement-learning |
| Entorno | SpaceInvadersNoFrameskip-v4 |
| Recompensa media (10 partidas, semilla 42, determinista) | 556,00 +/- 26,91 |
| Puntuacion del curso (media - desviacion tipica) | 529,09 (umbral: 200) |
| Comprobacion extra (30 partidas, semilla 1000) | 608,67 +/- 108,46 |
| Pasos de entrenamiento | 1.000.000 |
| Tiempo de pared | 3,2 horas (CPU, 4 nucleos) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; la red convolucional de Atari es pequena y cabe holgadamente en cualquier GPU consumer. En CPU funciona sin problema.
- GPU recomendadas: no requiere GPU; el autor entreno en 4 CPUs. Cualquier GPU (T4, RTX 3060, RTX 4090, A100, H100) acelera la inferencia pero no es necesaria.
- Cabe en GPU consumer: si, en cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: Stable-Baselines3 (carga directa del `.zip`), `huggingface_sb3` para descarga desde el Hub, Gymnasium + ale-py para el entorno.
- Latencia y throughput: no disponibles de forma publicada; la inferencia por paso es del orden de milisegundos en CPU para este tamano de red.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sjg80/dqn-SpaceInvadersNoFrameskip-v4 | DQN | SpaceInvadersNoFrameskip-v4 | 556,00 +/- 26,91 | no disponible | Hugging Face |
| Agentes DQN de referencia del curso Deep RL (rl_zoo3) | DQN | SpaceInvadersNoFrameskip-v4 | no disponible en la informacion | no disponible | Hugging Face / rl-baselines3-zoo |
| Agentes PPO de referencia del curso Deep RL | PPO | SpaceInvadersNoFrameskip-v4 | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de cifras comparables de otros agentes en la informacion proporcionada; las filas de referencia se incluyen solo como categoria de comparacion cualitativa.

## Limitaciones y advertencias

- Especifico de un unico entorno: la politica solo funciona en `SpaceInvadersNoFrameskip-v4`; no generaliza a otros juegos ni tareas.
- Sin licencia declarada: la ausencia de licencia impide asumir permisos de uso comercial; hay que contactar con el autor antes de reutilizarlo en produccion.
- Resultados no verificados: la metrica del model-index esta marcada como `verified: false` y proviene de una unica ejecucion de 10 partidas con semilla fija, por lo que la varianza real es mayor (la comprobacion de 30 partidas muestra +/- 108,46).
- Entrenamiento limitado: 1.000.000 de pasos es un presupuesto bajo para Atari; el rendimiento esta por debajo de agentes DQN de referencia entrenados con muchos mas pasos.
- Sin datos de sesgo, alucinacion o multilingue: no aplican a un agente de RL, pero tampoco se han publicado analisis de robustez frente a perturbaciones del entorno.
- Reproducibilidad dependiente de versiones: requiere las versiones concretas de stable-baselines3, gymnasium, ale-py y torch indicadas; cambios de version pueden alterar la carga o los resultados.
- Uso previsto didactico: no esta disenado ni validado para produccion ni para tareas fuera del entorno de juego.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sjg80/dqn-SpaceInvadersNoFrameskip-v4
- Curso Deep RL de Hugging Face (Unidad 3): https://huggingface.co/learn/deep-rl-course
- Stable-Baselines3: https://stable-baselines3.readthedocs.io
- rl-baselines3-zoo (hiperparametros Atari): https://github.com/DLR-RM/rl-baselines3-zoo
- Gymnasium: https://gymnasium.farama.org
- ale-py: https://github.com/Farama-Foundation/Arcade-Learning-Environment
- huggingface_sb3: https://github.com/huggingface/huggingface_sb3
