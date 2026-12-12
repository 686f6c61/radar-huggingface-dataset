# SamerAyyad/VLA_Samer_07.12.2026_20eps_policy_Pi0

## Resumen

Este repositorio contiene un fine-tuning del modelo fundacional de robótica π₀ (Pi0), desarrollado originalmente por Physical Intelligence, adaptado a la librería LeRobot de Hugging Face. Se trata de una política Vision-Language-Action (VLA) generalista que recibe imágenes de cámara y estado propioceptivo del robot, interpreta instrucciones en lenguaje natural y emite comandos de acción de 7 dimensiones. El autor del fine-tuning es SamerAyyad y el modelo está especializado en una única tarea de manipulación con un brazo UR5.

El modelo parte de `lerobot/pi0_base` y se ha entrenado sobre un dataset propio de 20 episodios y 12.901 fotogramas a 30 FPS, con la tarea "Pick up the CPU with the suction gripper and place it in the box". Con 4.028.019.472 parámetros y un repositorio de 8,9 GB en formato safetensors, es un modelo de gran tamano orientado a inferencia en robot real, no a despliegue en GPU de consumo.

Su relevancia es doble: por un lado demuestra el flujo completo de fine-tuning de π₀ en LeRobot sobre un robot concreto (UR5 con pinza de succión); por otro, sirve como ejemplo reproducible de adaptación de un VLA generalista a una tarea industrial específica. No obstante, al ser un modelo de autor individual con cero descargas y sin evaluación publicada, debe tratarse como un artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀ (Pi0), implementación LeRobot |
| Parametros totales | 4.028.019.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en lenguaje natural; el modelo base π₀ soporta inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de π₀ (Pi0) de Physical Intelligence, un VLA que combina un backbone de visión-lenguaje con un cabezal de acciones. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La política consume una imagen RGB de 3×480×640 y un vector de estado de 7 dimensiones, y produce un vector de acción de 7 dimensiones (típicamente posición/orientación del efector y estado de la pinza).

El fine-tuning se realizó con LeRobot 0.6.2 sobre el dataset `SamerAyyad/VLA_Samer_07.12.2026_20eps` (20 episodios, 12.901 fotogramas, 30 FPS, robot UR5). La configuración de entrenamiento fue: 20.000 pasos, batch size 32, optimizador AdamW, learning rate 2,5e-05 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni datos adicionales más allá del dataset citado; se trata, por tanto, de un fine-tuning de imitación supervisada sobre una única tarea.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones para un brazo UR5 con pinza de succión.
- Percepción visual: procesa imágenes RGB de 480×640 procedentes de una cámara.
- Interpretación de instrucciones en lenguaje natural: la tarea se especifica como texto ("Pick up the CPU with the suction gripper and place it in the box").
- Condicionamiento por estado propioceptivo: integra un vector de estado de 7 dimensiones junto con la observación visual.
- Ejecución de políticas de imitación: diseñado para rollout en robot real mediante `lerobot-rollout`.
- Especialización en una tarea única: no se documentan capacidades de generalización a otras tareas, objetos o entornos.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Automatización de pick-and-place con pinza de succión: el modelo ejecuta la secuencia de recogida de una CPU y su depósito en una caja sobre un UR5, adecuado para prototipos de línea de montaje o clasificación de componentes electrónicos.
- Prototipado rápido de políticas VLA: sirve como plantilla reproducible para equipos que quieran adaptar π₀ a su propio robot y tarea usando LeRobot, ya que incluye el comando exacto de entrenamiento y rollout.
- Investigación en imitación supervisada: útil para estudiar el comportamiento de un VLA fine-tuneado con pocos datos (20 episodios) y comparar curvas de éxito frente al modelo base.
- Validación de pipelines de datos robóticos: el dataset asociado (12.901 fotogramas a 30 FPS) permite probar herramientas de visualización y curación de datos de LeRobot.
- Benchmark interno de hardware UR5: permite medir latencia y estabilidad de una política VLA en un brazo industrial concreto antes de invertir en datasets mayores.
- Educación y demos: adecuado para demostraciones de manipulación robótica guiada por lenguaje en entornos controlados, dado su bajo coste de entrenamiento (20.000 pasos) y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja una plantilla vacía para tasas de éxito en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.028 millones de parámetros, en FP16 se requieren aproximadamente 8 GB solo para pesos; contando activaciones y buffers de visión, se recomienda un mínimo de 16 GB de VRAM.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia cómoda; RTX 3090 (24 GB) también es viable en FP16.
- GPU de consumo: posible en RTX 4090/3090 con FP16; en GPUs de 8-12 GB requeriría cuantización, para la cual no se publican pesos alternativos.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía documentada; no se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del robot, la cámara y la GPU, y no se documentan en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamerAyyad/VLA_Samer_07.12.2026_20eps_policy_Pi0 | 4.028.019.472 | no disponible | Pick-and-place UR5 (1 tarea) | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/pi0_base | no disponible en la informacion | no disponible | VLA generalista multi-robot | Apache 2.0 | Hugging Face (modelo base) |
| π₀ original (Physical Intelligence) | no disponible en la informacion | no disponible | VLA generalista multi-robot | no disponible | Blog y OpenPI |

La comparación se limita al modelo base y al π₀ original, ya que no se dispone de datos de benchmarks ni de otros fine-tunes comparables en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenado con 20 episodios para una única tarea; no se espera generalización a otros objetos, posiciones o entornos.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que su fiabilidad en producción es desconocida.
- Sesgos de datos: el dataset refleja una configuración concreta de cámara, iluminación y robot UR5; cambios en estas condiciones pueden degradar el rendimiento.
- Riesgo de sobreajuste: 20.000 pasos sobre 20 episodios sugiere alta probabilidad de sobreajuste al dataset.
- Idiomas: no se documenta soporte multilingüe; las instrucciones de tarea están en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base π₀ y sus dependencias deben verificarse por separado.
- Reproducibilidad: requiere LeRobot 0.6.2 y una configuración de hardware específica (UR5, cámara OpenCV a 640×480 y 30 FPS); los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- Madurez: cero descargas y cero likes en el momento de la consulta; tratar como artefacto experimental, no como modelo listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamerAyyad/VLA_Samer_07.12.2026_20eps_policy_Pi0
- Dataset de entrenamiento: https://huggingface.co/datasets/SamerAyyad/VLA_Samer_07.12.2026_20eps
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamerAyyad/VLA_Samer_07.12.2026_20eps
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Guía de LeRobot para π₀: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de imitación (grabar datos y entrenar): https://huggingface.co/docs/lerobot/en/il_robots
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Blog de π₀ de Physical Intelligence: https://www.physicalintelligence.company/blog/pi0
