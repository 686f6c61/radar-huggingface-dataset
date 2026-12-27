# yrpark/pi05-robocasa365-waffle-reheat

## Resumen

`yrpark/pi05-robocasa365-waffle-reheat` es un checkpoint de política robótica derivado de la familia pi0.5 de openpi, ajustado mediante LoRA sobre el modelo base `pi05_base` para ejecutar una única tarea de manipulación denominada `WaffleReheat` en el entorno de simulación RoboCasa365. El autor del repositorio es `yrpark` y el modelo no está pensado como modelo de lenguaje de propósito general, sino como un controlador visio-motor entrenado con 500 episodios de demostraciones del brazo robótico PandaOmron.

La arquitectura combina un backbone lingüístico Gemma 2B (sobre el que se aplica LoRA) con un "action expert" de aproximadamente 300 millones de parámetros, un esquema típico de modelos flow-matching de visión-lenguaje-acción. Recibe observaciones de tres cámaras (agentview-left, eye-in-hand y agentview-right), un vector de estado de 16 dimensiones y un prompt de texto con la descripción de la tarea, y produce una acción de 12 dimensiones del entorno RoboCasa (almacenada con padding hasta 32), con un horizonte de ejecución de 50 pasos.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para quien trabaja en políticas de manipulación robótica en RoboCasa365 y quiere evaluar cómo un ajuste LoRA barato sobre pi0.5 se comporta en una tarea compuesta de cocina. Es un artefacto de investigación de una tarea única, sin ficha de licencia ni idiomas declarados en el repositorio, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) sobre pi0.5: Gemma 2B con LoRA como backbone + action expert de ~300M parámetros |
| Parametros totales | No disponible (el repositorio indica Gemma 2B + 300M aproximadamente, sin cifra exacta) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada de prompt textual; idiomas del backbone Gemma no declarados) |
| Licencia | No disponible |
| Formato de pesos | Checkpoint openpi en `19999/params` con `19999/assets` (estadísticas de normalización); tamaño de repo 6,3 GB |
| Entrada multimodal | 3 cámaras (agentview-left, wrist eye-in-hand, agentview-right) + vector de estado de 16 dimensiones + prompt de texto |
| Salida | Acción RoboCasa de 12 dimensiones (padding a 32), horizonte 50 |
| Dataset de entrenamiento | RoboCasa365 `WaffleReheat`, PandaOmron, 500 episodios, formato LeRobot v2.1 |
| Configuración de entrenamiento | 20.000 pasos, batch 64, cosine lr 5e-5 a 5e-6 con warm-up 1k, AdamW con clip 1.0 |
| Config de openpi | `pi05_robocasa_WaffleReheat` en `tactile_base` (`src/openpi/training/config.py`) |

## Arquitectura y entrenamiento

El modelo sigue el diseño de pi0.5 de openpi: un backbone de lenguaje vision-lenguaje (Gemma 2B) sobre el que se aplica LoRA para adaptarlo a la tarea, junto a un módulo específico de acción ("action expert") de unos 300 millones de parámetros que produce las acciones continuas del robot. El checkpoint parte de la inicialización `pi05_base` y se ajusta exclusivamente sobre la tarea compuesta `WaffleReheat` de RoboCasa365, un benchmark de manipulación robótica en cocina.

El ajuste se realizó durante 20.000 pasos con tamaño de lote 64, programación de learning rate coseno de 5e-5 a 5e-6 con 1.000 pasos de calentamiento, y optimizador AdamW con gradient clipping de 1,0. El conjunto de entrenamiento consta de 500 episodios registrados con el robot PandaOmron en formato LeRobot v2.1. Las observaciones incluyen tres vistas de cámara más un estado de 16 dimensiones, y el texto de la tarea se introduce como prompt. No hay evidencia en la información disponible de refinamiento por RLHF o DPO, ni de detalles sobre el número total de tokens o la composición del dataset más allá de los 500 episodios mencionados.

## Capacidades

- Control visio-motor para una única tarea: manipulación `WaffleReheat` en el simulador RoboCasa365 (calentar un gofre).
- Condicionamiento por prompt de texto: la tarea se especifica como descripción textual.
- Fusión multimodal: tres cámaras simultáneas (base izquierda, muñeca y base derecha) más estado propioceptivo de 16 dimensiones.
- Generación de acciones continuas: vector de 12 dimensiones por paso con horizonte de 50 pasos (planificación de trayectoria corta).
- No dispone de capacidades de generación de texto abierto, razonamiento general, código, matemáticas, tool calling, funcionalidad de agentes, visión para descripción de escenas ni multilingüismo como funcionalidades expuestas.

