# SMONICA/ppo-LunarLander-v2

## Resumen

SMONICA/ppo-LunarLander-v2 es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) para resolver el entorno LunarLander-v2 de Gymnasium. Lo publica el usuario SMONICA en Hugging Face mediante la librería stable-baselines3, el framework de referencia para algoritmos de RL clásicos. No se trata de un modelo de lenguaje, sino de una política neuronal que controla una nave en un simulador fisico 2D.

El modelo resuelve una tarea concreta: aterrizar de forma segura el módulo lunar entre dos banderas en un terreno irregular, aplicando empuje a los motores principal y laterales. El espacio de observaciones es un vector de 8 dimensiones (posición, velocidad, ángulo, velocidad angular y contacto con el suelo) y el espacio de acciones es discreto con 4 opciones (no hacer nada, encender motor principal, encender motor izquierdo, encender motor derecho).

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo de agente PPO entrenado para un benchmark clásico de RL, útil para reproducir experimentos, comparar hiperparámetros o integrar en pipelines de evaluación de stable-baselines3. El autor declara una recompensa media de 232,32 ± 17,48 en el entorno, por encima del umbral de resolución habitual (200), lo que indica que la política ha aprendido a aterrizar de forma estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal fully-connected (política y función de valor) entrenada con PPO |
| Parametros totales | no disponible (no declarado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control, no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de stable-baselines3 (archivo .zip con la política serializada) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad (clipped surrogate objective) que estabiliza las actualizaciones respecto a policy gradient vanilla. La política es una red neuronal densa que mapea el vector de 8 observaciones a una distribución categórica sobre 4 acciones; la función de valor comparte o no tronco según la configuración de stable-baselines3. No hay datos en la model card sobre el número de capas, unidades por capa, tasa de aprendizaje, número de timesteps de entrenamiento ni composición del dataset de experiencias (rollouts).

No se documenta si hubo ajuste fino, curriculum learning, normalización de observaciones o recompensas modificadas. La model card incluye una sección "Usage" con código incompleto (marcada como TODO), lo que limita la reproducibilidad directa sin consultar la documentación de stable-baselines3 y huggingface_sb3.

## Capacidades

- Control de políticas en entornos de RL con espacio de acciones discreto (LunarLander-v2).
- Aterrizaje autónomo de un módulo lunar 2D en el simulador de Gymnasium.
- Inferencia rápida: la política es una red pequeña, ejecutable en CPU sin GPU.
- Integración con stable-baselines3 para evaluación, reentrenamiento o comparación de hiperparámetros.
- Carga desde el Hub mediante huggingface_sb3.load_from_hub.
- No soporta tool calling, function calling, agentes multi-step basados en lenguaje, capacidades multilingües ni visión.
- No dispone de modo thinking ni de razonamiento simbólico más allá de la política entrenada.

## Casos de uso

- Reproducción de experimentos de RL: cargar el agente con load_from_hub y evaluar la recompensa media en LunarLander-v2 para validar pipelines de entrenamiento o comparar con nuevas ejecuciones de PPO.
- Docencia y formación: ejemplo mínimo de agente PPO entrenado que ilustra el ciclo observación-acción-recompensa en un entorno físico 2D, útil en cursos de aprendizaje por refuerzo.
- Baseline para comparación de algoritmos: usar esta política como referencia frente a A2C, DQN o SAC en el mismo entorno para medir diferencias de rendimiento y estabilidad.
- Pruebas de infraestructura de RL: validar sistemas de logging, evaluación y despliegue de políticas en stable-baselines3 sin necesidad de entrenar desde cero.
- Investigación en transferencia: emplear la política como inicialización o punto de partida en variantes de LunarLander (viento, gravedad, terreno) para estudiar generalización.
- Demostraciones interactivas: integrar el agente en visualizaciones de Gymnasium con renderizado para mostrar el comportamiento aprendido en charlas o tutoriales.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados, `verified: false`):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| PPO | LunarLander-v2 | mean_reward | 232,32 ± 17,48 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; la política es una red densa pequeña que se ejecuta en CPU.
- GPU recomendadas: no necesaria; cualquier CPU moderna es suficiente. GPU opcional (cualquier modelo CUDA compatible) si se reentrena.
- Cabe en GPU de consumo: sí, en cualquier GPU, e incluso en CPU sin aceleración.
- Opciones de despliegue: stable-baselines3 en Python, con huggingface_sb3 para la carga desde el Hub; Gymnasium para el entorno.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño de la red, la inferencia por paso es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / parametros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SMONICA/ppo-LunarLander-v2 | PPO | LunarLander-v2 | no disponible | no disponible | Hugging Face |
| Agentes PPO de referencia de stable-baselines3 | PPO | LunarLander-v2 | no disponible | MIT (código de la librería) | Repositorio de stable-baselines3 |
| Agentes DQN para LunarLander-v2 | DQN | LunarLander-v2 | no disponible | variable según autor | Hugging Face / repositorios de RL |

No se dispone de datos comparativos de rendimiento entre estos agentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en LunarLander-v2; no generaliza a otras tareas ni entornos sin reentrenamiento.
- La recompensa declarada (232,32 ± 17,48) no está verificada por el Hub (`verified: false`); conviene reproducirla antes de usarla como referencia.
- No se especifica la licencia, lo que impide confirmar si el uso comercial está permitido.
- La model card contiene código de uso incompleto (sección "Usage" con TODO), lo que dificulta la carga directa sin consultar la documentación de stable-baselines3.
- No hay información sobre hiperparámetros, número de timesteps ni semillas, lo que limita la reproducibilidad exacta.
- Al ser un agente de RL, no tiene sesgos lingüísticos ni riesgo de alucinación en el sentido de los modelos de lenguaje, pero sí puede presentar comportamientos subóptimos en estados no vistos durante el entrenamiento.
- No apto para producción en dominios críticos sin validación adicional: la política se ha entrenado en un simulador simplificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SMONICA/ppo-LunarLander-v2
- Librería stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- Documentación de stable-baselines3: https://stable-baselines3.readthedocs.io/
- Entorno LunarLander-v2 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- huggingface_sb3: https://github.com/huggingface/huggingface_sb3
