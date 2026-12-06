# williamdgomez/act_so101_right

## Resumen

`williamdgomez/act_so101_right` es una política de imitación (imitation learning) basada en ACT (Action Chunking with Transformers), el método presentado en el paper arXiv:2304.13705, entrenada y publicada con la librería LeRobot de Hugging Face. El autor, williamdgomez, la ha entrenado para controlar un robot seguidor de la plataforma SO-101 (`so_follower`) en una tarea concreta de manipulación: coger un cubo de una cinta superior y colocarlo en una cinta inferior. No es un modelo de lenguaje, sino un modelo de robótica que mapea observaciones (estado articular de 6 dimensiones y dos imágenes RGB de 480x640) a acciones de 6 dimensiones.

El modelo tiene 51.668.614 parámetros (unos 51,7 millones) y un tamaño de repositorio de 0,4 GB en formato safetensors. ACT predice trozos (chunks) de acciones futuras en lugar de un único paso, lo que reduce el error de acumulación típico de las políticas de imitación clásicas y suele mejorar la tasa de éxito en tareas de manipulación fina. Se entrenó sobre el dataset `williamdgomez/right`, con 230 episodios y 119.988 fotogramas a 30 FPS.

Su relevancia es práctica: es un ejemplo reproducible de extremo a extremo (grabación de datos con teleoperación, entrenamiento con LeRobot y despliegue con `lerobot-rollout`) para quien quiera evaluar políticas de imitación en robots de bajo coste. La licencia es apache-2.0 según los metadatos de Hugging Face, aunque la model card del autor deja el campo de licencia como "More Information Needed".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 (metadatos de Hugging Face); la model card indica "More Information Needed" |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer que combina un codificador de imágenes (procesa las cámaras `top` y `wrist`, ambas de 3x480x640) con un codificador del estado del robot (vector de 6 dimensiones) y un decodificador que genera chunks de acciones de 6 dimensiones. La innovación central del método es predecir secuencias cortas de acciones futuras en lugar de un solo paso, lo que estabiliza el control y mitiga el compounding error. La política se entrenó con imitación supervisada sobre datos de teleoperación, sin RLHF ni DPO, ya que no es un modelo generativo de texto.

La configuración de entrenamiento documentada incluye 15.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot 0.7.0. El dataset de entrenamiento (`williamdgomez/right`) contiene 230 episodios y 119.988 fotogramas a 30 FPS para una única tarea: "Pick the cube from the upper belt and place it on the lower belt". No se documentan aumentos de datos, composición del dataset más allá de la tarea ni detalles del backbone visual.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de estado articular e imágenes.
- Percepción visual multi-cámara: consume dos flujos RGB (`top` y `wrist`) de 480x640.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en lugar de pasos individuales.
- Ejecución de una tarea específica de pick-and-place sobre cintas transportadoras.
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y despliegue mediante CLI (`lerobot-train`, `lerobot-rollout`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en líneas de montaje: el modelo traslada un cubo de una cinta superior a una inferior, un escenario de manipulación repetitiva donde la política aprende de demostraciones de teleoperación y puede desplegarse con `lerobot-rollout` durante sesiones de 60 segundos o indefinidas.
- Prototipado de robots de bajo coste: la plataforma SO-101 y LeRobot permiten validar una política de imitación en hardware asequible antes de escalar a brazos industriales.
- Investigación en imitation learning: sirve como referencia reproducible de ACT con hiperparámetros documentados (15.000 pasos, lr 1e-05) para comparar variantes de entrenamiento.
- Generación de datos sintéticos de evaluación: la política puede ejecutarse en simulación o en banco de pruebas para medir tasas de éxito antes de un despliegue real.
- Formación y docencia en robótica: el flujo completo (grabación, entrenamiento, despliegue) es un ejemplo didáctico de aprendizaje por imitación con visión.
- Benchmark interno de políticas: al tener una tarea y un dataset bien definidos, permite comparar ACT con otros métodos (Diffusion Policy, VQ-BeT) sobre el mismo entorno.
- Despliegue en entornos controlados de laboratorio: útil para tareas de clasificación de objetos donde la variabilidad de posiciones y la iluminación están acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet". No se dispone de tasas de éxito en robot real, ni de comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 millones de parámetros, los pesos en FP32 ocupan aproximadamente 0,2 GB y en FP16 unos 0,1 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamaño, una RTX 3060/4060 o superior es suficiente. El cuello de botella real es el procesamiento de dos cámaras a 30 FPS, no la memoria.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de dispositivo CUDA en entrenamiento (`--policy.device=cuda`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; dependen de la GPU, de la resolución de las cámaras y del bucle de control del robot. El dataset se capturó a 30 FPS, lo que sugiere que el sistema debe operar en ese orden de frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| williamdgomez/act_so101_right | 51,7 M | no aplica | Pick-and-place SO-101 | apache-2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | no aplica | Manipulación con chunks de acciones | no disponible | Paper |
| Diffusion Policy | no disponible | no aplica | Políticas de difusión para manipulación | no disponible | Repositorio de referencia |
| Otras políticas LeRobot (p. ej. VQ-BeT, TDMPC) | no disponible | no aplica | Manipulación diversa | no disponible | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; las diferencias principales son metodológicas (chunks de acciones frente a difusión o discretización) y de plataforma (SO-101 frente a otros robots).

## Limitaciones y advertencias

- Tarea única: la política está entrenada exclusivamente para "Pick the cube from the upper belt and place it on the lower belt"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, lo que impide estimar su fiabilidad en producción.
- Sensibilidad al entorno: al ser imitation learning, el rendimiento depende de la distribución de los datos de teleoperación (posiciones, iluminación, distractores); cambios fuera de distribución degradan la política.
- Dependencia de la cámara: los nombres y la calibración de las cámaras deben coincidir con los usados en entrenamiento (`top` y `wrist`), y la resolución debe ser 480x640 a 30 FPS.
- Licencia ambigua: los metadatos indican apache-2.0, pero la model card deja la licencia como "More Information Needed"; conviene verificar antes de uso comercial.
- Sin capacidades lingüísticas ni de razonamiento: no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones erróneas o inseguras en el robot; se recomienda supervisión humana y límites de seguridad en el hardware.
- Sesgos: no documentados; pueden aparecer sesgos derivados de las posiciones y objetos presentes en el dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/williamdgomez/act_so101_right
- Dataset de entrenamiento: https://huggingface.co/datasets/williamdgomez/right
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=williamdgomez/right
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
