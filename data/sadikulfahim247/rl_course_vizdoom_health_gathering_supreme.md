# sadikulfahim247/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio contiene una política de aprendizaje por refuerzo profundo entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de benchmark clásico en el que un agente debe recoger packs de salud para sobrevivir el máximo tiempo posible mientras esquiva proyectiles. No es un modelo de lenguaje ni un transformer generativo: es un agente de control entrenado para una tarea concreta de un videojuego en primera persona.

El modelo ha sido desarrollado por el usuario `sadikulfahim247` en el contexto de un curso de aprendizaje por refuerzo, empleando la librería Sample-Factory 2.0, un framework de RL distribuido de código abierto mantenido por Alex Petrenko. El artefacto publicado es el checkpoint resultante de una ejecución de entrenamiento, no un modelo de propósito general.

Su relevancia es fundamentalmente didáctica: sirve como ejemplo reproducible de cómo empaquetar y distribuir políticas entrenadas con Sample-Factory a través de Hugging Face Hub, y como referencia de rendimiento (recompensa media de 32,31 ± 15,43) en un entorno estándar de ViZDoom. El tamaño del repositorio es de 0,1 GB, coherente con los pesos de una red convolucional pequeña típica de estos entornos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de RL basada en red convolucional + capas densas, según el estándar de Sample-Factory para entradas visuales; no confirmado en la información) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica; el agente procesa observaciones por paso, no secuencias de texto) |
| Tipos de cuantizacion | No disponible (no se documentan cuantizaciones para este artefacto) |
| Idiomas soportados | No disponible (no aplica; no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | No disponible (checkpoint de Sample-Factory; el repositorio pesa 0,1 GB) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory que combina muestreo paralelo de entornos con actualizaciones de política desacopladas. Para el entorno `doom_health_gathering_supreme`, la política procesa observaciones visuales (frames del juego) y produce acciones discretas (movimiento y disparo), siguiendo la configuración por defecto de Sample-Factory para ViZDoom. La información disponible no detalla el número exacto de capas, canales o neuronas de la red.

No se especifican en la información proporcionada el número total de pasos de entorno, la composición del dataset (en RL no hay dataset en el sentido supervisado; se generan trayectorias on-policy), ni si se aplicaron técnicas adicionales como reward shaping o curriculum. El entrenamiento se realizó con Sample-Factory 2.0 y el checkpoint permite reanudar el entrenamiento mediante el script `train_full.py` con `--restart_behavior=resume` y un `--train_for_env_steps` suficientemente alto.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: navegación, recogida de packs de salud y evasión de proyectiles.
- Toma de decisiones en tiempo real a partir de observaciones visuales del juego.
- Política entrenada exclusivamente para una tarea; no generaliza a otros entornos sin reentrenamiento.
- Soporte de reanudación de entrenamiento (continual learning) desde el checkpoint publicado.
- Compatibilidad con el ecosistema Sample-Factory: carga desde Hugging Face Hub, ejecución con `enjoy_doom.py` y subida con `--push_to_hub`.
- No dispone de tool calling, function calling, capacidades multilingües, generación de texto, visión general, audio ni modo de razonamiento extendido.

## Casos de uso

- Docencia en cursos de aprendizaje por refuerzo: sirve como checkpoint de referencia para que los alumnos comparen sus propias políticas con una ejecución ya entrenada en el mismo entorno y configuración.
- Reproducción de experimentos: permite ejecutar `enjoy_doom.py` y verificar la recompensa media declarada (32,31 ± 15,43) sin necesidad de repetir el entrenamiento completo.
- Entrenamiento continuado: el checkpoint se puede reanudar con `train_full.py` para estudiar el efecto de más pasos de entorno sobre la recompensa, útil en prácticas de ajuste fino de hiperparámetros.
- Benchmarking de algoritmos de RL: sirve como línea base APPO frente a otras variantes (PPO, DQN, etc.) en `doom_health_gathering_supreme`, un entorno con recompensa dispersa y alta varianza.
- Integración en pipelines de investigación con Sample-Factory: el formato de checkpoint y la API de carga desde el Hub permiten incorporarlo a experimentos automatizados de comparación de políticas.
- Demostración de despliegue de políticas en Hugging Face Hub: ejemplo completo del flujo `load_from_hub` → `enjoy` → `push_to_hub`, replicable para otros entornos de ViZDoom o Atari.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Métrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 32,31 ± 15,43 |

No se han publicado en la información disponible resultados comparativos con otros modelos o algoritmos en el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,1 GB) y la naturaleza de la política (red convolucional pequeña), es previsible que quepa holgadamente en GPUs de consumo, aunque no se confirma en la documentación.
- GPU recomendadas: no disponibles. Sample-Factory soporta ejecución en CPU y GPU; para inferencia de una sola política de ViZDoom, una GPU de gama media o incluso CPU suele ser suficiente, pero no se aportan datos concretos.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño del checkpoint, aunque no se especifica en la información.
- Opciones de despliegue: Sample-Factory (scripts `enjoy_doom.py` y `train_full.py`), con carga desde el Hub mediante `python -m sample_factory.huggingface.load_from_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints comparables en el mismo entorno ni referencias a políticas alternativas con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Es una política específica para un único entorno; no es un modelo de propósito general ni un modelo de lenguaje.
- La recompensa media declarada (32,31 ± 15,43) presenta una desviación estándar elevada, lo que indica alta varianza entre episodios y fiabilidad limitada como métrica única.
- El resultado del benchmark está marcado como no verificado (`verified: false`) en el model-index.
- No se especifica licencia, lo que impide conocer las restricciones de uso comercial o redistribución.
- No se documentan sesgos, pero al ser una política entrenada en un entorno sintético, su comportamiento está acotado a las dinámicas del juego y no refleja sesgos sociales del mundo real.
- No se detallan los hiperparámetros, el número de pasos de entrenamiento ni la configuración exacta de la red, lo que dificulta la reproducibilidad completa.
- El repositorio se creó y actualizó en diciembre de 2026 según los metadatos, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sadikulfahim247/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
