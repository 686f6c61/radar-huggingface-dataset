# SUNGWOONHW/connectailab-rl-SUNGWOONHWANG-humanoid-v4

## Resumen

connectailab-rl-SUNGWOONHWANG-humanoid-v4 es un agente de aprendizaje por refuerzo entrenado con PPO (Stable-Baselines3) sobre el entorno `Humanoid-v5` de MuJoCo/Gymnasium. No se trata de un modelo de lenguaje, sino de una política neuronal que controla los 17 actuadores de torque de un humanoide simulado a partir de observaciones sensoriales de 348 dimensiones. El objetivo del autor es conseguir una marcha bípeda dinámica y estable, con sincronización de balanceo cruzado de brazos y piernas similar a la humana.

El desarrollo se atribuye al usuario de Hugging Face SUNGWOONHW, ingeniero de diseño de componentes de automoción en SUBARU (Gunma, Japón), en el contexto del curso de IA de refuerzo "AI CITY BUILDERS" del CONNECT AI LAB. La innovación principal declarada es un currículo de entrenamiento en cinco fases que va desde el bloqueo del tren superior hasta el jogging dinámico a 1,5 m/s, pasando por la introducción de una recompensa de contrabalanceo brazo-pierna.

El modelo es relevante como referencia reproducible de entrenamiento por currículo en control continuo con PPO, y como ejemplo de política de locomoción bípeda que, según la model card, completa 300 fotogramas (10 s a 30 fps) sin caídas ni reseteos. El repositorio tiene 74 descargas y un tamaño de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados junto con la documentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal densa 512 x 512 con activación Tanh (política y función de valor), entrenada con PPO |
| Parametros totales | no disponible (no se indica el recuento exacto de pesos en la informacion proporcionada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; los pesos de SB3 suelen distribuirse en formato PyTorch) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | no disponible (librería declarada: stable-baselines3; el tamaño del repo es 0,0 GB) |

## Arquitectura y entrenamiento

La política es una red fully-connected de dos capas ocultas de 512 unidades con Tanh, que mapea observaciones de 348 dimensiones a 17 acciones de torque continuo. El entrenamiento usa PPO de Stable-Baselines3 con 16 entornos en paralelo (SubprocVecEnv), `n_steps` de 1024, minibatch de 256, 10 épocas por actualización, clip range de 0,2, coeficiente de entropía de 0,0006 y learning rate de 2,0e-4 con decaimiento lineal. El entorno es `Humanoid-v5` de Gymnasium/MuJoCo, con velocidad objetivo de 1,5 m/s.

El elemento diferencial es el currículo de cinco fases, con un total declarado de 4,5 millones de pasos: (1) 1M pasos con el tren superior bloqueado (`lock_upper_body=True`) para forzar la formación de la zancada con caderas y rodillas; (2) 1M pasos con los 17 motores desbloqueados e introducción de una recompensa de balanceo cruzado (pierna izquierda adelante con brazo derecho y viceversa); (3) 500k pasos de ajuste fino de esa recompensa, alcanzando una tasa de sincronización del 74,2 %; (4) 1M pasos con criterio de terminación relajado a un margen biomecánico de 26° para aprender recuperación dinámica; y (5) 1M pasos con velocidad objetivo elevada y zancada ampliada. No se documenta uso de RLHF, DPO ni datos supervisados, al tratarse de RL puro en simulación.

## Capacidades

- Control continuo de 17 articulaciones de un humanoide simulado en MuJoCo `Humanoid-v5`.
- Locomoción bípeda erguida con sincronización de balanceo cruzado brazo-pierna (tasa declarada del 73,4 %).
- Recuperación dinámica de equilibrio: tolera inclinaciones de hasta 26° antes de la terminación del episodio.
- Marcha continua sin reseteos durante 300 fotogramas (10 s a 30 fps), según la model card.
- Velocidad punta declarada de 2,00 m/s y velocidad media de 0,63-0,74 m/s; zancada máxima de 32,6 cm.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo: sirve como referencia reproducible de un currículo de cinco fases con PPO sobre `Humanoid-v5`, útil para comparar estrategias de recompensa y programación de fases.
- Estudio de recompensas de estilo humano: la recompensa de contrabalanceo brazo-pierna permite analizar cómo se induce una coordinación biomecánica concreta sin datos de demostración.
- Benchmark de estabilidad en control continuo: la métrica de 300 fotogramas sin caída y el margen de 26° sirven para evaluar políticas de locomoción bípeda.
- Transferencia sim-to-real como línea de trabajo: la política podría servir de base para experimentos de robustez (dominio aleatorizado, ruido en observaciones) antes de cualquier despliegue físico, aunque el autor no documenta esta validación.
- Docencia y divulgación: ejemplo didáctico de entrenamiento por currículo en el marco del curso CONNECT AI LAB, con hiperparámetros y curva de aprendizaje publicados.
- Pruebas de infraestructura de RL: con 16 entornos paralelos y una política pequeña, es útil para validar pipelines de entrenamiento con Stable-Baselines3 y MuJoCo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas de entrenamiento y evaluación, recogidas en la siguiente tabla:

