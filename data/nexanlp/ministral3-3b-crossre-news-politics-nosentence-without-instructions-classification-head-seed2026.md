# NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tuning) de un modelo Ministral 3 de 3B de parámetros, concretamente sobre el checkpoint `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, orientado a una tarea de clasificación de relaciones entre entidades en noticias de temática política. El modelo ha sido desarrollado por el usuario NexaNLP sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`, en la variante sin instrucciones y sin prefijo de oración, con semilla 2026.

El resultado es un modelo derivado de 3.429.021.696 parámetros en formato safetensors, pensado para investigadores que trabajan en extracción de relaciones (CrossRE) y clasificación de texto periodístico. Al estar publicado recientemente, con 0 descargas y 0 "likes", se trata de un artefacto de investigación más que de un modelo listo para producción.

Su relevancia práctica es limitada fuera del ámbito concreto para el que fue entrenado: no cuenta con licencia declarada, ni idiomas declarados, ni pipeline definido en el Hub, por lo que debe consultarse la licencia del modelo base y evaluarse directamente en el entorno de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Ministral 3), derivada del checkpoint base Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly |
| Parametros totales | 3.429.021.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible (MIT según nota del autor: seguir la licencia aplicable del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer de tipo decoder-only correspondiente a la familia Ministral 3 y ha sido sometido a un ajuste fino completo (full fine-tuning) sobre una cabecera de clasificación de relaciones entre entidades. El ajuste se realizó sobre la versión "without instruction" del conjunto `fahmidiqbal/crossre_without_instructions_news-politics`, es decir, sin instrucciones y sin el prefijo `Sentence:` para los documentos de entrada. Se empleó la semilla 2026, y los resultados de las diez condiciones de evaluación se guardan en el directorio `evaluation/` del propietario.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica adicional más allá del ajuste fino sobre la base instruct. El propio autor indica que debe respetarse la licencia aplicable del modelo base, sin concretar cuál.

## Capacidades

- Clasificación de relaciones entre entidades (CrossRE) en textos de noticias de temática política.
- Generación de texto y razonamiento heredados del modelo instruct base, en la medida en que el ajuste no los haya degradado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (heredado potencialmente del modelo base, sin confirmar).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponible (no se declaran idiomas en el Hub).
- Capacidad especial: evaluación en diez condiciones de clasificación documentadas por el autor en el directorio `evaluation/`.

## Casos de uso

- Extracción de relaciones en noticias políticas: el modelo recibe córrecs y devuelve una etiqueta de relación entre entidades, adecuado para pipelines de análisis de medios.
- Investigación en extracción de relaciones (CrossRE): reproduce las evaluaciones con semilla 2026 y permite comparar frente a otras metodologías sobre el mismo dataset.
- Análisis de cobertura política automatizada: procesamiento por lotes de artículos para detectar relaciones no explícitas en el texto.
- Construcción de grafos de conocimiento periodísticos: clasificación de pares entidad-entidad para enriquecer grafos sobre actores políticos.
- Benchmarking de modelos de clasificación de texto: el checkpoint y sus scripts de evaluación sirven como referencia experimental en trabajos académicos.
- Filtrado y etiquetado de corpus: preprocesado de grandes volúmenes de noticias para clasificar pares y relaciones antes de tareas posteriores de modelado.
- Prototipado de sistemas de vigilancia informativa: detección de asociaciones entre personas, organizaciones y eventos dentro de noticias políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona diez condiciones de evaluación almacenadas en el directorio `evaluation/`, pero no se detallan las puntuaciones en la información proporcionada.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 7 GB para inferencia con los 3.429.021.696 parámetros, sin margen para contexto largo ni overhead de framework.
- VRAM estimada en FP8: aproximadamente 3,5–4 GB.
- VRAM estimada en INT4 (GGUF Q4): aproximadamente 2–2,5 GB.
- GPU recomendadas: A100, H100, L40S, RTX 4090, RTX 3090, RTX 4080 y tarjetas similares con 8 GB o más para BF16.
- Compatible con GPU de consumo: sí, en cuantización INT4/INT8 cabe en GPUs de 4–8 GB; en BF16 requiere 8–16 GB.
- Opciones de despliegue: vLLM, llama.cpp (requiere conversión a GGUF), Ollama, TGI y transformers con safetensors.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026) | 3.429.021.696 | no disponible | no disponible (seguir licencia del base) | Hub, 0 descargas |
| Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly | no disponible | no disponible | no disponible | Hub |
| Familia Ministral 3 3B (Mistral AI) | ~3B | no disponible | no disponible | Hub y web de Mistral |

## Limitaciones y advertencias

- Sesgos: no hay información sobre sesgos; al entrenarse sobre noticias políticas puede heredar los sesgos del corpus y del dominio.
- Riesgo de alucinación: el ajuste para clasificación de relaciones puede provocar etiquetas incorrectas en textos fuera del dominio noticias-política.
- Contexto e idioma: longitud de contexto e idiomas no declarados; no debe asumirse soporte multilingüe ni ventanas largas.
- Licencia: no declarada explícitamente en el Hub; el autor indica que debe seguirse la licencia del modelo base. Verificar antes de uso comercial.
- Producción: descargas y "likes" en 0, sin pipeline definido ni tarjeta de rendimiento; se recomienda validar en un entorno propio antes de integrar.
- Artefacto de investigación: la evaluación se limita a diez condiciones no detalladas; no hay evidencia publicada de generalización fuera del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026
- Modelo base: https://huggingface.co/Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly
- Dataset de entrenamiento: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
