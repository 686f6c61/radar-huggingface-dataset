# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r6

## Resumen
Qwen3.5-0.8B-JRAG-Reader-r6 es un modelo de lenguaje afinado por el usuario ryusuke8318 a partir de Qwen/Qwen3.5-0.8B, orientado especificamente a tareas de lectura dentro de pipelines de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. El modelo no es un asistente generalista: esta entrenado para recibir un contexto recuperado y una pregunta, y devolver una respuesta estructurada en JSON con los campos `answer` y `chunk_id`.

El problema que resuelve es acotado y practico: en sistemas RAG multietapa, el "lector" debe localizar la respuesta dentro de fragmentos recuperados y citar el fragmento exacto del que procede. Este modelo se entrena para esa tarea concreta, incluyendo preguntas de dos saltos (multi-hop) y respuestas numericas, lo que lo hace util como componente de un pipeline de question answering sobre corpus japones.

Con 873 millones de parametros y un repositorio de 1,8 GB, es un modelo pequeno que puede ejecutarse en hardware modesto. Su relevancia radica en su especializacion: en lugar de competir en capacidades generales, ofrece un formato de salida fijo y verificable, adecuado para integrarse en sistemas de recuperacion con trazabilidad de fuentes. La licencia Apache 2.0 del modelo base facilita su adopcion comercial, aunque los datos de entrenamiento derivados de corpus japoneses introducen obligaciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste LoRA con pesos integrados |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (entrenado en bf16) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se afina mediante LoRA durante 2 epocas en precision bf16, tras lo cual los pesos del adaptador se integran en el modelo base. La innovacion no esta en la arquitectura, sino en el diseno del dato de entrenamiento y del formato de E/S.

El conjunto de entrenamiento combina los splits de train de JSQuAD (JGLUE) y JEMHopQA, y en esta revision r6 tambien JaQuAD y auto-wiki-qa. A partir de estos se construyeron preguntas de dos saltos concatenando la pregunta original con el titulo del articulo, aproximadamente la mitad con respuestas numericas. El contexto se recupero con el mismo esquema de busqueda multietapa del notebook de envio, generando 7.048 ejemplos. El autor declara que el conjunto de evaluacion propio y los ficheros de preguntas del concurso no se usaron en entrenamiento. La entrada replica el formato `answer_prompt` del pipeline, y la salida esperada es un JSON con `answer` y `chunk_id`, lo que convierte al modelo en un componente de extraccion con cita de fuente.

## Capacidades
- Generacion de respuestas extractivas a partir de un contexto recuperado, en japones.
- Salida estructurada en JSON con los campos `answer` y `chunk_id`, que permite citar el fragmento de origen.
- Resolucion de preguntas de dos saltos (multi-hop) sobre articulos de Wikipedia en japones.
- Manejo de respuestas numericas en aproximadamente la mitad de los ejemplos de entrenamiento.
- Integracion como componente "reader" en pipelines RAG multietapa.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documenta capacidad multimodal (vision o audio).
- Capacidad multilingue limitada al japones segun la model card.

## Casos de uso
- Lectura en pipelines RAG sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados y la pregunta, y devuelve la respuesta junto con el `chunk_id` del fragmento que la sustenta, lo que permite auditar la fuente en produccion.
- Question answering con trazabilidad: al forzar una salida JSON con identificador de fragmento, encaja en sistemas que necesitan mostrar al usuario de donde sale cada respuesta y descartar respuestas sin cita.
- Preguntas multi-hop: para consultas que requieren combinar informacion de dos articulos, el entrenamiento especifico con JEMHopQA y preguntas de dos saltos construidas le permite manejar ese patron mejor que un modelo generico del mismo tamano.
- Extraccion de datos numericos: al haberse entrenado con aproximadamente la mitad de respuestas numericas, es adecuado para tareas de extraccion de cifras (poblaciones, fechas, cantidades) desde textos enciclopedicos.
- Componente de bajo coste en sistemas de busqueda empresarial: con menos de mil millones de parametros, puede desplegarse en una GPU de consumo para servir la etapa de lectura de un buscador interno sobre documentacion en japones.
- Evaluacion y prototipado de pipelines RAG: sirve como lector de referencia para comparar estrategias de recuperacion (numero de etapas, tamano de chunk) manteniendo fijo el modelo de lectura.
- Filtrado de respuestas sin soporte: si el contexto recuperado no contiene la respuesta, el formato de salida permite detectar respuestas vacias o mal formadas y activar una ruta de fallback o de escalado a un modelo mayor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: en torno a 1,8 GB solo para pesos, mas memoria para el contexto y el estado de la cache KV; con contexto largo el consumo crece de forma proporcional a la longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1 GB para pesos; en 4 bits, en torno a 0,5 GB, aunque no se documentan artefactos cuantizados publicados para este modelo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para bf16 con contextos moderados; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 son sobradamente suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 6 GB o mas, y tambien en CPU mediante llama.cpp u Ollama si se generan pesos GGUF.
- Opciones de despliegue: vLLM o TGI para servicio con concurrencia, llama.cpp u Ollama para entornos locales, y transformers con la clase correspondiente de la familia Qwen3.5 para integracion directa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r6 | 873 M | No disponible | Japones | Apache 2.0 | Afinado para lectura RAG con salida JSON y cita de fragmento |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Multilingue | Apache 2.0 | Modelo generalista; no garantiza formato JSON ni cita de fuente |
| Modelos lectores RAG japoneses de tamano similar | No disponible | No disponible | Japones | Variable | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias
- El modelo esta disenado exclusivamente para japones; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- La salida esperada es un JSON con `answer` y `chunk_id`; fuera de ese formato de prompt puede degradarse y producir respuestas mal formadas.
- Riesgo de alucinacion: aunque el entrenamiento busca respuestas extractivas con cita, un modelo de este tamano puede generar respuestas no presentes en el contexto o citar un `chunk_id` incorrecto; conviene validar que el `chunk_id` exista y que la respuesta aparezca en el fragmento.
- Sesgos: los derivados de los corpus de entrenamiento (Wikipedia en japones, JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa); no se documenta analisis de sesgos.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, pero los datos de entrenamiento incluyen JSQuAD y JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0), ademas de chunks derivados de Wikipedia japonesa (CC BY-SA 4.0). El uso comercial debe evaluar el cumplimiento de las obligaciones de atribucion y compartir igual de esas fuentes.
- El autor declara que los ficheros de preguntas del concurso y su conjunto de evaluacion propio no se usaron en entrenamiento, pero no se aportan metricas de evaluacion independientes.
- No hay informacion sobre la longitud de contexto soportada, lo que dificulta dimensionar el pipeline de recuperacion.
- El modelo tiene 0 likes y 259 descargas en el momento de la consulta, por lo que la validacion por parte de la comunidad es escasa.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r6
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
