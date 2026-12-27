# wuzhoujin/dqn-space-invaders

## Resumen

`wuzhoujin/dqn-space-invaders` es una política de aprendizaje por refuerzo entrenada con el algoritmo DQN (Deep Q-Network) de la librería Stable-Baselines3 para el entorno `SpaceInvadersNoFrameskip-v4` de Atari, incluido en Gymnasium mediante ale-py. El autor es el usuario de Hugging Face `wuzhoujin`, y el repositorio se publicó el 27 de diciembre de 2026 con 0 descargas y 0 likes. El modelo resuelve la tarea concreta de jugar a Space Invaders a partir de píxeles: la red recibe cuatro fotogramas en escala de grises de 84 × 84 y emite una acción discreta del entorno.

La relevancia es acotada: no es un modelo de lenguaje ni un sistema generalista, sino un artefacto reproducible de investigación y docencia en RL profundo. Su interés técnico está en que demuestra un flujo completo de entrenamiento, selección de checkpoint por validación y evaluación con semillas independientes, con pesos exportados en SafeTensors (1.687.206 parámetros) en lugar del formato `.zip` habitual de Stable-Baselines3, lo que facilita la inspección y la carga desde otros frameworks. Se enmarca en el curso de Deep RL de Hugging Face (Unidad 3) y su uso previsto es la experimentación en el simulador indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red Q profunda (DQN) sobre CNN con entrada de 4 fotogramas apilados en escala de grises de 84 × 84 (detalles de capas no disponibles) |
| Parametros totales | 1.687.206 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observación de 4 fotogramas apilados de 84 × 84 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | SafeTensors (red Q online) |
| Libreria / pipeline | stable-baselines3 / reinforcement-learning |
| Entorno | SpaceInvadersNoFrameskip-v4 |

## Arquitectura y entrenamiento

Es un agente DQN estándar de Stable-Baselines3: una red convolucional que procesa 4 fotogramas en escala de grises de 84 × 84 apilados como observación y produce valores Q para las acciones discretas de `SpaceInvadersNoFrameskip-v4`. El repositorio no detalla el número de capas convolucionales ni la dimensión de la cabeza fully-connected, aunque el total de parámetros (1.687.206) es coherente con la CNN CnnPolicy por defecto de SB3 para Atari. El archivo SafeTensors contiene únicamente la red Q online, que el script de evaluación importa en una instancia nueva de DQN para inferencia.

El entrenamiento se describe en dos fases: una red inicial entrenada durante 15.000 decisiones y una ejecución posterior de un millón de decisiones con replay buffer nuevo y estado de Adam reiniciado. El checkpoint final se seleccionó por validación a las 525.000 decisiones adicionales. La evaluación usó cinco semillas independientes con 5.000 decisiones greedy cada una; las puntuaciones incluyen solo partidas completas y emplean retornos brutos antes del recorte de recompensa (reward clipping). El autor advierte de que algunas trayectorias se repiten entre evaluaciones.

## Capacidades

- Control de un agente en el videojuego Atari Space Invaders a partir de píxeles (observaciones de 4 × 84 × 84 en escala de grises).
- Política determinista en modo greedy para inferencia reproducible.
- Exportación en SafeTensors para inspección de pesos y carga en frameworks distintos de Stable-Baselines3.
- Evaluación reproducible con semillas fijas mediante `evaluate.py` y `evaluation.json`.
- No soporta generación de texto, código, visión genérica, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción didáctica de la Unidad 3 del curso Deep RL de Hugging Face: el repositorio incluye script de evaluación y versiones fijadas de dependencias (SB3 2.9.2, Gymnasium 1.1.1, ale-py 0.12.1, PyTorch 2.11, NumPy 2.2.3), lo que permite replicar el experimento en un aula o taller.
- Línea base de comparación en investigación en Atari: sirve como referencia de retorno medio (882,69) frente a variantes como Double DQN, Rainbow o PPO en el mismo entorno.
- Auditoría y análisis de pesos: al estar en SafeTensors se pueden cargar en PyTorch puro para estudiar filtros convolucionales o comparar con checkpoints propios.
- Integración en pipelines de evaluación automatizada: el script `evaluate.py` puede encadenarse en CI para verificar que un cambio de entorno o de versión de ale-py no degrada el retorno.
- Estudio de variabilidad de semillas: los cinco seeds con retornos por episodio del `evaluation.json` permiten analizar varianza y estabilidad de la política.
- Prototipo de entrenamiento DQN desde cero: el flujo descrito (15.000 decisiones iniciales, reinicio de replay y Adam, selección por validación a 525.000 pasos) se puede adoptar como receta para otros entornos de Atari.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| Mean reward (Media) | 882.69230769 |
| Desviacion estandar (poblacional) | 218.73425556 |
| Media menos SD | 663.9581 |
| Episodios evaluados | 13 |
| Semillas de test | 5 (5.000 decisiones greedy por semilla) |

