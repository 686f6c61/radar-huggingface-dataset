# SFAgen/openarm_rotate_cap_lerobot_real_v01_gr00t_b64

## Resumen
`SFAgen/openarm_rotate_cap_lerobot_real_v01_gr00t_b64` es una política de robótica (vision-language-action, VLA) entrenada con LeRobot y el tipo de política `groot` sobre el dataset `SFAgen/openarm_rotate_cap_lerobot_real_v01`. Se trata de un ajuste fino de GR00T N1.7, el modelo fundacional cross-embodiment de NVIDIA para razonamiento y habilidades de robots humanoides, que combina un backbone de visión-lenguaje Cosmos-Reason2/Qwen3-VL con un transformer de acciones de flow matching.

El modelo resuelve una tarea concreta de manipulación bimanual: "Use both hands to grab the handled tool, insert it into the cap, and rotate the handle to tighten it." Para ello consume estado propioceptivo (vector de dimensión 16) y tres cámaras (`body_cam`, `wrist_cam`, `right_wrist_cam`, a 480x640 RGB) y produce un vector de acción de dimensión 16, con una frecuencia de entrenamiento de 30 FPS.

Su relevancia es práctica: demuestra el flujo completo de captura de datos reales, entrenamiento de una política GR00T en LeRobot 0.6.2 y despliegue directo sobre un robot OpenArm (`openarm_umeow`), todo con licencia Apache 2.0. Los metadatos del Hub reportan 3.144.016.000 parámetros totales y un repositorio de 12,6 GB. No es un modelo de propósito general: es un especialista de tarea entrenada con 10 episodios y 25.235 frames.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone visión-lenguaje Cosmos-Reason2/Qwen3-VL + transformer de acciones de flow matching (GR00T N1.7) |
| Parámetros totales | 3.144.016.000 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en inglés vía `--task`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento
GR00T N1.7 es un modelo fundacional cross-embodiment que condiciona la predicción de acciones en visión, lenguaje y propiocepción. El backbone Cosmos-Reason2/Qwen3-VL procesa las imágenes y la instrucción textual, y una cabeza de tipo flow-matching action transformer genera la trayectoria de acción continua. La política se ha entrenado y publicado con LeRobot 0.6.2 y el tipo de política `groot`.

Los datos de entrenamiento provienen del dataset `SFAgen/openarm_rotate_cap_lerobot_real_v01`: 10 episodios y 25.235 frames a 30 FPS, con tres cámaras y estado de 16 dimensiones. La configuración de entrenamiento fue de 20.000 pasos, batch size 64, optimizador AdamW, learning rate 0.0001 y semilla 1000. No se documenta el número de tokens, la composición completa del dataset ni si se aplicaron etapas de RLHF o DPO en este ajuste.

