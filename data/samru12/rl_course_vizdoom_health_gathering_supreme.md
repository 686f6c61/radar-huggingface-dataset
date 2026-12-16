# Samru12/rl_course_vizdoom_health_gathering_supreme

## Resumen

`Samru12/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario Samru12 en Hugging Face como parte de un curso de RL, utilizando la librería Sample-Factory 2.0 desarrollada por Alex Petrenko. No es un modelo de lenguaje: es una política neuronal que controla al agente en un escenario de shooter en primera persona donde el objetivo es recoger botiquines manteniéndose con vida.

El repositorio ocupa aproximadamente 0,1 GB e incluye los pesos de la política, checkpoints de TensorBoard y la configuración necesaria para reanudar el entrenamiento o ejecutar la política con el script `enjoy` de Sample-Factory. El resultado declarado por el autor es una recompensa media de 12,46 ± 5,35 en el entorno, sin verificación externa.

Su relevancia es limitada fuera del ámbito educativo: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, carga desde el Hub y evaluación) y como referencia para comparar configuraciones de APPO en ViZDoom.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (APPO, Sample-Factory 2.0); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de RL sobre observaciones del entorno ViZDoom) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Checkpoints de Sample-Factory (compatible con la librería `sample-factory`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El agente se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory 2.0. La política procesa observaciones del entorno `doom_health_gathering_supreme` de ViZDoom (escenario de recogida de botiquines en un mapa con enemigos) y produce acciones discretas de movimiento y disparo. No se dispone de información sobre el número de capas, canales, función de activación ni tamaño del vector de características de la red.

El entrenamiento se realizó mediante el script `train` de Sample-Factory con el algoritmo APPO y el entorno indicado. La model card no detalla el número total de pasos de entorno, la composición de datos (en RL no hay dataset supervisado), ni si se aplicaron técnicas adicionales como reward shaping o currículos. El repositorio permite reanudar el entrenamiento con `--restart_behavior=resume` y ajustar `--train_for_env_steps` según el punto de parada.

## Capacidades

- Control de agente en el entorno ViZDoom `doom_health_gathering_supreme`: movimiento y recogida de botiquines.
- Política entrenada con APPO, adecuada para evaluación y continuación de entrenamiento con Sample-Factory.
- Carga directa desde Hugging Face mediante `python -m sample_factory.huggingface.load_from_hub`.
- Ejecución de la política con el script `enjoy` de Sample-Factory.
- Reanudación del entrenamiento con el script `train` y `--restart_behavior=resume`.
- No soporta generación de texto, código, matemáticas, visión general, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Docencia en aprendizaje por refuerzo: el repositorio sirve como ejemplo funcional de un agente APPO entrenado en ViZDoom, listo para cargarse y evaluarse en un aula o taller sin necesidad de entrenar desde cero.
- Reproducción de experimentos: permite verificar la recompensa media declarada (12,46 ± 5,35) ejecutando el script `enjoy` con la configuración del repositorio.
- Punto de partida para fine-tuning en RL: se puede reanudar el entrenamiento con `--restart_behavior=resume` y aumentar `--train_for_env_steps` para mejorar la política sobre el mismo entorno.
- Comparación de algoritmos: útil como baseline APPO frente a otros algoritmos (PPO, IMPALA) en el mismo escenario de ViZDoom.
- Integración en pipelines de Sample-Factory: el formato de checkpoint y la carga desde el Hub permiten incorporar el agente en flujos automatizados de entrenamiento y evaluación.
- Estudio de robustez en entornos visuales: el escenario `health_gathering_supreme` exige navegación y gestión de recursos bajo presión de enemigos, lo que lo hace útil para analizar políticas entrenadas con refuerzo en observaciones de imagen.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,46 ± 5,35 | No |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,1 GB, lo que sugiere que la política es pequeña y probablemente cabe en GPU de consumo, aunque no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, es plausible ejecutarlo en GPU consumer (por ejemplo, RTX 3060 o superior) o incluso en CPU, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí, sin confirmación del autor.
- Opciones de despliegue: Sample-Factory (`load_from_hub`, scripts `enjoy` y `train`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, otros agentes APPO publicados en Sample-Factory para entornos ViZDoom comparten formato y pipeline, pero no se aportan datos concretos de comparación.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo en producción.
- Resultados no verificados: la recompensa media declarada (12,46 ± 5,35) no está marcada como verificada en el model-index.
- Específico de un único entorno: la política está entrenada para `doom_health_gathering_supreme` y no generaliza a otras tareas sin reentrenamiento.
- Sin información sobre arquitectura interna, número de parámetros ni hiperparámetros de entrenamiento.
- Sin datos de sesgos, alucinación o comportamiento fuera de distribución; al ser un agente de RL, el riesgo relevante es la baja robustez ante variaciones del entorno.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso o validación independiente.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni desplegarse como chatbot.

## Enlaces

- Hugging Face: https://huggingface.co/Samru12/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