No se han publicado otros resultados de benchmarks (por ejemplo, comparación con puntuaciones humanas o con otros algoritmos) en la información disponible. El autor advierte de que ejecuciones de entrenamiento repetidas o cambios en la versión del entorno pueden producir resultados distintos, y de que algunas trayectorias de evaluación se repiten.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; la red tiene 1,69 M de parámetros en float32 (unos 6,75 MB de pesos) y la entrada por paso es un tensor de 1 × 4 × 84 × 84.
- GPU recomendadas: cualquier GPU consumer sirve; el cuello de botella real es la emulación del entorno Atari (CPU), no la inferencia de la red. Una RTX 4090 o A100 no aportan ventaja significativa frente a una GPU de gama media o incluso CPU.
- Cabe en cualquier GPU consumer y también en CPU para inferencia; el entrenamiento completo (un millón de decisiones) es viable en GPU consumer en tiempos del orden de horas a días según hardware, aunque no se publican cifras.
- Opciones de despliegue: Stable-Baselines3 2.9.2 con PyTorch 2.11 y SafeTensors, usando el script `evaluate.py` sobre un entorno Gymnasium 1.1.1 + ale-py 0.12.1 con OpenCV. No hay soporte para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entorno | Retorno medio | Licencia |
|---|---|---|---|---|---|
| wuzhoujin/dqn-space-invaders | DQN (SB3) | 1.687.206 | SpaceInvadersNoFrameskip-v4 | 882,69 ± 218,73 | No disponible |
| Política SB3 por defecto DQN/CnnPolicy | DQN (SB3) | ~1,69 M | Atari NoFrameskip | No disponible | MIT (SB3) |
| Agentes de referencia del curso Deep RL (Unidad 3) | DQN (SB3) | ~1,69 M | SpaceInvadersNoFrameskip-v4 | No disponible | No disponible |

No se dispone de resultados publicados de variantes como Double DQN, Rainbow o PPO en este mismo entorno dentro de la información proporcionada; cualquier comparación numérica con ellas sería especulativa.

## Limitaciones y advertencias

- Ámbito estrictamente limitado a `SpaceInvadersNoFrameskip-v4`; no generaliza a otros juegos ni a tareas fuera del simulador.
- Evaluación con solo 13 episodios y 5 semillas: la desviación estándar de 218,73 es alta en relación con la media de 882,69, por lo que la estimación tiene incertidumbre considerable.
- El autor declara que algunas trayectorias se repiten y que el resultado proviene de una única política entrenada, sin réplicas de entrenamiento.
- Los resultados del model-index están marcados como no verificados.
- Licencia no disponible: no puede asumirse permiso de uso comercial ni redistribución de los pesos sin consultar al autor.
- La reproducción depende de versiones concretas de las dependencias (SB3 2.9.2, Gymnasium 1.1.1, ale-py 0.12.1, PyTorch 2.11, NumPy 2.2.3); cambios de versión del entorno Atari pueden alterar los retornos.
- El archivo SafeTensors contiene solo la red Q online; no incluye el target network ni el optimizador necesarios para reanudar el entrenamiento.
- Sesgos y riesgo de alucinación no aplican como en modelos de lenguaje, pero el agente puede explotar peculiaridades del simulador (comportamientos degenerados o no naturales) que reduzcan su robustez ante variaciones del entorno.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/wuzhoujin/dqn-space-invaders
- Curso de Deep RL de Hugging Face, Unidad 3: https://huggingface.co/learn/deep-rl-course/en/unit3/hands-on
- Repositorio de Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Repositorio de Gymnasium: https://github.com/Farama-Foundation/Gymnasium
- Repositorio de ale-py: https://github.com/Farama-Foundation/Arcade-Learning-Environment
- Paper de DQN (Mnih et al., Nature 2015): https://www.nature.com/articles/nature14236