## Capacidades
- Política de imitación visuomotora para manipulación robótica bimanual.
- Consumo de observaciones multimodales: estado propioceptivo `(16,)` y tres imágenes RGB `(3, 480, 640)`.
- Generación de acciones continuas de dimensión 16 a partir de la observación actual.
- Condicionamiento por instrucción en lenguaje natural mediante el campo `--task`.
- Ejecución autónoma mediante `lerobot-rollout` con estrategia `base`.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train`, visualización del dataset e inferencia con la CLI estándar.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual ni visión general fuera del bucle de control robótico.

## Casos de uso
- **Automatización de ensamblaje con los dedos:** insertar y roscar un cabezal roscado sobre un mango, replicando la tarea entrenada; el modelo está ajustado específicamente a esa secuencia bimanual con tres vistas simultáneas.
- **Investigación en imitación de tareas de roscado:** servir como línea base reproducible para estudiar variaciones de posición de objeto, iluminación o distracciones en tareas de inserción y giro.
- **Transferencia entre robots OpenArm:** al ser una política `openarm_umeow` con estado de 16 dimensiones, es útil para evaluar la variabilidad de ejecución entre unidades del mismo tipo de robot.
- **Generación de datos sintéticos de demostración:** ejecutar la política con `lerobot-rollout` y registrar episodios para ampliar el dataset original en tareas relacionadas.
- **Pruebas de estrés de control de bajo nivel:** medir estabilidad de las acciones generadas a 30 FPS en bucles reales y comparar con controladores programados.
- **Integración en un pipeline de aprendizaje por imitación:** usar el flujo `lerobot-train --policy.type=groot` como plantilla para entrenar políticas GR00T sobre otros datasets propios con la misma interfaz de observaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet."). No se dispone de tasas de éxito, métricas de precisión de acción ni throughput medido.

## Requisitos de hardware
- Tamaño del repositorio: 12,6 GB, que da una cota inferior del espacio en disco y de la memoria necesaria para cargar los pesos en precisión completa.
- VRAM estimada para inferencia con los 3.144 millones de parámetros: del orden de 6-7 GB en bf16/fp16 solo para pesos, más el coste del backbone de visión (tres imágenes de 480x640) y de las activaciones; una estimación prudente ronda los 10-16 GB en GPU.
- GPU recomendadas: NVIDIA A100, H100 o L40S para entrenamiento y ejecución con margen; GPUs de consumo como RTX 4090 (24 GB) son plausibles para inferencia según la estimación anterior, aunque no hay confirmación del autor. No hay datos para GPUs con menos de 12 GB.
- Opciones de despliegue: inferencia mediante `lerobot-rollout --policy.path=...` con `--policy.device=cuda`; entrenamiento mediante `lerobot-train --policy.type=groot`. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI para esta política.
- Latencia y throughput: no disponibles. La política está entrenada sobre datos a 30 FPS, lo que fija el ritmo de control objetivo, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/openarm_rotate_cap_lerobot_real_v01_gr00t_b64 | Política VLA ajustada en LeRobot (GR00T N1.7) | 3.144.016.000 | no disponible | Apache 2.0 | Hub de Hugging Face |
| GR00T N1.7 (NVIDIA, base) | Modelo fundacional cross-embodiment | no disponible | no disponible | No indicada en la información | GitHub NVIDIA/Isaac-GR00T |
| Otras políticas de la familia groot en LeRobot | Políticas VLA para robots concretos | no disponible | no disponible | Apache 2.0 (habitual en el ecosistema LeRobot) | Hub de Hugging Face |

No se dispone de datos comparativos de rendimiento para estos modelos en la información proporcionada.

## Limitaciones y advertencias
- Entrenada con un único dataset de 10 episodios para una única tarea ("grab the handled tool, insert it into the cap, and rotate the handle to tighten it"); la generalización a otras tareas, objetos o robots no está demostrada.
- No hay tasa de éxito publicada en robot real; cualquier despliegue en producción requiere evaluación propia con ensayos repetidos.
- Las observaciones están fijadas a tres cámaras concretas (`body_cam`, `wrist_cam`, `right_wrist_cam`) y a la resolución 480x640; cambiar nombres, número de cámaras o resolución rompe la interfaz de la política.
- La dimensión de estado y acción es 16; es incompatible con robots cuyo espacio articular no mapea a 16 dimensiones.
- Frecuencia de datos de 30 FPS: la política no ha visto episodios a otras frecuencias ni con jitter relevante.
- No hay información sobre sesgos, sesgo demográfico ni riesgo de alucinación (concepto aplicable aquí al riesgo de acciones erróneas o inseguras, no documentado por el autor).
- La licencia Apache 2.0 permite uso comercial, pero la política hereda dependencias del backbone NVIDIA GR00T N1.7: conviene verificar la licencia del modelo base antes de uso comercial.
- El repositorio reporta 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado y sin validación comunitaria.
- No se documentan cuantizaciones listas para usar ni soporte de ejecución en CPU.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SFAgen/openarm_rotate_cap_lerobot_real_v01_gr00t_b64
- Dataset: https://huggingface.co/datasets/SFAgen/openarm_rotate_cap_lerobot_real_v01
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/openarm_rotate_cap_lerobot_real_v01
- Repositorio GR00T N1.7 (NVIDIA): https://github.com/NVIDIA/Isaac-GR00T
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de GR00T en LeRobot: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Flujo de aprendizaje por imitación: https://huggingface.co/docs/lerobot/en/il_robots
- Hoja de referencia de la CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
