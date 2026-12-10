# s1nbo/fastcatan-agents

## Resumen

fastcatan-agents es una colección de pesos de redes neuronales entrenadas mediante aprendizaje por refuerzo multiagente para jugar a Catan de 4 jugadores, concretamente sobre el simulador fastCatan 2.2.3. El autor es s1nbo, y los pesos forman parte de una tesis de máster en la TU Berlin (DAI-Labor, 2026). No es un modelo de lenguaje: es un conjunto de checkpoints de políticas entrenadas con PPO, DQN y AlphaZero, pensadas para evaluar cómo el comercio entre jugadores afecta al rendimiento de agentes que compiten entre sí.

La pregunta de investigación es cuándo el comercio beneficia a agentes que compiten y cómo la amenaza competitiva modifica su disposición y las condiciones de cooperación. El repositorio incluye no solo los tres modelos finales, sino todos los checkpoints conservados de todas las ejecuciones de entrenamiento, con configuraciones, métricas y diffs de código para reproducir los resultados.

El interés del artefacto es doble: por un lado, sirve como referencia para investigación en RL multiagente con negociación; por otro, su tamaño (6,2 GB de pesos, unas 27 GB con todo el histórico) y su naturaleza de pesos de política lo alejan de los modelos generativos convencionales. La arquitectura es una red de tronco compartido (Trunk) con cabezas lineales sobre 286 acciones, no un transformer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con tronco compartido (Trunk: capa lineal sobre 1089 observaciones + bloques residuales con LayerNorm) y cabezas lineales; variantes PPO, DQN y AlphaZero |
| Parámetros totales | No disponible (depende de width × depth; configuraciones de 1024×5, 2048×3 y 1024×3) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observación de 1089 floats por paso, 286 acciones |
| Tipos de cuantización | No disponible (pesos en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; el dominio es el juego de Catan) |
| Licencia | MIT |
| Formato de pesos | `torch.save` (`.pt`), cargables con `torch.load(path, weights_only=True)` |

## Arquitectura y entrenamiento

Cada checkpoint es un diccionario de PyTorch que contiene `algo`, `width`, `depth`, `env_steps` y los state dicts correspondientes: `policy` y `value` para PPO, `q` para DQN, o `net` y `n_sims` para AlphaZero. Todas las redes comparten la clase `common.Trunk`, que proyecta los 1089 floats de observación con una capa lineal y aplica bloques residuales con LayerNorm; las cabezas son lineales sobre las 286 acciones de fastCatan 2.2.3 (OBS_VERSION 1). AlphaZero además lee sus parámetros de búsqueda del `config.json` de la ejecución, por lo que ese fichero debe mantenerse junto al checkpoint.

El entrenamiento se hizo con self-play con comercio activado en todos los asientos, frente a una liga de versiones pasadas congeladas (80 % self-play puro y oponentes PFSP en el resto). La recompensa es +1 para el ganador y −1 para el resto, 0 para todos al alcanzar el límite de turnos, sin shaping. Semilla 1, una estación de trabajo con RTX 4070 y 24 hilos, con presupuestos en horas de reloj. Los tres modelos finales son: PPO (`ppo_big_s1`, red 2048×3, 6,0B pasos de entorno, 50,3 h), DQN (`dqn_long_s1`, 2048×3, 19,0B pasos, 144,6 h) y AlphaZero (`az_long2_s1`, 1024×5, 400M pasos, 40,7 h). Una segunda ejecución de AlphaZero (`az_big_s1`, 2048×3) seguía entrenando al crear el repositorio.

## Capacidades

- Jugar a Catan de 4 jugadores con comercio entre jugadores activado en todos los asientos.
- Políticas entrenadas con tres algoritmos distintos (PPO, DQN y AlphaZero), seleccionables por checkpoint.
- AlphaZero incorpora búsqueda con número de simulaciones configurable (`n_sims`) y parámetros leídos del `config.json`.
- Evaluación cruzada entre checkpoints mediante `evaluate.py vs` (por ejemplo, PPO contra DQN a 400 partidas).
- Registro de métricas de entrenamiento (pérdidas, pasos por segundo, win rate contra aleatorio) en `metrics.jsonl`.
- Reproducibilidad: cada ejecución incluye `config.json` con ajustes, semilla, horas, versiones, commit del código y GPU, además de diffs de cambios no commiteados.
- No soporta tool calling, agentes multi-step fuera del juego, visión, audio ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en RL multiagente con negociación: usar los checkpoints como línea base para estudiar cuándo el comercio mejora el rendimiento de agentes que compiten, comparando PPO, DQN y AlphaZero bajo las mismas condiciones.
- Estudio de formación de coaliciones: el simulador y los pesos permiten analizar cómo la amenaza competitiva altera la disposición a cooperar y los términos del intercambio entre asientos.
- Evaluación de algoritmos de RL: comparar PPO, DQN y AlphaZero en un dominio de información imperfecta con comercio, usando los checkpoints finales y las métricas de entrenamiento ya publicadas.
- Reproducción de experimentos de tesis: descargar las ejecuciones completas (unos 27 GB) y reejecutar el pipeline con `config.json`, `metrics.jsonl` y los diffs de código para validar resultados.
- Desarrollo de agentes de juego: integrar la carga de checkpoints (`evaluate.load`) en prototipos de bots para Catan y medir su rendimiento contra Alpha-Beta K=8 en partidas 2v2.
- Análisis de robustez frente a oponentes: usar la liga de versiones congeladas y PFSP para estudiar cómo generalizan las políticas frente a estilos de juego distintos.
- Docencia en RL: emplear el repositorio como ejemplo completo de entrenamiento self-play con presupuesto en horas de reloj y una única GPU de consumo (RTX 4070).

