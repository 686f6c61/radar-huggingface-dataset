# rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit

## Resumen

kai-decider-27b-qwen3.8 es un modelo de decisión desarrollado por el usuario kroonen-ai (la conversión a MLX la firma rob-x-ai). No es un modelo generativo al uso: lee un estado estructurado (por ejemplo, un JSON con datos de negocio) junto con preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción, extrayéndola de la distribución del siguiente token sobre las etiquetas de las opciones. Está construido sobre una base de la familia Qwen 3.5, con 26.895.993.856 parámetros totales (unos 26,9 mil millones).

Esta ficha concreta es la conversión a formato MLX para Apple Silicon con cuantización de 8 bits afín y tamaño de grupo 64, generada con mlx-lm en el commit `3c5fda5`. El repositorio ocupa 28,6 GB. La relevancia actual radica en que permite ejecutar un modelo de decisión calibrado en hardware de Apple mediante MLX, manteniendo una concordancia muy alta con el modelo bf16 original en las evaluaciones publicadas.

La licencia es `muse-spark-open` (no estándar, catalogada como "other" en Hugging Face), y el modelo está etiquetado únicamente para inglés. Se enmarca en la competición White Circle Halo y en el ecosistema "systemone" del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5), adaptado como modelo de decisión; pesos en MLX |
| Parámetros totales | 26.895.993.856 (~26,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits afín (affine), tamaño de grupo 64; existe también versión 4-bit MLX y GGUF |
| Idiomas soportados | inglés (`en`) |
| Licencia | muse-spark-open (catalogada como "other") |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); variantes GGUF y bf16 safetensors disponibles en otros repos |

## Arquitectura y entrenamiento

El modelo parte de `kroonen-ai/kai-decider-27b-qwen3.8`, un modelo de decisión construido sobre una base Qwen 3.5. La innovación principal no está en la arquitectura del transformer, sino en la interfaz de decisión: el modelo recibe un estado y un conjunto de preguntas tipadas, y las respuestas se leen de la distribución sobre los tokens de las etiquetas de cada opción en la posición inmediatamente anterior a cada marca. Las probabilidades se calibran con temperaturas por tipo definidas en `decision.json`: `choice` 1.01, `noul` 1.25 y `score` 0.969.

En cuanto a los datos de entrenamiento, la model card remite a la del modelo base. Se documenta un proceso riguroso de descontaminación: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench en sus niveles públicos, DecisionPivot, BEV y toda la suite pública Decision Index, edición 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0.7) y coincidencia de secuencias de 13 palabras. Se descartaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets públicos como ARC o Aegis 2.0. No se detalla el número total de tokens de entrenamiento ni la composición completa del dataset, ni si hubo RLHF o DPO.

La conversión a MLX se realizó con `mlx_lm.convert --quantize --q-bits 8 --q-group-size 64`. La validación se hizo con mlx-lm sobre el backend CUDA de MLX (versión 0.32.5, una RTX PRO 6000), no sobre Apple Silicon.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas de tipo `choice` (probabilidad por criterio), `noul` (probabilidad de verdadero) y `score` (probabilidad por nivel y valor esperado).
- Lectura de estados estructurados, incluidos objetos JSON con campos de texto.
- Salida calibrada por tipo de pregunta mediante temperaturas específicas.
- Integración con el ecosistema transformers (`DecisionConfig`, `label_token_ids`, `process_scores`, pipeline `decision`).
- Ejecución en Apple Silicon mediante MLX (esta conversión) y en otros entornos mediante GGUF o bf16.
- Capacidades generativas generales del modelo base: no documentadas en esta model card.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.

## Casos de uso

- Clasificación de estados de facturas y alertas financieras: el modelo recibe un JSON con datos de factura (proveedor, importe, estado de pago, vencimiento) y devuelve probabilidad de estado (`paid`, `overdue`, `draft`), si procede alertar a finanzas y un nivel de urgencia con valor esperado. Es el ejemplo canónico de la model card y encaja por su interfaz de estado más preguntas tipadas.
- Triaje de tickets de soporte: a partir de un estado con el texto y metadatos del ticket, obtener la probabilidad de cada categoría y una puntuación de urgencia, permitiendo enrutado automático con umbrales de confianza.
- Evaluación de riesgo en pipelines de decisión: usar las probabilidades calibradas como señal para reglas de negocio (por ejemplo, alertar solo si la probabilidad de `noul` supera un umbral), aprovechando la calibración por tipo.
- Moderación o cumplimiento con criterios múltiples: definir criterios como opciones de una pregunta `choice` y obtener la probabilidad de cada uno sobre un estado textual, útil para revisiones auditables con scores en lugar de texto libre.
- Automatización en macOS con MLX: desplegar el modelo localmente en equipos Apple Silicon para tareas de decisión sensibles a la privacidad, sin enviar estados a servicios externos, gracias al formato MLX de 8 bits.
- Investigación en modelos de decisión: comparar el comportamiento del modelo cuantizado frente al bf16 en nuevos conjuntos de preguntas, usando la concordancia documentada como referencia de fidelidad de la cuantización.
- Puntuación de solicitudes o formularios: convertir campos estructurados en un estado y obtener probabilidades por nivel (`score`) para priorizar colas de revisión manual.

