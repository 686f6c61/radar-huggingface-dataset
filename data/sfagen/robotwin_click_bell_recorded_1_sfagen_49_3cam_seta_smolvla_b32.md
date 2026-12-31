# SFAgen/robotwin_click_bell_recorded_1_sfagen_49_3cam_setA_smolvla_b32

## Resumen
Este repositorio contiene una política vision-lenguaje-acción (VLA) de tipo SmolVLA, un modelo compacto de robótica entrenado para controlar un brazo robótico en una tarea concreta: pulsar el centro superior de una campana azul con forma de cúpula. Lo publica el usuario SFAgen y se ha generado mediante un ajuste fino del modelo base `lerobot/smolvla_base` con el framework LeRobot sobre un dataset propio de 50 episodios y 4570 fotogramas grabados a 30 FPS.

La relevancia práctica es directa: SmolVLA, presentado en el paper arXiv:2506.01844, es un modelo VLA de dimensiones reducidas (unos 450 millones de parámetros) pensado para ejecutarse en hardware de consumo, lo que lo convierte en una alternativa viable frente a políticas VLA de gran tamaño que requieren GPUs de centro de datos. Este checkpoint en concreto está especializado en una única tarea de manipulación con tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y una dimensión de estado de 6 valores, produciendo acciones de 14 dimensiones.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors y un tamaño de repositorio de 0,9 GB. No incluye resultados de evaluación en robótica real ni reparto de idiomas documentado, por lo que debe tratarse como una política de imitación de propósito específico y no como un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) compacta, política SmolVLA sobre LeRobot |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política basada en observaciones, no en contexto textual extenso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`; tamaño del repo 0,9 GB) |

## Arquitectura y entrenamiento
SmolVLA es un modelo de visión-lenguaje-acción compacto que procesa observaciones multimodales (imágenes de varias cámaras más el estado del robot) y produce directamente acciones de control. En este checkpoint, las entradas son `observation.state` con forma `(6,)`, tres imágenes `(3, 256, 256)` correspondientes a las cámaras `cam_high`, `cam_left_wrist` y `cam_right_wrist`, y una salida `action` de forma `(14,)`. El modelo deriva del checkpoint base `lerobot/smolvla_base` mediante ajuste fino, según la model card, y se distribuye en el ecosistema LeRobot 0.6.2.

El ajuste fino se realizó durante 20.000 pasos con tamaño de batch 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000, sobre el dataset `SFAgen/robotwin_click_bell_recorded_1_sfagen_49_3cam_setA` (50 episodios, 4570 fotogramas, 30 FPS) para la tarea "Tap the top center of the blue dome-shaped bell." No se documentan en la ficha detalles adicionales sobre la composición del dataset, técnicas de refuerzo o innovaciones concretas implementadas sobre el modelo base.

## Capacidades
- Generación de acciones de control para un brazo robótico a partir de observaciones visuales de tres cámaras y del estado articular.
- Ejecución de una tarea específica de manipulación: pulsar el centro superior de una campana azul en forma de cúpula.
- Acondicionamiento por instrucción textual de tarea (`--task`), heredado del paradigma visión-lenguaje-acción de SmolVLA.
- Integración nativa con LeRobot para despliegue (`lerobot-rollout`) y reentrenamiento (`lerobot-train`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión multi-cámara, política de imitación): sí, con tres flujos visuales de 256x256.

## Casos de uso
- Automatización de tareas de pulsación o contacto en entornos de laboratorio: el modelo recibe tres vistas de la escena y el estado del brazo y devuelve 14 valores de acción para ejecutar la pulsación de la campana; es adecuado porque está ajustado específicamente sobre esa tarea.
- Investigación en aprendizaje por imitación con LeRobot: sirve como ejemplo reproducible de ajuste fino de SmolVLA desde `lerobot/smolvla_base` con un dataset propio de 50 episodios.
- Validación de pipelines de grabación multi-cámara a 30 FPS: el modelo espera exactamente tres cámaras de 256x256 y estado de 6 dimensiones, lo que permite comprobar que la adquisición de datos y el calibrado son coherentes.
- Prototipado en hardware de consumo: con 450 millones de parámetros y 0,9 GB de pesos, puede desplegarse en estaciones de trabajo con GPU de gama media para pruebas de política en bucle corto (`--duration=60`).
- Evaluación de robustez y variabilidad posicional: la ficha sugiere anotar cambios de posición de objetos, iluminación o distractores, de modo que el checkpoint puede usarse como línea base en estudios de generalización de políticas VLA.
- Integración en demostraciones de robótica educativa: el comando `lerobot-rollout` permite lanzar la política sobre un brazo real con cámaras OpenCV y una instrucción textual, resultando útil para talleres y pruebas de concepto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robótica real, ni métricas de precisión de acción, ni comparativas cuantitativas con otras políticas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en precisión completa (FP32) serían aproximadamente 1,8 GB solo de pesos, y alrededor de 0,9 GB en FP16/BF16, a lo que se suma el coste de procesar tres imágenes de 256x256. La model card no publica mediciones.
- GPU recomendadas: no disponible; la descripción general de SmolVLA indica que puede desplegarse en hardware de consumo, sin especificar modelos.
- Cabe en GPU de consumo: sí según la afirmación genérica de SmolVLA sobre hardware de consumo, aunque no se detallan modelos concretos (RTX 4090, etc. no confirmados para este checkpoint).
- Opciones de despliegue: LeRobot con `lerobot-rollout --strategy.type=base --policy.path=...`; vLLM, llama.cpp, Ollama y TGI no están soportados ni documentados para esta política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_click_bell..._smolvla_b32 (este) | 450.046.176 | no disponible | sin evaluación publicada | apache-2.0 | Hugging Face, librería LeRobot |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Otras políticas VLA de gran tamaño (p. ej. familias tipo pi0/OpenVLA) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos suficientes para comparar parámetros, contexto o rendimiento frente a alternativas concretas; la única comparación documentada es que este checkpoint es un ajuste fino de `lerobot/smolvla_base`.

## Limitaciones y advertencias
- Especialización extrema: el modelo está entrenado para una única tarea ("Tap the top center of the blue dome-shaped bell.") y un único tipo de robot (`arm`); fuera de ese escenario su comportamiento no está garantizado.
- Ausencia total de evaluación: no hay tasas de éxito en robótica real, por lo que no puede afirmarse su fiabilidad en producción.
- Dependencia de la configuración de cámaras: requiere exactamente tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y estado de 6 dimensiones; nombres o índices incorrectos invalidan la inferencia.
- Dataset pequeño: 50 episodios y 4570 fotogramas a 30 FPS limitan la generalización ante cambios de posición, iluminación, distractores o robots distintos.
- Sin información sobre sesgos, idiomas ni alucinación: al ser una política de acción y no un modelo generativo de texto, estas categorías no están documentadas y no deben asumirse.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos; no se documentan restricciones adicionales.
- Caveat de producción: la model card recomienda citar el método (arXiv:2506.01844) y LeRobot; la versión de LeRobot usada en entrenamiento es 0.6.2, por lo que conviene verificar compatibilidad con versiones distintas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_click_bell_recorded_1_sfagen_49_3cam_setA_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_click_bell_recorded_1_sfagen_49_3cam_setA
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_click_bell_recorded_1_sfagen_49_3cam_setA
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
