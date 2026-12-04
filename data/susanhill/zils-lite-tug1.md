# SusanHill/zils-lite-tug1

## Resumen

zils-lite-tug1 es un ajuste fino mediante LoRA del modelo turion-ai/turion-jev-0.8b, que a su vez es un fine-tune de Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario SusanHill y está orientado a tareas de decisión: clasificación, razonamiento de opción múltiple, análisis de sentimiento y emoción, inferencia de lenguaje natural y enrutamiento de consultas. Con 852.985.920 parámetros, se posiciona como un modelo compacto pensado para entornos con recursos limitados.

El modelo se entrena sobre particiones de entrenamiento públicas que cubren tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), tareas artísticas (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). La licencia Apache-2.0 facilita su uso comercial y su integración en pipelines existentes.

Su relevancia radica en ofrecer un modelo de menos de mil millones de parámetros con capacidades de decisión y clasificación multitaréa, lo que permite desplegarlo en hardware de consumo. No obstante, la información pública disponible es muy escasa: no se detallan idiomas soportados, benchmarks ni procedimientos de entrenamiento más allá de la lista de datasets.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, según la model card); detalles no disponibles |
| Parámetros totales | 852.985.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de Qwen3.5, según indica la model card, aunque no se especifican detalles como el número de capas, dimensiones ocultas, mecanismo de atención ni longitud de contexto nativa. El modelo base turion-ai/turion-jev-0.8b es un fine-tune de Qwen/Qwen3.5-0.8B, y zils-lite-tug1 se obtiene mediante un ajuste LoRA sobre él.

El entrenamiento se realiza sobre particiones de entrenamiento públicas de un conjunto heterogéneo de tareas: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), tareas de análisis artístico (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC). No se indica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento de opción múltiple sobre tareas tipo SIQA, PIQA, CSQA y BIG-bench.
- Resolución de problemas matemáticos de nivel escolar (GSM8K).
- Tool calling y function calling, entrenado con datos de Glaive.
- Clasificación de sentimiento, emoción, ironía y sarcasmo.
- Inferencia de lenguaje natural (MNLI, ANLI, RTE) y similitud semántica (STS-B).
- Enrutamiento y clasificación de consultas para recuperación (Banking77, CLINC, 20 Newsgroups, QNLI).
- Capacidades multilingües: no disponibles según la información pública.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar tickets entrantes en categorías predefinidas (por ejemplo, las de Banking77 o CLINC) y derivarlos al departamento adecuado, gracias a su entrenamiento específico en tareas de clasificación de intenciones.
- Análisis de sentimiento y emoción en reseñas: permite etiquetar opiniones de usuarios en categorías emocionales o de polaridad, útil para monitorización de reputación en redes sociales y plataformas de comercio.
- Detección de ironía y sarcasmo en moderación de comunidades: su entrenamiento en tareas artísticas facilita filtrar comentarios sarcásticos que podrían malinterpretarse en sistemas automáticos.
- Tool calling en asistentes ligeros: al haber sido entrenado con Glaive, puede integrarse en agentes que necesiten invocar funciones externas (APIs, bases de datos) en entornos con recursos limitados.
- Resolución de preguntas de opción múltiple en sistemas educativos: adecuado para generar respuestas a cuestionarios de cultura general o razonamiento común (SIQA, PIQA, CSQA).
- Clasificación de documentos y noticias: con datos de 20 Newsgroups y QNLI, puede emplearse para categorizar artículos o pares pregunta-respuesta en pipelines de búsqueda y recuperación.
- Filtrado de similitud semántica: mediante STS-B, puede usarse para detectar duplicados o medir la similitud entre pares de frases en sistemas de deduplicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852 millones de parámetros, en fp16 requiere aproximadamente 1,7 GB de VRAM; en cuantización de 8 bits, en torno a 0,9 GB; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) puede ejecutar el modelo en cuantización; para fp16 se recomienda al menos 4 GB (RTX 3060 o superior).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con safetensors. No se han publicado archivos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-lite-tug1 | 852.985.920 | No disponible | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible | Hugging Face |
| turion-ai/turion-jev-0.8b (base) | ~0,8B | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy escasa: no se documentan idiomas, contexto, benchmarks ni detalles de entrenamiento, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación inherente a los modelos generativos de pequeño tamaño, especialmente en tareas de razonamiento abierto.
- Sesgos potenciales derivados de los datasets de entrenamiento (Glaive, BIG-bench, 20 Newsgroups, etc.), no documentados por el autor.
- Posible sobreajuste a las tareas de decisión y clasificación para las que fue entrenado, con rendimiento limitado en generación libre.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin archivos GGUF publicados, lo que limita el despliegue directo en llama.cpp u Ollama sin conversión previa.
- No se especifica la longitud de contexto, por lo que no se recomienda su uso en conversaciones de contexto largo sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-tug1
- Modelo base: https://huggingface.co/turion-ai/turion-jev-0.8b
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-0.8B
