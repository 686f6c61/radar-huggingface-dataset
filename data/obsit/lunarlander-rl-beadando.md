# Obsit/lunarlander-rl-beadando

## Resumen

`Obsit/lunarlander-rl-beadando` es un repositorio de artefactos de aprendizaje por refuerzo (RL) para el entorno `LunarLander-v3` de Gymnasium, publicado por el usuario Obsit como entrega academica ("beadando" significa tarea o entrega en hungaro). No es un modelo de lenguaje: contiene politicas entrenadas con algoritmos DQN y PPO de Stable Baselines3, empaquetadas en ficheros `.zip` que se cargan con `PPO.load()` o `DQN.load()`.

El repositorio incluye variantes por semilla (`dqn_base*.zip`, `ppo_base*.zip`), checkpoints del mejor modelo intermedio (`dqn_base*_best.zip`) y una variante de PPO con penalizacion temporal (`ppo_timepen*.zip`, recompensa original menos 0,05 por paso). El objetivo es resolver el problema de control de un modulo lunar en 2D con acciones discretas (no hacer nada, encender motor principal, encender motores laterales).

Su relevancia es limitada fuera del ambito docente: se trata de un ejercicio de asignatura con 0 descargas, 0 likes y sin model card tecnica detallada. Resulta util como referencia para reproducir experimentos basicos de DQN y PPO en LunarLander-v3 con Stable Baselines3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de RL (DQN y PPO) entrenadas con Stable Baselines3 sobre redes neuronales MLP; arquitectura exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | Ficheros `.zip` de Stable Baselines3 (`dqn_base*.zip`, `dqn_base*_best.zip`, `ppo_base*.zip`, `ppo_timepen*.zip`) |

## Arquitectura y entrenamiento

El repositorio agrupa politicas entrenadas con dos algoritmos de RL profundo: DQN (Deep Q-Network, off-policy, con red Q y probablemente replay buffer y red objetivo) y PPO (Proximal Policy Optimization, on-policy, con funcion de valor y politica separadas). Ambos se ejecutan sobre el entorno `LunarLander-v3` de Gymnasium, que expone un espacio de observaciones continuo de 8 dimensiones y un espacio de acciones discretas de 4 valores.

Segun la model card, existen variantes por semilla para ambos algoritmos, checkpoints del "mejor modelo" durante el entrenamiento en DQN y una configuracion de PPO con penalizacion de -0,05 por paso (`ppo_timepen*`). No se especifican hiperparametros, numero de pasos de entrenamiento, arquitectura de las redes (capas y unidades), tasas de aprendizaje ni curvas de recompensa. Tampoco se documenta si se aplico normalizacion de observaciones o recompensas.

## Capacidades

- Control de un agente en el entorno `LunarLander-v3` con acciones discretas (no-op, motor principal, motor lateral izquierdo, motor lateral derecho).
- Carga directa mediante `stable_baselines3`: `PPO.load("ppo_base.zip")` o `DQN.load("dqn_base.zip")`.
- Evaluacion por semilla: los ficheros `*base*.zip` corresponden a distintas semillas de entrenamiento.
- Seleccion de checkpoint intermedio en DQN mediante los ficheros `dqn_base*_best.zip`.
- Variante con coste por paso en PPO (`ppo_timepen*.zip`) para experimentar con trade-off entre recompensa y eficiencia temporal.
- No soporta generacion de texto, codigo, vision, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Docencia de aprendizaje por refuerzo: usar los ficheros `ppo_base.zip` y `dqn_base.zip` como punto de partida para que estudiantes comparen DQN y PPO en un mismo entorno sin entrenar desde cero.
- Reproduccion de experimentos: cargar cada variante por semilla y medir la varianza de la recompensa final entre semillas, evaluando la estabilidad de cada algoritmo.
- Estudio de checkpoints intermedios: los ficheros `dqn_base*_best.zip` permiten analizar el efecto de guardar el mejor modelo durante el entrenamiento frente al modelo final.
- Analisis de penalizacion temporal: comparar `ppo_base*.zip` con `ppo_timepen*.zip` para estudiar como un coste de -0,05 por paso modifica la politica aprendida y la duracion de los episodios.
- Integracion en pipelines de evaluacion con Stable Baselines3: cargar los `.zip` en scripts de evaluacion (`model.predict(obs)`) para generar metricas de recompensa media y desviacion estandar por episodio.
- Referencia para entornos Gymnasium: usar el repositorio como plantilla de estructura de entrega (ficheros por algoritmo, por semilla y por criterio de seleccion) en proyectos academicos similares.
- Baseline en investigacion aplicada: emplear estas politicas como linea base de DQN/PPO en LunarLander-v3 antes de probar algoritmos mas avanzados (SAC, TD3, A2C).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la recompensa es la "original" para `dqn_base*`, `dqn_base*_best` y `ppo_base*`, y "original − 0,05 / paso" para `ppo_timepen*`, sin valores numericos de recompensa media ni curvas de aprendizaje.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tipo de entorno (observaciones de 8 dimensiones, redes MLP pequenas) la inferencia es viable en CPU.
- GPU recomendadas: no se requiere GPU para inferencia; cualquier CPU moderna es suficiente. Para reentrenamiento, una GPU consumer (por ejemplo, RTX 3060 o superior) acelera el muestreo, aunque LunarLander-v3 es un entorno ligero que suele entrenarse en CPU en tiempos razonables.
- Cabe en GPU consumer: si, aunque no es necesario; el cuello de botella es la simulacion del entorno, no la red.
- Opciones de despliegue: `stable_baselines3` sobre Python con Gymnasium; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Obsit/lunarlander-rl-beadando | Politicas RL (DQN, PPO) para LunarLander-v3 | No disponible | No aplica | No disponible | No disponible | Hugging Face, 0 descargas |
| Modelos RL de referencia en Stable Baselines3 RL Zoo | Politicas RL para entornos Gymnasium | No disponible | No aplica | Recompensas publicadas en RL Zoo | MIT (codigo SB3) | Repositorio RL Zoo |
| CleanRL (implementaciones DQN/PPO) | Implementaciones de algoritmos RL | No disponible | No aplica | Curvas publicadas en documentacion | MIT | GitHub |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Repositorio sin model card tecnica completa: no hay hiperparametros, arquitectura de red, numero de pasos ni curvas de recompensa, lo que impide reproducir exactamente el entrenamiento.
- Licencia no especificada: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Tamano del repo de 0,0 GB segun la plataforma, lo que sugiere que los ficheros pueden no estar disponibles o que la medicion no se ha actualizado.
- 0 descargas y 0 likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Entorno especifico: las politicas solo son validas para `LunarLander-v3` con la configuracion de observaciones y acciones de Gymnasium; no generalizan a otros entornos.
- Riesgo de sobreajuste a semillas concretas: al haber una variante por semilla, la recompensa puede variar entre ficheros y no se documenta la varianza.
- El nombre del repositorio indica que es una entrega academica ("beadando"), por lo que no debe tratarse como un artefacto mantenido ni versionado.
- No apto para produccion: no es un modelo de lenguaje ni un componente de software con garantias de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Obsit/lunarlander-rl-beadando
- Stable Baselines3 (documentacion): https://stable-baselines3.readthedocs.io/
- Gymnasium LunarLander: https://gymnasium.farama.org/environments/box2d/lunar_lander/
