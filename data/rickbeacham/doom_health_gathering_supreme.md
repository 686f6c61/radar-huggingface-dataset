# rickbeacham/doom_health_gathering_supreme

## Resumen

`rickbeacham/doom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de investigación clásico en el que el agente debe recoger pociones de salud mientras esquiva ataques enemigos. Lo publica el usuario rickbeacham en Hugging Face Hub como ejemplo de integración entre Sample-Factory 2.0 y el Hub.

No es un modelo de lenguaje ni un modelo generativo: es una política neuronal que mapea observaciones del entorno (píxeles o variables del juego) a acciones discretas. Su relevancia es metodológica y educativa, ya que sirve como referencia reproducible para entrenar, evaluar y reanudar experimentos de RL con Sample-Factory.

El repositorio ocupa 0,4 GB e incluye los pesos de la política junto con los artefactos de entrenamiento (checkpoints, configuración y logs de TensorBoard). La model card declara un rendimiento medio de recompensa de 12,53 ± 6,45 en el entorno de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (algoritmo APPO, Sample-Factory 2.0); arquitectura de red concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente de RL sobre observaciones del entorno) |
| Tipos de cuantizacion | No disponible (no es un modelo de lenguaje; se distribuyen checkpoints de PyTorch) |
| Idiomas soportados | No aplica (no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints de Sample-Factory (PyTorch) dentro del repositorio del Hub |

## Arquitectura y entrenamiento

El modelo se entrena con APPO, una variante asíncrona de PPO implementada en Sample-Factory 2.0, un framework de RL distribuido que separa los workers de muestreo de los de aprendizaje y sincroniza los pesos de forma periódica. La política consume observaciones del entorno ViZDoom `health_gathering_supreme` y produce acciones discretas; el entrenamiento se realiza mediante optimización de la política con recorte de la ratio de probabilidades (clipping de PPO) y una función de valor aprendida de forma conjunta.

No se dispone de información sobre el número de pasos de entorno, la composición de los datos de entrenamiento, la arquitectura exacta de la red (capas, canales, tamaño de las capas ocultas) ni sobre técnicas adicionales como normalización de recompensas o currículos. La model card únicamente indica que el modelo se entrenó con Sample-Factory 2.0 y documenta cómo descargarlo, ejecutarlo con el script `enjoy` y reanudar el entrenamiento con `--restart_behavior=resume`.

## Capacidades

- Control de políticas en entornos ViZDoom: el agente ejecuta acciones discretas para moverse y recoger objetos de salud en el escenario `health_gathering_supreme`.
- Aprendizaje por refuerzo con APPO: la política está optimizada para maximizar la recompensa acumulada del entorno de entrenamiento.
- Reanudación de entrenamiento: el checkpoint permite continuar el entrenamiento desde el estado guardado mediante `--restart_behavior=resume`.
- Evaluación y despliegue mediante Sample-Factory: se ejecuta con el script `enjoy` correspondiente al entorno.
- Registro de métricas: el repositorio incluye artefactos de TensorBoard para inspeccionar curvas de entrenamiento.
- No soporta generación de texto, razonamiento simbólico, código, matemáticas, visión genérica, tool calling, agentes multi-paso sobre herramientas ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de RL: sirve como punto de partida para reproducir resultados de APPO en `health_gathering_supreme` y comparar configuraciones de hiperparámetros con una línea base ya entrenada.
- Reanudación de entrenamientos largos: el checkpoint permite continuar el entrenamiento desde el paso guardado en lugar de empezar desde cero, útil en entornos con presupuestos de cómputo limitados.
- Docencia y formación en RL: el modelo y su script de evaluación ofrecen un ejemplo completo y ejecutable de un pipeline de RL con Sample-Factory, desde la descarga hasta la evaluación.
- Investigación en ViZDoom: permite estudiar el comportamiento de políticas entrenadas en escenarios de recogida de salud y analizar curvas de recompensa con TensorBoard.
- Benchmarking de frameworks de RL: se puede usar como referencia para comparar el rendimiento de Sample-Factory frente a otras implementaciones de PPO/APPO en el mismo entorno.
- Integración con el Hugging Face Hub: demuestra el flujo de carga y subida de modelos de RL mediante `load_from_hub` y `--push_to_hub`, útil para equipos que quieran versionar políticas en el Hub.
- Análisis de robustez de políticas: al ser un entorno con recompensa ruidosa (12,53 ± 6,45), permite estudiar la varianza de la política y su estabilidad ante perturbaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,53 ± 6,45 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,4 GB, por lo que el checkpoint cabe con holgura en cualquier GPU consumer, aunque el consumo real depende de la arquitectura de la red y del renderizado del entorno ViZDoom.
- GPU recomendadas: no se especifican; al tratarse de un agente de RL sobre ViZDoom, cualquier GPU con soporte CUDA (por ejemplo, RTX 3060 o superior) es suficiente para inferencia y para reanudar el entrenamiento.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna; no se dispone de datos concretos de consumo de memoria.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), con descarga mediante `python -m sample_factory.huggingface.load_from_hub -r rickbeacham/doom_health_gathering_supreme`. No aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la misma categoría (agentes APPO entrenados en `doom_health_gathering_supreme`) en la información proporcionada. Como referencia cualitativa, el propio framework Sample-Factory publica otros agentes de RL en el Hub, pero no se han encontrado datos concretos para comparar parámetros, contexto, rendimiento ni licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rickbeacham/doom_health_gathering_supreme | no disponible | no aplica | mean_reward 12,53 ± 6,45 | no disponible | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado; al ser un agente de RL sobre un entorno de juego, su comportamiento está acotado al escenario de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la política puede generalizar mal fuera de la distribución de observaciones vista durante el entrenamiento.
- Limitaciones de contexto o idioma: no procesa lenguaje natural; no tiene capacidades multilingües ni de contexto textual.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de reutilizarlo en producción.
- Caveat para producción: el resultado declarado (12,53 ± 6,45) no está verificado y presenta una varianza elevada; no se han publicado detalles de la arquitectura, los hiperparámetros ni el número de pasos de entrenamiento, lo que dificulta la reproducibilidad exacta.
- El modelo está ligado a la versión 2.0 de Sample-Factory y al entorno `doom_health_gathering_supreme`; cambiar de versión del framework o del entorno puede romper la compatibilidad de los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/rickbeacham/doom_health_gathering_supreme
- Sample-Factory (repositorio): https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Documentación de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
