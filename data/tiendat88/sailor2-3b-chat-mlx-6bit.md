# Tiendat88/Sailor2-3B-Chat-mlx-6bit

## Resumen

Sailor2-3B-Chat-mlx-6bit es una cuantización comunitaria en 6 bits del modelo Sailor2-3B-Chat, publicada por el usuario Tiendat88 en Hugging Face. El modelo base, desarrollado por Sail (Universidad de Singapur junto con socios de la región SEA), está diseñado para generación de texto conversacional en 12 idiomas, con especial énfasis en idiomas del sudeste asiático. Esta versión concreta adapta los pesos al formato MLX para ejecutarse en Mac con chip Apple mediante la librería mlx-lm.

El problema que resuelve esta variante es la ejecución local del modelo en hardware Apple Silicon, reduciendo el tamaño de los pesos de 7,16 GB (precisión original) a 3,82 GB, lo que permite cargar el modelo en equipos con memoria unificada moderada. El modelo base tiene 3 mil millones de parámetros (según el ID del repositorio) y arquitectura Qwen2, con una longitud de contexto que no se detalla en la información disponible.

Es relevante para desarrolladores que trabajan en macOS y necesitan un modelo multilingüe ligero con soporte para conversación, especialmente si el objetivo incluye idiomas del sudeste asiático. Sin embargo, se trata de una conversión no oficial, con métricas limitadas que solo miden la deriva respecto al original en vietnamita, no la calidad de las respuestas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, según tags del repositorio) |
| Parámetros totales | 3 mil millones (según el ID del repositorio; no verificado en la información disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6 bits (MLX), formato cuantizado |
| Idiomas soportados | en, zh, id, th, vi, ms, lo, my, jv, km, su, tl |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2, un transformer decoder-only, según las etiquetas del repositorio. Esta variante concreta es una cuantización a 6 bits del modelo base sail/Sailor2-3B-Chat, realizada por la comunidad con la librería MLX. El proceso de cuantización reduce los pesos a 6 bits por parámetro, lo que resulta en un tamaño de repositorio de 3,82 GB.

No se dispone en la información proporcionada de detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si se empleó RLHF o DPO). La model card de esta variante remite a la del modelo original para esos detalles, pero no los incluye. Tampoco se mencionan innovaciones técnicas como decodificación especulativa o atención lineal en esta cuantización.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat (`apply_chat_template`).
- Soporte multilingüe en 12 idiomas: inglés, chino, indonesio, tailandés, vietnamita, malayo, lao, birmano, javanés, jemer, sundanés y tagalo.
- Ejecución local en macOS mediante Apple Silicon y la librería mlx-lm.
- Inferencia en modo chat interactivo (`mlx_lm.chat`) y programática (`mlx_lm.load` y `generate`).
- No se mencionan capacidades de tool calling, function calling, visión, audio ni razonamiento multi-paso extendido en la información disponible.

## Casos de uso

- **Chat local en macOS para desarrolladores**: uso interactivo con `mlx_lm.chat` para consultas y asistencia de texto sin enviar datos a servicios en la nube, aprovechando la cuantización de 3,82 GB para equipos con memoria unificada limitada.
- **Generación de texto en idiomas del sudeste asiático**: el modelo base cubre vietnamita, tailandés, indonesio, malayo, lao, birmano, javanés, jemer, sundanés y tagalo, lo que lo hace apto para prototipos de chat en esos idiomas.
- **Integración en aplicaciones Python locales**: la API `mlx_lm.load` y `generate` permite integrar el modelo en scripts de automatización de generación de texto en entornos macOS.
- **Asistencia para traducción de documentos en prototipos**: dado su soporte multilingüe en 12 idiomas, puede emplearse como base en pipelines experimentales de traducción, sin garantías de calidad más allá de las métricas de deriva proporcionadas.
- **Pruebas de cuantización y comparación de formatos**: el repositorio incluye datos comparativos frente a la versión 8 bits y la original, útil como caso de estudio para evaluar el impacto de la cuantización en perplejidad y acuerdo top-1.
- **Investigación sobre modelos multilingües ligeros**: sirve como punto de partida para experimentos con modelos de 3B parámetros en contextos de recursos limitados, ejecutables en hardware Apple.

## Benchmarks y rendimiento

La model card proporciona datos de deriva de la cuantización medida sobre 13.797 tokens de texto vietnamita (oraciones del conjunto de test de FLEURS). No son puntuaciones de calidad de respuesta, sino medidas de divergencia respecto al modelo original:

| Modelo | Tamaño | Perplejidad ↓ | KL ↓ | Acuerdo top-1 ↑ |
|---|---|---|---|---|
| Original | 7,16 GB | 12,50 | – | – |
| 8 bits | 4,52 GB | 12,51 | 0,0011 | 98,1% |
| 6 bits | 3,82 GB | 12,54 | 0,0029 | 96,6% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los números anteriores solo muestran la deriva frente al original y solo se midieron en vietnamita.

## Requisitos de hardware

- **Tamaño de pesos**: 3,82 GB en cuantización 6 bits MLX, según el repositorio. La memoria real de inferencia será mayor que el tamaño de los pesos, pero no se proporciona una estimación concreta en la información disponible.
- **Hardware objetivo**: ejecución en Mac con chip Apple mediante MLX. No se mencionan GPU NVIDIA ni otros aceleradores.
- **Encaje en GPU de consumo**: no aplicable a GPU convencionales según la documentación; el soporte es para Apple Silicon con memoria unificada.
- **Despliegue**: mlx-lm (único soporte indicado en la información disponible). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sailor2-3B-Chat-mlx-6bit (este) | 3B (según ID, no verificado) | 3,82 GB | no disponible | 12 (SEA + en, zh) | Apache 2.0 | MLX, macOS |
| Sailor2-3B-Chat (original) | 3B (según ID) | 7,16 GB | no disponible | 12 | Apache 2.0 | Hugging Face |
| Sailor2-3B-Chat-mlx-8bit | 3B (según ID) | 4,52 GB | no disponible | 12 | Apache 2.0 | MLX, macOS |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría fuera de la familia Sailor2.

## Limitaciones y advertencias

- **Conversión comunitaria no oficial**: la model card indica explícitamente que no está afiliada a los autores originales. No hay garantías de equivalencia funcional.
- **Métricas limitadas**: la evaluación de deriva se realizó solo en vietnamita (13.797 tokens); no se midió para los otros 11 idiomas.
- **Calidad de respuesta no evaluada**: los números de perplejidad, KL y acuerdo top-1 miden divergencia frente al original, no la calidad de las respuestas generadas.
- **Riesgo de alucinación**: no cuantificado en la información disponible; debe asumirse presente en un modelo de 3B parámetros.
- **Sesgos**: no disponibles en la información proporcionada; deben revisarse en la model card del modelo base.
- **Contexto**: longitud de contexto no disponible, lo que limita la planificación de casos de uso que requieran ventanas largas.
- **Licencia**: Apache 2.0 según la model card, heredada del modelo original. Se recomienda revisar los términos completos en la ficha de sail/Sailor2-3B-Chat.
- **Ecosistema**: solo soporte MLX; no hay indicación de compatibilidad con otros motores de inferencia.
- **Madurez**: 0 descargas y 0 likes en el momento de la consulta, lo que indica nula validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/Sailor2-3B-Chat-mlx-6bit
- Modelo base: https://huggingface.co/sail/Sailor2-3B-Chat
- Versión 8 bits: https://huggingface.co/Tiendat88/Sailor2-3B-Chat-mlx-8bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
