# SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy_smolvla_b32

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) denominada SmolVLA, ajustada por el usuario SFAgen a partir del modelo base `lerobot/smolvla_base`. Se trata de un modelo compacto de robótica que, a partir de observaciones visuales de tres cámaras y del estado articular del brazo, genera acciones de 14 dimensiones para ejecutar una tarea de manipulación concreta: apilar un cuenco de tamaño medio sobre otro.

El modelo está orientado a la imitación de tareas de manipulación robótica y se distribuye en formato safetensors dentro del ecosistema LeRobot, con un total de 450.046.176 parámetros y un tamaño de repositorio de 0,9 GB. Su relevancia radica en que demuestra el flujo completo de ajuste fino de un VLA pequeño sobre un conjunto de datos de demostraciones reales (49 episodios, 18.862 fotogramas a 30 FPS), lo que permite desplegar políticas robóticas en hardware de consumo sin requerir infraestructura de entrenamiento a gran escala.

La ficha describe un artefacto de investigación con licencia Apache 2.0, sin resultados de evaluación publicados y con cero descargas en el momento de la consulta. Es, por tanto, un punto de partida reproducible más que un modelo validado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA compacto basado en SmolVLA (paper arXiv:2506.01844); detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de acción por paso, no modelo de lenguaje conversacional) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base (ajuste fino) |
| Tipo de robot | arm |
| Camaras | cam_high, cam_left_wrist, cam_right_wrist |
| Entrada observation.state | STATE, forma (6,) |
| Entrada observation.images.camera1/2/3 | VISUAL, forma (3, 256, 256) |
| Salida action | ACTION, forma (14,) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción compacto que combina codificadores visuales con un módulo de lenguaje y una cabeza de predicción de acciones, diseñado para ejecutarse en hardware de consumo. La model card referencia el artículo arXiv:2506.01844, que describe el método, pero no detalla en este repositorio la configuración interna de capas, el número de tokens de entrenamiento del modelo base ni la composición del corpus multimodal original.

El ajuste fino se realizó con LeRobot 0.6.2 sobre el conjunto de datos `ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy`, compuesto por 49 episodios y 18.862 fotogramas a 30 FPS, con la tarea "Pick up the medium-sized bowl for holding food and set the medium-sized bowl for holding food on it." La configuración de entrenamiento fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se indica en la información disponible si hubo etapas de RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas adicionales más allá de las propias del método SmolVLA.

## Capacidades

- Generación de acciones robóticas de 14 dimensiones a partir de observaciones visuales y de estado articular.
- Procesamiento de tres flujos de imagen simultáneos (cámara alta y dos cámaras de muñeca) a resolución 256x256.
- Condicionamiento por instrucción en lenguaje natural mediante el campo `task`.
- Ejecución de políticas de imitación en bucle cerrado sobre un brazo robótico tipo `arm`.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No dispone de capacidades de generación de texto libre, razonamiento general, código, matemáticas ni tool calling: es una política de acción, no un asistente conversacional.
- No se documenta soporte multilingüe ni modo de razonamiento extendido.

## Casos de uso

- Apilado de cuencos en laboratorio: el modelo ejecuta directamente la tarea para la que fue entrenado, tomando las tres cámaras y el estado articular como entrada y emitiendo las 14 componentes de acción del brazo a 30 FPS.
- Reproducción de experimentos de imitación: sirve como referencia reproducible para validar el pipeline de LeRobot (grabación de datos, ajuste fino y rollout) con un conjunto de datos público de 49 episodios.
- Punto de partida para ajuste fino en tareas similares: al derivar de `lerobot/smolvla_base`, puede reentrenarse con `lerobot-train` sobre nuevos conjuntos de demostraciones de manipulación con tres cámaras.
- Evaluación de políticas compactas en hardware de consumo: su tamaño de 0,9 GB y sus 450 millones de parámetros permiten ejecutar el rollout en equipos con GPU de gama media, algo relevante para prototipado académico.
- Banco de pruebas de generalización: permite medir cómo se comporta una política entrenada con 49 episodios ante cambios de posición de objetos, iluminación o distractores en un entorno tipo RobotWin.
- Integración en pipelines de investigación de VLA: el repositorio expone las formas exactas de entrada y salida, lo que facilita conectarlo a entornos simulados o a robots reales con la misma configuración de cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors y un repositorio de 0,9 GB, la huella en memoria es del orden de 1-2 GB en precisión nativa, sin contar los búferes de las tres cámaras a 256x256.
- GPU recomendadas: no disponibles en la documentación; el método SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en GPU de consumo: sí, según la descripción del método ("consumer-grade hardware"), aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path`), con soporte de cámaras OpenCV a 640x480 y 30 FPS. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la política está pensada para operar en bucle a 30 FPS, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_stack_bowls_..._smolvla_b32 (este) | 450.046.176 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face, 0 descargas |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras políticas VLA compactas (p. ej. familias tipo OpenVLA) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo base declarado, ya que la información proporcionada no incluye datos de alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrenó con un único conjunto de 49 episodios de una tarea concreta, lo que implica un sesgo fuerte hacia esa tarea, ese robot y esa disposición de cámaras.
- Riesgo de alucinación: no aplica en el sentido conversacional, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (posiciones de objetos, iluminación, distractores).
- Limitaciones de contexto o idioma: no disponible; la instrucción de tarea es una cadena fija en inglés y no se documenta soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el modelo base `lerobot/smolvla_base` debe verificarse por separado.
- Caveats para producción: no hay resultados de evaluación, cero descargas y cero likes; el repositorio se creó y actualizó en diciembre de 2026. No debe considerarse un modelo validado para despliegue real sin una evaluación propia en el robot objetivo.
- La model card incluye un comando de rollout con `--policy.path=ethanCSL/...`, que no coincide con el ID del repositorio `SFAgen/...`; conviene verificar la ruta correcta antes de ejecutar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SFAgen/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Conjunto de datos: https://huggingface.co/datasets/ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del conjunto de datos: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_stack_bowls_two_recorded_1_sfagen_48_3cam_wristcopy
