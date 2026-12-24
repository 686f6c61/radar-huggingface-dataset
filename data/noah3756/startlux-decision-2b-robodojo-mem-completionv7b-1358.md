# noah3756/StartLux-Decision-2B-RoboDojo-Mem-CompletionV7B-1358

## Resumen

StartLux-Decision-2B-RoboDojo-Mem-CompletionV7B-1358 es una fusión de un evaluador de finalización de tareas ("completion evaluator") y un adaptador, publicada por el usuario noah3756 dentro del proyecto embodied-planner-harness. El modelo está etiquetado para robótica y se presenta como una versión de comparación (V7B-1358) de un sistema mayor, no como un modelo generalista independiente.

Su relevancia es acotada: la model card indica explícitamente que el repositorio solo conserva artefactos del modelo y que, para ejecutar el sistema completo, hacen falta el código fuente del planificador, modelos de percepción y dependencias de simulador. El repositorio apenas tiene descargas ni "likes", se creó el 24 de diciembre de 2026 y está basado en la familia `qwen3_5` (etiqueta declarada por el autor).

No hay información pública sobre parámetros reales, longitud de contexto, idiomas, licencia o entrenamiento. Aunque el nombre contiene "2B", la ficha advierte que el alcance de los recuentos de parámetros no está verificado y no se infiere tamaño de VRAM a partir del nombre. La única cifra objetiva es el tamaño del repo: 4,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta del repo: qwen3_5) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card indica que se conservan los ficheros de licencia originales "donde estén disponibles") |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4,7 GB |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

No se ha publicado información detallada de arquitectura en la documentación disponible. La etiqueta `qwen3_5` sugiere que el artefacto deriva de la familia Qwen 3.5 y la descripción lo identifica como una fusión ("merged") de un evaluador de finalización y un adaptador, una técnica habitual para combinar los pesos de una LoRA con el modelo base y obtener un checkpoint único.

Tampoco hay datos sobre tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas. La model card solo indica que el artefacto se archivó desde un espacio de trabajo del usuario (embodied-planner-harness) el 24 de diciembre de 2026 y que forma parte de una comparación V7B-1358.

## Capacidades

- Evaluación de finalización de tareas (*completion evaluator*) dentro de un *harness* de planificación encarnada.
- Planificación en entornos robóticos, presumiblemente mediante el sistema embodied-planner-harness del que forma parte.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el rol "completion evaluator" sugiere integración en bucles de decisión, pero no se detalla.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo *thinking*, visión, audio): no disponible.

## Casos de uso

- **Evaluación de políticas en entornos simulados**: el modelo se usaría como juez de finalización dentro del *harness* para decidir si un agente robótico ha completado una tarea en RoboDojo, permitiendo comparar checkpoints (por ejemplo, la variante V7B-1358 frente a otras).
- **Selección de candidatos en planificación**: como evaluador de "completion", filtraría trayectorias generadas por el planificador antes de ejecutarlas en el simulador.
- **Investigación en planificación encarnada**: serviría para reproducir o comparar resultados de embodied-planner-harness, cargando el modelo junto con el código del planificador y los modelos de percepción requeridos.
- **Línea base para experimentos de fusión de adaptadores**: el checkpoint, al ser un "merged" de adaptador y evaluador, puede usarse como referencia para medir el efecto de distintas variantes de fusión (V7B frente a otras versiones).
- **Integración en pipelines de evaluación offline**: con 4,7 GB de safetensors, se puede cargar en un nodo de cómputo con GPU suficiente para ejecutar evaluaciones en lote sobre épocas del simulador.
- **Reproducción de comparativas A/B de checkpoints**: el nombre incluye el identificador 1358, pensado para trazar la versión concreta empleada en experimentos previos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repo no incluye métricas de MMLU, HumanEval, GSM8K ni métricas específicas de robótica (éxito de tarea, recompensa media en RoboDojo, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible para el modelo en sí (el autor no publica número de parámetros). Como referencia, con 4,7 GB de pesos en safetensors, una carga en bf16 o fp16 requeriría aproximadamente 2× el almacenamiento (~9,4 GB) más activaciones y KV cache, pero es una estimación dependiente del formato real de los pesos.
- GPU recomendadas: no disponibles. Cualquier GPU con ≥16 GB de VRAM (por ejemplo, RTX 4090, L4, A10) sería un punto de partida razonable si se confirma que los pesos son de baja precisión, pero no hay datos para afinar la recomendación.
- ¿Cabe en GPU de consumo?: probablemente en RTX 4090/5090 si el repositorio almacena pesos en bf16/fp16 y el modelo está en el rango de 2B efectivos, pero el dato no está verificado.
- Opciones de despliegue: al ser safetensors y etiquetarse como `qwen3_5`, sería compatible con transformers y vLLM si la arquitectura coincide con la de Qwen 3.5. No se mencionan GGUF, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.
- Nota: la model card insiste en que ejecutar el sistema completo requiere planificador, modelos de percepción y simulador, por lo que la VRAM total dependerá de esas dependencias adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso | Notas |
|---|---|---|---|---|---|
| StartLux-Decision-2B-RoboDojo-Mem-CompletionV7B-1358 | no disponible | no disponible | no disponible | evaluador de finalización en RoboDojo | 4,7 GB safetensors; sin descargas |
| Otras variantes de StartLux en el espacio de noah3756 | no disponible | no disponible | no disponible | evaluación/planificación robótica | no disponible |
| Qwen 3.5 (familia base) | no disponible | no disponible | no disponible | generalista | base declarada por la etiqueta |

No se dispone de información de comparativas cuantitativas ni de modelos directamente equivalentes en la documentación pública del repositorio.

## Limitaciones y advertencias

- La model card es muy escasa: no aporta arquitectura, contexto, idiomas ni licencia; cualquier uso en producción requiere inspeccionar los ficheros de licencia del repo.
- El repositorio es un artefacto aislado de un sistema mayor; el modelo por sí solo no puede ejecutar el flujo completo de planificación robótica.
- Riesgo de alucinación y sesgos: no disponibles; no hay evaluación publicada.
- El nombre incluye "2B" pero el autor no confirma el número real de parámetros; no debe asumirse tamaño ni VRAM a partir del nombre.
- Cero descargas y cero "likes" en el momento de la ficha: no hay evidencia comunitaria de uso ni de validación independiente.
- Al tratarse de un checkpoint de comparación (V7B-1358), podría estar destinado a experimentos y no a despliegue estable; no hay nota de soporte.
- Comprobar los avisos de licencia originales antes de cualquier uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/noah3756/StartLux-Decision-2B-RoboDojo-Mem-CompletionV7B-1358
- No se han encontrado más enlaces (paper, blog, repositorio de código, demo) en la información disponible.
