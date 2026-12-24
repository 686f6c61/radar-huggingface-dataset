# s1nbo/fastcatan-agents

## Resumen

fastcatan-agents es un conjunto de pesos de agentes de aprendizaje por refuerzo entrenados para jugar a Settlers of Catan en partidas de 4 jugadores, desarrollado por Sinan Bove (TU Berlin) como parte de su tesis de máster "Reinforcement Learning in Stochastic Multi-Agent Environments: Mastering Settlers of Catan" (2026). El repositorio publica tres agentes finales entrenados con algoritmos distintos: PPO, DQN y MCTS al estilo AlphaZero, todos con una red de 2048 × 3 parámetros de capa oculta y profundidad 3.

La relevancia del trabajo radica en el entorno: Catan es un juego estocástico y multiagente donde los jugadores pueden intercambiar recursos entre sí. La tesis investiga si agentes recompensados únicamente por ganar aprenden a cooperar mediante intercambios y cómo cambia su comportamiento cuando un oponente lidera. Todos los agentes se entrenaron con self-play y una recompensa binaria (+1 ganador, −1 resto, 0 en el límite de turnos), sin shaping.

El repositorio ocupa 26,1 GB e incluye los checkpoints finales, los registros de las búsquedas de hiperparámetros y los runs intermedios de las variantes MCTS, junto con el código, la configuración y las métricas de cada entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward de 2048 × 3 (anchura 2048, profundidad 3) con cabezas separadas de política y valor (PPO), Q (DQN) o red única con simulación MCTS (AlphaZero-style) |
| Parametros totales | No disponible (no se indica el número exacto de parámetros en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el estado es la observación del entorno Catan) |
| Tipos de cuantizacion | No disponible (checkpoints en punto flotante PyTorch estándar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Dict de `torch.save` cargable con `torch.load(path, weights_only=True)`; contiene `algo`, `width`, `depth`, `env_steps` y los state dicts `policy`/`value` (PPO), `q` (DQN) o `net` + `n_sims` (MCTS) |

## Arquitectura y entrenamiento

Los tres agentes comparten una red de 2048 unidades por capa y profundidad 3. El agente PPO utiliza cabezas separadas de política y valor; el agente DQN usa una cabeza Q; el agente MCTS combina la red con búsqueda en árbol al estilo AlphaZero, leyendo sus ajustes de búsqueda del `config.json` del run. El entrenamiento se realizó por self-play con intercambios activados en todos los asientos, frente a un pool de versiones congeladas: 80 % self-play puro y el resto oponentes PFSP.

La recompensa es +1 para el ganador y −1 para el resto, con 0 para todos si se alcanza el límite de turnos, sin shaping. Semilla 1, una estación de trabajo con RTX 4070 y 24 hilos, con presupuestos medidos en horas de reloj. Los tres runs finales fueron: PPO (`ppo_big_s1`) con 6,0·10⁹ pasos y 50,3 h; DQN (`dqn_long_s1`) con 1,9·10¹⁰ pasos y 144,6 h; MCTS (`az_boot_s1`) con 1,2·10⁹ pasos y 90,5 h. Cada checkpoint final se seleccionó como el mejor de su run mediante un round robin alrededor del pico y un enfrentamiento contra Alpha-Beta.

## Capacidades

- Jugar partidas completas de Settlers of Catan de 4 jugadores con intercambios entre jugadores activados.
- Toma de decisiones en un entorno estocástico y multiagente con información imperfecta sobre las intenciones de los rivales.
- Políticas entrenadas con tres algoritmos distintos: PPO, DQN y MCTS estilo AlphaZero.
- Aprendizaje implícito de cooperación mediante intercambios (objeto de estudio de la tesis).
- Evaluación reproducible contra oponentes Alpha-Beta K=8, entre agentes y en round robin.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas, ni soporta tool calling ni agentes.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: usar los pesos como punto de partida o línea base para estudiar cooperación emergente y negociación en entornos estocásticos.
- Benchmark de algoritmos RL: comparar PPO, DQN y MCTS con la misma arquitectura (2048 × 3) y la misma recompensa binaria en un juego complejo.
- Estudio de dinámicas de intercambio: analizar cómo cambian las propuestas de trade de los agentes cuando un oponente lidera, replicando los experimentos de la tesis.
- Evaluación de agentes propios: enfrentar agentes nuevos contra los checkpoints publicados con `evaluate.py --games N` para obtener tasas de victoria por asiento con intervalos de Wilson.
- Simulación de oponentes para entrenamiento: usar los agentes congelados como pool de oponentes PFSP al entrenar nuevas políticas.
- Docencia y divulgación: ilustrar de forma práctica self-play, PFSP, MCTS con red de valor y recompensa sin shaping en un entorno de juego de mesa popular.

## Benchmarks y rendimiento

| Agente | Checkpoint | Entrenamiento | Tasa de victoria vs 2 Alpha-Beta K=8, sin trades (IC 95 % Wilson) |
|---|---|---|---|
| PPO | `ppo_big_s1/ckpt_006000000000.pt` | 6,0·10⁹ pasos, 50,3 h | 14,4 % [13,0; 15,8] |
| DQN | `dqn_long_s1/ckpt_019000000000.pt` | 1,9·10¹⁰ pasos, 144,6 h | 30,4 % [28,8; 31,8] |
| MCTS (AlphaZero-style) | `az_boot_s1/ckpt_001200000000.pt` | 1,2·10⁹ pasos, 90,5 h | 5,3 % [4,4; 6,3] |

Las tasas son por asiento sobre 1.000 partidas; el 25 % equivale a un empate parejo en mesa de 4. DQN es el mejor agente final, con 30,4 % frente al 25 % de referencia; MCTS obtiene 5,3 %.

## Requisitos de hardware

- El entrenamiento final se realizó en una estación de trabajo con una RTX 4070 y 24 hilos; el DQN consumió 144,6 h y el MCTS 90,5 h de reloj.
- La inferencia de la red (2048 × 3) es ligera; el coste real proviene de la búsqueda MCTS en el agente AlphaZero, que ejecuta simulaciones por decisión (`n_sims` en el checkpoint).
- El repositorio completo ocupa 26,1 GB; la descarga selectiva de los tres checkpoints finales y los `config.json` reduce sustancialmente el uso de disco.
- Despliegue: la evaluación se hace con el código del repositorio (`python evaluate.py ...`) sobre PyTorch; no se documentan servidores de inferencia tipo vLLM, llama.cpp u Ollama, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Arquitectura | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastcatan-agents (PPO) | PPO | 2048 × 3 | 6,0·10⁹ pasos | MIT | Hugging Face + GitHub |
| fastcatan-agents (DQN) | DQN | 2048 × 3 | 1,9·10¹⁰ pasos | MIT | Hugging Face + GitHub |
| fastcatan-agents (MCTS) | AlphaZero-style | 2048 × 3 + búsqueda | 1,2·10⁹ pasos | MIT | Hugging Face + GitHub |
| Alpha-Beta K=8 (oponente de referencia) | Búsqueda tradicional | No disponible | No aplica | No disponible | Incluido en el simulador |

No se dispone de modelos públicos comparables específicos para Catan 4 jugadores con intercambios en la información proporcionada.

## Limitaciones y advertencias

- Todos los agentes se entrenaron con semilla 1; no hay evidencia de robustez frente a otras semillas o configuraciones.
- El mejor agente final (DQN) gana el 30,4 % de las partidas por asiento contra Alpha-Beta K=8 sin trades; no se reportan resultados contra jugadores humanos.
- El agente MCTS depende del `config.json` del run, que debe mantenerse junto al checkpoint; sin él, la carga de ajustes de búsqueda falla.
- Los pesos se entrenaron con el simulador fastCatan 2.2.3 y se evaluaron con 2.2.4; la versión 2.2.4 solo enmascara un "accept" que el respondedor no puede pagar, por lo que conviene fijar la versión del simulador para reproducibilidad.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código ni multilingües.
- Licencia MIT: uso comercial y modificación permitidos con atribución, sin restricciones documentadas adicionales.
- No se documentan sesgos específicos más allá de los inherentes al self-play y a la política de recompensa binaria sin shaping.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/s1nbo/fastcatan-agents
- Código, resultados y reproducción: https://github.com/s1nbo/fastcatan-agents
- Simulador fastCatan: https://github.com/s1nbo/fastcatan
- Tesis: "Reinforcement Learning in Stochastic Multi-Agent Environments: Mastering Settlers of Catan", Sinan Bove, TU Berlin, 2026 (no disponible enlace directo en la información proporcionada)
