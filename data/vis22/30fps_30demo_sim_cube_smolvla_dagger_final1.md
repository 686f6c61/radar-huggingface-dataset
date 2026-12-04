# vis22/30fps_30demo_sim_cube_smolvla_dagger_final1

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) denominada smolvla, afinada a partir del modelo base lerobot/smolvla_base mediante la librería LeRobot. Se trata de un modelo compacto de robótica que combina percepción visual, instrucciones en lenguaje natural y generación de acciones motoras, diseñado para ejecutarse en hardware de consumo. El autor, vis22, lo ha entrenado para la tarea concreta de recoger un cubo y depositarlo en una papelera dentro de un entorno simulado MuJoCo con un robot de tipo piper_mujoco.

El modelo resuelve el problema del control robótico por imitación: dado un estado articular de 6 dimensiones y tres cámaras (una global y dos adicionales a 256x256 píxeles), produce un vector de acción de 7 dimensiones. Su relevancia radica en que demuestra que un VLA de apenas 450 millones de parámetros puede aprender tareas de manipulación a partir de 50 episodios y 23.520 fotogramas a 30 FPS, sin necesidad de infraestructura de entrenamiento masiva.

La ficha describe un checkpoint de investigación con licencia Apache 2.0, publicado en diciembre de 2026 y con 19 descargas, orientado a reproducir el flujo de trabajo de LeRobot y a servir como ejemplo de afinado de smolvla para tareas específicas de manipulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, según el paper SmolVLA (arXiv:2506.01844) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural, presumiblemente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un VLA compacto que procesa observaciones multimodales (estado articular y hasta tres cámaras) y emite acciones continuas. La política consume observation.state de forma (6,), tres entradas visuales de forma (3, 256, 256) y produce una acción de forma (7,). El checkpoint se ha afinado desde lerobot/smolvla_base, por lo que hereda la arquitectura y los pesos preentrenados del modelo base.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset vis22/modify1_30fps_30demo_sim_cube, compuesto por 50 episodios y 23.520 fotogramas a 30 FPS, con la tarea "pick the cube and place it in the bin". La configuración reportada incluye 20.000 pasos de entrenamiento, batch size de 8, optimizador AdamW, learning rate de 1e-4 y semilla 1000. El nombre del repositorio sugiere el uso de DAgger (dagger) en el proceso de recogida de datos o afinado, aunque la model card no detalla el procedimiento de agregación de datos.

## Capacidades

- Control robótico por imitación: genera acciones de 7 dimensiones (posición y agarre) a partir de observaciones visuales y de estado articular.
- Percepción visual multi-cámara: procesa tres flujos de imagen de 256x256 píxeles.
- Ejecución de instrucciones en lenguaje natural: acepta una descripción textual de la tarea ("pick the cube and place it in the bin").
- Integración con LeRobot: se ejecuta con el comando lerobot-rollout y se entrena con lerobot-train.
- Despliegue en hardware de consumo: el tamaño de 450 millones de parámetros y el repo de 0,9 GB permiten inferencia en GPU de gama media.
- Entorno simulado: entrenado para el robot piper_mujoco en simulación.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas ni razonamiento general.

## Casos de uso

- Automatización de pick-and-place en simulación: el modelo ejecuta la tarea de recoger un cubo y colocarlo en una papelera dentro de MuJoCo, sirviendo como banco de pruebas para pipelines de control antes de trasladarlos a un robot físico.
- Prototipado de políticas VLA: al estar afinado desde smolvla_base, permite validar el flujo completo de LeRobot (grabación de datos, entrenamiento, rollout) con un coste computacional reducido.
- Investigación en imitación con pocos datos: con solo 50 episodios y 23.520 fotogramas, es un caso de estudio para evaluar la eficiencia de smolvla en regímenes de datos escasos.
- Evaluación de DAgger: el nombre del checkpoint sugiere un entrenamiento con agregación de datos, útil para comparar estrategias de recogida de datos frente a imitación pura.
- Base para afinado en tareas nuevas: el modelo puede reentrenarse con lerobot-train sobre un dataset propio para otras tareas de manipulación con el mismo robot.
- Docencia y demostraciones: su tamaño contenido y su licencia permisiva lo hacen adecuado para talleres y cursos sobre VLA y robótica de imitación.
- Pruebas de integración de cámaras: permite verificar la configuración de tres cámaras (índices, resolución y FPS) en un robot piper_mujoco antes de desplegar políticas más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros en precisión completa se sitúa en torno a 2 GB de pesos, y en fp16 alrededor de 1 GB, aunque estas cifras son estimaciones a partir del recuento de parámetros y no datos publicados.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (lerobot-rollout para inferencia y lerobot-train para entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vis22/30fps_30demo_sim_cube_smolvla_dagger_final1 | 450 M | no disponible | Pick-and-place simulado (piper_mujoco) | apache-2.0 | Hugging Face, 19 descargas |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para afinado | no disponible | Hugging Face (modelo base) |
| Otras políticas VLA (p. ej. OpenVLA, π0) | no disponible | no disponible | Manipulación general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse en un único entorno simulado y una única tarea, el modelo probablemente no generaliza fuera de ella.
- Riesgo de alucinación: no aplica en el sentido textual, pero la política puede generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no se especifica ventana de contexto ni idiomas; las instrucciones se limitan a la tarea entrenada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base lerobot/smolvla_base puede tener condiciones propias que conviene verificar.
- Caveat para producción: es un checkpoint de investigación con 19 descargas y sin resultados de evaluación; no se recomienda su uso en robots físicos sin validación exhaustiva.
- Entrenado en simulación (piper_mujoco): la transferencia a un robot real no está demostrada.
- El nombre del repositorio menciona DAgger, pero la model card no detalla el procedimiento, lo que dificulta la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vis22/30fps_30demo_sim_cube_smolvla_dagger_final1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/vis22/modify1_30fps_30demo_sim_cube
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vis22/modify1_30fps_30demo_sim_cube
