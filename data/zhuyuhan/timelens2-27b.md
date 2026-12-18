# ZhuYuhan/TimeLens2-27B

## Resumen

TimeLens2-27B es un modelo de anclaje temporal de vídeo (video temporal grounding) desarrollado por ZhuYuhan sobre el modelo base Qwen/Qwen3.8-27B mediante ajuste fino. Dado un vídeo y una consulta textual, el modelo predice los intervalos temporales relevantes expresados en segundos, resolviendo la tarea de localizar el momento exacto de un vídeo que responde a una descripción en lenguaje natural.

El modelo tiene 27.356.728.560 parámetros (aproximadamente 27,4 mil millones), se distribuye en formato safetensors bajo licencia Apache 2.0 y se publica con la librería transformers y el pipeline `video-text-to-text`. La arquitectura subyacente corresponde a la familia Qwen3.5/Qwen3.8, según las etiquetas del repositorio.

Su relevancia radica en que acompaña al artículo TimeLens2, aceptado en ICLR 2027, y publica resultados en siete benchmarks de anclaje temporal de vídeo con una media de 51,56 % de mIoU. La longitud de contexto, los idiomas soportados y los detalles de cuantización no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5/Qwen3.8 (etiqueta `qwen3_5`), ajuste fino de Qwen/Qwen3.8-27B |
| Parámetros totales | 27.356.728.560 (≈27,4 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

TimeLens2-27B es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B, que actúa como base multimodal de tipo image-text-to-text. El pipeline declarado es `video-text-to-text`, y el modelo añade la capacidad específica de anclaje temporal: a partir de un vídeo y una consulta textual, devuelve intervalos temporales en segundos. La arquitectura concreta del bloque de codificación visual, la resolución de muestreo de fotogramas y el mecanismo de predicción de intervalos no están detallados en la información disponible.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El trabajo asociado (arXiv:2607.17423) fue aceptado en ICLR 2027 y el repositorio oficial de código y evaluación es MCG-NJU/TimeLens2, donde se describe el procedimiento de inferencia y evaluación.

## Capacidades

- Anclaje temporal de vídeo: localización de intervalos temporales en segundos a partir de una consulta textual.
- Comprensión video-texto: pipeline `video-text-to-text` sobre entradas de vídeo y texto.
- Razonamiento multimodal heredado del modelo base Qwen3.8-27B (capacidades específicas del base no detalladas en la información disponible).
- Evaluación en múltiples dominios de anclaje temporal: Charades-STA, ActivityNet Captions, QVHighlights, VUE-TR, VUE-TR-v2, MomentSeeker y Ego4D-NLQ-v2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio adicionales: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda y recuperación de momentos en vídeo: dado un archivo de vídeo y una consulta como "el momento en que se presenta el producto", el modelo devuelve el intervalo temporal en segundos, lo que permite construir índices de búsqueda semántica sobre vídeo.
- Edición y montaje automático: localizar segmentos relevantes de material grabado para generar clips o resúmenes sin revisión manual, usando las predicciones de intervalos como entrada a un pipeline de corte.
- Análisis de vídeo egocéntrico: con los resultados en Ego4D-NLQ-v2 (23,04 % mIoU) el modelo puede emplearse en escenarios de primera persona para localizar acciones descritas por el usuario.
- Moderación y auditoría de contenido audiovisual: localizar en un vídeo los tramos que coinciden con una descripción textual para revisión humana posterior, reduciendo el tiempo de inspección.
- Anotación asistida de datasets: generar propuestas de intervalos temporales que un anotador valida, acelerando la creación de conjuntos de datos de anclaje temporal.
- Publicidad y análisis de audiencia: identificar en un vídeo el instante en que aparece una marca o producto descrito en texto, para medir exposición y generar métricas.
- Integración en asistentes de vídeo: combinar el modelo con un LLM de diálogo para responder preguntas del tipo "¿en qué minuto ocurre X?" sobre un vídeo dado.

## Benchmarks y rendimiento

Resultados publicados en la model card (mIoU, %):

| Benchmark | mIoU (%) |
|---|---:|
| Charades-STA | 61,17 |
| ActivityNet Captions | 63,75 |
| QVHighlights | 71,10 |
| VUE-TR | 56,34 |
| VUE-TR-v2 | 53,74 |
| MomentSeeker | 31,77 |
| Ego4D-NLQ-v2 | 23,04 |
| Media (no ponderada) | 51,56 |

Los dos benchmarks VUE utilizan los subconjuntos de vídeo disponible. La media es la media aritmética no ponderada de los siete benchmarks. No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 27,4 B parámetros en precisión de 16 bits, el peso de los pesos ronda los 55 GB (el repositorio ocupa 54,7 GB), por lo que la inferencia en fp16 requiere del orden de 60 GB o más de VRAM; en cuantizaciones de 8 y 4 bits las necesidades se reducirían aproximadamente a la mitad y a la cuarta parte, respectivamente, aunque no se confirman formatos de cuantización soportados.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, encajan GPU de centro de datos con 80 GB (A100, H100) para fp16; en consumer GPU solo sería viable con cuantización agresiva y no confirmada.
- ¿Cabe en consumer GPU?: no disponible. Con 27,4 B parámetros no es viable en fp16 en tarjetas de 24 GB; requeriría cuantización no documentada.
- Opciones de despliegue: transformers (librería declarada) y el repositorio oficial TimeLens2 para inferencia y evaluación. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de anclaje temporal de vídeo (parámetros, contexto, rendimiento, licencia y disponibilidad). La comparativa con alternativas queda, por tanto, como no disponible.

## Limitaciones y advertencias

- Riesgo de alucinación: no evaluado en la información disponible; en tareas de anclaje temporal el modelo puede predecir intervalos inexistentes o mal delimitados.
- Rendimiento desigual entre dominios: los resultados varían ampliamente, desde 71,10 % mIoU en QVHighlights hasta 23,04 % en Ego4D-NLQ-v2 y 31,77 % en MomentSeeker, lo que indica menor fiabilidad en vídeo egocéntrico y consultas complejas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Limitaciones de contexto e idioma: no disponible; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con obligación de conservar avisos de copyright y licencia; el modelo base Qwen3.8-27B debe verificarse por si impone condiciones adicionales.
- Caveat de producción: el modelo está orientado a la tarea específica de anclaje temporal y su uso fuera de ese dominio no está validado; la evaluación requiere seguir el repositorio oficial MCG-NJU/TimeLens2.
- Madurez: el repositorio tiene 132 descargas y 2 likes en el momento de la consulta, lo que indica una adopción limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ZhuYuhan/TimeLens2-27B
- Artículo (arXiv): https://arxiv.org/abs/2607.17423
- Código y uso: https://github.com/MCG-NJU/TimeLens2
- Colección TimeLens2: https://huggingface.co/collections/MCG-NJU/timelens2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
