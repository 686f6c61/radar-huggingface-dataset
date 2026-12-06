# VicMont2/ppo-LunarLander-v3

## Resumen

VicMont2/ppo-LunarLander-v3 es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno LunarLander-v3 de Gymnasium, haciendo uso de la librería stable-baselines3. Lo publica el usuario VicMont2 en Hugging Face y su propósito es resolver la tarea de control continuo de un módulo de aterrizaje lunar: aplicar empuje en dos dimensiones para posar la nave suavemente sobre la plataforma entre dos banderas.

No se trata de un modelo de lenguaje ni de un transformer generativo, sino de una política neuronal de pequeña escala que mapea observaciones del entorno (8 dimensiones continuas) a acciones discretas. Por tanto, su relevancia es acotada: sirve como referencia educativa y como ejemplo reproducible de un agente PPO con un retorno medio declarado de 258,51 ± 19,58, suficiente para considerarse resuelto el entorno (el umbral habitual de resolución de LunarLander es 200).

El repositorio es de tamaño 0,0 GB, con 86 descargas y sin likes, y la model card está prácticamente vacía (el bloque de uso contiene un "TODO" sin completar). La información disponible sobre arquitectura interna, hiperparámetros y proceso de entrenamiento es muy limitada, por lo que muchos campos de esta ficha se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para PPO (stable-baselines3); capas y tamaños no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL con observación de 8 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (no se documenta cuantización) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | pesos de stable-baselines3 (formato .zip de SB3, según la convención de la librería); no confirmado en la model card |

## Arquitectura y entrenamiento

El agente emplea PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad (clipped surrogate objective) y optimización mediante actor-crítico. La implementación es la de stable-baselines3, que por defecto usa una red MLP con dos capas ocultas de 64 unidades para política y valor, aunque los hiperparámetros concretos de este entrenamiento (learning rate, número de pasos, coeficiente de entropía, número de entornos en paralelo, semilla) no se documentan en la model card.

El entorno LunarLander-v3 es un problema de control con espacio de observación continuo de 8 dimensiones y espacio de acciones discreto de 4 valores (no hacer nada, encender motor izquierdo, encender motor principal, encender motor derecho). La recompensa combina proximidad al punto de aterrizaje, velocidad, ángulo, contacto con el suelo y consumo de combustible. No hay información sobre el número total de timesteps de entrenamiento, la composición de episodios ni si se aplicaron técnicas adicionales como normalización de observaciones o currículo. Tampoco se documenta ninguna innovación técnica más allá del uso estándar de PPO.

## Capacidades

- Control de un módulo de aterrizaje lunar en el entorno LunarLander-v3 mediante acciones discretas de empuje.
- Política entrenada para maximizar recompensa acumulada; retorno medio declarado de 258,51 ± 19,58.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso en el sentido de agentes LLM; su "razonamiento" es la política reactiva paso a paso.
- Sin capacidades multilingües, de visión, audio ni modo de pensamiento.
- Uso esperado exclusivamente mediante la API de stable-baselines3 (`model.predict(obs)`).

## Casos de uso

- Referencia educativa en cursos de aprendizaje por refuerzo: permite cargar el agente con `load_from_hub` y reproducir la curva de recompensa para ilustrar PPO en un entorno clásico de control.
- Baseline de comparación: sirve como punto de partida para comparar variantes de PPO, SAC o DQN sobre LunarLander-v3 con el mismo protocolo de evaluación.
- Pruebas de infraestructura de RL: útil para validar pipelines de entrenamiento, registro de modelos en Hugging Face y evaluación automática con `evaluate` de SB3.
- Demostración de integración Hugging Face + stable-baselines3: ejemplo mínimo para enseñar cómo se publica y se recupera un agente desde el Hub.
- Docencia de evaluación estadística: el intervalo ± 19,58 sobre varias semillas permite discutir varianza y significancia en RL.
- Prototipado de entornos de simulación física: como política de referencia al desarrollar wrappers o variantes de LunarLander con perturbaciones.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| PPO | LunarLander-v3 | mean_reward | 258,51 ± 19,58 |

No se han publicado otros resultados de benchmarks en la información disponible. El umbral convencional de resolución de LunarLander-v3 es 200 de retorno medio, por lo que el valor declarado supera ese umbral, aunque al no estar verificado conviene reproducirlo antes de usarlo como referencia.

## Requisitos de hardware

- Inferencia en CPU: suficiente; la política es una MLP pequeña y el coste por paso es despreciable.
- VRAM estimada: inferior a 1 GB en cualquier GPU moderna; no requiere GPU dedicada.
- GPU recomendadas: ninguna en particular; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) sirve para entrenar o evaluar.
- Cabe en cualquier GPU consumer y también en entornos sin GPU.
- Opciones de despliegue: stable-baselines3 (carga directa del .zip), `huggingface_sb3` para descarga desde el Hub, y Gymnasium para el entorno. No aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del bucle de simulación de Gymnasium más que del modelo.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VicMont2/ppo-LunarLander-v3 | PPO | LunarLander-v3 | 8 dimensiones | no disponible | Hugging Face |
| Agentes PPO de referencia de stable-baselines3 RL Zoo | PPO | LunarLander-v3 | 8 dimensiones | MIT (código) | GitHub / RL Zoo |
| Agentes DQN sobre LunarLander-v2/v3 | DQN | LunarLander | 8 dimensiones | MIT (código) | GitHub / RL Zoo |

No se dispone de datos de rendimiento comparables publicados en la información proporcionada para los agentes alternativos; la comparación se limita a algoritmo, entorno y disponibilidad.

## Limitaciones y advertencias

- La model card está incompleta: el bloque de uso contiene un "TODO" y no hay instrucciones reproducibles.
- El resultado de 258,51 ± 19,58 está marcado como no verificado (`verified: false`); puede no reproducirse con otras semillas o versiones de Gymnasium.
- La licencia no está declarada, lo que impide asumir uso comercial sin consultar al autor.
- Es específico de LunarLander-v3: no generaliza a otros entornos ni tareas.
- No hay información sobre sesgos, alucinación (no aplica) ni robustez frente a perturbaciones del entorno.
- Dependencia de versiones concretas de stable-baselines3 y Gymnasium; cambios de API pueden romper la carga.
- Sin documentación de hiperparámetros ni de semillas, la reproducibilidad del entrenamiento no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VicMont2/ppo-LunarLander-v3
- stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- huggingface_sb3: https://github.com/huggingface/huggingface_sb3
- Entorno LunarLander-v3 (Gymnasium): https://gymnasium.farama.org/environments/box2d/lunar_lander/
- RL Zoo de stable-baselines3: https://github.com/DLR-RM/rl-baselines3-zoo
