# Sposborn/rl_course_vizdoom_health_gathering_supreme

## Resumen

`rl_course_vizdoom_health_gathering_supreme` es un agente de aprendizaje por refuerzo profundo entrenado con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom. Lo publica el usuario Sposborn en Hugging Face como artefacto de un curso de RL, y se distribuye en formato nativo de Sample-Factory 2.0 (pesos de la red de política y valor acompañados de la configuración del experimento).

No es un modelo de lenguaje: no genera texto ni admite prompts. Su única función es seleccionar acciones visuales a partir de fotogramas del entorno de ViZDoom, en concreto la tarea de recoger botiquines mientras se esquiva el ataque de monstruos. Su relevancia es acotada: sirve como referencia reproducible para practicar carga, evaluación y reanudación de entrenamiento con Sample-Factory, no como componente de producción.

El repositorio ocupa aproximadamente 0,1 GB y declara un único resultado de rendimiento: recompensa media de 8,22 ± 3,06 en el entorno de entrenamiento, con verificación marcada como falsa por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para RL profundo (política de tipo CNN sobre observaciones visuales, segun la configuracion de Sample-Factory para ViZDoom) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de RL por pasos; no dispone de ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada visual; no hay idiomas) |
| Licencia | no disponible |
| Formato de pesos | formato nativo de Sample-Factory (checkpoint de experimento; no se distribuye en safetensors ni GGUF) |

## Arquitectura y entrenamiento

El agente se ha entrenado con Sample-Factory 2.0 mediante el algoritmo APPO, una variante asíncrona de PPO en la que varios workers de entorno recogen experiencia en paralelo y actualizan una política compartida. Para ViZDoom, Sample-Factory emplea una red convolucional que procesa los fotogramas RGB del juego y produce la distribución de acciones, junto con una cabeza de valor usada como línea base en el cálculo de ventajas. La model card no detalla el número de capas, canales ni neuronas, por lo que no es posible reconstruir el recuento de parámetros.

El entorno de entrenamiento es `doom_health_gathering_supreme`, una tarea de ViZDoom en dificultad suprema. El autor no documenta el número total de pasos de entorno consumidos, la composición de datos (en RL no hay dataset estático, sino experiencia generada por interacción), ni el uso de RLHF o DPO, que no aplican a este paradigma. La model card solo indica que el modelo se puede reanudar con `--restart_behavior=resume` y sugiere un `--train_for_env_steps` muy alto para continuar el entrenamiento.

## Capacidades

- Control de política visual en el entorno ViZDoom: selecciona acciones a partir de fotogramas RGB del juego.
- Resolución de la tarea `doom_health_gathering_supreme`, orientada a maximizar la recogida de botiquines y la supervivencia.
- Carga y reanudación de entrenamiento mediante las utilidades de Sample-Factory (`load_from_hub`, scripts `enjoy` y `train`).
- Exportación a TensorBoard para inspeccionar métricas de entrenamiento, segun las etiquetas del repositorio.
- No soporta generación de texto, código, matemáticas, visión general ni razonamiento multilingüe.
- No dispone de tool calling, function calling ni capacidades de agente conversacional.
- No dispone de modo de razonamiento, audio ni otras modalidades distintas del entorno de simulación para el que fue entrenado.

## Casos de uso

- Reproducción de un experimento de curso de RL: descargar el checkpoint con `load_from_hub` y ejecutar el script `enjoy` para comprobar que se obtiene una recompensa cercana a 8,22 en el entorno declarado.
- Reanudación de entrenamiento: usar `--restart_behavior=resume` para continuar la optimización desde el estado guardado y comparar curvas en TensorBoard frente a un entrenamiento desde cero.
- Comparación de algoritmos de RL: servir como línea base APPO frente a PPO u otros algoritmos de Sample-Factory sobre el mismo entorno, con la recompensa media como métrica común.
- Docencia y demostración de infraestructura de RL: mostrar el flujo completo de carga desde el Hub, ejecución en local y publicación con `--push_to_hub`.
- Pruebas de integración de Sample-Factory: validar instalaciones, versiones de dependencias y rendimiento de workers de entorno con un checkpoint conocido y pequeño (0,1 GB).
- Estudio de sensibilidad a la dificultad: evaluar el mismo agente sobre variantes de ViZDoom de menor dificultad para medir cuánto depende del entorno de entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Algoritmo | Entorno | Metrica | Valor |
|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 8,22 ± 3,06 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible, ni comparaciones con otros agentes sobre el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 0,1 GB y la red de política para ViZDoom es pequena, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no hay recomendaciones del autor; por tamano, cualquier GPU con al menos 2-4 GB de VRAM es suficiente.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna, y tambien en CPU para inferencia puntual.
- Opciones de despliegue: Sample-Factory (`sample_factory.huggingface.load_from_hub` y scripts `enjoy`/`train`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un agente de RL.
- Latencia y throughput estimados: no disponibles. Dependen del entorno ViZDoom, del renderizado y del numero de workers de Sample-Factory.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Metrica declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sposborn/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | mean_reward 8,22 ± 3,06 | no disponible | Hugging Face (Sample-Factory) |
| Otros checkpoints de Sample-Factory para ViZDoom | no disponible | variantes de ViZDoom | no disponible | no disponible | Hub de Hugging Face |
| Baseline PPO sobre doom_health_gathering_supreme | PPO | doom_health_gathering_supreme | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa queda limitada a la fila de este repositorio.

## Limitaciones y advertencias

- El resultado de recompensa media (8,22 ± 3,06) esta marcado como no verificado (`verified: false`), por lo que debe tomarse como declaracion del autor y no como metrica auditada.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier uso fuera de un curso o experimento personal.
- El agente esta especializado en un unico entorno y una unica tarea de ViZDoom; no generaliza a otros juegos ni a texto.
- La model card no documenta numero de pasos de entrenamiento, semillas, hiperparametros ni configuracion de red, lo que dificulta la reproducibilidad exacta.
- La varianza declarada (± 3,06 sobre una media de 8,22) es alta en terminos relativos, lo que sugiere comportamiento inestable entre episodios.
- La reanudacion del entrenamiento requiere ajustar `--train_for_env_steps` manualmente; si se deja el valor original, el experimento puede terminar de inmediato.
- El repositorio no incluye idiomas ni cuantizaciones; cualquier intento de usarlo como modelo de lenguaje es un error de interpretacion.
- La fecha de publicacion del repositorio es diciembre de 2026; su contenido puede no estar alineado con versiones anteriores de Sample-Factory.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sposborn/rl_course_vizdoom_health_gathering_supreme
- Sample-Factory 2.0 (codigo fuente): https://github.com/alex-petrenko/sample-factory
- Documentacion de Sample-Factory: https://www.samplefactory.dev/
- Guia de integracion con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