## Benchmarks y rendimiento

Los datos publicados miden el win rate por asiento del aprendiz frente a Alpha-Beta K=8 en 1.000 partidas 2v2, con el comercio entre jugadores desactivado. 0,25 corresponde a un empate técnico.

| Modelo | Checkpoint | Red | Entrenamiento | Win rate vs Alpha-Beta K=8 (IC 95 % Wilson) |
|---|---|---|---|---|
| PPO | `ppo_big_s1/ckpt_006000000000.pt` | 2048 × 3 | 6,0B pasos, 50,3 h | 0,145 [0,132, 0,160] |
| DQN | `dqn_long_s1/ckpt_019000000000.pt` | 2048 × 3 | 19,0B pasos, 144,6 h | 0,313 [0,298, 0,328] |
| AlphaZero | `az_long2_s1/ckpt_000400000000.pt` | 1024 × 5 | 400M pasos, 40,7 h | 0,011 [0,008, 0,017] |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los pesos totales del repositorio son 6,2 GB y el histórico completo unos 27 GB, pero cada checkpoint individual es una red pequeña de tamaño moderado.
- GPU recomendadas: el entrenamiento se realizó en una única RTX 4070 con 24 hilos de CPU; no se documentan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, el entrenamiento se hizo en una RTX 4070, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- Opciones de despliegue: PyTorch con `torch.load(path, weights_only=True)` y el código del repositorio (`evaluate.py`, `evaluate.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; las métricas de entrenamiento incluyen pasos por segundo en `metrics.jsonl`, pero no se ofrecen cifras de inferencia en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fastcatan-agents (PPO) | RL para Catan | No disponible (2048×3) | No aplica | 0,145 vs Alpha-Beta K=8 | MIT | Hugging Face |
| fastcatan-agents (DQN) | RL para Catan | No disponible (2048×3) | No aplica | 0,313 vs Alpha-Beta K=8 | MIT | Hugging Face |
| fastcatan-agents (AlphaZero) | RL para Catan | No disponible (1024×5) | No aplica | 0,011 vs Alpha-Beta K=8 | MIT | Hugging Face |

No se dispone de información sobre modelos comparables de RL para Catan con comercio entre jugadores en la documentación proporcionada; la comparativa se limita a las tres variantes internas del propio repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling, visión ni audio.
- El dominio es exclusivamente Catan de 4 jugadores sobre fastCatan 2.2.3 (OBS_VERSION 1); los pesos no son transferibles a otras versiones del simulador ni a otros juegos sin reentrenar.
- AlphaZero depende del `config.json` de su ejecución para leer los parámetros de búsqueda; sin ese fichero junto al checkpoint, la carga puede ser incompleta o incorrecta.
- Los win rates frente a Alpha-Beta K=8 son bajos en términos absolutos (0,011 para AlphaZero, 0,145 para PPO), lo que indica una brecha considerable frente a la referencia Alpha-Beta en las condiciones medidas.
- La ejecución `ppo_long_s1` colapsó tras unos 7,3B pasos, lo que evidencia inestabilidad en el entrenamiento de PPO bajo esta configuración.
- La segunda ejecución de AlphaZero (`az_big_s1`) seguía entrenando al crear el repositorio; sus checkpoints no estaban disponibles en ese momento.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas por no ser un modelo generativo; las advertencias relevantes son de reproducibilidad y de alcance del dominio.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el trabajo original y verificar las dependencias del código (fastCatan 2.2.3 y `requirements.txt`).

## Enlaces

- Hugging Face: https://huggingface.co/s1nbo/fastcatan-agents
- Código, resultados y reproducción: https://github.com/s1nbo/fastcatan-agents
- Simulador fastCatan: https://github.com/s1nbo/fastcatan
- Detalles de entrenamiento: https://github.com/s1nbo/fastcatan-agents/blob/main/results/training.md
