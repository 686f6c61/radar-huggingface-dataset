# ReijiReijiReiji/qwen3.5-0.8b-hop2-query-qgh2-jm1

## Resumen

qwen3.5-0.8b-hop2-query-qgh2-jm1 es un fine-tune de tipo LoRA fusionado sobre Qwen/Qwen3.5-0.8B, desarrollado por el usuario ReijiReijiReiji. El modelo está especializado en una tarea muy concreta de recuperación de información multi-salto: a partir de una pregunta y de los resultados de una primera búsqueda, generar la consulta de búsqueda del segundo salto, redactada de forma que empiece por el título del artículo que hay que consultar. No es un modelo de propósito general, sino una pieza dentro de un pipeline RAG jerárquico en japonés.

El modelo base Qwen3.5-0.8B es un transformer denso de aproximadamente 873 millones de parámetros. Este fine-tune conserva exactamente la misma arquitectura, por lo que el resultado es un checkpoint de ~0,87 B de parámetros con pesos en safetensors y un tamaño de repositorio de 1,8 GB. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia es acotada pero clara: demuestra cómo un modelo pequeño puede especializarse en un subproblema de razonamiento multi-salto (generación de consultas de segundo salto) con datos derivados de JEMHopQA y Wikipedia japonesa, reduciendo el coste de inferencia frente a usar un LLM grande para esa misma subtarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5), estructura idéntica a Qwen/Qwen3.5-0.8B |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible oficialmente; los datos de entrenamiento son en japones |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Qwen3.5-0.8B original: un transformer denso de ~873 M de parámetros. El autor indica explícitamente que la estructura es idéntica a la del modelo base. Sobre ese checkpoint se aplicó un entrenamiento adicional con LoRA y posteriormente se fusionaron los pesos en el modelo, dando lugar a este checkpoint.

El entrenamiento es un SFT (supervised fine-tuning) para una tarea de generación de consultas de segundo salto: la entrada es una pregunta más los resultados de la primera búsqueda, y la salida es una consulta de búsqueda que comienza por el nombre del artículo que hay que consultar. Los datos proceden de cl-nagoya/auto-wiki-qa, JSQuAD/JGLUE, JaQuAD y JEMHopQA, además de un conjunto de chunks distribuidos en el curso "LLM講座2 2026" derivados de Wikipedia japonesa. Parte de las preguntas de entrenamiento fueron generadas por otro modelo derivado, ReijiReijiReiji/qwen3.5-0.8b-qg. Este modelo es a su vez un fine-tune LoRA fusionado sobre un checkpoint intermedio del mismo autor (revision 61565c14ed5b47e1bb763d6f7d6c6d7462c79d30). No se documentan detalles de hiperparámetros, número de tokens de entrenamiento ni uso de RLHF/DPO.

## Capacidades

- Generación de consultas de búsqueda de segundo salto en japonés: dada una pregunta y los resultados del primer salto, produce una consulta que empieza por el título del artículo objetivo.
- Razonamiento multi-salto orientado a recuperación: encadenamiento pregunta → primer salto → consulta de segundo salto.
- Comprensión de contexto en japonés, limitada a la tarea de retrieval para la que fue entrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso general más allá del caso de uso específico.
- No se documentan capacidades de visión, audio ni modo thinking.
- Capacidades multilingües: no documentadas; el entrenamiento es exclusivamente en japonés.

## Casos de uso

- Generación de consultas en pipelines RAG multi-salto: el modelo recibe la pregunta del usuario y los chunks recuperados en el primer salto y emite la consulta del segundo salto, permitiendo encadenar recuperaciones sobre Wikipedia japonesa sin intervención manual.
- Sistemas de question answering sobre Wikipedia en japonés: integrado como componente de planificación de búsqueda dentro de un sistema mayor, reduce la carga de un LLM grande al resolver solo la parte de formulación de consultas.
- Enrutamiento de búsquedas en bases documentales japonesas: dado un primer resultado, el modelo identifica el artículo relacionado y genera una consulta dirigida, útil en motores de búsqueda internos con estructura de artículos.
- Evaluación de pipelines de recuperación: sirve como generador de consultas controlado para medir la calidad de un retriever en tareas de multi-hop (JEMHopQA y similares).
- Prototipado de asistentes documentales de bajo coste: al tener <1 B de parámetros, puede desplegarse en CPU o GPU modesta para experimentar con arquitecturas de recuperación jerárquica.
- Filtrado y reescritura de consultas en buscadores: reescribir la consulta del usuario en función del contexto recuperado para mejorar la precisión del segundo salto en un motor de búsqueda japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~1,8 GB de pesos, más overhead de activaciones y KV cache; en la práctica cabe en GPUs con 4-6 GB.
- En cuantización de 8 bits: ~0,9 GB de pesos; en 4 bits: ~0,5 GB (aunque no se publican pesos cuantizados oficiales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer y en CPU: por su tamaño, es viable la inferencia en CPU con llama.cpp u Ollama si se generan pesos GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos al formato adecuado; el repositorio solo publica safetensors.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera baja latencia, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-hop2-query-qgh2-jm1 | 873 M | no disponible | Generación de consultas de segundo salto (japonés) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | ~873 M | no disponible | Propósito general | Apache-2.0 | Hugging Face |
| ReijiReijiReiji/qwen3.5-0.8b-qg | ~873 M | no disponible | Generación de preguntas (japonés) | Apache-2.0 (heredada) | Hugging Face |

La comparación con alternativas de la misma categoría (modelos especializados en generación de consultas de retrieval en japonés) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de generación de consultas de segundo salto su rendimiento como modelo de chat o generación general no está garantizado y probablemente sea deficiente.
- Entrenado exclusivamente con datos en japonés; el comportamiento en otros idiomas no está documentado y no debería asumirse.
- Riesgo de alucinación en los títulos de artículo generados: el modelo puede producir nombres de artículo que no existan en el corpus de destino.
- Dependencia del formato de los resultados del primer salto: si el pipeline de recuperación cambia la estructura de los chunks, el modelo puede degradarse.
- Datos de entrenamiento con licencias CC BY-SA (3.0 y 4.0) y CC BY-SA 4.0 para los chunks de Wikipedia; aunque el modelo se distribuye como Apache-2.0, conviene revisar las obligaciones de atribución y compartir-igual de los datasets fuente si se redistribuye o se usa comercialmente.
- No se documentan sesgos específicos, pero al derivar de Wikipedia japonesa puede heredar los sesgos de cobertura y sesgo de género/geográfico de esa fuente.
- Sin datos de benchmarks ni de evaluación independiente: no hay evidencia publicada de su calidad frente a alternativas.
- El repositorio tiene muy pocas descargas (33) y ningún like, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-hop2-query-qgh2-jm1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint intermedio del autor: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-hop2-query-qgh2
- Modelo generador de preguntas: https://huggingface.co/ReijiReijiReiji/qwen3.5-0.8b-qg
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Wikipedia en japonés: https://ja.wikipedia.org/
