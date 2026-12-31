# SFAgen/robotwin_dump_bin_bigbin_recorded_50_3cam_smolvla_b32

## Resumen
Este repositorio contiene una política de robotica entrenada con LeRobot sobre el modelo SmolVLA, un modelo vision-lenguaje-accion (VLA) compacto. Lo publica el usuario SFAgen y se ha obtenido mediante ajuste fino de `lerobot/smolvla_base` usando el dataset `SFAgen/robotwin_dump_bin_bigbin_recorded_50_3cam`, con 50 episodios y 8.524 frames a 30 FPS de la tarea "Take the simple tabletop trashbin using arm, pour contents inside".

El modelo tiene 450.046.176 parámetros, ocupa 0,9 GB en el repositorio y consume tres cámaras de entrada (256x256x3) junto con un vector de estado de dimensión 6, produciendo un vector de acción de dimensión 14. Es relevante porque muestra el flujo completo de ajuste fino de una política VLA compacta orientada a hardware de consumo, desplegable mediante la librería LeRobot y con licencia Apache-2.0.

No hay datos de idiomas soportados en la información disponible; se trata de un modelo de control motor y no de un modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) SmolVLA, estilo transformer; detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (entrada por observación: 3 imágenes de 256x256x3 y estado de dimensión 6) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento
SmolVLA es un modelo vision-lenguaje-accion compacto presentado en el paper arXiv:2506.01844, disenado para lograr rendimiento competitivo con costes computacionales reducidos y despliegue en hardware de consumo. El modelo recibe observaciones multimodales (tres cámaras de 256x256 y un estado propioceptivo de 6 dimensiones) y emite un vector de acción de 14 dimensiones, lo que corresponde a un brazo robótico con cámaras en muñeca y visión superior.

El ajuste fino parte de `lerobot/smolvla_base` y se realizó con LeRobot 0.6.2 durante 20.000 pasos, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El dataset de entrenamiento contiene 50 episodios (8.524 frames a 30 FPS) de una tarea de manipulación en simulación RoboTwin (retirar un cubo de basura de sobremesa y verter su contenido). No se especifican en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de acciones de control (vector de 14 dimensiones) a partir de observaciones visuales y propioceptivas.
- Política de imitación para una tarea concreta: retirar un cubo de basura de sobremesa con un brazo y verter el contenido.
- Procesamiento de tres cámaras simultáneas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) a 256x256.
- Integración con el ecosistema LeRobot para ejecución en robot y reentrenamiento.
- No consta soporte de tool calling, función calling ni razonamiento multi-paso.
- No consta capacidad multilingüe ni modo de pensamiento (etiquetas think).

## Casos de uso
- Automatización de manipulación en simulación RoboTwin: ejecutar la tarea de vaciado de cubo de basura mediante `lerobot-rollout` sobre el robot `arm`, aprovechando que la política está ajustada exactamente a esa tarea y a esa configuración de cámaras.
- Investigación en imitation learning: servir como línea base reproducible (20.000 pasos, AdamW, lr 1e-4, semilla 1000) para estudiar variabilidad y transferencia de políticas VLA compactas.
- Desarrollo de pipelines de agarre y vertido en brazos robóticos de laboratorio: reutilizar la política como punto de partida y ajustarla con nuevos datasets de 50 episodios similares.
- Benchmarking de hardware de consumo: evaluar latencia y viabilidad de SmolVLA (450 M parámetros, 0,9 GB) en GPU de gama media para control a 30 FPS.
- Prototipado educativo de robótica: enseñar el flujo completo de datos, entrenamiento y despliegue con LeRobot usando un modelo pequeño y licencia permisiva.
- Generación de datos sintéticos de demostraciones: emplear la política como experto para recolectar trayectorias adicionales y ampliar el dataset `robotwin_dump_bin_bigbin_recorded_50_3cam`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; con 450 M parámetros y 0,9 GB de pesos en safetensors, la inferencia en precisión nativa requiere del orden de 2 GB de VRAM, cifra orientativa no confirmada en la información.
- GPU recomendadas: no disponibles en la información; el paper describe despliegue en hardware de consumo.
- Compatibilidad con GPU de consumo: no confirmada en la información; el tamaño de parámetros (450 M) sugiere viabilidad en GPU de gama media, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`) con `--policy.device=cuda`; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están soportadas ni mencionadas.
- Latencia y throughput: no disponibles; la entrada de datos está a 30 FPS y las cámaras se configuran a 30 FPS en el ejemplo de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/robotwin_..._smolvla_b32 (este) | 450.046.176 | 3 cámaras 256x256 + estado (6,) | sin evaluación publicada | apache-2.0 | Hub, 0 descargas |
| lerobot/smolvla_base | no disponible | no disponible | referencia del paper arXiv:2506.01844 | apache-2.0 (según base) | Hub |
| Otras políticas VLA (p. ej. OpenVLA, pi0) | no disponible en la información | no disponible | no disponible en la información | no disponible en la información | no disponible en la información |

La única comparación documentada es con el modelo base `lerobot/smolvla_base`, del que este repositorio es un ajuste fino especializado en una tarea concreta. No se dispone de datos para comparar con otras familias VLA dentro de la información proporcionada.

## Limitaciones y advertencias
- Especialización extrema: la política está entrenada para una única tarea y un único tipo de robot (`arm`); no se espera generalización a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito ni pruebas en robot real, por lo que no se puede asegurar rendimiento en producción.
- Dependencia de la configuración de sensores: requiere exactamente tres cámaras con los nombres y resolución (256x256) del entrenamiento; un cambio de calibración, iluminación o posición de cámara puede degradar el comportamiento.
- Dataset pequeño: 50 episodios y 8.524 frames; riesgo de sobreajuste y baja robustez ante variaciones de posición de objetos o distractores.
- Sesgos: no constan sesgos documentados, pero el dominio simulado (RoboTwin) puede no transferir a entornos reales.
- Licencia Apache-2.0: permite uso comercial con atribución; no hay restricciones adicionales indicadas.
- Repositorio sin descargas ni likes (0/0) en el momento de la consulta: adopción nula y sin mantenimiento verificado.
- No se documentan requisitos de seguridad física; operar un brazo robot con esta política exige supervisión y límites de par/velocidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_dump_bin_bigbin_recorded_50_3cam_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/SFAgen/robotwin_dump_bin_bigbin_recorded_50_3cam
- Paper SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- CLI cheat-sheet: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizar dataset en Spaces: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_dump_bin_bigbin_recorded_50_3cam
