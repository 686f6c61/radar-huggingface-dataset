# Songyuan666/HiSTG

## Resumen

HiSTG (Hierarchical Spatiotemporal Graphs) es un modelo de robótica orientado a manipulación bimanual móvil de horizonte largo, desarrollado por el usuario Songyuan666. El modelo emplea grafos espacio-temporales jerárquicos para mantener el contexto de la tarea y coordinar la manipulación con dos brazos a lo largo de secuencias prolongadas de acciones. Se distribuye como un conjunto de checkpoints entrenados conjuntamente en diez tareas, con selecciones específicas por tarea.

La relevancia del modelo radica en su enfoque sobre un problema clásico en robótica: la manipulación bimanual de horizonte largo, donde el estado de la tarea debe mantenerse coherente durante muchas etapas y la coordinación entre ambos brazos es crítica. HiSTG aborda esto mediante una representación jerárquica de grafos espacio-temporales en lugar de una política puramente reactiva.

La información pública disponible es escasa: el repositorio ocupa 38,8 GB, usa pesos en safetensors y PyTorch, y no declara licencia ni idiomas. No se especifican arquitectura detallada, número de parámetros ni longitud de contexto en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (representacion basada en grafos espacio-temporales jerarquicos; detalles de red no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La model card describe HiSTG como un modelo que utiliza grafos espacio-temporales jerárquicos para mantener el contexto de la tarea y guiar la manipulación coordinada de dos brazos en horizontes largos. El modelo se entrena conjuntamente en diez tareas y el repositorio ofrece checkpoints seleccionables por tarea, incluyendo un modelo base de diez tareas y selecciones específicas para "Cook Hot Dogs" y "Turn On the Radio".

No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas más allá de la representación jerárquica de grafos. Tampoco se detalla la arquitectura de red subyacente (transformer, MoE, SSM u otra).

## Capacidades

- Manipulación bimanual móvil: coordinación de dos brazos en tareas de manipulación de horizonte largo.
- Mantenimiento de contexto de tarea mediante grafos espacio-temporales jerárquicos.
- Entrenamiento multi-tarea: diez tareas entrenadas conjuntamente con checkpoints seleccionables por tarea.
- Selección de checkpoint por tarea específica (por ejemplo, cocinar perritos calientes o encender la radio).
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, tool calling ni agentes conversacionales.

## Casos de uso

- Manipulación bimanual doméstica: el modelo puede ejecutar tareas de cocina como "Cook Hot Dogs" usando el checkpoint seleccionado, coordinando ambos brazos en secuencias prolongadas.
- Control de electrodomésticos: el checkpoint "Turn On the Radio" permite encender dispositivos mediante manipulación física coordinada.
- Investigación en robótica de horizonte largo: sirve como base para estudiar cómo las representaciones de grafos espacio-temporales mantienen el contexto de tarea en secuencias largas.
- Entrenamiento multi-tarea: el modelo base de diez tareas permite evaluar la transferencia entre tareas y la especialización por checkpoint.
- Benchmarking de manipulación bimanual: útil para comparar políticas de manipulación bimanual móvil en entornos controlados.
- Prototipado en laboratorio: integrable en el runtime HiSTG para tareas específicas de manipulación con dos brazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime HiSTG específico del autor; descarga mediante `hf download` con inclusión de la carpeta del checkpoint seleccionado.
- Latencia y throughput estimados: no disponible.

El tamaño del repositorio (38,8 GB) sugiere pesos de gran volumen, pero no se especifica el desglose por checkpoint ni los requisitos de memoria en inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de manipulación bimanual móvil de horizonte largo con representaciones de grafos espacio-temporales jerárquicos.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican restricciones ni permisos para uso comercial; es necesario contactar con el autor antes de cualquier uso en producción.
- Idiomas no declarados: no aplica un soporte multilingüe documentado.
- Información técnica muy limitada: sin parámetros, contexto ni detalles de arquitectura, la evaluación rigurosa del modelo es difícil.
- Especialización por tarea: los checkpoints seleccionados están entrenados para tareas concretas; el uso fuera de esas tareas puede degradar el rendimiento.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser un modelo de robótica entrenado en diez tareas, su generalización a entornos no vistos no está documentada.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni señales de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Songyuan666/HiSTG
- Índice de checkpoints: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/index.json
- Checkpoint "Cook Hot Dogs": https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/cook_hot_dogs/selected
- Checkpoint "Turn On the Radio": https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/turning_on_radio/selected
- Modelo base de diez tareas: https://huggingface.co/Songyuan666/HiSTG/tree/main/checkpoints/ten_task_baseline/baseline
