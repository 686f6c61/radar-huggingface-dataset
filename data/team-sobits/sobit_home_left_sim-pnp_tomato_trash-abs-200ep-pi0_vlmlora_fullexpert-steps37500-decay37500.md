# team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi0_vlmlora_fullexpert-steps37500-decay37500

## Resumen

Este repositorio contiene una política Vision-Language-Action (VLA) denominada pi0, desarrollada originalmente por Physical Intelligence y adaptada a LeRobot por Hugging Face. El modelo base es `lerobot/pi0_base`, un modelo fundacional de robótica de propósito general que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motrices para controlar distintos tipos de robots. Este checkpoint concreto ha sido ajustado por el equipo team-sobits para una tarea específica de manipulación móvil.

El ajuste fino se ha realizado sobre el dataset `team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep`, compuesto por 200 episodios y 48.141 fotogramas a 10 FPS, con la tarea única "Throw the tomato can into the trash bin" (lanzar la lata de tomate a la papelera). El modelo opera con un robot de tipo `mobile_manipulator` y dos cámaras: `head_camera` (480x640) y `hand_left_camera` (400x640), consumiendo un vector de estado de 20 dimensiones y produciendo un vector de acción de 20 dimensiones.

La relevancia de esta ficha radica en que ejemplifica el flujo actual de ajuste fino de modelos fundacionales de robótica mediante LeRobot, con licencia Apache 2.0 y pesos en formato safetensors. No obstante, se trata de un checkpoint muy especializado, con escasa difusión (18 descargas) y sin resultados de evaluación publicados, por lo que su utilidad práctica fuera del entorno concreto de entrenamiento es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en pi0 (transformer multimodal con adaptador LoRA en el componente VLM y experto completo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo se basa en pi0, una política VLA de propósito general que integra un modelo visión-lenguaje con un cabezal de acciones. La variante aquí publicada incorpora un ajuste LoRA sobre el componente VLM (`pi0_vlmlora`) manteniendo el experto de acciones completo (`fullexpert`), lo que sugiere una estrategia de bajo rango para adaptar la comprensión visual-lingüística sin reentrenar la totalidad del modelo base. El nombre del checkpoint indica 37.500 pasos de entrenamiento con un decaimiento del mismo número de pasos.

El entrenamiento se realizó con LeRobot 0.6.1, optimizador AdamW, batch size de 16, learning rate de 2,5e-05 y semilla 1000. El dataset consta de 200 episodios de demostración (48.141 fotogramas a 10 FPS) en un entorno simulado de manipulación móvil con una única tarea: depositar una lata de tomate en una papelera. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste por imitación.

## Capacidades

- Generación de acciones motrices de 20 dimensiones a partir de observaciones visuales y de estado propioceptivo.
- Percepción visual multimodal mediante dos cámaras (cabeza y mano izquierda).
- Ejecución de una tarea de manipulación concreta: recoger una lata de tomate y lanzarla a una papelera.
- Control de un robot de tipo manipulador móvil.
- Comprensión de instrucciones en lenguaje natural limitada a la tarea de entrenamiento (el prompt de tarea es "Throw the tomato can into the trash bin").
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general, audio: no disponible (la visión está restringida a las dos cámaras del robot).

## Casos de uso

- Automatización de tareas de recogida de residuos en entornos domésticos simulados: el modelo puede ejecutar la secuencia de aproximación, agarre y lanzamiento de una lata a una papelera, siempre que el robot y las cámaras coincidan con la configuración de entrenamiento.
- Investigación en aprendizaje por imitación: sirve como punto de partida para estudiar cómo el ajuste LoRA sobre un VLM afecta al rendimiento en políticas de manipulación, comparando con el modelo base `lerobot/pi0_base`.
- Reproducción de experimentos de robótica: al estar entrenado con LeRobot 0.6.1 y parámetros documentados, permite replicar el pipeline de entrenamiento y evaluar la reproducibilidad del ajuste fino.
- Benchmark de referencia para tareas de "pick-and-place" en simulación: útil como línea base para comparar nuevas políticas entrenadas sobre el mismo dataset.
- Docencia y formación en VLA: ejemplo didáctico de cómo se estructura un repositorio LeRobot con observaciones, acciones, dataset y configuración de entrenamiento.
- Prototipado de despliegue en robots manipuladores móviles: mediante `lerobot-rollout` se puede probar la política en hardware real con la misma disposición de cámaras, aunque la tasa de éxito no está documentada.
- Evaluación de robustez ante cambios de iluminación o posición de objetos: el checkpoint permite estudiar la degradación de una política sobreajustada a un único escenario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, métricas de MMLU, HumanEval, GSM8K ni de ningún otro benchmark estándar, dado que se trata de una política robótica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 23,6 GB, lo que sugiere pesos en precisión completa o bf16; la inferencia requeriría al menos una GPU con memoria suficiente para cargar el modelo completo (probablemente 24 GB o más, aunque no está confirmado).
- GPU recomendadas: no disponible. Por el tamaño del repositorio, se presume necesario al menos una GPU de clase A100, H100 o RTX 4090, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? No confirmado; probablemente una RTX 4090 (24 GB) podría alojarlo si los pesos se cargan en bf16, pero no hay datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a políticas robóticas de este tipo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi0_vlmlora_fullexpert-steps37500-decay37500 | no disponible | no disponible | sin evaluación publicada | Apache 2.0 | Hugging Face (18 descargas) |
| lerobot/pi0_base | no disponible | no disponible | modelo fundacional, sin métricas específicas en esta ficha | Apache 2.0 | Hugging Face |
| Otras políticas LeRobot ajustadas (p. ej., ACT, Diffusion Policy) | no disponible | no disponible | no disponible | varía | Hugging Face |

No se dispone de datos comparativos cuantitativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al entrenarse sobre un único escenario simulado, el modelo probablemente está sobreajustado a posiciones, iluminación y objetos concretos.
- Riesgo de alucinación: en el contexto robótico, se traduce en acciones erráticas o fallos de agarre cuando el entorno difiere del de entrenamiento; no hay evaluación que lo cuantifique.
- Limitaciones de contexto o idioma: la tarea está restringida a una única instrucción en inglés ("Throw the tomato can into the trash bin"); no se documenta soporte multilingüe ni generalización a otras tareas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base pi0 puede tener condiciones adicionales que el autor no detalla; conviene revisar la licencia de `lerobot/pi0_base`.
- Caveat para producción: sin tasas de éxito publicadas, no es recomendable desplegarlo en entornos reales sin una evaluación previa exhaustiva; además, requiere que el robot y las cámaras coincidan exactamente con la configuración de entrenamiento.
- El checkpoint tiene 18 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- No se especifican los idiomas soportados ni el número de parámetros, lo que dificulta estimar costes de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep-pi0_vlmlora_fullexpert-steps37500-decay37500
- Dataset de entrenamiento: https://huggingface.co/datasets/team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=team-sobits/sobit_home_left_sim-pnp_tomato_trash-abs-200ep
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Blog de Physical Intelligence sobre pi0: https://www.physicalintelligence.company/blog/pi0
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guía LeRobot pi0: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
