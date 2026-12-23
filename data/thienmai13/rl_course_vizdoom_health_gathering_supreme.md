# ThienMai13/rl_course_vizdoom_health_gathering_supreme

## Resumen

`ThienMai13/rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de videojuego en primera persona en el que el agente debe recoger botellas de salud mientras sobrevive. Lo publica el usuario ThienMai13 en Hugging Face como checkpoint de un curso de RL, utilizando la librería Sample-Factory 2.0.

No es un modelo de lenguaje ni un modelo generativo: es una política neuronal que mapea observaciones visuales del entorno a acciones discretas. Su relevancia es formativa y experimental, como ejemplo reproducible de entrenamiento con APPO y de integración con el Hub de Hugging Face mediante Sample-Factory.

El repositorio ocupa aproximadamente 0,1 GB e incluye los pesos del agente y los artefactos necesarios para reanudar el entrenamiento o ejecutar la política con el script `enjoy` de Sample-Factory.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de aprendizaje por refuerzo (APPO, Asynchronous Proximal Policy Optimization) sobre observaciones del entorno ViZDoom |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | artefactos de Sample-Factory (checkpoint de entrenamiento); no se especifica safetensors ni GGUF |
| Algoritmo | APPO |
| Entorno | doom_health_gathering_supreme (ViZDoom) |
| Libreria | sample-factory 2.0 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El agente se entrena con APPO, un algoritmo de gradiente de política con múltiples workers asíncronos que combina PPO con una arquitectura de actor-crítico y un buffer de experiencia desacoplado. En Sample-Factory, la política suele incluir un codificador convolucional para las observaciones visuales del entorno y cabezas separadas de política y valor. No se especifican en la información disponible el número de capas, canales ni el número total de parámetros de la red.

El entrenamiento se realizó sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario de recogida de objetos con recompensa basada en la salud acumulada y la supervivencia. La model card no detalla el número de pasos de entorno, la composición del dataset (en RL no aplica un dataset supervisado al uso), ni si se emplearon técnicas adicionales como currículo o recompensas conformadas. El checkpoint se publica con la estructura estándar de Sample-Factory para permitir reanudar el entrenamiento con `--restart_behavior=resume`.

## Capacidades

- Control de políticas en el entorno ViZDoom `doom_health_gathering_supreme`: selección de acciones discretas a partir de observaciones del juego.
- Ejecución de la política entrenada mediante el script `enjoy` de Sample-Factory.
- Reanudación del entrenamiento desde el checkpoint con el script `train` y `--restart_behavior=resume`.
- Carga desde el Hub de Hugging Face con `python -m sample_factory.huggingface.load_from_hub`.
- Subida de nuevos checkpoints al Hub con la bandera `--push_to_hub`.
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, agentes multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Docencia y práctica de RL: el checkpoint sirve como punto de partida para que estudiantes de un curso de refuerzo profundo inspeccionen una política entrenada con APPO y comparen curvas de recompensa en TensorBoard.
- Reproducción de experimentos: permite reanudar el entrenamiento con `--restart_behavior=resume` y continuar desde el número de pasos en que terminó, útil para validar resultados de clase.
- Evaluación de algoritmos: se puede usar como línea base de APPO en `doom_health_gathering_supreme` frente a otros algoritmos (PPO, A2C) o variantes de hiperparámetros.
- Integración con el Hub: sirve de ejemplo práctico de cómo Sample-Factory carga y publica checkpoints en Hugging Face mediante `load_from_hub` y `--push_to_hub`.
- Análisis de políticas visuales: al tratarse de un entorno con observaciones de imagen, permite estudiar cómo una política convolucional aprende a localizar y recoger objetos en un escenario 3D.
- Prototipado de pipelines de RL: el flujo de entrenamiento, evaluación y publicación puede reutilizarse como plantilla para otros entornos de ViZDoom o de Sample-Factory.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 9.33 +/- 2.53 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer, aunque no se detalla el consumo en ejecución.
- GPU recomendadas: no se especifican; para entrenamiento con Sample-Factory se suele requerir una GPU con soporte CUDA, pero la información disponible no indica modelos concretos.
- Compatibilidad con GPU consumer: probable por el tamaño del repositorio (0,1 GB), si bien no se confirma en la documentación.
- Opciones de despliegue: Sample-Factory (scripts `enjoy` y `train`), carga desde el Hub con `load_from_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un agente de RL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, otros checkpoints de Sample-Factory para entornos ViZDoom (por ejemplo, variantes de `doom_health_gathering` o `doom_deathmatch`) serían los comparables naturales, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia de esos modelos en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThienMai13/rl_course_vizdoom_health_gathering_supreme | no disponible | no aplica | mean_reward 9.33 +/- 2.53 en doom_health_gathering_supreme | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tareas de NLP, visión general ni tool calling.
- La política está especializada exclusivamente en el entorno `doom_health_gathering_supreme`; no se espera transferencia directa a otros entornos sin reentrenamiento.
- La métrica declarada (mean_reward 9.33 +/- 2.53) está marcada como no verificada en el model-index, por lo que conviene reproducirla antes de tomarla como referencia.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial o redistribución.
- No se detallan hiperparámetros, número de pasos de entrenamiento ni configuración de la red, lo que limita la reproducibilidad exacta del experimento.
- Al tratarse de un checkpoint de curso, puede contener artefactos de entrenamiento intermedios y no necesariamente una política convergida.
- No se especifican sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a un agente de RL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThienMai13/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face en Sample-Factory: https://www.samplefactory.dev/10-huggingface/huggingface/
