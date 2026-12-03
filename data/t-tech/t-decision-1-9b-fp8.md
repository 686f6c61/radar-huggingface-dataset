# t-tech/T-Decision-1-9B-FP8

## Resumen

T-Decision-1-9B-FP8 es la versión cuantizada en FP8 del modelo T-Decision-1-9B, desarrollado por t-tech. Se trata de un modelo de decisión diseñado específicamente para tareas de selección de opciones, clasificación binaria con probabilidad y puntuación de respuestas según rúbricas, en ruso e inglés. A diferencia de los modelos generativos convencionales, su propósito es recibir un contexto y una o varias preguntas, y devolver una decisión estructurada (opción elegida, sí/no con probabilidad, o puntuación).

El modelo forma parte de una familia de cinco tamaños que comparten el mismo formato de entrada y salida, lo que facilita la sustitución entre variantes según los requisitos de latencia y coste. Con 9.409.813.744 parámetros totales y un repositorio de 13,5 GB, esta variante FP8 reduce el peso en memoria respecto a los pesos originales en precisión completa, manteniendo la licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

La relevancia de este modelo radica en su enfoque especializado: en lugar de competir como modelo de propósito general, se posiciona como componente para pipelines de decisión, enrutamiento, reranking y clasificación, con soporte declarado para visión y una evaluación propia (T Decision Index) que cubre 52 bancos en ruso y 54 en inglés organizados en ocho grupos temáticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tags del repositorio) |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (esta variante); el modelo base está disponible en precisión original |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, según los tags del repositorio (`qwen3_5`), y se distribuye como un checkpoint cuantizado en FP8 del modelo base t-tech/T-Decision-1-9B. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas como decodificación especulativa o atención lineal.

La información disponible indica únicamente que se trata de una familia de modelos de decisión con cinco tamaños que comparten el mismo formato de entrada y salida. La evaluación se realiza mediante el T Decision Index, que agrupa bancos de pruebas en ocho categorías: conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política. No se han publicado detalles sobre la metodología de entrenamiento ni sobre el proceso de cuantización a FP8.

## Capacidades

- Selección de opciones: dado un contexto y una o varias preguntas, el modelo elige una opción entre las disponibles.
- Clasificación binaria con probabilidad: responde sí/no y proporciona una probabilidad asociada.
- Puntuación según rúbrica: evalúa una respuesta y le asigna una puntuación conforme a criterios definidos.
- Clasificación y enrutamiento: orientado a tareas de categorización y direccionamiento de consultas.
- Reranking y relevancia: evaluación de pares contexto-respuesta para recuperación y ordenación.
- Soporte de visión: el tag `vision` indica capacidades multimodales, aunque la model card no detalla su alcance.
- Multilingüe limitado: ruso e inglés exclusivamente.
- Formato de entrada/salida unificado entre los cinco tamaños de la familia, lo que facilita el intercambio de variantes.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo recibe el mensaje del usuario y un conjunto de categorías o departamentos, y selecciona la opción adecuada. Su formato de decisión estructurada simplifica la integración con sistemas de ticketing.
- Reranking en pipelines de búsqueda: dado un contexto y pares de documentos candidatos, el modelo puntúa la relevancia de cada par, lo que permite reordenar resultados de un motor de recuperación antes de la generación final.
- Moderación de contenido: clasificación binaria con probabilidad para detectar contenido inapropiado, tóxico o sensible, apoyándose en los bancos de evaluación de toxicidad y temas sensibles incluidos en el T Decision Index.
- Evaluación automática de respuestas: puntuación según rúbrica de salidas generadas por otros modelos, útil en pipelines de control de calidad y en la evaluación de asistentes conversacionales.
- Clasificación de reseñas y sentimiento: categorización de opiniones de usuarios en ruso e inglés, con aplicación directa en análisis de reputación y monitorización de producto.
- Extracción de decisiones en flujos de agentes: el modelo actúa como componente de decisión dentro de un agente multi-paso, seleccionando la siguiente acción o herramienta a invocar a partir del contexto acumulado.
- Filtrado de PII y datos sensibles: clasificación de tokens o fragmentos según categorías de información personal, apoyándose en los bancos de PII incluidos en la evaluación.

## Benchmarks y rendimiento

La model card describe el T Decision Index con 52 bancos en ruso y 54 en inglés, pero no proporciona los resultados numéricos obtenidos por el modelo en dichos bancos. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP8 ocupan aproximadamente 9,4 GB (9.409.813.744 parámetros a 1 byte por parámetro), a los que hay que sumar overhead de activaciones y KV cache; se estima un mínimo práctico de 12-16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más (RTX 4090, RTX 4080 Super, RTX 5090), siempre que el runtime soporte FP8.
- Opciones de despliegue: vLLM y TGI para servir con soporte de FP8; llama.cpp y Ollama si se dispone de conversión a GGUF (no confirmada en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| T-Decision-1-9B-FP8 | 9,4 B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| T-Decision-1-9B (base) | 9,4 B | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |
| Otros tamaños de la familia T-Decision-1 | no disponible | no disponible | ru, en | Apache 2.0 | Decisión, clasificación, reranking |

No se dispone de información sobre modelos comparables de otros desarrolladores en la documentación proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente que los usuarios deben ejercer cautela y son responsables del entrenamiento adicional y la supervisión necesarios para garantizar que las respuestas cumplan estándares éticos y de seguridad aceptables.
- La responsabilidad de incorporar el modelo a soluciones industriales o comerciales recae íntegramente en quienes lo despliegan.
- Cobertura lingüística limitada a ruso e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- No se detalla la longitud de contexto soportada, lo que impide evaluar su idoneidad para tareas con contextos extensos.
- Riesgo de alucinación y de sesgos no cuantificado en la información disponible.
- La cuantización FP8 puede introducir degradación respecto al modelo base en tareas sensibles; no se han publicado comparativas entre ambas variantes.
- No se especifican restricciones adicionales de licencia más allá de Apache 2.0, pero se recomienda verificar los términos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-9B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-9B
- Fuentes de evaluación citadas en la model card (selección): 
  - BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
  - CEDR: https://github.com/sag111/CEDR
  - Russian SuperGLUE: https://huggingface.co/datasets/RussianNLP/russian_super_glue
  - GOAT: https://github.com/deepvk/goat
  - LIBRA: https://github.com/ai-forever/LIBRA
  - RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
  - MERA: https://mera.a-ai.ru/en/text/tasks/4
  - RuBQ: https://github.com/vladislavneon/RuBQ
  - RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
