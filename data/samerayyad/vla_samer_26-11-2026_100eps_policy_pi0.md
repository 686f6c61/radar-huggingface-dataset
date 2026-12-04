# SamerAyyad/VLA_Samer_26.11.2026_100eps_policy_Pi0

## Resumen

Este repositorio contiene una política Vision-Language-Action (VLA) denominada `pi0`, desarrollada por SamerAyyad como fine-tuning del modelo base `lerobot/pi0_base`. π₀ es un modelo fundacional de robótica de propósito general creado por Physical Intelligence, capaz de interpretar entradas visuales e instrucciones en lenguaje natural para controlar distintos tipos de robots. La implementación en LeRobot está adaptada del repositorio OpenPI de los autores originales.

Se trata de un ajuste específico para un robot UR5 equipado con una pinza de succión, entrenado sobre un dataset propio de 100 episodios (67.696 fotogramas a 30 FPS) para una única tarea: recoger una CPU con la pinza de succión y colocarla en una caja. El modelo consume una imagen de cámara de 480x640 píxeles y un vector de estado de 7 dimensiones, y produce un vector de acción de 7 dimensiones.

Con 4.028 millones de parámetros y un tamaño de repositorio de 8,9 GB en formato safetensors, esta ficha representa un caso de uso muy concreto de fine-tuning de un VLA sobre hardware real. Es relevante para quienes exploran el despliegue de políticas de imitación en brazos robóticos industriales con el ecosistema LeRobot, aunque su alcance está limitado a la tarea y el robot específicos para los que fue entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀ (Physical Intelligence), implementación LeRobot/OpenPI |
| Parámetros totales | 4.028.019.472 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en lenguaje natural, sin lista de idiomas publicada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi0_base |
| Tipo de robot | UR5 con pinza de succión |
| Entradas | imagen de cámara (3, 480, 640) y estado (7,) |
| Salidas | acción (7,) |
| Tamaño del repositorio | 8,9 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del VLA π₀ de Physical Intelligence, adaptado a LeRobot. π₀ es una política generalista que combina percepción visual, comprensión de lenguaje natural y generación de acciones motoras en un único modelo. La arquitectura subyacente corresponde a la publicada por Physical Intelligence en su blog y en el repositorio OpenPI, si bien la model card no detalla la composición interna (backbone de visión, encoder de lenguaje, cabeza de acciones, uso de flow matching u otras técnicas de generación de acciones).

El entrenamiento se realizó sobre el dataset `SamerAyyad/VLA_Samer_26.11.2026_100eps`, compuesto por 100 episodios y 67.696 fotogramas a 30 FPS, todos ellos correspondientes a una única tarea: "Pick up the CPU with the suction gripper and place it in the box". La configuración de entrenamiento reportada incluye 20.000 pasos, batch size de 32, optimizador AdamW, learning rate de 2,5e-05, semilla 1000 y LeRobot versión 0.6.2. No se especifica el número de tokens de entrenamiento, la composición del dataset más allá de los episodios indicados, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en políticas de imitación robótica).

## Capacidades

- Control robótico de un brazo UR5 con pinza de succión para la tarea específica de recoger una CPU y depositarla en una caja.
- Percepción visual a partir de una cámara RGB con resolución 480x640.
- Interpretación de instrucciones de tarea en lenguaje natural (la tarea se pasa como cadena de texto en el comando de rollout).
- Generación de acciones continuas de 7 dimensiones (posición/orientación y estado de la pinza).
- Política de imitación entrenada de extremo a extremo sobre demostraciones teleoperadas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo thinking; el modelo es una política VLA orientada exclusivamente al control motor.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la secuencia de recogida de una CPU con succión y depósito en caja sobre un UR5, adecuado para tareas repetitivas de manipulación en entornos controlados.
- Prototipado rápido de políticas de imitación con LeRobot: sirve como referencia de fine-tuning de π₀ sobre un dataset propio de 100 episodios, útil para equipos que quieran replicar el flujo de entrenamiento con su propio hardware.
- Investigación en manipulación robótica: permite estudiar el comportamiento de un VLA fundacional ajustado a una tarea concreta y comparar la generalización frente al modelo base `lerobot/pi0_base`.
- Docencia y formación en robótica: el modelo y su dataset asociado (visualizable en el Space de LeRobot) constituyen un ejemplo completo de pipeline de imitación, desde la grabación hasta el despliegue.
- Validación de hardware UR5 con succión: útil para verificar la integración de cámaras, calibración y comunicación con el robot antes de escalar a tareas más complejas.
- Benchmark interno de políticas VLA: al ser un fine-tuning acotado, puede emplearse como línea base para medir mejoras de nuevas políticas sobre la misma tarea y robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.028 millones de parámetros en safetensors (8,9 GB de repositorio), la inferencia en precisión completa requiere al menos ~16 GB de VRAM, aunque este cálculo no está confirmado por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar GPUs de gama alta (A100, H100) o consumer de gama alta (RTX 4090, 24 GB), pero no hay datos oficiales.
- ¿Cabe en consumer GPU?: no confirmado. El tamaño del checkpoint sugiere que una GPU con 24 GB podría albergarlo en FP16, pero no se ha verificado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamerAyyad/VLA_Samer_26.11.2026_100eps_policy_Pi0 | 4.028 M | no disponible | Pick-and-place CPU con UR5 | apache-2.0 | Hugging Face (32 descargas) |
| lerobot/pi0_base | no disponible | no disponible | Política VLA generalista | no disponible en la información | Hugging Face |
| π₀ original (Physical Intelligence) | no disponible | no disponible | Política VLA generalista multi-robot | no disponible en la información | Blog y OpenPI |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea ("Pick up the CPU with the suction gripper and place it in the box") y un único robot (UR5 con succión); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- No se han publicado resultados de evaluación, por lo que se desconoce la tasa de éxito real en el robot.
- Riesgo de alucinación motora: al ser una política de imitación, puede generar acciones plausibles pero incorrectas ante situaciones no vistas durante el entrenamiento (nuevas posiciones de objetos, iluminación distinta, oclusiones).
- Sesgos conocidos: no documentados, pero al entrenarse sobre 100 episodios de un único operador y entorno, hereda los sesgos de esas demostraciones (posiciones, velocidades, trayectorias).
- Limitaciones de idioma: no se especifica qué idiomas acepta la instrucción de tarea; la model card solo muestra la instrucción en inglés.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `lerobot/pi0_base` y del π₀ original de Physical Intelligence, que no se detalla en la información disponible.
- El repositorio tiene muy baja adopción (32 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de validación por parte de terceros.
- Para producción, es imprescindible validar la política en el robot real con múltiples repeticiones y condiciones variables antes de confiar en ella.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SamerAyyad/VLA_Samer_26.11.2026_100eps_policy_Pi0
- Dataset de entrenamiento: https://huggingface.co/datasets/SamerAyyad/VLA_Samer_26.11.2026_100eps
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamerAyyad/VLA_Samer_26.11.2026_100eps
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Repositorio OpenPI: no disponible como enlace directo en la información; referenciado en la model card
- Guía LeRobot pi0: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
