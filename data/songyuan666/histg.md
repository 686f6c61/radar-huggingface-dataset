# Songyuan666/HiSTG

## Resumen

HiSTG (Hierarchical Spatiotemporal Graphs) es un modelo de robótica desarrollado por el usuario Songyuan666 y publicado en Hugging Face bajo el pipeline `robotics`. Aborda el problema de la manipulación bimanual móvil de largo horizonte: coordinar dos brazos robóticos mientras la base se desplaza, manteniendo el contexto de la tarea a lo largo de secuencias extensas. Para ello emplea grafos espaciotemporales jerárquicos que estructuran la información temporal y espacial de la tarea.

El modelo se entrena de forma conjunta en diez tareas distintas (cocinar perritos calientes, encender la radio, colgar cuadros, traer agua, hacer palomitas, recoger basura, mover cajas, entre otras) y el repositorio distribuye checkpoints seleccionados por tarea, además de un modelo base de diez tareas. El repositorio ocupa 221,3 GB y contiene pesos en formato safetensors para PyTorch.

No se dispone de información sobre arquitectura interna, número de parámetros, longitud de contexto, licencia ni idiomas soportados en la información proporcionada. Es relevante ahora porque los modelos de manipulación bimanual de largo horizonte son un área activa de investigación en robótica de servicio, y este repositorio ofrece checkpoints listos para usar por tarea.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de robótica basado en grafos espaciotemporales jerárquicos; detalles internos no disponibles) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors (PyTorch) |
| Tamaño del repositorio | 221,3 GB |
| Pipeline | Robotics |
| Librería | PyTorch |
| Tareas de entrenamiento | 10 tareas conjuntas |

## Arquitectura y entrenamiento

La model card indica que HiSTG utiliza grafos espaciotemporales jerárquicos para mantener el contexto de la tarea y guiar la manipulación coordinada de dos brazos a lo largo de horizontes largos. El modelo se entrena de forma conjunta en diez tareas, y el repositorio proporciona checkpoints seleccionados por tarea, además de un modelo base de diez tareas.

No se dispone de información sobre el número de tokens o episodios de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Tampoco se detalla la arquitectura interna del modelo (transformer, MoE, SSM o híbrida).

## Capacidades

- Manipulación bimanual móvil de largo horizonte: coordinación de dos brazos robóticos con desplazamiento de la base.
- Seguimiento de contexto de tarea mediante grafos espaciotemporales jerárquicos.
- Ejecución de diez tareas específicas: cocinar perritos calientes, encender la radio, colgar cuadros, traer agua, hacer palomitas en microondas, recoger basura y mover cajas a almacenamiento, entre otras.
- Selección de checkpoint por tarea: el repositorio incluye checkpoints seleccionados, finales y alternativos para cada tarea.
- Modelo base de diez tareas para uso generalista.
- No se dispone de información sobre soporte de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento.

## Casos de uso

- Manipulación bimanual en entornos domésticos: el modelo puede ejecutar tareas como cocinar perritos calientes o hacer palomitas en microondas seleccionando el checkpoint correspondiente, lo que resulta adecuado para robótica de servicio en hogares.
- Logística de almacén con dos brazos: la tarea de mover cajas a almacenamiento se aborda con checkpoints finales y alternativos, útil para robots móviles que transportan y colocan objetos.
- Tareas de mantenimiento y montaje: colgar cuadros requiere coordinación bimanual precisa; el checkpoint específico permite reutilizar el modelo en escenarios de instalación.
- Recogida de residuos: la tarea de picking up trash con checkpoint final y alternativo es aplicable a robots de limpieza en espacios públicos o industriales.
- Investigación en manipulación de largo horizonte: el modelo base de diez tareas sirve como punto de partida para experimentos de coordinación bimanual y planificación jerárquica.
- Integración en runtime robótico: el flujo de descarga mediante `hf download` y la apertura del checkpoint en el runtime de HiSTG permiten desplegar el modelo por tarea en un pipeline de robótica existente.
- Evaluación comparativa de checkpoints: los checkpoints finales y alternativos por tarea permiten comparar variantes de entrenamiento en el mismo entorno de ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio ocupa 221,3 GB, pero no se detalla el tamaño de cada checkpoint ni el consumo en inferencia).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime propio de HiSTG para cada tarea; descarga de checkpoints mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica directamente a un modelo de robótica, pero no se dispone de información sobre tasas de fallo en ejecución.
- Limitaciones de contexto o idioma: no disponible.
- El modelo está entrenado específicamente en diez tareas; su generalización fuera de ellas no está documentada.
- El repositorio es muy grande (221,3 GB), lo que exige espacio de almacenamiento y ancho de banda considerables para descargar checkpoints.
- No se detallan requisitos de hardware ni procedimientos de seguridad para la ejecución física de los brazos robóticos.
- La información de la model card es escasa; faltan detalles de arquitectura, entrenamiento y evaluación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Songyuan666/HiSTG
- Índice de checkpoints: https://huggingface.co/Songyuan666/HiSTG/blob/main/checkpoints/index.json
- Checkpoint modelo base de diez tareas: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/ten_task_baseline/baseline
- Checkpoint Cook Hot Dogs: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/cook_hot_dogs/selected
- Checkpoint Turn On the Radio: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/turning_on_radio/selected
- Checkpoint Hanging Pictures (Final): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/hanging_pictures/final
- Checkpoint Hanging Pictures (Alternate): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/hanging_pictures/alternate
- Checkpoint Bring Water: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/bringing_water/selected
- Checkpoint Make Microwave Popcorn (Final): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/make_microwave_popcorn/final
- Checkpoint Make Microwave Popcorn (Alternate): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/make_microwave_popcorn/alternate
- Checkpoint Picking Up Trash (Final): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/picking_up_trash/final
- Checkpoint Picking Up Trash (Alternate): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/picking_up_trash/alternate
- Checkpoint Bringing Water (Final): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/bringing_water/final
- Checkpoint Bringing Water (Alternate): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/bringing_water/alternate
- Checkpoint Moving Boxes To Storage (Final): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/moving_boxes_to_storage/final
- Checkpoint Moving Boxes To Storage (Alternate): https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/moving_boxes_to_storage/alternate
