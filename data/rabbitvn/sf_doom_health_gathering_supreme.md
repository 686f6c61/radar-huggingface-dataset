# rabbitvn/sf_doom_health_gathering_supreme

## Resumen

`rabbitvn/sf_doom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de combate en primera persona donde el agente debe recoger botellas de salud mientras esquiva ataques. Lo publica el usuario `rabbitvn` en Hugging Face Hub y se distribuye como una política entrenada con Sample-Factory 2.0, la librería de RL de código abierto de Alex Petrenko.

No es un modelo de lenguaje: es un checkpoint de política neuronal (red convolucional y recurrente sobre observaciones de píxeles del juego) que se carga con la librería `sample-factory` para ejecutar o continuar el entrenamiento. Su relevancia es práctica para investigadores de RL que quieran reproducir o reutilizar una política preentrenada en un benchmark clásico de ViZDoom sin tener que entrenar desde cero.

El repositorio ocupa 0,2 GB y el autor declara un `mean_reward` de 7,99 ± 4,25 en el entorno, con el resultado marcado como no verificado. La model card no especifica licencia, idiomas ni hiperparámetros de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (actor-crítico) para RL sobre observaciones visuales, entrenada con APPO; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el estado se mantiene en una memoria recurrente de la política) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoint de Sample-Factory (no se indica si safetensors o pickle; el repo pesa 0,2 GB) |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory 2.0, que combina actores distribuidos con un learner central y actualizaciones con clipping de la ratio de probabilidades. En entornos ViZDoom, la política suele ser una red convolucional que procesa fotogramas RGB del juego seguida de capas recurrentes (LSTM o GRU) para mantener memoria a corto plazo; sin embargo, la model card no detalla la configuración concreta de capas, canales ni tamaño del estado recurrente.

El entorno `doom_health_gathering_supreme` es un escenario de ViZDoom en el que el agente debe recoger botellas de salud mientras sobrevive a los ataques de enemigos, con recompensa positiva por cada botella recogida y penalización por muerte. La model card no indica el número de pasos de entrenamiento, la composición del dataset (en RL no hay dataset fijo, sino interacción con el entorno) ni si se emplearon técnicas adicionales como reward shaping o currículo. El resultado declarado es un `mean_reward` de 7,99 ± 4,25, no verificado.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme`: navegación, recogida de botellas de salud y evasión de ataques a partir de observaciones visuales.
- Política entrenada con APPO lista para ejecución mediante el script `enjoy` de Sample-Factory.
- Reanudación de entrenamiento desde el checkpoint con el script `train` y `--restart_behavior=resume`.
- Integración con el ecosistema Sample-Factory y Hugging Face Hub (`load_from_hub`, `--push_to_hub`).
- No soporta generación de texto, tool calling, agentes multi-paso, capacidades multilingües ni visión general fuera del entorno de juego.

## Casos de uso

- Reproducción de benchmarks de RL: cargar el checkpoint con `python -m sample_factory.huggingface.load_from_hub -r rabbitvn/sf_doom_health_gathering_supreme` y ejecutar `enjoy` para obtener la recompensa media en `doom_health_gathering_supreme` y compararla con el valor declarado de 7,99 ± 4,25.
- Punto de partida para fine-tuning: reanudar el entrenamiento con `--restart_behavior=resume` y un `--train_for_env_steps` alto para mejorar la política sin partir de cero, útil si se quiere ajustar hiperparámetros de APPO.
- Estudio de algoritmos asíncronos: usar este checkpoint como referencia de APPO en ViZDoom para comparar contra PPO síncrono u otros algoritmos en el mismo entorno.
- Docencia y formación en RL: ejemplo práctico de un pipeline completo Sample-Factory (entrenamiento, publicación en Hub, carga y evaluación) para cursos o talleres.
- Investigación en entornos visuales de FPS: base para experimentar con variantes del escenario (cambios de recompensa, dificultad o mapas) y medir la transferencia de la política preentrenada.
- Integración en pipelines de evaluación automatizada: script de CI que descarga el modelo, ejecuta N episodios y comprueba que la recompensa media no cae por debajo de un umbral, detectando regresiones en cambios de código de Sample-Factory.

## Benchmarks y rendimiento

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 7.99 +/- 4.25 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,2 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer, pero no se especifica el consumo en ejecución.
- GPU recomendadas: no disponibles; al ser una política de RL sobre píxeles, es probable que funcione en GPU consumer (RTX 3060, RTX 4090) e incluso en CPU para inferencia, aunque no hay datos confirmados.
- Cabe en GPU consumer: sí, por el tamaño del repo (0,2 GB), aunque no se indica el modelo de GPU mínimo.
- Opciones de despliegue: Sample-Factory (`load_from_hub`, scripts `enjoy` y `train`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rabbitvn/sf_doom_health_gathering_supreme | APPO (Sample-Factory 2.0) | doom_health_gathering_supreme | mean_reward 7.99 +/- 4.25 | no disponible | Hugging Face Hub |
| Otros checkpoints de Sample-Factory en ViZDoom | APPO u otros algoritmos | distintos escenarios ViZDoom | no disponible | no disponible | Hugging Face Hub (no se identifican concretos en la informacion proporcionada) |
| Alternativas de RL para ViZDoom (p. ej. implementaciones propias de PPO) | PPO u otros | doom_health_gathering_supreme | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El resultado de `mean_reward` (7,99 ± 4,25) está marcado como no verificado por el autor; la varianza es alta, lo que sugiere comportamiento inestable entre episodios.
- No se especifica licencia, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo en productos.
- No hay información sobre la arquitectura exacta, hiperparámetros de APPO ni número de pasos de entrenamiento, lo que dificulta la reproducibilidad.
- El modelo está especializado exclusivamente en `doom_health_gathering_supreme`; no es transferible a otros entornos sin reentrenamiento.
- Riesgo de sobreajuste al escenario concreto y a la configuración de ViZDoom usada durante el entrenamiento.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para tareas de texto, visión general o agentes conversacionales.
- La fecha de creación indicada (2026-12-31) es futura respecto a la información habitual del Hub; conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/rabbitvn/sf_doom_health_gathering_supreme
- Sample-Factory (GitHub): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
