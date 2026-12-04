# team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_sigliplora-steps30k-decay30k

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) denominada pi05, desarrollada originalmente por Physical Intelligence y adaptada a la librería LeRobot de Hugging Face. Se trata de un fine-tuning del modelo base `lerobot/pi05_base` sobre el conjunto de datos `sobit_home_left_sim-pnp_tomato_trash-abs-200ep`, compuesto por 200 episodios y 48.141 fotogramas a 10 FPS en los que un manipulador móvil simulado ejecuta la tarea "lanzar la lata de tomate a la papelera". El modelo resuelve el problema de control robótico por imitación a partir de observaciones visuales y de estado, generando directamente comandos de acción de 20 dimensiones.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de aplicación de la arquitectura pi05 en un entorno simulado de manipulación doméstica; por otro, sirve como ejemplo de cómo LeRobot permite entrenar y desplegar políticas VLA con un flujo de trabajo reproducible. El nombre del repositorio indica que el entrenamiento combinó LoRA sobre el componente visión-lenguaje (vlmlora) con LoRA SigLIP (sigliplora), con 30.000 pasos de entrenamiento y un decaimiento de la tasa de aprendizaje a partir de los 30.000 pasos.

El modelo tiene un tamaño de repositorio de 2,6 GB y se distribuye bajo licencia Apache 2.0. No se han publicado resultados de evaluación ni datos sobre idiomas soportados, y la información técnica disponible se limita a la model card generada automáticamente por LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) pi05, adaptada de OpenPI; no se detalla el backbone exacto en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.6.1 |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | mobile_manipulator |
| Camaras | head_camera, hand_left_camera |
| Entradas | observation.state (20,), observation.images.head_camera (3, 480, 640), observation.images.hand_left_camera (3, 400, 640) |
| Salidas | action (20,) |
| Tamano del repositorio | 2,6 GB |
| Pasos de entrenamiento | 30.000 |
| Batch size | 20 |
| Optimizador | AdamW |
| Tasa de aprendizaje | 2,5e-05 |
| Semilla | 1000 |
| Dataset de entrenamiento | team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep (200 episodios, 48.141 fotogramas, 10 FPS) |
| Tarea | "Throw the tomato can into the trash bin" |

## Arquitectura y entrenamiento

La arquitectura subyacente es pi05, un modelo de visión-lenguaje-acción presentado por Physical Intelligence como evolución de pi0, orientado a la generalización en entornos abiertos. La implementación utilizada aquí procede del repositorio OpenPI y se ha integrado en LeRobot. El modelo consume dos flujos visuales (cámara de cabeza a 480x640 y cámara de mano izquierda a 400x640) junto con un vector de estado de 20 dimensiones, y produce un vector de acción también de 20 dimensiones. No se especifica en la información disponible el número de parámetros, la profundidad del transformer ni la composición exacta del dataset de preentrenamiento de pi05.

El entrenamiento de este fine-tuning se realizó durante 30.000 pasos con AdamW, batch size de 20 y tasa de aprendizaje de 2,5e-05, sobre 200 episodios simulados de la tarea de lanzar una lata a la papelera. El identificador del repositorio sugiere el uso de LoRA sobre el módulo visión-lenguaje y LoRA SigLIP, una técnica de adaptación eficiente que congela la mayor parte del modelo base y entrena adaptadores de bajo rango. No se documentan en la model card detalles sobre RLHF, DPO ni sobre innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico por imitación: genera acciones de 20 dimensiones para un manipulador móvil a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente una cámara de cabeza y una cámara de mano izquierda con resoluciones distintas.
- Ejecución de tareas de manipulación específicas: entrenado para "lanzar la lata de tomate a la papelera" en un entorno simulado.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train` para despliegue y reentrenamiento.
- Fine-tuning eficiente: el uso de LoRA sobre el componente visión-lenguaje y SigLIP permite adaptar el modelo base con recursos moderados.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes ni procesamiento de audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de tareas de recogida de residuos en simulación: el modelo puede ejecutar la política de lanzar una lata a una papelera en un entorno simulado, sirviendo como banco de pruebas para algoritmos de manipulación antes de transferir a un robot físico.
- Investigación en aprendizaje por imitación: el repositorio proporciona un punto de partida reproducible para estudiar cómo el fine-tuning con LoRA sobre pi05 afecta al rendimiento en tareas de manipulación con pocos datos (200 episodios).
- Evaluación de técnicas de adaptación eficiente: al combinar LoRA en el módulo visión-lenguaje y LoRA SigLIP, el modelo permite comparar estrategias de ajuste fino sobre un VLA preentrenado en términos de estabilidad y convergencia.
- Desarrollo de pipelines de entrenamiento con LeRobot: sirve como ejemplo de configuración completa (dataset, hiperparámetros, comandos CLI) para equipos que quieran replicar el flujo en sus propios robots.
- Pruebas de robustez visual en entornos simulados: las dos cámaras con resoluciones distintas permiten estudiar la contribución de cada vista al éxito de la tarea y diseñar experimentos de ablación.
- Docencia y formación en robótica: el modelo y su dataset asociado constituyen un caso práctico de tamaño manejable (2,6 GB) para enseñar conceptos de VLA, imitación y despliegue con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 2,6 GB, lo que sugiere que el modelo completo en precisión de 16 bits podría caber en GPUs de consumo con 8-12 GB, pero no se confirma.
- GPU recomendadas: no disponibles; LeRobot admite `--policy.device=cuda`, por lo que se requiere una GPU compatible con CUDA para inferencia y entrenamiento.
- Cabe en GPU de consumo: no confirmado; el tamaño de 2,6 GB es compatible con tarjetas como RTX 3060/4060 en teoría, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_sigliplora-steps30k-decay30k | no disponible | no disponible | Manipulacion movil simulada (lata a papelera) | apache-2.0 | Hugging Face, 12 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base para fine-tuning | no disponible en esta ficha | Hugging Face |
| pi0 (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible en esta ficha | OpenPI |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría. La comparativa se limita a la relación de fine-tuning con el modelo base y la familia pi0/pi05.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse en un entorno simulado con una única tarea, el modelo puede sobreajustarse a las condiciones visuales y físicas de esa simulación.
- Riesgo de alucinación: en el contexto de VLA, el riesgo se traduce en acciones incorrectas o inseguras cuando el estado observado se aleja de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no se especifica longitud de contexto ni idiomas soportados; la tarea está definida en inglés en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` y la arquitectura pi05 pueden tener condiciones adicionales que no se detallan en esta ficha.
- Caveat para producción: no hay resultados de evaluación en robot real; el modelo se entrenó en simulación y su transferencia a hardware físico no está validada.
- El repositorio tiene solo 12 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- La model card no proporciona información sobre el número de parámetros, la composición del dataset de preentrenamiento ni el proceso de alineación, lo que dificulta evaluar su robustez.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi05_vlmlora_sigliplora-steps30k-decay30k
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de pi05 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
