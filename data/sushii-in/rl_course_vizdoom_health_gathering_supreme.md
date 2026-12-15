# Sushii-in/rl_course_vizdoom_health_gathering_supreme

## Resumen

`Sushii-in/rl_course_vizdoom_health_gathering_supreme` es un modelo de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario Sushii-in en Hugging Face como parte de un curso de RL, utilizando la librería Sample-Factory 2.0 desarrollada por Alex Petrenko.

No se trata de un modelo de lenguaje ni de un transformer generativo: es una política neuronal entrenada para jugar en un escenario concreto de ViZDoom, donde el agente debe recoger botellas de salud mientras sobrevive a los enemigos. Su relevancia es educativa y de investigación: sirve como referencia reproducible de un pipeline completo de entrenamiento RL (entorno, algoritmo, checkpoint y métricas) y como punto de partida para continuar entrenamiento o evaluar políticas en ViZDoom.

El repositorio ocupa aproximadamente 0,1 GB e incluye los pesos del agente y los artefactos de entrenamiento (logs de TensorBoard) asociados al experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de RL (APPO, Sample-Factory 2.0); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | Checkpoint de Sample-Factory (librería `sample-factory`); formato exacto de fichero no disponible |

## Arquitectura y entrenamiento

El modelo se ha entrenado con APPO, el algoritmo de RL asíncrono implementado en Sample-Factory 2.0, que combina PPO con trabajadores de recogida de experiencia en paralelo y actualizaciones desacopladas. El entorno de entrenamiento es `doom_health_gathering_supreme`, un escenario de ViZDoom en el que el agente debe recoger objetos de salud mientras esquiva ataques enemigos; es un benchmark clásico de RL con observaciones visuales y recompensa dispersa.

La model card no detalla la arquitectura concreta de la red (capas, canales, tamaño de la representación), el número total de pasos de entrenamiento, la composición del dataset (en RL no hay dataset supervisado, sino experiencia generada por interacción con el entorno) ni si se aplicaron técnicas adicionales como reward shaping o currículum. Lo que sí se documenta es el comando para reanudar el entrenamiento con `--restart_behavior=resume` y un `--train_for_env_steps` de 10.000.000.000, lo que indica que el autor contempla continuar el entrenamiento desde el checkpoint publicado.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme` a partir de observaciones del entorno.
- Política entrenada con APPO para maximizar la recompensa media del escenario.
- Reanudación del entrenamiento desde el checkpoint publicado mediante Sample-Factory.
- Evaluación mediante el script `enjoy` de Sample-Factory.
- Registro de métricas de entrenamiento en TensorBoard (tag `tensorboard`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Docencia y cursos de RL: el modelo sirve como ejemplo reproducible de un pipeline completo con Sample-Factory, desde la descarga del checkpoint hasta la evaluación con `enjoy`, útil en asignaturas de aprendizaje por refuerzo.
- Reproducción de experimentos: investigadores pueden cargar el checkpoint y verificar la recompensa media declarada (11,53 ± 4,87) en el entorno `doom_health_gathering_supreme` para validar sus propias configuraciones de Sample-Factory.
- Punto de partida para fine-tuning en RL: el comando de reanudación con `--restart_behavior=resume` permite continuar el entrenamiento durante más pasos y comparar curvas de aprendizaje frente al checkpoint original.
- Benchmarking de algoritmos: sirve como línea base APPO en ViZDoom para comparar con otros algoritmos (PPO, IMPALA) o variantes de hiperparámetros en el mismo entorno.
- Estudio de recompensa dispersa en entornos visuales: el escenario `health_gathering_supreme` es un caso conocido de recompensa dispersa; el checkpoint permite analizar el comportamiento de la política aprendida en ese régimen.
- Integración en pipelines de evaluación automática: al estar en Hugging Face Hub y cargarse con `sample_factory.huggingface.load_from_hub`, puede incorporarse a scripts de evaluación reproducibles en CI para experimentos de RL.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 11.53 +/- 4.87 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 0,1 GB, lo que sugiere un checkpoint pequeño, pero no se detalla el consumo en GPU.
- GPU recomendadas: no disponible. Sample-Factory soporta entrenamiento e inferencia en GPU NVIDIA con CUDA, pero la model card no especifica modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamaño del repositorio (0,1 GB) es plausible que quepa en GPU de consumo, pero no hay dato oficial.
- Opciones de despliegue: Sample-Factory 2.0 (carga con `python -m sample_factory.huggingface.load_from_hub -r Sushii-in/rl_course_vizdoom_health_gathering_supreme` y evaluación con el script `enjoy`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, otros checkpoints APPO de Sample-Factory publicados en Hugging Face para entornos ViZDoom comparten el mismo pipeline de entrenamiento y formato de checkpoint, pero no se han facilitado métricas de esos modelos para comparar.

| Modelo | Algoritmo | Entorno | Parametros | Contexto | Licencia |
|---|---|---|---|---|---|
| Sushii-in/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | no disponible | no aplica | no disponible |
| Otros checkpoints APPO de Sample-Factory | APPO | ViZDoom (varios) | no disponible | no aplica | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un agente de RL en un entorno acotado, su comportamiento está limitado al escenario de entrenamiento.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de lenguaje.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural.
- Restricciones de licencia: la licencia no está declarada en la informacion disponible, por lo que no se puede confirmar el uso comercial ni la redistribución.
- La métrica `mean_reward` de 11,53 ± 4,87 está marcada como `verified: false` en el `model-index`; conviene reproducirla antes de usarla como referencia.
- El escenario ViZDoom puede requerir dependencias adicionales (ViZDoom, Sample-Factory 2.0, TensorBoard) y configuración específica del entorno para ejecutar el script `enjoy`.
- El comando de reanudación de entrenamiento requiere ajustar `--train_for_env_steps` a un valor suficientemente alto, según advierte la propia model card.
- No se documentan hiperparámetros, arquitectura de red ni número de pasos de entrenamiento, lo que dificulta la reproducibilidad exacta del experimento.

## Enlaces

- Hugging Face: https://huggingface.co/Sushii-in/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Documentación de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
