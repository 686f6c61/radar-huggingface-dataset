# olaverse/MIST-QG-Instruct-Large-1.0

## Resumen

MIST-QG-Instruct-Large-1.0 es un modelo de lenguaje de 9.409.813.744 parámetros (aproximadamente 9,4B) desarrollado por olaverse, especializado en generación de preguntas con instrucciones. Se trata de un ajuste fino mediante LoRA del modelo base base9b, orientado a tres tareas concretas: creación de ítems de examen a partir de material docente, generación de preguntas de coaching sobre borradores de escritura de estudiantes (sin proponer tramas) y elaboración de cuestionarios a partir de los puntos clave de una lección.

Su relevancia radica en que devuelve las respuestas en un único objeto JSON, lo que permite integrarlo directamente en aplicaciones educativas sin postprocesado complejo. El modelo admite instrucciones explícitas sobre tipo de pregunta, número, dificultad, estilo del enunciado, idioma y audiencia, y cubre 22 idiomas según los metadatos del Hub. Es el hermano mayor de MIST-QG-Instruct-1.0 (4B) y se diferencia de MIST-QG-1.1, que genera consultas de búsqueda para datos de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según tags del Hub); no se detalla en la model card |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, ko, it, pt, zh, ja, ru, uk, tr, fr, id, sv, es, fa, ur, de, pl, pcm, ar, nl, af, vi, multilingual (22 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre base9b, según los metadatos de la model card (`base_model_relation: finetune`). Los tags del Hub lo asocian a la arquitectura qwen3_5, pero la model card no detalla la arquitectura interna, el número de tokens de entrenamiento ni la composición del dataset. Tampoco se especifica si se emplearon técnicas de RLHF o DPO.

La model card indica que los datos de entrenamiento fueron filtrados por Gemma 4 31B, y que todas las métricas publicadas provienen de ese mismo modelo como evaluador. El modelo se entrenó para producir respuestas en un único objeto JSON, con plantillas de chat específicas para cada tarea (ítems de examen, coaching de escritura y cuestionarios de lección), y debe usarse con el modo de pensamiento desactivado (`enable_thinking=False`).

## Capacidades

- Generación de ítems de examen a partir de un texto fuente: opción múltiple (3 a 5 opciones), verdadero/falso, rellenar huecos, respuesta corta con puntos de corrección y preguntas abiertas.
- Control explícito de parámetros: tipo de pregunta, número de ítems, dificultad, estilo del enunciado (preguntas directas, frases incompletas, "cuál NO es", problemas aplicados) e idioma.
- Cada ítem incluye el desarrollo del razonamiento y una explicación.
- Generación de preguntas de coaching sobre borradores de escritura: diagnóstico breve de objetivo, obstáculo y causa-efecto, con citas del borrador y preguntas abiertas sobre los puntos débiles, sin añadir eventos, motivos ni detalles nuevos.
- Generación de cuestionarios de lección a partir de puntos clave de aprendizaje, ideas erróneas y palabras clave: opción múltiple (una o varias respuestas), emparejamiento, ordenación, rellenar huecos y respuesta corta.
- Salida en JSON único: el 98% de las respuestas son un solo objeto JSON sin texto alrededor, según la model card.
- Capacidad multilingüe en 22 idiomas, con mejor rendimiento en inglés y en las principales lenguas europeas y asiáticas.
- Soporte de conversación multi-turno mediante plantilla de chat de transformers.
- No se documenta soporte de tool calling, function calling, capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación automática de exámenes de práctica para plataformas educativas: el modelo produce ítems de opción múltiple, verdadero/falso y respuesta corta a partir de un texto docente, con respuesta correcta y explicación, listos para insertarse en una base de datos mediante el JSON de salida.
- Corrección asistida y feedback de escritura en aulas: el modelo analiza el borrador de un estudiante y genera preguntas de coaching que guían la revisión sin imponer la trama, útil para profesores que quieren devolver comentarios estructurados.
- Creación de cuestionarios interactivos para lecciones: a partir de puntos clave y conceptos erróneos, el modelo genera mezclas de opción múltiple, emparejamiento y ordenación en el formato solicitado, con una tasa del 100% de cumplimiento de la mezcla pedida según la model card.
- Integración en pipelines de evaluación formativa: el JSON único y predecible permite conectarlo a sistemas de gestión del aprendizaje (LMS) que consuman directamente los ítems generados.
- Evaluación de comprensión lectora en múltiples idiomas: el modelo cubre 22 idiomas, lo que permite generar preguntas sobre un mismo texto en inglés, español, francés, alemán, árabe, chino, japonés, coreano, entre otros, con un rendimiento aceptable en las lenguas principales.
- Apoyo a la preparación de oposiciones y exámenes de secundaria: el modelo está orientado a estudiantes de 14 a 19 años según el prompt de sistema de la model card, por lo que encaja en plataformas de repaso de asignaturas concretas.
- Generación de preguntas para investigación cualitativa o entrevistas estructuradas: la capacidad de producir preguntas abiertas sobre un material dado puede reutilizarse fuera del ámbito educativo, siempre que se revise el contenido.

## Benchmarks y rendimiento

| Metrica | MIST-QG-Instruct-Large-1.0 | Base sin ajustar | DeepSeek V4 Flash | Qwen3.5-27B |
|---|---|---|---|---|
| Ítems de examen que pasan la comprobación independiente (global) | 68% | 27% | 70% | no disponible |
| Ítems de examen que pasan la comprobación (inglés) | 86% | no disponible | 72% | no disponible |
| Preguntas de coaching que añaden una idea de trama | 20% | 59-74% (Qwen3.5 sin ajustar) | 42% | no disponible |
| Borradores con al menos tres preguntas buenas con inicios distintos | 69% | no disponible | 61% | no disponible |
| Respuestas en un único objeto JSON | 98% | no disponible | no disponible | no disponible |
| Número de ítems de examen solicitado respetado | 96% | no disponible | no disponible | no disponible |
| Mezcla exacta de tipos de pregunta en cuestionarios | 100% | no disponible | no disponible | no disponible |
| Preguntas de cuestionario que pasan la comprobación | 76% | 81% | no disponible | 90% |

Todas las métricas proceden de evaluaciones realizadas con Gemma 4 31B, según la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 9,4B, la inferencia en BF16 requiere aproximadamente 19 GB de VRAM (2 bytes por parámetro), y en cuantización de 4 bits alrededor de 6-7 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría en una RTX 4090 (24 GB) en BF16 y en GPUs de centro de datos como A100 o H100.
- Cabe en GPU de consumo: previsiblemente sí en RTX 4090 con BF16, y en GPUs de 8-12 GB con cuantización, aunque el autor no lo documenta.
- Opciones de despliegue: la model card incluye un ejemplo con vLLM (`from vllm import LLM, SamplingParams`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIST-QG-Instruct-Large-1.0 | 9,4B | no disponible | 68% ítems de examen válidos (86% en inglés); 20% de coaching con trama añadida | Apache 2.0 | Hugging Face (olaverse) |
| MIST-QG-Instruct-1.0 | 4B | no disponible | no disponible | no disponible | Hugging Face (olaverse) |
| MIST-QG-1.1 | no disponible | no disponible | Orientado a consultas de búsqueda, no comparable en tarea | no disponible | Hugging Face (olaverse) |
| DeepSeek V4 Flash | no disponible | no disponible | 70% ítems de examen válidos (72% en inglés); 42% de coaching con trama añadida | no disponible | no disponible |
| Qwen3.5-27B | 27B | no disponible | 90% preguntas de cuestionario válidas | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura lingüística desigual: en hindi, bengalí, tailandés, tamil, telugu, suajili, amárico, hausa, yoruba, igbo, zulú y somalí menos de la mitad de los ítems pasan la comprobación, por lo que el autor no recomienda su uso en esos idiomas.
- Los cuestionarios de lección son menos precisos que los de modelos más grandes: 76% de preguntas válidas frente a 90% de Qwen3.5-27B y 81% de su base sin ajustar. El autor recomienda revisar las respuestas antes de usarlas.
- Todas las evaluaciones las realizó un modelo (Gemma 4 31B), que además filtró los datos de entrenamiento; ningún profesor ni hablante nativo ha revisado muestras todavía.
- No es una fuente de hechos: los ítems evalúan lo que enseña el material fuente, por lo que hay que proporcionarle contenido preciso.
- Riesgo de alucinación no cuantificado de forma independiente: la validación se apoya en un evaluador automático.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base base9b, cuyo repositorio en Hugging Face no está verificado en la información disponible.
- La model card no documenta la longitud de contexto, los tipos de cuantización soportados ni el rendimiento en tool calling o agentes, lo que limita su uso en pipelines complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/MIST-QG-Instruct-Large-1.0
- Modelo base: https://huggingface.co/base9b
- Hermano menor (4B): https://huggingface.co/olaverse/MIST-QG-Instruct-1.0
- Modelo para consultas de búsqueda: https://huggingface.co/olaverse/MIST-QG-1.1
