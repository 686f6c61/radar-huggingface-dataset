# ZhuYuhan/TimeLens2-27B-SFT

## Resumen

TimeLens2-27B-SFT es un modelo de grounding temporal de vídeo desarrollado por ZhuYuhan y el grupo MCG-NJU, construido mediante ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.8-27B. Su tarea principal es, dado un vídeo y una consulta textual, predecir los intervalos temporales relevantes expresados en segundos. Pertenece a la familia TimeLens2, cuyo artículo asociado (arXiv:2607.17423) fue aceptado en ICLR 2027.

El modelo resuelve el problema de la localización de momentos concretos dentro de vídeos largos a partir de lenguaje natural, una tarea central para sistemas de búsqueda y análisis de vídeo. Con 27.356.728.560 parámetros totales (aproximadamente 27,4 mil millones) y pesos en formato safetensors, se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial e integración en investigación. Su relevancia actual radica en que combina un backbone de lenguaje de última generación con capacidades de grounding temporal, un campo en rápida expansión para agentes multimodales y herramientas de edición y recuperación de vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (video-text-to-text), basado en Qwen/Qwen3.8-27B |
| Parametros totales | 27.356.728.560 (aproximadamente 27,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 54,7 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen/Qwen3.8-27B, un transformer multimodal de tipo image-text-to-text, y ha sido ajustado mediante supervisión (SFT) para la tarea específica de grounding temporal de vídeo. El pipeline declarado es video-text-to-text, con etiquetas que indican capacidades de vídeo y localización temporal (temporal-grounding).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre el uso de técnicas como RLHF o DPO. Tampoco se especifican innovaciones técnicas concretas más allá de la propia tarea de predicción de intervalos temporales en segundos a partir de una consulta textual y un vídeo. El artículo asociado (arXiv:2607.17423) y el repositorio oficial de código (github.com/MCG-NJU/TimeLens2) son las fuentes para obtener estos detalles.

## Capacidades

- Grounding temporal de vídeo: dado un vídeo y una consulta en lenguaje natural, predice los intervalos temporales relevantes en segundos.
- Procesamiento multimodal vídeo-texto: entrada conjunta de vídeo y texto.
- Localización de momentos (moment retrieval) en vídeos de distinta duración, incluidos vídeos de ego-centric y de actividad diaria (según los benchmarks evaluados).
- Capacidades heredadas del backbone Qwen/Qwen3.8-27B (generación de texto y razonamiento multimodal), aunque la model card no detalla explícitamente cuáles se conservan tras el SFT.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Capacidades especiales adicionales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Búsqueda de momentos en vídeo: un usuario introduce una consulta como "el momento en que el presentador anuncia el resultado" y el modelo devuelve el intervalo temporal en segundos, adecuado para sistemas de búsqueda semántica sobre archivos de vídeo.
- Indexación y recuperación de contenido audiovisual: integrar el modelo en pipelines que segmentan vídeos largos y etiquetan intervalos relevantes para motores de búsqueda internos.
- Edición de vídeo asistida: localizar automáticamente escenas o acciones concretas para generar cortes preliminares en herramientas de edición.
- Análisis de vídeo egocéntrico: los benchmarks Ego4D-NLQ-v2 y MomentSeeker indican uso en vídeos de primera persona, útil para aplicaciones de asistencia personal o análisis de actividad.
- Moderación y auditoría de contenido: localizar intervalos que coincidan con descripciones textuales para revisión humana posterior.
- Investigación en grounding temporal: servir como modelo de referencia (SFT) para comparar métodos de localización temporal en benchmarks como Charades-STA, ActivityNet Captions o QVHighlights.
- Anotación automática de datasets: generar propuestas de intervalos temporales para acelerar el etiquetado de vídeos en proyectos de investigación.

## Benchmarks y rendimiento

| Benchmark | mIoU (%) |
|---|---:|
| Charades-STA | 62,26 |
| ActivityNet Captions | 64,12 |
| QVHighlights | 73,94 |
| VUE-TR | 50,81 |
| VUE-TR-v2 | 49,60 |
| MomentSeeker | 30,06 |
| Ego4D-NLQ-v2 | 22,54 |
| **Promedio** | **50,48** |

Los dos benchmarks VUE utilizan los subconjuntos de vídeo disponible. El promedio es la media no ponderada sobre los siete benchmarks. No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 27,4 mil millones de parámetros en safetensors, en precisión de 16 bits se requerirían aproximadamente 55 GB de VRAM; en cuantización de 8 bits, alrededor de 27 GB, y en 4 bits, alrededor de 14 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un despliegue en precisión completa requeriría GPUs de clase A100/H100 de 80 GB o configuraciones multi-GPU.
- Cabida en GPU de consumo: no disponible de forma confirmada; con cuantización agresiva podría ser viable en GPUs de 24 GB, pero no hay datos oficiales.
- Opciones de despliegue: transformers (librería declarada) y el repositorio oficial github.com/MCG-NJU/TimeLens2 para inferencia y evaluación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de grounding temporal similares en la información proporcionada. El modelo base Qwen/Qwen3.8-27B es el punto de referencia arquitectónico, pero no se ofrecen métricas comparativas frente a otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente en la model card; como modelo multimodal de lenguaje, existe riesgo de predicciones temporales incorrectas o imprecisas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos antes de producción.
- Caveats para producción: el modelo es una versión SFT y su uso previsto es la inferencia mediante el repositorio oficial; el rendimiento en benchmarks como Ego4D-NLQ-v2 (22,54 mIoU) y MomentSeeker (30,06 mIoU) es notablemente inferior al de Charades-STA o QVHighlights, por lo que la precisión depende mucho del dominio del vídeo.
- El tamaño del repositorio (54,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/ZhuYuhan/TimeLens2-27B-SFT
- Artículo (arXiv): https://arxiv.org/abs/2607.17423
- Código y uso: https://github.com/MCG-NJU/TimeLens2
- Colección TimeLens2: https://huggingface.co/collections/MCG-NJU/timelens2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
