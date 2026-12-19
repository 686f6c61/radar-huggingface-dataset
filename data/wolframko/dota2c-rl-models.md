# wolframko/dota2c-rl-models

## Resumen

`dota2c-rl-models` es un repositorio de checkpoints de politicas entrenadas con PPO (Proximal Policy Optimization) para el simulador de Dota 2 `dota2.c`, escrito en C++/CUDA por el mismo autor (Wolframko). No se trata de un modelo de lenguaje, sino de un conjunto de pesos de redes neuronales destinados a inferencia en un entorno de aprendizaje por refuerzo, empaquetados como ficheros `.pt` de PyTorch.

El repositorio incluye tres checkpoints: uno para el escenario 1v1 Shadow Fiend Mid entrenado en la fase G4, un baseline PPO para el mismo escenario y otro para el modo 5v5 macro. Su relevancia radica en que acompaña a un simulador ligero y determinista de Dota 2 orientado a investigacion en RL, lo que permite reproducir entrenamientos y evaluar agentes sin depender del cliente oficial del juego.

El repo fue creado el 18 de diciembre de 2026, ocupa 0.0 GB segun la metadata de Hugging Face, no registra descargas ni likes y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal de politica PPO en PyTorch; no se especifica topologia) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

Los checkpoints corresponden a politicas entrenadas mediante PPO, un algoritmo de RL on-policy con clipping de la ratio de probabilidad. El entorno de entrenamiento es `dota2.c`, un simulador de Dota 2 en C++/CUDA, y la version del juego referenciada es el parche 7.42. Se publican tres variantes: `dota2c_sf_grandmaster_g4_best.pt` (1v1 Shadow Fiend Mid, fase G4), `dota2c_sf_ppo_best.pt` (baseline PPO para el mismo escenario) y `dota2c_5v5_ppo_best.pt` (5v5 macro).

No se proporcionan en la informacion disponible datos sobre la arquitectura concreta de la red (capas, dimensiones, tipo de encoder de observaciones), el numero de pasos de entrenamiento, el tamano del dataset de rollouts, la funcion de recompensa ni si se aplicaron tecnicas adicionales como GAE, normalizacion de ventajas o curricula. Tampoco se detalla que distingue la fase "G4" del baseline PPO.

## Capacidades

- Inferencia de politica para control de heroes en el simulador `dota2.c`.
- Escenario 1v1 Shadow Fiend Mid (dos checkpoints: baseline PPO y G4).
- Escenario 5v5 macro (un checkpoint).
- Salida de acciones compatible con el entorno `dota2.c` (no se detalla el espacio de acciones).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingues.
- No se documentan capacidades de vision, audio ni agentes multi-paso fuera del bucle de RL.

## Casos de uso

- Investigacion en RL para MOBA: usar los checkpoints como punto de partida para reproducir resultados o comparar algoritmos (PPO baseline frente a G4) en el escenario 1v1 Shadow Fiend Mid.
- Entrenamiento de agentes propios: cargar `dota2c_sf_ppo_best.pt` como inicializacion y continuar el entrenamiento con recompensas o curricula modificados en `dota2.c`.
- Evaluacion de simuladores: medir el rendimiento de `dota2.c` como entorno de RL ejecutando los checkpoints publicados y comparando metricas de win rate o recompensa acumulada.
- Benchmarking de algoritmos de RL: emplear los tres checkpoints como linea base para comparar PPO con otros metodos (SAC, IMPALA, etc.) en los mismos escenarios.
- Docencia y prototipado: disponer de politicas ya entrenadas para demostrar conceptos de RL en un entorno de juego con reglas conocidas (parche 7.42).
- Desarrollo de herramientas de analisis de partidas: ejecutar los agentes en el simulador para generar trazas y estudiar decisiones macro en 5v5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no publicarse la arquitectura ni el numero de parametros, no puede estimarse; los ficheros `.pt` se distribuyen en un repo de 0.0 GB segun la metadata, lo que sugiere pesos pequenos, pero no es un dato concluyente.
- GPU recomendadas: no disponible. El simulador `dota2.c` usa C++/CUDA, por lo que se requiere una GPU compatible con CUDA para ejecutar el entorno; no se especifica modelo minimo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) e integracion con el simulador `dota2.c`; no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) porque no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de RL para Dota 2 con checkpoints publicados en Hugging Face. Como referencia cualitativa, existen proyectos como OpenAI Five (no publicado como pesos abiertos) y entornos como Gym-Atari o PettingZoo, pero no son directamente comparables en escenario ni en formato de distribucion.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial y la redistribucion de los checkpoints quedan sin marco legal explicito.
- Los checkpoints estan ligados a una version concreta del simulador (`dota2.c`) y al parche 7.42; cambios en el entorno pueden invalidar las politicas.
- No se documenta la arquitectura ni el espacio de observaciones/acciones, lo que dificulta la reutilizacion fuera del simulador original.
- No hay informacion sobre sesgos, alucinacion o limitaciones de contexto porque no es un modelo de lenguaje; estos conceptos no aplican.
- El repo no registra descargas ni likes y fue creado recientemente (18 de diciembre de 2026), por lo que no hay evidencia comunitaria de reproducibilidad.
- El tamano del repo figura como 0.0 GB, lo que puede indicar que los ficheros `.pt` no estan realmente subidos o que la metadata no los contabiliza; conviene verificarlo antes de depender del repositorio.
- No se especifican requisitos de version de PyTorch ni de CUDA para cargar los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/wolframko/dota2c-rl-models
- Repositorio del simulador `dota2.c`: https://github.com/Wolframko/dota2.c
