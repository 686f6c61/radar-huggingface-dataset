# SamerAyyad/VLA_Samer_07.12.2026_50eps_policy_Pi0

## Resumen

Este repositorio contiene una política Vision-Language-Action (VLA) denominada pi0, un fine-tuning del modelo base `lerobot/pi0_base` de Physical Intelligence, adaptado por SamerAyyad para una tarea concreta de manipulación robótica sobre un brazo UR5. El modelo original pi0 es un modelo fundacional de robótica de propósito general que combina comprensión visual, interpretación de instrucciones en lenguaje natural y generación de acciones motoras, y esta versión concreta ha sido entrenada mediante aprendizaje por imitación sobre un dataset propio de 50 episodios.

La política consume una imagen RGB de 480x640 píxeles y un vector de estado de 7 dimensiones, y produce un vector de acción de 7 dimensiones, lo que la hace directamente desplegable en un UR5 equipado con pinza de succión. Está implementada sobre la librería LeRobot de Hugging Face (versión 0.6.2) y se distribuye en formato safetensors con licencia Apache 2.0.

Su relevancia es acotada pero representativa: se trata de un ejemplo típico de fine-tuning de un modelo VLA fundacional para una tarea industrial concreta ("coger la CPU con la pinza de succión y colocarla en la caja"), con un pipeline reproducible de entrenamiento e inferencia mediante las herramientas CLI de LeRobot. No es un modelo de propósito general ni un LLM, sino una política robótica especializada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (pi0), adaptación LeRobot del modelo de Physical Intelligence |
| Parámetros totales | 4.028.019.472 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,9 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es pi0, un modelo fundacional de robótica de Physical Intelligence que integra percepción visual, comprensión de lenguaje y generación de acciones en una única política generalista. La implementación utilizada aquí procede del repositorio OpenPI de Physical Intelligence y ha sido adaptada a LeRobot. La política recibe como entrada una observación visual `observation.images.camera` con forma `(3, 480, 640)` y un estado proprioceptivo `observation.state` de forma `(7,)`, y emite una acción de forma `(7,)`. El modelo base cuenta con aproximadamente 4.028 millones de parámetros.

El fine-tuning se realizó sobre el dataset `SamerAyyad/VLA_Samer_07.12.2026_50eps`, compuesto por 50 episodios, 32.763 fotogramas a 30 FPS y una única tarea: "Pick up the CPU with the suction gripper and place it in the box". La configuración de entrenamiento fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 2,5e-05 y semilla 1000, ejecutado con LeRobot 0.6.2. No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de alineación posteriores al entrenamiento por imitación.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones para un brazo UR5 con pinza de succión.
- Percepción visual: procesa imágenes RGB de 480x640 a 30 FPS como entrada de observación.
- Condicionamiento por instrucción en lenguaje natural: acepta una descripción textual de la tarea (por ejemplo, "Pick up the CPU with the suction gripper and place it in the box").
- Ejecución de políticas de imitación de extremo a extremo sobre hardware real mediante `lerobot-rollout`.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento simbólico ni procesamiento de audio.

## Casos de uso

- Automatización de pick-and-place industrial: la política ejecuta la secuencia de coger una CPU con pinza de succión y depositarla en una caja, adecuada para líneas de montaje o clasificación de componentes electrónicos.
- Prototipado rápido de tareas robóticas: sirve como plantilla reproducible para entrenar una política VLA sobre un dataset propio de 50 episodios y desplegarla en un UR5 en pocas horas.
- Investigación en aprendizaje por imitación: permite reproducir el pipeline completo de LeRobot (grabación, entrenamiento con `lerobot-train`, rollout con `lerobot-rollout`) sobre un caso real y acotado.
- Benchmark de referencia para fine-tuning de pi0: útil para comparar hiperparámetros (pasos, batch, learning rate) en tareas de manipulación con un solo brazo.
- Demostraciones educativas de VLA: el modelo y su dataset asociado permiten ilustrar cómo un modelo fundacional de robótica se especializa en una tarea concreta con datos limitados.
- Integración en celdas de fabricación con UR5: al estar entrenado específicamente para un UR5 y una tarea de succión, puede desplegarse en entornos controlados donde la variabilidad de objetos y posiciones sea baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.028 millones de parámetros en safetensors (8,9 GB de repo), una estimación en FP16 rondaría los 8-9 GB, pero no está confirmada por el autor.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con al menos 16 GB de VRAM (RTX 4090, A100, H100) sería razonable para FP16, si bien no se documenta.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y superiores por el tamaño del modelo, pero no verificado en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles. El sistema opera a 30 FPS según el dataset de entrenamiento, pero no se reporta latencia de inferencia medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamerAyyad/VLA_Samer_07.12.2026_50eps_policy_Pi0 | 4.028 M | no disponible | Pick-and-place UR5 | Apache 2.0 | Hugging Face |
| lerobot/pi0_base | no disponible | no disponible | Política VLA generalista | Apache 2.0 | Hugging Face |
| Otros fine-tunes de pi0 en LeRobot | variable | no disponible | Tareas específicas | según autor | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenada para una única tarea ("coger la CPU con pinza de succión y colocarla en la caja") sobre un UR5 concreto; no generaliza a otras tareas, objetos o robots sin reentrenamiento.
- Dataset muy reducido: 50 episodios y 32.763 fotogramas, lo que limita la robustez frente a variaciones de iluminación, posiciones de objetos o distractores.
- Sin evaluación publicada: no hay resultados de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia de hardware específico: requiere un UR5 con pinza de succión y una cámara con la configuración exacta de observación (`observation.images.camera` a 480x640, 30 FPS).
- Riesgo de sobreajuste y alucinación motora: al ser una política de imitación con pocos datos, puede generar trayectorias no seguras ante estados no vistos.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea está en inglés.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el entorno real antes de desplegarlo.
- Sin cuantizaciones publicadas: no se ofrecen versiones GGUF, AWQ ni GPTQ, lo que limita el despliegue en hardware de bajos recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamerAyyad/VLA_Samer_07.12.2026_50eps_policy_Pi0
- Dataset de entrenamiento: https://huggingface.co/datasets/SamerAyyad/VLA_Samer_07.12.2026_50eps
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Blog de pi0 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Guía de pi0 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamerAyyad/VLA_Samer_07.12.2026_50eps
