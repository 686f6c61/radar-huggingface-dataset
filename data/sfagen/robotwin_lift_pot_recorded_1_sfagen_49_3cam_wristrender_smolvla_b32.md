# SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32

## Resumen

Este repositorio contiene una política de vision-lenguaje-acción (VLA) llamada `robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32`, publicada por el usuario SFAgen en el Hub de Hugging Face. Se trata de un ajuste fino del modelo base `lerobot/smolvla_base` (SmolVLA), un modelo compacto de visión-lenguaje-acción orientado a robótica manipulativa, con 450.046.176 parámetros (aproximadamente 450 millones) y entrenado mediante el framework LeRobot. Resuelve una tarea concreta: elevar una olla de cocina redonda con asas usando dos brazos en un entorno RoboTwin, con tres cámaras de observación (una vista alta y dos vistas de muñeca).

El modelo consume estado propioceptivo de 6 dimensiones y tres imágenes RGB de 256×256 píxeles, y produce un vector de acción de 14 dimensiones por paso. Está ajustado sobre 50 episodios (6231 fotogramas a 30 FPS) y 20.000 pasos de entrenamiento con batch size 32, optimizador AdamW y tasa de aprendizaje 1e-4. Por su tamaño reducido y su licencia Apache 2.0, es relevante para quienes investigan políticas de imitación asequibles desplegables en hardware de consumo, aunque su ámbito de aplicación se limita estrictamente a la tarea y configuración de robot para la que fue entrenado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) compacta del tipo SmolVLA, basada en transformador multimodal con codificador de visión y módulo de acción; detalles internos no disponibles en la model card |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la entrada es una observación por paso: estado de 6 dimensiones y tres imágenes de 256×256, sin ventana de contexto textual explícita) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,9 GB) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción compacto que combina percepción visual, comprensión de instrucciones de tarea y generación de acciones motoras en una única política. En esta instancia, la política recibe `observation.state` con forma `(6,)` y tres entradas visuales (`observation.images.camera1`, `camera2`, `camera3`) de forma `(3, 256, 256)`, correspondientes a una cámara alta (`cam_high`) y dos cámaras de muñeca (`cam_left_wrist`, `cam_right_wrist`). La salida es un vector `action` de forma `(14,)`, coherente con una plataforma de dos brazos. El modelo base es `lerobot/smolvla_base` y el ajuste fino se realizó con LeRobot 0.6.2.

El entrenamiento se llevó a cabo sobre el dataset `SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristrender`, que contiene 50 episodios y 6231 fotogramas grabados a 30 FPS para la tarea "Raise the round kitchenpot with handles using both arms". La configuración reportada es de 20.000 pasos de entrenamiento, batch size 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. No se detalla en la información disponible la composición del dataset, la existencia de RLHF/DPO ni innovaciones técnicas específicas del ajuste fino; el artículo asociado (arXiv 2506.01844) describe SmolVLA como una política eficiente de bajo coste computacional.

## Capacidades

- Generación de acciones motoras continuas de 14 dimensiones para un robot de dos brazos a partir de observaciones visuales y propioceptivas.
- Percepción visual multimodal con tres cámaras simultáneas (vista alta y dos vistas de muñeca).
- Ejecución de la tarea específica "Raise the round kitchenpot with handles using both arms" en el entorno RoboTwin.
- Aprendizaje por imitación: la política se ha ajustado sobre demostraciones reales/simuladas (50 episodios).
- Condicionamiento por instrucción textual de tarea (el campo `task` se pasa en la inferencia).
- Compatibilidad con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general fuera del bucle de control, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en manipulación bimanual: la política sirve como punto de partida para reproducir o comparar experimentos de elevación de objetos con dos brazos en RoboTwin, usando la instrucción textual y las tres cámaras como entradas.
- Evaluación de políticas VLA compactas: al tener 450 millones de parámetros y licencia Apache 2.0, es adecuada para pruebas académicas de imitación de bajo coste en hardware de consumo.
- Reentrenamiento con datos propios: el repositorio documenta el comando `lerobot-train` partiendo de `lerobot/smolvla_base`, de modo que puede usarse como base para ajustar la misma tarea con nuevas demostraciones.
- Simulación y validación de pipeline: permite probar el flujo completo de LeRobot (grabación, entrenamiento, rollout) antes de invertir en datasets mayores.
- Benchmark de referencia para tareas de "lift pot": al estar entrenada en una tarea concreta y con métricas no publicadas, puede servir como línea base interna en comparativas de algoritmos de imitación.
- Integración en entornos de laboratorio con brazo robótico y tres cámaras calibradas: el comando de despliegue documentado permite lanzar la política durante 60 segundos sobre el robot físico o simulado con `--robot.type=arm`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros en safetensors (repositorio de 0,9 GB), la inferencia en precisión nativa requiere del orden de 1 a 2 GB de VRAM, aunque este dato no está confirmado en la documentación.
- GPU recomendadas: no disponible. SmolVLA se describe como desplegable en hardware de consumo, pero no se enumeran modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada con modelos específicos; el artículo asociado indica que SmolVLA está diseñado para hardware de consumo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), y entrenamiento con `lerobot-train`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA fine-tuned, SFAgen) | 450.046.176 | 3 imágenes 256×256 + estado (6,), salida acción (14,) | Sin resultados publicados | Apache 2.0 | Hugging Face Hub (0 descargas, 0 likes) |
| lerobot/smolvla_base | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face Hub |
| Otros modelos VLA de la misma categoría (p. ej. políticas VLA grandes) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está ajustada para una única tarea ("Raise the round kitchenpot with handles using both arms") y para una configuración de robot concreta (`arm`, tres cámaras `cam_high`, `cam_left_wrist`, `cam_right_wrist`); no se espera generalización fuera de ese dominio.
- Sin evaluación publicada: no hay tasas de éxito ni métricas de robótica que permitan valorar su fiabilidad real.
- Riesgo de alucinación motora: como toda política de imitación entrenada con 50 episodios, puede producir acciones erróneas o inestables ante objetos, posiciones o iluminación distintos a los de entrenamiento.
- Dependencia de calibración: el despliegue exige que los nombres e índices de cámara coincidan con las claves de observación entrenadas; una configuración incorrecta invalida la política.
- Idiomas: no disponibles; la instrucción de tarea está en inglés y no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene conservar avisos de atribución y citar el artículo de SmolVLA y LeRobot.
- Repositorio sin tracción (0 descargas, 0 likes) y creado y actualizado el mismo día; no hay evidencia de mantenimiento ni de validación por terceros.
- No se documentan cuantizaciones ni formatos alternativos, lo que puede limitar el despliegue en dispositivos con poca memoria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristrender_smolvla_b32
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristrender
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_lift_pot_recorded_1_sfagen_49_3cam_wristrender
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Artículo SmolVLA (arXiv 2506.01844): https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
