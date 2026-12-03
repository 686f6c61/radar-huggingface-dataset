# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-ft1

## Resumen

Qwen3.5-0.8B-JRAG-Reader-ft1 es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. Se trata de un modelo especializado en tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés, entrenado para actuar como "lector" que, dado un conjunto de fragmentos recuperados y una pregunta, devuelve la respuesta junto con el identificador del fragmento que la sustenta. El modelo se creó para el concurso final del curso LLM講座2 2026, en el que había que construir un sistema RAG capaz de responder preguntas sobre Wikipedia japonesa.

El modelo tiene 873.438.784 parámetros (aproximadamente 0,87 mil millones) y mantiene la arquitectura multimodal del modelo base, con pipeline declarado como image-text-to-text y text-generation. La licencia es Apache-2.0. El ajuste se realizó sobre una única época con tasa de aprendizaje 1e-05, actualizando todos los parámetros.

Su relevancia radica en que ejemplifica el patrón de especialización de modelos pequeños para tareas concretas de RAG, con salida estructurada en JSON que incluye la respuesta y la referencia al fragmento fuente, lo que facilita la trazabilidad y la evaluación automática en sistemas de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado para japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen3.5 con capacidad multimodal (image-text-to-text) y alrededor de 0,87 mil millones de parámetros. El ajuste fue un full fine-tuning de todos los parámetros durante una época con tasa de aprendizaje 1e-05. No se dispone de información sobre la composición exacta de tokens ni sobre el uso de RLHF o DPO.

Los datos de entrenamiento provienen de JSQuAD (JGLUE) train, JEMHopQA train, y de preguntas de JSQuAD, JaQuAD y auto-wiki-qa conectadas por nombre de artículo para construir mecánicamente preguntas de dos pasos. Según la model card, no se incluyeron ni el conjunto de evaluación propio ni el fichero de preguntas del concurso. La entrada sigue el formato `answer_prompt` del cuaderno de entrega, y la salida es un JSON con las claves `answer` y `chunk_id`. Las preguntas de dos pasos se sintetizaron mediante reglas y plantillas que encadenan las preguntas anteriores por nombre de artículo, sin generación por LLM ni corrección manual.

## Capacidades

- Generación de texto y respuesta a preguntas sobre fragmentos de Wikipedia japonesa.
- Salida estructurada en JSON con la respuesta y el identificador del fragmento de evidencia (`chunk_id`).
- Razonamiento de dos pasos sobre preguntas compuestas (encadenadas por nombre de artículo).
- Procesamiento multimodal de entrada (image-text-to-text), heredado del modelo base.
- Conversación multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingües: no disponibles; el entrenamiento se centró en japonés.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Sistemas RAG sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados y la pregunta, y devuelve la respuesta con el `chunk_id` de evidencia, lo que permite auditar la fuente de cada respuesta.
- Preguntas compuestas de dos pasos: gracias al entrenamiento con preguntas encadenadas por artículo, puede resolver consultas que requieren combinar información de dos entidades relacionadas.
- Evaluación automática de pipelines de recuperación: la salida JSON estructurada facilita comparar la respuesta y el fragmento citado contra referencias, sin postprocesado complejo.
- Prototipado de asistentes documentales en japonés: su tamaño reducido (0,87 B) permite desplegarlo en entornos con recursos limitados para pruebas de concepto.
- Trazabilidad en atención al cliente: al devolver el identificador del fragmento, se puede mostrar al usuario la fuente exacta de la respuesta en una base documental.
- Investigación en ajuste fino especializado: sirve como referencia de cómo un modelo pequeño puede especializarse en una tarea concreta de lectura extractiva con una sola época de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 M de parámetros, en fp16 se requieren aproximadamente 1,7 GB solo para pesos; en cuantización de 8 bits, alrededor de 0,9 GB; en 4 bits, unos 0,5 GB (estimaciones a partir del recuento de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con al menos 4-6 GB de VRAM debería poder ejecutar el modelo en cuantizaciones bajas; para fp16 se recomienda 8 GB o más.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, en función de la cuantización.
- Opciones de despliegue: transformers (librería declarada); compatibilidad con endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-ft1 | 873 M | no disponible | Apache-2.0 | RAG sobre Wikipedia japonesa |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | Modelo general multimodal |
| Modelos QA japoneses pequeños (p. ej. basados en BERT) | variable | no disponible | variable | QA extractiva |

La comparación con alternativas concretas no está disponible en la información proporcionada; solo se confirma el modelo base como referencia directa.

## Limitaciones y advertencias

- El modelo está especializado en un formato de entrada concreto (`answer_prompt`) y una salida JSON específica; usarlo fuera de ese formato puede degradar los resultados.
- Entrenado exclusivamente para japonés y sobre fragmentos de Wikipedia; su rendimiento en otros dominios o idiomas no está documentado.
- Riesgo de alucinación inherente a los modelos generativos, especialmente si los fragmentos recuperados no contienen la respuesta.
- Solo se entrenó durante una época con un conjunto de datos acotado; puede sobreajustar al formato y a la distribución de las preguntas de entrenamiento.
- Las preguntas de dos pasos se generaron mecánicamente mediante reglas y plantillas, lo que puede introducir sesgos de formato en el entrenamiento.
- No se dispone de información sobre sesgos sociales o culturales específicos.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias CC BY-SA (3.0 y 4.0), lo que puede imponer obligaciones de atribución y compartir igual sobre los datos derivados; conviene revisar la compatibilidad antes de un uso comercial.
- No hay datos publicados de benchmarks ni de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-ft1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
