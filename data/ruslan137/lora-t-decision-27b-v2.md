# ruslan137/lora-t-decision-27b-v2

## Resumen

T-Decision-1 es una familia de modelos de decisión para ruso e inglés publicada por el usuario ruslan137, derivada mediante fine-tuning del modelo base Qwen/Qwen3.8-27B. A diferencia de un modelo generativo conversacional, está diseñado para recibir un contexto y una o varias preguntas y devolver una decisión estructurada: seleccionar una opción, responder sí/no con una probabilidad o puntuar una respuesta según una rúbrica. La ficha corresponde a la variante de 27B, denominada lora-t-decision-27b-v2.

El modelo emplea una arquitectura multimodal con atención bidireccional y salida estructurada tipada (image-text-to-typed-output), orientada a tareas de clasificación, reranking, calibración, enrutamiento y selección de herramientas. Su relevancia radica en cubrir un nicho poco atendido: modelos de decisión calibrados y evaluables mediante un índice propio (T Decision Index) con 52 bancos de evaluación en ruso y 54 en inglés, agrupados en ocho dominios como conocimiento y razonamiento, enrutamiento, recuperación, herramientas, afecto, juicio y seguridad.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors (bf16), con soporte declarado para motores de inferencia como vLLM y SGLang. El repositorio ocupa 54,7 GB y el modelo se publica como fine-tune del Qwen3.8-27B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional (según etiquetas de la model card) |
| Parámetros totales | 27B (según el nombre del modelo y el modelo base; recuento no verificado) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (según etiquetas); no se detallan otras cuantizaciones |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.8-27B, un transformer multimodal, y ha sido adaptado mediante fine-tuning (la relación con el modelo base se declara como "finetune"). Las etiquetas de la model card indican atención bidireccional, lo que sugiere que el modelo no está pensado para generación autoregresiva libre, sino para tareas de decisión y puntuación sobre el contexto completo. También se etiqueta como "image-text-to-typed-output", lo que implica soporte para entradas de imagen y texto con salida estructurada tipada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona una familia de cinco tamaños que comparten el mismo formato de entrada y salida, pero no detalla innovaciones técnicas adicionales como decodificación especulativa o attention linear.

## Capacidades

- Clasificación y selección de opciones a partir de un contexto y una pregunta.
- Respuestas sí/no con probabilidad calibrada.
- Puntuación de respuestas según rúbrica.
- Reranking de candidatos.
- Enrutamiento y selección de herramientas (tool-selection).
- Salida estructurada tipada (structured-output).
- Procesamiento multimodal de imagen y texto (image-text-to-typed-output).
- Capacidades multilingües limitadas a ruso e inglés.
- Calibración de probabilidades como capacidad destacada.
- Atención bidireccional para evaluar el contexto completo.

## Casos de uso

- Enrutamiento de consultas en sistemas multiagente: el modelo recibe la consulta del usuario y una lista de herramientas o agentes disponibles, y selecciona la opción más adecuada gracias a su capacidad de tool-selection y salida estructurada.
- Reranking en pipelines de recuperación (RAG): dado un conjunto de documentos candidatos y una consulta, el modelo puntúa y ordena los fragmentos, integrándose en la fase de reranking tras la búsqueda vectorial.
- Moderación de contenido en ruso e inglés: clasificación de toxicidad, NSFW, discurso de odio y temas sensibles, con probabilidades calibradas para fijar umbrales de decisión.
- Evaluación automática de respuestas de otros modelos: puntuación según rúbrica (rubric rating) para construir pipelines de evaluación LLM-as-a-judge con salida tipada.
- Análisis de sentimiento y postura en reseñas y redes sociales: clasificación de emociones, intensidad y stance en textos rusos e ingleses.
- Clasificación de documentos y titulares: asignación de categorías temáticas (ciencia, medicina, derecho, agro, agua) en flujos de procesamiento documental.
- Extracción de entidades PII y etiquetado BIO: detección de datos personales en textos para cumplimiento de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe el T Decision Index con 52 bancos en ruso y 54 en inglés agrupados en ocho dominios, pero no incluye las puntuaciones obtenidas por el modelo en dichos bancos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54 GB para los pesos, más overhead de activaciones y KV cache; se recomienda al menos 64-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en bf16 sin cuantización; no se documentan cuantizaciones alternativas.
- Opciones de despliegue declaradas: vLLM y SGLang.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Decision-1 (27B) | 27B | No disponible | Decisión, clasificación, reranking, multimodal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Generación multimodal general | No disponible en la información | Hugging Face |
| Modelos de clasificación/reranking dedicados (p. ej. cross-encoders) | Típicamente <1B | No disponible | Clasificación y reranking de texto | Variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card advierte explícitamente que los usuarios deben ejercer cautela y son responsables del entrenamiento adicional y la supervisión necesarios para garantizar estándares éticos y de seguridad.
- La responsabilidad de integrar el modelo en soluciones industriales o comerciales recae íntegramente en quien lo despliega.
- Solo se declaran soporte para ruso e inglés; otros idiomas no están cubiertos.
- No se documentan sesgos conocidos ni tasas de alucinación.
- Al ser un modelo de decisión con salida estructurada, no está pensado para generación de texto libre.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se dispone de información sobre la longitud de contexto máxima, lo que limita la planificación de despliegues con contextos largos.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ruslan137/lora-t-decision-27b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