| Metrica | Valor declarado |
|---|---|
| Recompensa de evaluación máxima | 3.078,39 |
| Recompensa de evaluación en fase 4 | 2.696 |
| Fotogramas sin caída | 300 (10 s a 30 fps) |
| Velocidad máxima instantánea | 2,00 m/s |
| Velocidad media | 0,63-0,74 m/s |
| Zancada máxima adelante-atrás | 32,6 cm |
| Sincronización de balanceo cruzado | 73,4 % |
| Ángulo de la columna | 9,18° |
| Anchura de la pelvis en la zancada | 29,4 cm |

## Requisitos de hardware

- Inferencia muy ligera: una red 512 x 512 con 348 entradas y 17 salidas ocupa del orden de unos pocos MB en FP32; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se requiere GPU dedicada; una RTX 3060 o superior acelera el entrenamiento, pero la inferencia funciona en CPU sin problema.
- Entrenamiento: los 4,5 millones de pasos con 16 entornos MuJoCo paralelos se benefician de una GPU de gama media-alta (RTX 3090/4090, A100) y de una CPU con suficientes núcleos para `SubprocVecEnv`.
- Despliegue: carga mediante Stable-Baselines3 (`PPO.load`) con Gymnasium y MuJoCo instalados; no aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Parámetros de red | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-SUNGWOONHWANG-humanoid-v4 | MuJoCo Humanoid-v5 | PPO con currículo de 5 fases | 512 x 512 Tanh | no disponible | Hugging Face (74 descargas) |
| Políticas PPO de referencia de Stable-Baselines3 RL Zoo | MuJoCo Humanoid-v4/v5 | PPO estándar | 256 x 256 o 512 x 512 | MIT (código) | GitHub, Hugging Face |
| Políticas de locomoción de MuJoCo Playground / Brax | MuJoCo, MJX | PPO en JAX | variables | Apache 2.0 (código) | GitHub |

La comparación cuantitativa de recompensas entre estos proyectos no es fiable porque las recompensas dependen de la versión del entorno y de las modificaciones de recompensa; no se dispone de datos comparables publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Es una política de RL específica del entorno `Humanoid-v5`; no es un modelo de lenguaje ni un modelo generalista, y no puede reutilizarse fuera de ese entorno sin reentrenamiento.
- No hay validación sim-to-real documentada: los resultados de 2,00 m/s y 300 fotogramas sin caída corresponden exclusivamente a simulación.
- Las métricas provienen de la propia model card del autor y no han sido verificadas de forma independiente.
- El tamaño del repositorio es de 0,0 GB, por lo que no está confirmado que los pesos entrenados estén efectivamente publicados; conviene comprobar los archivos antes de intentar cargarlo.
- La licencia no está indicada, lo que impide confirmar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- No se documentan sesgos de género, raza u otros, pero al ser un agente de control físico no aplican sesgos lingüísticos; sí puede heredar sesgos del diseño de la función de recompensa (por ejemplo, una marcha concreta considerada "correcta").
- No hay información sobre robustez frente a perturbaciones externas, cambios de masa, fricción o ruido sensorial.
- El modelo depende de la versión exacta de Gymnasium, MuJoCo y Stable-Baselines3; cambios de versión pueden alterar el comportamiento de la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SUNGWOONHW/connectailab-rl-SUNGWOONHWANG-humanoid-v4
- Vídeo de la marcha de 10 s: https://huggingface.co/SUNGWOONHW/connectailab-rl-SUNGWOONHWANG-humanoid-v4/resolve/main/replay.mp4
- Curva de aprendizaje: https://huggingface.co/SUNGWOONHW/connectailab-rl-SUNGWOONHWANG-humanoid-v4/resolve/main/learning_curve.png
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium Humanoid-v5: https://gymnasium.farama.org/environments/mujoco/humanoid/
- MuJoCo: https://mujoco.org/
- CONNECT AI LAB: no disponible (no se proporciona URL en la informacion disponible)
