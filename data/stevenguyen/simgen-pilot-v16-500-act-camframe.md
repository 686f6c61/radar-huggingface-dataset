# SteveNguyen/simgen-pilot-v16-500-act-camframe

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y produce políticas más robustas en robótica de manipulación. Este repositorio concreto, `simgen-pilot-v16-500-act-camframe`, es una política ACT entrenada con LeRobot sobre 500 episodios teleoperados del robot `grabette` para la tarea "put the red cube in the green box".

El modelo consume una imagen de cámara (`observation.images.cam0`, 3×486×648) y un vector de estado de 2 dimensiones, y produce un vector de acción de 8 dimensiones. Con 51,6 millones de parámetros y licencia Apache 2.0, es un modelo compacto pensado para inferencia en tiempo real sobre hardware de consumo, no para despliegue en la nube.

Su relevancia es la de un artefacto reproducible de investigación: demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento, rollout) sobre un robot y una tarea concretos. No es un modelo de lenguaje ni un modelo fundacional; es una política específica que solo funciona con la morfología y la tarea para las que fue entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.615.368 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de un frame) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea está descrita en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un transformer que, en lugar de predecir una única acción por paso, predice un chunk de acciones futuras (en este caso, un vector de acción de 8 dimensiones por paso). El modelo combina un codificador visual que procesa la imagen de la cámara `cam0` con un codificador del estado del robot (2 dimensiones), y un decodificador que genera la secuencia de acciones. Esta formulación reduce el error de acumulación típico de las políticas paso a paso y permite movimientos más suaves y coordinados.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `SteveNguyen/simgen-pilot-v16-500-act-camframe`: 500 episodios, 145.143 frames a 30 FPS, tarea "put the red cube in the green box". Configuración: 80.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta uso de RLHF, DPO ni datos sintéticos adicionales; es aprendizaje por imitación puro a partir de teleoperación.

## Capacidades

- Manipulación robótica de un solo brazo sobre el robot `grabette`: colocar un cubo rojo en una caja verde.
- Percepción visual a partir de una única cámara RGB (`cam0`, resolución 486×648).
- Predicción de chunks de acciones de 8 dimensiones a partir de un estado de 2 dimensiones.
- Ejecución en tiempo real a 30 FPS (frecuencia del dataset de entrenamiento).
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento, código, matemáticas, multilingüismo ni modalidades de audio o vídeo.

## Casos de uso

- Replicación de experimentos de imitación: sirve como referencia reproducible para validar el pipeline de LeRobot (grabación, entrenamiento, rollout) sobre un robot de bajo coste.
- Automatización de una tarea de pick-and-place concreta: colocar el cubo rojo en la caja verde en un entorno controlado, con la política ejecutándose a 30 FPS sobre la cámara `cam0`.
- Base para fine-tuning con nuevos datos: al ser una política ACT de 51,6 M de parámetros, se puede reentrenar con `lerobot-train` sobre datasets propios del mismo robot y tarea.
- Docencia y formación en robótica: ejemplo completo y ligero de aprendizaje por imitación, adecuado para cursos y talleres donde se quiera mostrar el ciclo completo sin infraestructura pesada.
- Evaluación de robustez visual: al depender de una sola cámara, permite estudiar cómo afectan cambios de iluminación, posición de objetos o distractores al éxito de la política.
- Prototipado de control de robots de bajo coste: el tamaño reducido del modelo permite desplegarlo en una GPU de consumo junto al robot, sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet". No se dispone de tasas de éxito en robot real ni en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (51,6 M de parámetros); cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para entrenamiento se recomienda al menos una RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en todas las GPU modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), PyTorch nativo. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El dataset está a 30 FPS y el modelo es lo bastante pequeño como para inferir en tiempo real en GPU de consumo, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simgen-pilot-v16-500-act-camframe (este) | 51,6 M | no aplica | Pick-and-place cubo rojo en caja verde | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | no aplica | Manipulación bimanual (ALOHA) | investigación | Paper + código |
| Diffusion Policy | no disponible | no aplica | Manipulación visual | MIT (implementaciones) | Repos públicos |
| VQ-BeT | no disponible | no aplica | Manipulación visual | MIT (implementaciones) | Repos públicos |

La comparación cuantitativa con alternativas no está disponible: no se han publicado tasas de éxito para esta política, y los modelos alternativos tienen configuraciones y tareas distintas.

## Limitaciones y advertencias

- Especialización extrema: la política solo está entrenada para la tarea "put the red cube in the green box" con el robot `grabette` y la cámara `cam0`; no generaliza a otras tareas, objetos ni morfologías.
- Sin evaluación publicada: no hay tasas de éxito en robot real ni en simulación, por lo que se desconoce su robustez práctica.
- Dependencia de la cámara: cambios en la posición, calibración o iluminación de `cam0` pueden degradar el rendimiento de forma significativa.
- Riesgo de sobreajuste al dataset: 500 episodios de una única tarea y un único operador pueden no cubrir variaciones suficientes de posición, velocidad o distractores.
- Sin capacidades de lenguaje ni razonamiento: no es adecuado para tareas que requieran planificación simbólica, instrucciones en lenguaje natural o interacción multimodal.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de LeRobot y de las dependencias de PyTorch; conviene revisar las licencias del stack completo.
- Sin datos de sesgos ni de alucinación: al no ser un modelo generativo de texto, estas categorías no aplican, pero sí existe riesgo de fallos silenciosos en la ejecución física (colisiones, agarres fallidos).
- Repositorio sin descargas ni likes: es un artefacto de investigación reciente, sin validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SteveNguyen/simgen-pilot-v16-500-act-camframe
- Dataset de entrenamiento: https://huggingface.co/datasets/SteveNguyen/simgen-pilot-v16-500-act-camframe
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SteveNguyen/simgen-pilot-v16-500-act-camframe
