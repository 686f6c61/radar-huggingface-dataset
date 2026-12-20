# reki05/rl-versenyauto-beadando

## Resumen

`reki05/rl-versenyauto-beadando` es un repositorio de modelos de aprendizaje por refuerzo (RL) entrenados con Stable-Baselines3 sobre un entorno propio de simulacion de carreras 2D con vista cenital (`racing_env.py`). El agente controla un coche que percibe los bordes de la pista mediante 7 sensores de distancia tipo laser y elige entre 9 acciones discretas (combinacion de volante y pedal). La recompensa premia el avance a lo largo de la pista (+100 por vuelta, -10 por salirse).

El repositorio incluye cuatro variantes entrenadas: dos con DQN y PPO sin modificaciones (`DQN_alap.zip`, `PPO_alap.zip`) y dos variantes de PPO con cambios en la funcion de recompensa y en la observacion (`PPO_jutalom.zip`, `PPO_megfigyeles.zip`). Se trata de un proyecto academico (el nombre indica "entrega" en hungaro) con fines demostrativos de RL profundo, no de un modelo de lenguaje.

Su relevancia es limitada fuera del ambito educativo: no es un modelo de proposito general, no tiene licencia declarada, no soporta idiomas ni texto y su utilidad se restringe a reproducir el entorno de simulacion y evaluar los agentes entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica/valor entrenada con DQN y PPO (Stable-Baselines3) sobre entorno Gymnasium |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | archivos `.zip` de Stable-Baselines3 (`DQN_alap.zip`, `PPO_alap.zip`, `PPO_jutalom.zip`, `PPO_megfigyeles.zip`) |

## Arquitectura y entrenamiento

Los agentes se entrenan con algoritmos de RL profundo de Stable-Baselines3: DQN (Deep Q-Network) para `DQN_alap.zip` y PPO (Proximal Policy Optimization) para las tres variantes restantes. El entorno es un simulador 2D de carrera con vista superior en el que el coche recibe 7 lecturas de sensores laser y dispone de 9 acciones discretas. La recompensa base otorga +100 por completar una vuelta y -10 por salirse de la pista.

Las variantes introducen dos modificaciones: `PPO_jutalom.zip` usa un envoltorio de recompensa (`SafeDrivingRewardWrapper`) que penaliza no mantener el centro de la pista y aplica -50 por colision; `PPO_megfigyeles.zip` usa un envoltorio de observacion (`TrackInfoObservationWrapper`) que anade direccion de la pista, distancia lateral y curva proxima. Los entrenamientos se realizaron con 200.000 pasos (DQN) y 300.000 pasos (PPO), con tiempos de entre 4,5 y 7,1 minutos por modelo. No se especifica la arquitectura exacta de las redes (capas, unidades) ni los hiperparametros.

## Capacidades

- Control de un agente en un entorno de simulacion 2D de carreras con observaciones de sensores laser.
- Seleccion de acciones discretas entre 9 combinaciones de volante y pedal.
- Generalizacion a pistas nuevas: los agentes PPO base y con recompensa modificada mantienen 0 % de colisiones en pistas no vistas durante el entrenamiento.
- Evaluacion reproducible mediante `model.predict(obs, deterministic=True)` con Stable-Baselines3.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el repositorio sirve como ejemplo completo de entrenamiento y evaluacion con Stable-Baselines3, incluyendo comparativa entre DQN y PPO y el efecto de modificar recompensas y observaciones.
- Practicas de ingenieria de recompensas: `PPO_jutalom.zip` demuestra como una penalizacion por colision y por no mantener el centro reduce la tasa de colisiones del 60 % (DQN) al 0 %.
- Estudio de diseno de observaciones: `PPO_megfigyeles.zip` permite analizar como anadir informacion de pista puede degradar el rendimiento si el agente no la explota correctamente (89 % de colisiones frente al 0 % de `PPO_alap.zip`).
- Benchmark interno de algoritmos RL: la tabla de resultados con 100 episodios de test permite comparar DQN frente a PPO en un entorno controlado.
- Prototipado de entornos Gymnasium: `racing_env.py` puede reutilizarse como base para experimentos propios de conduccion autonoma en 2D.
- Reproduccion de experimentos academicos: los archivos `.zip` y el codigo del entorno permiten replicar los resultados publicados en la model card.

## Benchmarks y rendimiento

Resultados publicados en la model card (100 episodios de test con la recompensa original):

| Metrica | DQN_alap | PPO_alap | PPO_jutalom | PPO_megfigyeles | Agente aleatorio |
|---|---:|---:|---:|---:|---:|
| Pasos de entrenamiento | 200.000 | 300.000 | 300.000 | 300.000 | no disponible |
| Tiempo de entrenamiento (min) | 7,12 | 4,52 | 4,51 | 4,84 | no disponible |
| Recompensa media | 359 | 562,33 | 552,65 | 128,64 | -9,22 |
| Desviacion de recompensa | 192,39 | 2,58 | 1,74 | 212,49 | 5,32 |
| Vueltas medias | 3,65 | 5,62 | 5,53 | 1,38 | -0,02 |
| Tasa de colision (%) | 60 | 0 | 0 | 89 | 73 |
| Tiempo medio por vuelta (pasos) | 205,15 | 195,28 | 197,67 | 188,2 | no disponible |
| Velocidad media | 2,23 | 2,38 | 2,32 | 1,62 | -0,01 |
| Pistas nuevas: vueltas medias | 3 | 5,68 | 5,59 | 1 | no disponible |
| Pistas nuevas: colisiones (%) | 66 | 0 | 0 | 91 | no disponible |

## Requisitos de hardware

- Inferencia en CPU: los agentes son redes pequenas de Stable-Baselines3 y se ejecutan en CPU sin GPU.
- GPU: no se requiere GPU para inferencia; el entrenamiento se completo en menos de 8 minutos por modelo, lo que sugiere que puede ejecutarse en CPU o en cualquier GPU consumer.
- VRAM estimada: no disponible (no se especifica el tamano de las redes).
- Despliegue: carga directa con `stable_baselines3` (`PPO.load` o `DQN.load`) junto con `racing_env.py`; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; la evaluacion de 100 episodios se realizo sin metricas de latencia publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; se trata de un proyecto academico de RL con entorno propio y no de un modelo de proposito general con alternativas publicas equivalentes.

## Limitaciones y advertencias

- Proyecto academico sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribucion.
- Entorno especifico: los agentes solo funcionan con `racing_env.py` y las observaciones para las que fueron entrenados; no son transferibles a otros dominios.
- `PPO_megfigyeles.zip` rinde peor que `PPO_alap.zip` (89 % de colisiones frente a 0 %), por lo que no debe usarse como modelo de referencia.
- `DQN_alap.zip` presenta una tasa de colision del 60 % en test y del 66 % en pistas nuevas, con alta varianza en recompensa (desviacion 192,39).
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje.
- No se especifican hiperparametros, arquitectura de red ni semillas, lo que dificulta la reproducibilidad exacta de los resultados.
- El repositorio ocupa 0,0 GB segun la metadata de Hugging Face, lo que puede indicar que los pesos no estan subidos o que el tamano es inferior al umbral de redondeo.

## Enlaces

- Hugging Face: https://huggingface.co/reki05/rl-versenyauto-beadando
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
