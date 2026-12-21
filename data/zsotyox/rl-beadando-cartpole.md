# zsotyox/rl-beadando-cartpole

## Resumen

`zsotyox/rl-beadando-cartpole` es un repositorio de Hugging Face que agrupa varios agentes de aprendizaje por refuerzo entrenados sobre el entorno `CartPole-v1` de Gymnasium mediante la librería Stable-Baselines3. El autor, `zsotyox`, lo publica como entrega de un curso de reinforcement learning, con fecha de creacion y actualizacion en diciembre de 2026 y un repositorio de 0.0 GB en el momento de la consulta.

El contenido principal son tres agentes (DQN, A2C y PPO) entrenados con la misma semilla (42), la misma politica (`MlpPolicy`) y 60 000 pasos de interaccion cada uno. A2C y PPO alcanzan una recompensa media de 500.0 sobre 100 episodios, el maximo posible en CartPole-v1 (500 pasos), mientras que DQN se queda en 155.3. El repositorio incluye ademas un DQN entrenado con el conjunto de hiperparametros completo de `rl-baselines3-zoo` y cinco agentes A2C entrenados con funciones de recompensa modificadas (40 000 pasos cada uno) para estudiar el efecto de distintas formulaciones de recompensa.

No es un modelo de lenguaje ni una red neuronal de gran escala: es un conjunto de politicas de control para un problema de juguete de 4 dimensiones de observacion y 2 acciones discretas. Su relevancia es exclusivamente didactica y experimental, util para reproducir resultados basicos de RL y para ilustrar fallos de diseno de recompensas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (`MlpPolicy` de Stable-Baselines3) para DQN, A2C y PPO |
| Parametros totales | no disponible (redes pequeñas de tipo MLP; el numero exacto no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL con observacion de 4 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ficheros de Stable-Baselines3 (`.zip`), segun el ejemplo de carga `DQN.load("dqn_cartpole")` |

## Arquitectura y entrenamiento

Los agentes usan la politica `MlpPolicy` de Stable-Baselines3, es decir, un perceptron multicapa que mapea la observacion del entorno (posicion del carro, velocidad, angulo y velocidad angular del poste) a una distribucion sobre las dos acciones discretas (empujar a izquierda o derecha). Los algoritmos empleados son DQN (value-based, off-policy), A2C (actor-critic sincrono, on-policy) y PPO (policy gradient con recorte de la ratio, on-policy). Todos se entrenaron con semilla 42 y 60 000 pasos de entorno.

El bloque experimental adicional entrena cinco agentes A2C con 40 000 pasos cada uno variando la funcion de recompensa: recompensa original, solo penalizacion, penalizacion desplazada (+10), recompensa normalizada y recompensa dispersa. El resultado documentado es que la variante "solo penalizacion" (`a2c_2`) aprende a terminar el episodio lo antes posible, con una longitud media de 9.4 pasos, un caso de manual de especificacion de recompensa defectuosa. Las variantes normalizada y dispersa alcanzan 500.0 pasos, igual que la recompensa original. Tambien se incluye `dqn_zoo_cartpole`, un DQN entrenado con el conjunto completo de hiperparametros de `rl-baselines3-zoo` durante 60 000 pasos.

## Capacidades

- Control de un entorno discreto de 2 acciones a partir de observaciones continuas de 4 dimensiones (`CartPole-v1`).
- Politicas deterministas y estocasticas segun el algoritmo (DQN greedy, A2C y PPO con politica estocastica).
- Reproduccion de experimentos: semilla fija (42) y mismo presupuesto de pasos para comparar algoritmos.
- Estudio comparativo de funciones de recompensa (5 variantes sobre A2C).
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia de reinforcement learning: el repositorio sirve como referencia reproducible para comparar DQN, A2C y PPO en un entorno de juguete con el mismo presupuesto de entrenamiento y semilla.
- Estudio de diseno de recompensas: las cinco variantes de A2C permiten ilustrar como una recompensa mal especificada (solo penalizacion) colapsa el aprendizaje a 9.4 pasos de media frente a 500.0 de la recompensa original.
- Validacion de pipelines de Stable-Baselines3: util para comprobar que la instalacion de SB3, Gymnasium y las dependencias de renderizado funcionan antes de pasar a entornos mas costosos.
- Generacion de videos de evaluacion: el repositorio incluye grabaciones MP4 de episodios para DQN, A2C, PPO y dos variantes de recompensa, utiles como material de presentacion o para depurar el renderizado.
- Referencia de hiperparametros: `dqn_zoo_cartpole` ofrece una configuracion de DQN tomada de `rl-baselines3-zoo` que puede reutilizarse como punto de partida en otros entornos discretos.
- Pruebas de integracion en proyectos de RL: al ser un modelo de 0.0 GB y entrenamiento en menos de 90 segundos por agente, sirve como caso de prueba rapido en CI para verificar carga, `predict` y evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (recompensa media sobre 100 episodios, maximo posible 500):

| Algoritmo | Pasos | Tiempo de entrenamiento | Recompensa media (100 episodios) |
|---|---|---|---|
| DQN | 60000 | 58.9 s | 155.3 |
| A2C | 60000 | 87.5 s | 500.0 |
| PPO | 60000 | 84.1 s | 500.0 |

Experimentos de modificacion de recompensa (A2C, 40 000 pasos, evaluados en el entorno original):

| Variante de recompensa | Longitud media de episodio (100 episodios) | Tiempo de entrenamiento |
|---|---|---|
| alap (sin modificacion) | 500.0 | 57.9 s |
| 1. solo penalizacion | 9.4 | 60.7 s |
| 2. penalizacion desplazada (+10) | 109.7 | 60.3 s |
| 3. normalizada | 500.0 | 60.9 s |
| 4. dispersa | 500.0 | 60.7 s |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; las redes `MlpPolicy` de CartPole son de pocos miles de parametros y caben en CPU sin problema.
- GPU recomendadas: no aplica; el entrenamiento completo de cada agente se realiza en menos de 90 segundos, lo que sugiere ejecucion en CPU.
- Cabe en cualquier GPU consumer y tambien en CPU; no se requiere GPU dedicada.
- Opciones de despliegue: carga directa con Stable-Baselines3 (`DQN.load`, `A2C.load`, `PPO.load`) sobre ficheros `.zip`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles de forma explicita; los tiempos de entrenamiento publicados (58.9 s para DQN, 87.5 s para A2C, 84.1 s para PPO con 60 000 pasos) dan una referencia aproximada del coste computacional en el entorno de entrenamiento del autor.

## Comparativa con modelos similares

| Modelo | Algoritmo | Pasos | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zsotyox/rl-beadando-cartpole` (DQN) | DQN | 60000 | 155.3 | no disponible | Hugging Face |
| `zsotyox/rl-beadando-cartpole` (A2C) | A2C | 60000 | 500.0 | no disponible | Hugging Face |
| `zsotyox/rl-beadando-cartpole` (PPO) | PPO | 60000 | 500.0 | no disponible | Hugging Face |
| `dqn_zoo_cartpole` (mismo repo) | DQN con hiperparametros de rl-baselines3-zoo | 60000 | no disponible | no disponible | Hugging Face |
| Agentes A2C con recompensa modificada (mismo repo) | A2C | 40000 | 9.4 a 500.0 segun variante | no disponible | Hugging Face |

No se han identificado en la informacion disponible otros modelos comparables fuera del propio repositorio.

## Limitaciones y advertencias

- Entorno de juguete: `CartPole-v1` tiene 4 dimensiones de observacion y 2 acciones; las politicas no son transferibles a tareas reales sin reentrenamiento.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- DQN con 60 000 pasos rinde claramente por debajo de A2C y PPO (155.3 frente a 500.0), por lo que no es adecuado como politica de referencia.
- La variante `a2c_2` (solo penalizacion) constituye un resultado negativo documentado: el agente aprende a terminar el episodio en 9.4 pasos de media.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de la distribucion del entorno de entrenamiento; estos conceptos no aplican a un agente de RL de este tipo.
- El repositorio figura con 0.0 GB y 0 descargas en el momento de la consulta; conviene verificar la integridad de los ficheros antes de reutilizarlos.
- La model card esta parcialmente en hungaro (etiquetas como "alap", "csak buntetes"), lo que puede dificultar la interpretacion de los experimentos de recompensa.

## Enlaces

- Hugging Face: https://huggingface.co/zsotyox/rl-beadando-cartpole
- Documentacion de Stable-Baselines3: https://stable-baselines3.readthedocs.io/
- Video A2C: https://huggingface.co/zsotyox/rl-beadando-cartpole/blob/main/videok/video_a2c/rl-video-episode-0.mp4
- Video solo penalizacion: https://huggingface.co/zsotyox/rl-beadando-cartpole/blob/main/videok/video_csak_buntetes/rl-video-episode-0.mp4
- Video DQN: https://huggingface.co/zsotyox/rl-beadando-cartpole/blob/main/videok/video_dqn/rl-video-episode-0.mp4
- Video recompensa normalizada: https://huggingface.co/zsotyox/rl-beadando-cartpole/blob/main/videok/video_normalizalt/rl-video-episode-0.mp4
- Video PPO: https://huggingface.co/zsotyox/rl-beadando-cartpole/blob/main/videok/video_ppo/rl-video-episode-0.mp4
- Curvas de aprendizaje (algoritmos): https://huggingface.co/zsotyox/rl-beadando-cartpole/blob/main/kepek/gorbek_algoritmusok.png
- Curvas de aprendizaje (recompensas): https://huggingface.co/zsotyox/rl-beadando-cartpole/blob/main/kepek/gorbek_jutalom.png
