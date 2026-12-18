# ZhuYuhan/TimeLens2-9B-SFT

## Resumen

TimeLens2-9B-SFT es un modelo de grounding temporal de vídeo desarrollado por ZhuYuhan (perteneciente al grupo MCG-NJU, según los enlaces al repositorio y la colección) y construido mediante fine-tuning de Qwen/Qwen3.5-9B. Dado un vídeo y una consulta en lenguaje natural, predice los intervalos temporales relevantes expresados en segundos. Es la versión SFT (supervised fine-tuning) presentada en el paper TimeLens2, aceptado en ICLR 2027.

El modelo cuenta con 9.409.813.744 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 18,8 GB, lo que corresponde a pesos en precisión completa o bf16. La tarea principal es el video-text-to-text orientado a localización temporal, un problema clave para sistemas de búsqueda y recuperación de momentos concretos dentro de vídeos largos.

Su relevancia actual radica en que aborda el grounding temporal sobre modelos base multimodales recientes (familia Qwen3.5) con licencia Apache 2.0, lo que facilita su integración en pipelines de análisis de vídeo y su uso comercial sin restricciones copyleft.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-9B), fine-tuning supervisado |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un modelo multimodal de la familia Qwen3.5, y se somete a un fine-tuning supervisado (SFT) específico para la tarea de grounding temporal de vídeo. La entrada es un vídeo junto con una consulta textual y la salida son intervalos temporales en segundos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación principal es la adaptación del modelo base a la predicción de marcas temporales precisas (temporal grounding) en lugar de la generación de descripciones libres. El paper asociado (arXiv:2607.17423) describe el método TimeLens2, y el repositorio oficial MCG-NJU/TimeLens2 proporciona el código de inferencia y evaluación.

## Capacidades

- Grounding temporal de vídeo: localización de intervalos temporales (en segundos) relevantes para una consulta textual.
- Procesamiento multimodal vídeo-texto (pipeline video-text-to-text).
- Comprensión de consultas en lenguaje natural para recuperación de momentos concretos en vídeo.
- Evaluación en múltiples benchmarks de grounding temporal (Charades-STA, ActivityNet Captions, QVHighlights, VUE-TR, MomentSeeker, Ego4D-NLQ-v2).
- Capacidades heredadas de Qwen3.5-9B no detalladas explícitamente en la model card (tool calling, agentes, multilingüismo): no disponible.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Búsqueda de momentos en vídeo: dado un vídeo largo y una consulta como "el momento en que se presenta el producto", el modelo devuelve el intervalo temporal exacto, útil para indexación y recuperación en plataformas de vídeo.
- Edición y postproducción asistida: localizar automáticamente escenas o eventos concretos para generar clips o cortes sin revisión manual completa del material.
- Análisis de vídeo deportivo: identificar intervalos de jugadas o eventos a partir de descripciones textuales, aprovechando el mIoU de 62,43 en ActivityNet Captions.
- Moderación y auditoría de contenido: señalar tramos temporales que coinciden con descripciones de eventos de interés para revisión humana.
- Sistemas de vigilancia y análisis de egocentrismo: localización de acciones en vídeo en primera persona (Ego4D-NLQ-v2), aplicable a análisis de comportamiento o seguridad laboral.
- Asistentes de vídeo interactivo: permitir preguntas del tipo "¿cuándo ocurre X?" en interfaces conversacionales sobre vídeo, integrando el modelo en un pipeline de video-text-to-text.
- Generación de capítulos y resúmenes temporales: segmentar vídeos educativos o conferencias en capítulos localizando los tramos correspondientes a cada tema.

## Benchmarks y rendimiento

Resultados publicados en la model card (mIoU en %):

| Benchmark | mIoU (%) |
|---|---:|
| Charades-STA | 60,73 |
| ActivityNet Captions | 62,43 |
| QVHighlights | 71,85 |
| VUE-TR | 49,56 |
| VUE-TR-v2 | 47,45 |
| MomentSeeker | 29,53 |
| Ego4D-NLQ-v2 | 22,04 |
| **Promedio** | **49,08** |

Los dos benchmarks VUE utilizan los subconjuntos de vídeo disponible. El promedio es la media no ponderada de los siete benchmarks. No se proporcionan comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409 M de parámetros, en bf16 se requieren aproximadamente 18-19 GB solo para pesos, más memoria para activaciones y procesamiento de vídeo; en cuantización de 8 bits rondaría 9-10 GB y en 4 bits unos 5-6 GB (estimaciones, no publicadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con margen limitado; GPUs de 16 GB solo con cuantización.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) en bf16 con gestión cuidadosa de memoria, y en GPUs de 16 GB o inferiores mediante cuantización.
- Opciones de despliegue: transformers (librería indicada), endpoints compatibles según los tags del Hub; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos de grounding temporal en la información proporcionada. Como referencia estructural, el modelo se basa en Qwen/Qwen3.5-9B (9.409 M de parámetros, licencia Apache 2.0), pero no se han publicado cifras de otros modelos comparables en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TimeLens2-9B-SFT | 9.409 M | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9.409 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de grounding temporal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento notablemente inferior en benchmarks de vídeo egocéntrico y consultas complejas: Ego4D-NLQ-v2 (22,04) y MomentSeeker (29,53) frente a QVHighlights (71,85), lo que indica menor fiabilidad en dominios alejados del entrenamiento.
- Riesgo de alucinación en la predicción de intervalos: el modelo puede devolver marcas temporales plausibles pero incorrectas, especialmente en vídeos largos o consultas ambiguas.
- Idiomas soportados no especificados; no hay garantía de buen rendimiento fuera del inglés.
- Longitud de contexto no disponible, lo que dificulta planificar el procesamiento de vídeos muy largos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.5-9B.
- Es una versión SFT; el paper menciona el método TimeLens2 completo, por lo que puede existir una variante posterior (p. ej. con RL) con mejor rendimiento.
- El repositorio ocupa 18,8 GB, lo que exige almacenamiento y ancho de banda considerables para descarga y despliegue.
- No se detallan requisitos de preprocesado de vídeo (muestreo de frames, resolución), que son críticos para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZhuYuhan/TimeLens2-9B-SFT
- Paper (arXiv:2607.17423): https://arxiv.org/abs/2607.17423
- Repositorio de código y uso: https://github.com/MCG-NJU/TimeLens2
- Colección TimeLens2: https://huggingface.co/collections/MCG-NJU/timelens2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
