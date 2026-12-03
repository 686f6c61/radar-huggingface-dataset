# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl30

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl30 es un ajuste fino de Qwen/Qwen3.5-0.8B (873.438.784 parametros) publicado por el usuario ryusuke8318 en Hugging Face. El modelo esta especializado en una tarea muy concreta: actuar como "lector" (reader) en un sistema RAG (Retrieval-Augmented Generation) sobre la Wikipedia en japones. Dado un prompt con contexto recuperado, devuelve un JSON con la respuesta y el identificador del fragmento (chunk) que la sustenta.

El modelo se construyo para el concurso final del curso "LLM講座2 2026", en el que habia que responder preguntas consultando la Wikipedia japonesa con un Qwen3.5-0.8B. No es un modelo generalista ni un chat: su formato de entrada replica el `answer_prompt` del notebook de entrega y su salida es un objeto JSON con las claves `answer` y `chunk_id`.

Tecnicamente, no se trata de un nuevo entrenamiento completo sino de una media ponderada de pesos (model soup): combina tres LoRA SFT integrados sobre el modelo base (media a partes iguales, peso 0,7) con una variante afinada mediante RL (GRPO, 50 pasos) sobre esa misma base (peso 0,3). El resultado es un modelo pequeno, de licencia Apache-2.0, pensado para inferencia local en tareas de QA extractiva con evidencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), multimodal image-text-to-text segun tags |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | japones (entrenado sobre datasets de QA en japones); resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 873 millones de parametros. Sobre esa base se construyeron tres adaptadores LoRA de SFT (denominados r6, r11 y r8) que se integraron en los pesos y se promediaron a partes iguales; esa mezcla se denomina s3r8. A partir de s3r8 se ejecuto un ajuste con RL usando GRPO durante 50 pasos, con una recompensa compuesta por la coincidencia exacta de la respuesta y la coincidencia del chunk de evidencia, restringida a los ejemplos sinteticos mas dificiles del conjunto de entrenamiento. El modelo final es una media ponderada elemento a elemento: 0,7 * s3r8 + 0,3 * rl5-s50.

Los datos de entrenamiento provienen de JSQuAD (JGLUE), JaQuAD, JEMHopQA, el dataset auto-wiki-qa de cl-nagoya y el conjunto de chunks distribuido en el curso (derivado de Wikipedia japonesa), todos con licencias CC BY-SA. Las preguntas de dos saltos se sintetizaron mediante reglas y plantillas que encadenan preguntas existentes por titulo de articulo, sin generacion por LLM ni correccion manual. Segun el autor, el conjunto de evaluacion propio y el fichero de preguntas del concurso no se usaron en entrenamiento. No se detalla el numero de tokens de entrenamiento, la composicion exacta por dataset ni hiperparametros del SFT.

## Capacidades

- Generacion de respuestas extractivas a partir de contexto recuperado, en formato JSON con las claves `answer` y `chunk_id`.
- Seleccion y citacion del fragmento de evidencia que sustenta la respuesta.
- QA sobre Wikipedia en japones, incluyendo preguntas de dos saltos sintetizadas por reglas.
- Manejo del formato de prompt especifico del notebook de entrega del curso (`answer_prompt`).
- Capacidad multimodal declarada por los tags del repositorio (image-text-to-text), heredada del modelo base; no se documenta su uso en esta ficha.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking ni audio.

## Casos de uso

- Pipeline RAG sobre Wikipedia japonesa: el modelo recibe los chunks recuperados por un retriever y devuelve la respuesta junto con el chunk de evidencia, lo que permite auditar la respuesta y descartar generaciones sin respaldo.
- Evaluacion de retrievers: al devolver el `chunk_id` utilizado, sirve para medir si el retriever coloca la evidencia correcta en el contexto y para comparar configuraciones de recuperacion.
- QA extractiva de bajo coste en local: con 873 millones de parametros puede ejecutarse en una sola GPU de consumo, lo que lo hace adecuado para prototipos y entornos sin presupuesto de API.
- Concurso y benchmarks de QA japones: disenado especificamente para el formato del concurso LLM講座2 2026, por lo que es directamente util como baseline en tareas equivalentes.
- Extraccion de evidencia en documentos estructurados: el formato de salida JSON con identificador de fragmento encaja en sistemas que necesitan trazabilidad de la fuente.
- Filtrado y validacion de respuestas: puede usarse como verificador barato que comprueba si una respuesta candidata esta respaldada por un chunk concreto antes de publicarla.
- Prototipado de asistentes documentales en japones: combinado con un indice vectorial, permite montar un asistente interno sobre una coleccion de documentos con citas verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de Exact Match, F1, MMLU, HumanEval ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 3 y 5 GB segun longitud de contexto y batch.
- En cuantizacion de 8 bits: aproximadamente 0,9 GB de pesos; en 4 bits, aproximadamente 0,5 GB. No se han publicado versiones GGUF oficiales, por lo que habria que generarlas con llama.cpp o similar.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 con contexto moderado (RTX 3060, RTX 4060, RTX 4090); A100/H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas con 8 GB o mas en fp16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (formato nativo del repo), vLLM y TGI para serving, llama.cpp/Ollama si se convierten los pesos a GGUF. Los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl30 | 873 M | no disponible | QA extractiva RAG en japones con cita de chunk | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Modelos QA japoneses tipo cl-nagoya (p. ej. basados en LLM pequenos) | variable | variable | QA/generacion en japones | variable | Hugging Face |
| Modelos reader clasicos (BERT japones afinado en JSQuAD/JaQuAD) | ~0,1-0,3 B | 512 tokens tipico | QA extractiva con span | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible. Frente a un BERT extractivo, este modelo genera JSON con chunk_id en lugar de spans, lo que simplifica la integracion en pipelines RAG pero anade riesgo de alucinacion en la respuesta. Frente al Qwen3.5-0.8B base, la diferencia es la especializacion en formato y tarea, no el tamano.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del formato `answer_prompt` y de la tarea de QA sobre Wikipedia japonesa su comportamiento no esta documentado y probablemente degrade.
- Riesgo de alucinacion: al ser un modelo generativo, puede producir respuestas no respaldadas por el chunk citado; el `chunk_id` debe validarse en produccion.
- Idiomas: solo se documenta el japones; el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: la longitud de contexto no se especifica en la model card; conviene verificar la del modelo base antes de disenar el pipeline.
- Datos de entrenamiento con licencias CC BY-SA: aunque los pesos se publican como Apache-2.0, la procedencia de los datos puede imponer obligaciones de atribucion o compartir-igual en determinados usos; conviene revisar la compatibilidad si se redistribuye el modelo o derivados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que la eleccion debe basarse en evaluacion propia.
- Proyecto de curso: mantenimiento y soporte no garantizados; 170 descargas y 0 likes en el momento de la consulta.
- El modelo es una media de pesos, no un entrenamiento adicional sobre la mezcla; los efectos de la combinacion sobre el comportamiento final no estan analizados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl30
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
