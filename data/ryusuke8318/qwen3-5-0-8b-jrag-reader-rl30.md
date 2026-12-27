# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl30

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl30 es un modelo derivado de Qwen/Qwen3.5-0.8B (873 millones de parametros) publicado por el usuario ryusuke8318. No se trata de un finetune adicional: los pesos se obtuvieron promediando, elemento a elemento y con ponderacion fija, los checkpoints de varias ejecuciones de ajuste (0,7 de un promedio de tres LoRA SFT fusionados y 0,3 de una version sometida a 50 pasos de RL con GRPO). El resultado actua como "lector" (reader) para tareas de RAG (retrieval-augmented generation) sobre la Wikipedia en japones.

El modelo recibe un prompt en el que se combinan una pregunta y los fragmentos recuperados, y devuelve un JSON con dos campos, `answer` y `chunk_id`, lo que lo hace directamente consumible por un pipeline de recuperacion y generacion. Su proposito original fue el concurso final del "LLM講座2 2026" (tarea de RAG sobre Wikipedia japonesa), orientado a evaluar respuestas exactas y la identificacion del fragmento que las respalda.

Es relevante para desarrolladores que quieran un reader de bajo coste y licencia permisiva (Apache-2.0) que quepa en hardware modesto. El modelo no incluye informacion sobre idiomas soportados en los metadatos del Hub y no se han publicado benchmarks formales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (no disponible mas detalle) |
| Parametros totales | 873.438.784 (segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponibles en la model card; pesos en safetensors (repo de 1,8 GB) |
| Idiomas soportados | no disponibles en metadatos; el entrenamiento se realizo sobre datos en japones (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tarea (pipeline) | text-generation; etiquetado tambien como image-text-to-text en los tags del Hub |
| Modelo base | Qwen/Qwen3.5-0.8B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-0.8B, sin innovaciones arquitectonicas propias. La peculiaridad reside en la construccion de los pesos finales:

- `s3r8`: promedio a partes iguales de tres r6/r11/r8 (checkpoints resultantes de fusionar LoRA SFT sobre Qwen3.5-0.8B), cada uno con peso 1/3.
- `rl5-s50`: version de `s3r8` entrenada 50 pasos con GRPO, con una recompensa que combina coincidencia exacta de la respuesta e identificacion correcta del `chunk_id`, restringida a los subconjuntos mas dificiles de las preguntas sinteticas de entrenamiento.
- Combinacion final: 0,7 de `s3r8` + 0,3 de `rl5-s50`, aplicada elemento a elemento (model averaging).

En cuanto a los datos, la model card cita las siguientes fuentes (solo particiones de entrenamiento salvo indicacion): JSQuAD (JGLUE, CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y el conjunto de chunks distribuido para el concurso (proveniente de la Wikipedia japonesa, CC BY-SA 4.0). Las transformaciones incluyen la conversion de pregunta-respuesta al formato de entrenamiento, la combinacion con fragmentos recuperados y la sintesis de preguntas de dos etapas mediante reglas y plantillas (sin generacion con LLM ni correccion manual). No se reporta el numero total de tokens de entrenamiento.

## Capacidades

- Generacion de respuestas con formato JSON fijo: `{"answer", "chunk_id"}`.
- Tareas de lectura comprensiva (reading comprehension) y RAG sobre corpus en japones.
- Extraccion del fragmento que sustenta la respuesta (grounding por `chunk_id`), apto para evaluacion automatica de fidelidad.
- Responde al formato de prompt definido como `answer_prompt` en el notebook de entrega del concurso.
- Capacidad multimodal potencial: los tags del Hub incluyen `image-text-to-text`, pero la model card no documenta funcionalidad de vision; no disponible como caracteristica verificada.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el entrenamiento reportado es en japones.
- Modo de razonamiento explicito (etiquetas think): no documentado.

## Casos de uso

- Atencion al cliente sobre base de conocimiento: usando el prompt de lectura con fragmentos recuperados del manual interno, el modelo devuelve una respuesta y el `chunk_id` que la respalda, lo que permite trazar la fuente y auditar respuestas.
- Evaluacion automatica de pipelines RAG: al producir `chunk_id`, se puede medir de forma objetiva tanto la exactitud de la respuesta como la precision en la seleccion del fragmento, util para comparar configuraciones de retrieval.
- Asistente de documentacion tecnica en japones: indexar articulos internos de la Wikipedia corporativa o un wiki interno y usar el modelo como lector en un servicio de consulta con coste de hardware muy reducido (8-9 GB en fp16, ~1 GB en cuantizaciones de 4 bits).
- Clasificacion y trazabilidad de citas en QA: en un sistema de preguntas y respuestas, usar `chunk_id` para enlazar cada respuesta a la seccion original y detectar respuestas no respaldadas.
- Prototipado educativo o de investigacion sobre RL aplicada a lectura: la receta de model averaging (SFT fusionado + GRPO + media ponderada) puede reproducirse con este modelo como referencia para experimentos academicos.
- Busqueda semantica con respuesta extractiva en entornos con GPU consumer: el modelo cabe en tarjetas RTX 4090, RTX 3090 o incluso CPU con llama.cpp en cuantizaciones bajas, lo que permite desplegar un reader local sin depender de APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica la motivacion del concurso y la recompensa usada durante el RL, sin cifras de MMLU, HumanEval, GSM8K ni de evaluacion de RAG.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,7-1,8 GB en fp16 (parametros 873 M) mas la cache KV; con cuantizacion 8 bits ~0,9-1 GB; con 4 bits ~0,5-0,6 GB.
- GPU recomendadas: cualquier GPU consumer con >= 4 GB de VRAM es suficiente (RTX 3050, RTX 4060, T4, RTX 4090). En GPU de datacenter (A100, H100) el modelo ocupa una fraccion minima y el cuello de botella pasa a ser el pipeline de retrieval.
- Cabe en GPU consumer y en CPU (en cuantizacion 4-8 bits, latencias interactivas aceptables para un reader de 873 M).
- Opciones de despliegue: transformers (libreria indicada en el Hub), vLLM, llama.cpp y Ollama mediante conversion a GGUF (no publicado por el autor, requiere conversion propia), TGI compatible por arquitectura Qwen.
- Latencia y throughput: no disponibles; no se han reportado mediciones.
- Tamano del repo: 1,8 GB (safetensors en fp16 aproximadamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en RAG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl30 | 873 M | no disponible | no disponible (sin benchmarks) | Apache-2.0 | Hugging Face Hub |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | no disponible | Apache-2.0 | Hugging Face Hub |
| Otros readers de Qwen3.5-0.8B afinados para JSQuAD/JaQuAD | no disponible | no disponible | no disponible | depende del autor | no disponible |

Comparativa no disponible con datos numericos; se recomienda evaluar el modelo sobre el mismo conjunto de preguntas que el pipeline de destino antes de adoptarlo.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre Wikipedia japonesa (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa), el modelo puede reflejar los sesgos y la cobertura tematica de esas fuentes; no se han publicado analisis de sesgo.
- Riesgo de alucinacion: el modelo devuelve una respuesta y un `chunk_id`; si los fragmentos recuperados no contienen la informacion, no hay garantia de que el modelo se abstenga. Se recomienda validar el `chunk_id` contra los fragmentos de entrada.
- Limitaciones de contexto e idioma: la model card no documenta la longitud de contexto efectiva ni idiomas soportados; el entrenamiento reportado es exclusivamente en japones.
- Restricciones de licencia: el modelo derivado se publica con Apache-2.0, pero los datos de entrenamiento (JSQuAD, JaQuAD, JEMHopQA, auto-wiki-qa, chunks de Wikipedia) estan bajo CC BY-SA 3.0/4.0. Conviene revisar la atribucion y compatibilidad si se distribuye el modelo o derivados en productos comerciales; la model card no ofrece un analisis legal.
- Reproducibilidad: el autor no publica codigo, semillas ni scripts de entrenamiento; los pesos son medias ponderadas de varios checkpoints, lo que dificulta la replicacion exacta.
- Entorno: los metadatos incluyen la etiqueta `image-text-to-text`, pero la funcionalidad multimodal no esta descrita; no asumir capacidades de vision.
- Adopcion: 157 descargas y 0 likes; el modelo es de uso experimental y no cuenta con evaluacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
