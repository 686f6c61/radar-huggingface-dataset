# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r8

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r8 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. Está especializado en tareas de lectura dentro de pipelines de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés, con especial énfasis en preguntas encadenadas de dos saltos (multi-hop). El modelo recibe un prompt con contexto documental y devuelve una respuesta en formato JSON con los campos `answer` y `chunk_id`.

El modelo resuelve el problema de localizar la evidencia correcta dentro de un conjunto de fragmentos recuperados, incluyendo fragmentos distractores, y de responder preguntas cuya resolución requiere encadenar dos consultas sucesivas. Con 873 millones de parámetros, está pensado para ejecutarse en hardware modesto y para integrarse como componente "reader" en arquitecturas RAG de dos etapas.

Es relevante por su tamaño reducido (por debajo de los 1.000 millones de parámetros), su licencia Apache-2.0 y su enfoque específico en japonés y en razonamiento multi-hop sobre Wikipedia, un nicho poco cubierto por modelos pequeños de propósito general. El repositorio ocupa 1,8 GB y acumula 222 descargas desde su publicación en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino con LoRA e integración de pesos |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio publica pesos en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only denso de 873 millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA durante 2 épocas en precisión bf16, tras lo cual los pesos del adaptador se fusionaron con los del modelo base, dando lugar a un checkpoint único en safetensors.

Los datos de entrenamiento combinan ejemplos de una y dos etapas de pregunta, incluyendo pares de preguntas encadenadas construidas de forma determinista (sin intervención de un LLM) a partir de los conjuntos auto-wiki-qa, JSQuAD y JaQuAD en sus particiones de entrenamiento. Las preguntas se enlazan por título de artículo, de modo que la respuesta de la primera pregunta coincide con el nombre del artículo de la segunda. El contexto de cada ejemplo incluye los fragmentos de evidencia de ambas etapas junto con fragmentos de artículos cercanos según embeddings de Ruri, actuando como distractores. El conjunto de evaluación propio y los artículos de las preguntas de validación quedaron excluidos del entrenamiento. La entrada replica el formato `answer_prompt` del notebook de entrega y la salida se estructura como JSON con las claves `answer` y `chunk_id`.

## Capacidades

- Generación de texto condicionada a contexto documental, orientada a extracción de respuestas.
- Razonamiento multi-hop: resuelve preguntas encadenadas de dos saltos donde la respuesta de la primera determina el artículo de la segunda.
- Localización de evidencia: devuelve el identificador del fragmento (`chunk_id`) que sustenta la respuesta.
- Discriminación frente a distractores: entrenado con fragmentos de artículos semánticamente próximos que no contienen la respuesta.
- Salida estructurada en JSON con los campos `answer` y `chunk_id`.
- Comprensión lectora en japonés sobre contenido de Wikipedia.
- No se documentan capacidades de tool calling, function calling, agentes autónomos, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Componente reader en pipelines RAG sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados por un retriever y selecciona la respuesta y el fragmento de evidencia, integrándose como segunda etapa tras la búsqueda vectorial.
- Preguntas encadenadas en asistentes de conocimiento: permite resolver consultas del tipo "¿quién dirigió la película basada en la novela de X?", donde la primera respuesta identifica la entidad de la segunda consulta.
- Verificación de citas y atribución de fuentes: al devolver el `chunk_id`, facilita la trazabilidad de cada respuesta hasta el fragmento concreto del corpus, requisito habitual en sistemas con auditoría.
- Despliegue en entornos con recursos limitados: con menos de 1.000 millones de parámetros, puede ejecutarse en GPU de consumo o incluso en CPU con cuantización adecuada, lo que lo hace apto para prototipos y servicios de bajo coste.
- Evaluación y benchmarking de retrievers: al estar entrenado con distractores deliberados, sirve para medir la calidad de la recuperación comparando si el modelo acierta el fragmento correcto entre candidatos cercanos.
- Filtrado de respuestas en bases de conocimiento internas en japonés: puede adaptarse a corpus con estructura similar (documentos fragmentados con identificadores) para tareas de question answering extractivo.
- Sistemas de atención al cliente sobre documentación japonesa: con contexto documental inyectado, responde consultas frecuentes citando el fragmento de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 2 y 3 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, en torno a 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en precisión completa; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque las dos últimas están sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070 y superiores; también en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con safetensors, vLLM y TGI para servicio con concurrencia; llama.cpp u Ollama requerirían conversión previa a GGUF, no publicada en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r8 | 873 M | No disponible | Japonés | Apache-2.0 | Reader RAG multi-hop |
| Qwen/Qwen3.5-0.8B (base) | 873 M | No disponible | Multilingüe | Apache-2.0 | Propósito general |
| Modelos reader RAG pequeños de la familia Qwen ajustados | Variable | No disponible | Variable | Apache-2.0 | RAG |

La comparación con alternativas concretas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base Qwen/Qwen3.5-0.8B, del que este checkpoint hereda arquitectura y tamaño pero del que difiere por el ajuste específico en japonés y en tareas de lectura RAG.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en japonés; su rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Es un ajuste fino especializado en un formato de prompt concreto (`answer_prompt`) y una salida JSON con `answer` y `chunk_id`; fuera de ese contrato de entrada y salida su comportamiento no está garantizado.
- Riesgo de alucinación: al ser un modelo de 873 millones de parámetros, puede generar respuestas plausibles pero no sustentadas en el contexto, especialmente cuando la evidencia no está presente entre los fragmentos.
- La longitud de contexto no está documentada, lo que impide planificar con precisión el número de fragmentos que pueden inyectarse por consulta.
- El entrenamiento se realizó con datos derivados de JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa bajo licencias CC BY-SA 3.0 y 4.0; aunque el checkpoint se distribuye como Apache-2.0, la procedencia de los datos de entrenamiento puede condicionar su uso comercial y exige revisión legal en despliegues productivos.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ), por lo que el despliegue en CPU o en GPUs muy limitadas requiere conversión manual.
- No se documentan mecanismos de tool calling ni de razonamiento agéntico, por lo que no es adecuado como orquestador en sistemas de agentes.
- El modelo no incluye salvaguardas documentadas frente a contenido sesgado o tóxico; se recomienda evaluación propia antes de exponerlo a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