## Benchmarks y rendimiento

La model card reporta la comparación de esta conversión MLX 8-bit frente al modelo bf16 en transformers, con las mismas preguntas:

| Benchmark | Preguntas | Concordancia en opción superior | Brecha media de probabilidad |
|---|---|---|---|
| OpenDecisions | 40 | 100% | 0.005 |
| JevBench | 40 | 100% | 0.002 |
| Typed Decisions | 200 | 94.0% | 0.051 (máxima 0.57) |

En Typed Decisions, la precisión de la versión MLX 8-bit es 0.685 frente a 0.670 del bf16. El modelo base bf16 obtiene una puntuación de decisión de 84.68 en el conjunto de test reservado, frente a 76.69 de su modelo base. Los resultados por familia y los benchmarks públicos completos se remiten a la model card del modelo base. No se han publicado en esta información resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio pesa 28,6 GB en 8 bits; se necesita memoria unificada suficiente para cargar los pesos más las activaciones (orientativamente, por encima de 30 GB de memoria disponible).
- Hardware objetivo: Apple Silicon con MLX; la validación se realizó en una RTX PRO 6000 mediante el backend CUDA de MLX, no en Apple.
- GPU consumer: no disponible de forma confirmada; por tamaño, queda fuera de GPUs consumer de 24 GB en esta cuantización. La variante 4-bit MLX reduce el requisito.
- Opciones de despliegue: mlx-lm (commit `3c5fda5`), transformers >= 5.26 para la lógica de decisión, y variantes GGUF para Ollama y llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kai-decider-27b-qwen3.8 MLX 8-bit (este) | ~26,9 mil M | no disponible | MLX safetensors 8-bit | muse-spark-open | Concordancia 94% con bf16 en Typed Decisions |
| kroonen-ai/kai-decider-27b-qwen3.8 (bf16) | ~26,9 mil M | no disponible | safetensors bf16 | muse-spark-open | Modelo de referencia; puntuación de decisión 84.68 |
| rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit | ~26,9 mil M | no disponible | MLX 4-bit | muse-spark-open | Menor huella de memoria, mayor pérdida de precisión potencial |
| rob-x-ai/kai-decider-27b-qwen3.8-GGUF | ~26,9 mil M | no disponible | GGUF | muse-spark-open | Para Ollama y llama.cpp |

No se dispone de comparación con modelos de decisión de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está etiquetado solo para inglés; el rendimiento en otros idiomas no está garantizado.
- Es un modelo de decisión, no un generador de texto libre: requiere el formato de estado y preguntas tipadas y la lógica de lectura de logits.
- La cuantización a 8 bits introduce desviaciones: 6% de discrepancia en la opción superior en Typed Decisions y brecha máxima de probabilidad de 0.57.
- La validación se hizo en CUDA, no en Apple Silicon; el rendimiento real en MLX sobre Apple no está documentado.
- Persiste solapamiento a nivel de fuente con datasets de los benchmarks (ARC, Aegis 2.0, entre otros), lo que puede inflar resultados en dominios relacionados.
- Licencia `muse-spark-open` no estándar: es necesario revisar `LICENSE-MUSE-SPARK-OPEN.md` antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Riesgo de alucinación y sesgos del modelo base: no documentados específicamente en esta model card.
- Longitud de contexto no especificada, lo que limita la planificación para estados muy grandes.
- Repositorio con pocas descargas (93) y un solo like: ecosistema pequeño y poca validación comunitaria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit
- Modelo base bf16: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8#results
- Variante GGUF: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Variante MLX 4-bit: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-4bit
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-MLX-8bit/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Repositorio mlx-lm (commit usado): https://github.com/ml-explore/mlx-lm/tree/3c5fda5c25b7a0822fbd5db7d4b9223a6f9a18ca