## Casos de uso

- Evaluación de políticas VLA en RoboCasa365: ejecutar el checkpoint en la tarea `WaffleReheat` para obtener una línea base reproducible de éxito en una de las tareas compuestas del benchmark.
- Comparación de métodos de adaptación: servir como referencia de ajuste LoRA sobre `pi05_base` frente a ajustes completos u otras variantes de pi0.5 en la misma tarea.
- Reproducción de pipelines openpi: usar la configuración `pi05_robocasa_WaffleReheat` de `tactile_base` para verificar la carga de `19999/params` y `19999/assets` y validar el flujo de entrenamiento e inferencia.
- Investigación de fusión multimodal en robótica: estudiar el efecto de las tres vistas (izquierda, muñeca, derecha) frente a configuraciones con menos cámaras en la tarea de calentar un gofre.
- Punto de partida para fine-tuning de otras tareas de cocina: reutilizar los pesos adaptados a RoboCasa como inicialización para tareas compuestas similares del mismo benchmark.
- Validación de datasets LeRobot v2.1: comprobar la compatibilidad del formato de datos de RoboCasa con el cargador de openpi y reproducir el entrenamiento con los hiperparámetros publicados.
- Docencia en aprendizaje por imitación: ejemplo corto y contenido (500 episodios, 20.000 pasos) para ilustrar ajuste LoRA en políticas de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint pesa 6,3 GB, lo que corresponde a una inferencia en GPU de consumo de gama alta (tarjetas con al menos 12-16 GB de VRAM) en precisión media o fp16; no hay datos de cuantización publicados.
- GPU recomendadas: no disponibles en la información. Por tamaño y esquema (Gemma 2B + expert de 300M + tres cámaras), son razonables tarjetas como RTX 4090, A100 o H100, pero esto no está verificado en la model card.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) y tarjetas de 12-16 GB con las precisiones adecuadas; sin confirmación oficial.
- Opciones de despliegue: inferencia mediante la librería openpi (checkpoint en formato `19999/params` con `19999/assets`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (`pi05-robocasa365-waffle-reheat`) | pi0.5 + LoRA, VLA de una tarea | Gemma 2B + expert de ~300M | No disponible | No disponible | Hugging Face (`yrpark`) |
| `pi05_base` (openpi) | pi0.5 base, VLA multi-tarea | Similar (Gemma 2B + expert de ~300M) | No disponible | No disponible en esta ficha | openpi / Hugging Face |
| Otros fine-tunes RoboCasa365 de pi0.5 | pi0.5 + LoRA, una tarea | Similar | No disponible | No disponible | Hugging Face (comunidad) |

No hay datos de rendimiento publicados para establecer una comparación cuantitativa con ninguno de los modelos de la tabla.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea `WaffleReheat` de RoboCasa365; no generaliza a otras tareas sin reentrenamiento.
- Licencia no declarada en el repositorio: no se puede asumir uso comercial libre; conviene contactar con el autor antes de cualquier despliegue en producción.
- Idiomas no declarados; el prompt de texto se plantea en el contexto de la tarea del simulador, no como interfaz multilingüe.
- No hay resultados de benchmarks, métricas de éxito en RoboCasa365 ni comparativas publicadas, por lo que el rendimiento real es desconocido.
- Con 0 descargas y 0 likes y fecha de creación reciente (diciembre de 2026), el checkpoint es de nuevo sin validación por la comunidad.
- Es un modelo experimental de investigación; no está pensado para robótica real sin una validación adicional de transferencia sim-to-real.
- Riesgo de alucinación no aplica en el sentido de generación de texto abierto, pero sí el riesgo de acciones fuera de distribución cuando las observaciones se alejan de las vistas y estados vistos en los 500 episodios de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-waffle-reheat
- OpenPI (referencia del framework citado en la model card): https://github.com/Physical-Intelligence/openpi
- RoboCasa (benchmark citado): no disponible
- Paper de pi0.5: no disponible en la información proporcionada
