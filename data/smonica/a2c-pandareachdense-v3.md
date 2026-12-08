# SMONICA/a2c-PandaReachDense-v3

## Resumen

Este repositorio contiene un agente entrenado con el algoritmo A2C (Advantage Actor-Critic) sobre el entorno PandaReachDense-v3, una tarea de control robótico de brazo manipulador simulada en MuJoCo y expuesta a través de la interfaz Gymnasium. Lo publica el usuario SMONICA en Hugging Face y se distribuye como un artefacto de la librería stable-baselines3, no como un modelo de lenguaje: no genera texto, no procesa lenguaje natural y no tiene parámetros en el sentido habitual de un transformer.

El objetivo del entorno es que un brazo robótico Franka Emika Panda alcance una posición objetivo en el espacio 3D, recibiendo una recompensa densa basada en la distancia al objetivo. El agente aprende una política que mapea observaciones de estado (posiciones, velocidades y coordenadas del objetivo) a acciones de control continuo de los actuadores.

Su relevancia es la de un ejemplo reproducible de entrenamiento de RL con stable-baselines3 en un benchmark estándar de manipulación robótica. El rendimiento declarado es modesto (recompensa media de -0,28 ± 0,10), lo que sugiere un entrenamiento parcial o de referencia más que un agente optimizado. No hay información sobre arquitectura de red, hiperparámetros ni número de pasos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (agente A2C de stable-baselines3; política de red neuronal no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (artefacto de stable-baselines3, presumiblemente .zip; el repo figura con 0.0 GB) |

## Arquitectura y entrenamiento

El agente emplea el algoritmo A2C, un método actor-critic síncrono con ventaja y retornos n-pasos, implementado en stable-baselines3. La política y la función de valor se representan mediante redes neuronales multicapa, aunque la model card no detalla el número de capas, las unidades por capa ni la función de activación. El entorno PandaReachDense-v3 es una tarea de recompensa densa en la que la señal de recompensa depende de la distancia entre el efector final y el objetivo, lo que facilita el aprendizaje frente a variantes con recompensa dispersa.

No se especifican en la información disponible el número de pasos de entrenamiento, la composición del dataset (el agente aprende por interacción con el simulador, no sobre un corpus), ni si se aplicaron técnicas de estabilización como normalización de observaciones o ajuste de hiperparámetros. Tampoco se documenta ninguna innovación técnica destacable. La model card incluye una sección de uso con un bloque de código incompleto (marcado como TODO), por lo que no hay instrucciones de carga verificadas.

## Capacidades

- Control continuo de un brazo robótico simulado (Franka Emika Panda) para alcanzar una posición objetivo en 3D.
- Aprendizaje por refuerzo con recompensa densa basada en distancia al objetivo.
- Política de inferencia rápida apta para ejecución en bucle de simulación.
- Integración con el ecosistema stable-baselines3 y huggingface_sb3 para carga del agente.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso en el sentido de razonamiento simbólico; su "multi-paso" es el bucle de control del entorno.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- No genera texto ni código.

## Casos de uso

- Reproducción de referencia en RL: sirve como punto de partida para comparar variantes de A2C, PPO o SAC sobre PandaReachDense-v3, cargando el agente con huggingface_sb3 y evaluándolo con el mismo entorno.
- Docencia y formación: útil en cursos de aprendizaje por refuerzo para ilustrar el flujo completo de entrenamiento, publicación y carga de un agente con stable-baselines3.
- Pruebas de infraestructura de simulación: permite validar pipelines de MuJoCo, Gymnasium y control robótico antes de escalar a tareas más complejas como PickAndPlace.
- Baseline para investigación en manipulación: ofrece una recompensa media de referencia (-0,28 ± 0,10) contra la que medir mejoras de nuevos algoritmos o ajustes de hiperparámetros.
- Integración en entornos de evaluación automatizada: puede incorporarse a suites que ejecuten agentes preentrenados y registren métricas de recompensa de forma estandarizada.
- Prototipado de control robótico en simulación: sirve para experimentar con políticas de alcance antes de transferir conceptos a entornos con recompensa dispersa o con mayor dimensión de estado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| A2C | PandaReachDense-v3 | mean_reward | -0,28 +/- 0,10 |

No se han publicado en la información disponible resultados comparativos con otros algoritmos ni curvas de aprendizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del artefacto (0.0 GB) y la naturaleza del agente, la inferencia es ligera y probablemente quepa en CPU.
- GPU recomendadas: no disponible; no se requiere GPU para ejecutar un agente A2C de este tipo, aunque el simulador MuJoCo puede beneficiarse de aceleración.
- Cabe en GPU de consumo: previsiblemente sí, dado el reducido tamaño del artefacto, aunque no se documenta.
- Opciones de despliegue: stable-baselines3 con huggingface_sb3 para carga; el entorno requiere Gymnasium y MuJoCo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros agentes comparables sobre PandaReachDense-v3 ni datos de rendimiento de alternativas como PPO o SAC en el mismo entorno.

## Limitaciones y advertencias

- Rendimiento limitado: la recompensa media declarada (-0,28 ± 0,10) indica un agente que no domina la tarea; no debe usarse como referencia de calidad.
- Licencia no especificada: no hay información sobre condiciones de uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- Model card incompleta: la sección de uso contiene un bloque de código con TODO sin completar, por lo que la carga del agente no está documentada de forma fiable.
- Sin datos de entrenamiento: se desconocen hiperparámetros, número de pasos y semillas, lo que dificulta la reproducibilidad.
- Específico de un entorno: el agente solo es válido para PandaReachDense-v3 y no generaliza a otras tareas de manipulación.
- Sin verificación de resultados: la métrica figura como no verificada (verified: false) en el model-index.
- Repositorio de tamaño 0.0 GB: conviene comprobar que los pesos están efectivamente subidos antes de intentar cargarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SMONICA/a2c-PandaReachDense-v3
- Librería stable-baselines3: https://github.com/DLR-RM/stable-baselines3
- Utilidad huggingface_sb3: https://github.com/huggingface/huggingface_sb3
