# YukiHSun/rl_course_vizdoom_health_gathering_supreme

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de aprendizaje por refuerzo profundo entrenada con APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario YukiHSun en el Hugging Face Hub como artefacto de un curso de reinforcement learning, empaquetado con el formato de Sample-Factory 2.0. El objetivo del agente es navegar por un escenario 3D en primera persona y recoger pociones de salud antes de que se agote el contador de vida, una tarea clásica de control secuencial con recompensa escasa y horizonte largo.

El interés práctico es acotado: sirve como ejemplo reproducible de entrenamiento APPO con ViZDoom, como punto de partida para continuar entrenamiento desde un checkpoint y como material didáctico. No es un modelo generativo ni procesa lenguaje natural; su entrada son fotogramas RGB del motor Doom y su salida es un conjunto discreto de acciones de movimiento.

El repositorio ocupa unos 0,1 GB y no declara licencia, idiomas soportados ni resultados verificados más allá de la métrica de recompensa media reportada por el autor. La fecha de creación indicada (2026-12-09) es la que consta en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | APPO (Asynchronous Proximal Policy Optimization) sobre red convolucional para observaciones visuales, implementada en Sample-Factory 2.0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el agente observa fotogramas del entorno ViZDoom; no hay ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de Sample-Factory (compatible con la libreria `sample-factory`); no se publican pesos en safetensors ni GGUF |
| Entorno de entrenamiento | `doom_health_gathering_supreme` (ViZDoom) |
| Algoritmo | APPO |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

APPO combina PPO con ejecución asíncrona de múltiples workers de entorno, lo que permite desacoplar la recolección de experiencia de la actualización de la política y mejorar la utilización de GPU en entornos con paso lento. En ViZDoom, la política recibe observaciones visuales (fotogramas del motor) y emite acciones discretas de movimiento y giro. La implementación de referencia es Sample-Factory 2.0, que gestiona el bucle de entrenamiento, el almacenamiento de rollouts y la serialización de checkpoints.

No se dispone de información sobre el número de pasos de entorno, la composición del dataset (en RL no hay dataset estático, sino experiencia generada por interacción), ni sobre técnicas adicionales como reward shaping, curriculum o aumentación de observaciones. La model card solo documenta los comandos de descarga, evaluación (`enjoy`) y reanudación del entrenamiento (`train` con `--restart_behavior=resume`), lo que confirma que el checkpoint permite continuar el aprendizaje desde el punto en que se detuvo.

## Capacidades

- Control de agente en un entorno 3D en primera persona (ViZDoom) con observaciones visuales.
- Navegación y recolección de objetos (pociones de salud) bajo una dinámica de vida decreciente.
- Política entrenada con APPO, reanudable para continuar entrenamiento desde el checkpoint.
- Evaluación reproducible mediante el script `enjoy` de Sample-Factory.
- Integración con el Hub de Hugging Face a través de `sample_factory.huggingface.load_from_hub`.
- No soporta tool calling, function calling, agentes multi-paso en el sentido de LLM, ni capacidades multilingües.
- No dispone de modo de razonamiento explícito, visión general fuera del entorno ni audio.

## Casos de uso

- Docencia en cursos de reinforcement learning: el checkpoint sirve como ejemplo funcional de un pipeline APPO completo, desde la descarga hasta la evaluación con `enjoy`, para que los alumnos comparen curvas de recompensa y ajusten hiperparámetros.
- Reproducción de experimentos: al estar empaquetado con Sample-Factory 2.0, permite replicar el resultado declarado (recompensa media 9,70 ± 4,10) en la misma versión de la librería y del entorno.
- Punto de partida para fine-tuning: el comando de reanudación con `--restart_behavior=resume` permite continuar el entrenamiento con cambios en la recompensa o en la configuración del entorno para estudiar transferencia.
- Investigación en reward shaping: el escenario `health_gathering_supreme` es un banco habitual para probar modificaciones de la función de recompensa; este checkpoint actúa como línea base.
- Comparación de algoritmos: sirve como referencia APPO frente a otros algoritmos (PPO, DQN) entrenados en el mismo entorno, siempre que se controle la versión de Sample-Factory.
- Demostración de despliegue en el Hub: ilustra el flujo `load_from_hub` y `--push_to_hub` para publicar y consumir políticas de RL como artefactos versionados.
- Pruebas de integración de ViZDoom: útil para validar instalaciones del motor y de las dependencias gráficas en entornos de CI con renderizado por software.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 9,70 ± 4,10 |

No se han publicado en la informacion disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) porque el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB y la política es una red convolucional pequeña, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; para entrenamiento continuado se recomienda una GPU con al menos 8-12 GB para acomodar workers y buffer de rollouts, aunque el dato no consta en la información proporcionada.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas tipo RTX 3060 o superiores, si bien no hay confirmación oficial.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Algoritmo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YukiHSun/rl_course_vizdoom_health_gathering_supreme | Política RL | doom_health_gathering_supreme | APPO | no disponible | Hugging Face Hub |
| Otros checkpoints APPO de Sample-Factory para ViZDoom | Política RL | mismos entornos ViZDoom | APPO | variable | Hugging Face Hub |
| Políticas PPO/DQN de referencia en ViZDoom | Política RL | doom_health_gathering_supreme | PPO/DQN | variable | Repositorios académicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts y no debe evaluarse con benchmarks de NLP.
- La métrica de recompensa declarada (9,70 ± 4,10) no está verificada (`verified: false`) y presenta una desviación típica elevada, lo que indica alta varianza entre episodios.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- El checkpoint está acoplado a la versión de Sample-Factory 2.0 y al entorno `doom_health_gathering_supreme`; cambios en la librería o en la configuración del entorno pueden romper la reproducibilidad.
- No hay información sobre sesgos, alucinaciones ni comportamiento fuera de distribución; en RL, el agente puede fallar de forma impredecible ante variaciones del entorno no vistas durante el entrenamiento.
- El repositorio no incluye pesos en formatos estándar de inferencia (safetensors, GGUF), solo checkpoints de Sample-Factory.
- Sin garantías de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiHSun/rl_course_vizdoom_health_gathering_supreme
- Repositorio Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Guía de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
