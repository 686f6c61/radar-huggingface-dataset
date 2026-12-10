# SamerAyyad/VLA_Samer_24.09.2026_200eps_Pi0_expert_policy

## Resumen

Este repositorio contiene una política Vision-Language-Action (VLA) denominada `pi0`, un ajuste fino del modelo base `lerobot/pi0_base` publicado por SamerAyyad. El modelo original π₀ es un modelo fundacional de robótica desarrollado por Physical Intelligence que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motoras para controlar robots. La implementación utilizada aquí es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence.

El ajuste fino se ha entrenado sobre un conjunto de datos propio de 300 episodios (189.884 fotogramas a 30 FPS) para una tarea concreta de manipulación con un robot UR5: coger una CPU con una ventosa y colocarla en una caja. El modelo consume una imagen de cámara de 480x640 y un vector de estado de 7 dimensiones, y produce un vector de acción de 7 dimensiones.

Con 4.028.019.472 parámetros y un tamaño de repositorio de 17,8 GB, se trata de un modelo de gran tamaño para robótica que requiere GPU de gama alta para inferencia. Es relevante como ejemplo práctico de ajuste fino de un modelo fundacional VLA sobre hardware asequible (UR5) y tareas industriales específicas, si bien las descargas y validación pública son todavía muy limitadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), basada en π₀ (transformer multimodal con flujo de acciones) |
| Parámetros totales | 4.028.019.472 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones se proporcionan como texto de tarea) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Biblioteca | lerobot |
| Modelo base | lerobot/pi0_base |
| Tipo de robot | ur5 |
| Entradas | imagen (3, 480, 640) + estado (7,) |
| Salidas | acción (7,) |
| Tamaño del repositorio | 17,8 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del π₀ base de Physical Intelligence, un modelo fundacional VLA que integra un codificador visual, un modelo de lenguaje y un cabezal de generación de acciones. La implementación corresponde a LeRobot, que adapta el código de OpenPI. La información disponible no detalla la composición interna exacta (número de capas, dimensión oculta, mecanismo de atención) ni el número de tokens de preentrenamiento del modelo base.

El ajuste fino se realizó con LeRobot 0.6.2 durante 20.000 pasos, con tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 2,5e-05 y semilla 1000. El conjunto de datos de entrenamiento (`SamerAyyad/VLA_Samer_11.10.2026_300eps`) contiene 300 episodios y 189.884 fotogramas a 30 FPS para una única tarea: "Pick up the CPU with the suction gripper and place it in the box". No se menciona el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste fino por imitación.

## Capacidades

- Control robótico de manipulación: genera acciones de 7 dimensiones para un robot UR5 a partir de observaciones visuales y de estado.
- Comprensión de instrucciones en lenguaje natural: la tarea se proporciona como texto (`--task="..."`) y el modelo la interpreta para condicionar la política.
- Percepción visual: procesa imágenes de cámara de 480x640 píxeles.
- Ejecución de tareas de pick-and-place con ventosa: entrenado específicamente para coger una CPU y depositarla en una caja.
- Inferencia en tiempo real a 30 FPS: el conjunto de datos y la configuración están pensados para control a esa frecuencia.
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No se dispone de información sobre soporte de tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento explícito.

## Casos de uso

- Automatización de pick-and-place industrial: el modelo puede controlar un UR5 para coger componentes (en este caso una CPU) con una ventosa y colocarlos en una caja, sustituyendo programación explícita de trayectorias por una política aprendida por imitación.
- Prototipado rápido de políticas robóticas: gracias a LeRobot y al modelo base π₀, un equipo puede grabar 300 episodios con un UR5 y obtener una política funcional en unas horas de entrenamiento (20.000 pasos), lo que acelera la validación de casos de uso.
- Investigación en imitación visual-motora: sirve como referencia reproducible para estudiar cómo un VLA fundacional se adapta a una tarea concreta con un dataset pequeño y hardware de laboratorio.
- Manipulación con ventosa en líneas de montaje: la política está especializada en agarre por succión, adecuada para componentes planos como placas o CPUs, y puede integrarse en celdas de fabricación.
- Base para ajustes finos adicionales: al estar publicada con licencia Apache 2.0 y formato safetensors, puede reutilizarse como punto de partida para otras tareas de manipulación con el mismo robot o similar.
- Docencia y demostraciones de VLA: el repositorio incluye comandos de despliegue (`lerobot-rollout`) y visualización del dataset, lo que facilita su uso en cursos o talleres de robótica aprendida.
- Evaluación comparativa de políticas: permite comparar el rendimiento de un ajuste fino de π₀ frente a políticas entrenadas desde cero en la misma tarea y robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4.028 millones de parámetros en safetensors (17,8 GB en fp32 o bf16 según el repo), se requiere al menos una GPU con 24 GB de VRAM para cargar los pesos en precisión completa; con cuantización a 8 bits podría reducirse a ~8-10 GB, aunque no se documentan cuantizaciones para este modelo.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia sin cuantizar; RTX 4090 (24 GB) podría ser suficiente en bf16 si el resto del pipeline (codificador visual, buffers) cabe en memoria.
- Cabe en GPU de consumo: probablemente en RTX 4090 o RTX 3090 (24 GB) en bf16, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de política robótica.
- Latencia y throughput: no disponibles. El sistema está pensado para control a 30 FPS, pero no se publican medidas reales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SamerAyyad/VLA_Samer_24.09.2026_200eps_Pi0_expert_policy | 4.028 M | no disponible | Pick-and-place UR5 con ventosa | Apache 2.0 | Hugging Face (7 descargas) |
| lerobot/pi0_base | no disponible en la información | no disponible | Política VLA generalista | Apache 2.0 (según repo base) | Hugging Face |
| π₀ original (Physical Intelligence) | no disponible en la información | no disponible | Política VLA generalista multi-robot | no disponible en la información | OpenPI (open source) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea ("coger la CPU con la ventosa y colocarla en la caja") y un único robot (UR5); no es un modelo generalista listo para otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real, por lo que se desconoce su robustez ante cambios de iluminación, posiciones de objetos o distracciones.
- Sesgos y alucinaciones: al ser una política de imitación, puede reproducir sesgos de las demostraciones (posiciones, velocidades, agarres) y fallar de forma impredecible fuera de la distribución de entrenamiento. No aplica el concepto de alucinación textual, pero sí el de acciones erróneas.
- Dependencia de la cámara y calibración: los nombres de cámara y las claves de observación deben coincidir exactamente con los del entrenamiento; cualquier cambio en la configuración de hardware invalida la política.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el modelo base π₀ puede tener condiciones adicionales que deben verificarse en su repositorio original.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea está en inglés y no se ha validado en otros idiomas.
- Madurez: 7 descargas y 0 likes indican que es un experimento personal, no un modelo validado por la comunidad.
- Requisitos de hardware elevados: 17,8 GB de pesos y 4.028 M de parámetros implican GPU de gama alta para inferencia en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamerAyyad/VLA_Samer_24.09.2026_200eps_Pi0_expert_policy
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SamerAyyad/VLA_Samer_11.10.2026_300eps
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SamerAyyad/VLA_Samer_11.10.2026_300eps
- Blog de π₀ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía de LeRobot para π₀: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
