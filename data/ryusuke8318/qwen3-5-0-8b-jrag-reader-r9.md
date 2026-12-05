# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r9

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r9 es un ajuste fino mediante LoRA del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318 y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo especializado en tareas de lectura dentro de un pipeline de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones, entrenado especificamente para resolver consultas encadenadas de dos pasos (two-step serial questions) y devolver como salida un objeto JSON con los campos `answer` y `chunk_id`.

El modelo parte de una arquitectura transformer densa de aproximadamente 873 millones de parametros (873.438.784 segun los pesos en safetensors), lo que lo situa en la categoria de modelos pequenos optimizados para despliegue con recursos limitados. Su entrenamiento se realizo con LoRA de rango 32, tasa de aprendizaje 1e-4, una epoca y precision bf16, fusionando posteriormente los pesos adaptadores en el modelo base para producir un checkpoint unico en formato safetensors.

La relevancia de esta ficha radica en que ejemplifica un caso de especializacion estrecha: no es un modelo de proposito general, sino un componente de lectura (reader) dentro de un sistema RAG japones, con un formato de entrada y salida estrictamente definido y un dominio de aplicacion acotado. Resulta util para desarrolladores que construyen sistemas de question answering sobre corpus japoneses y necesitan un modelo ligero que emita respuestas estructuradas con identificadores de fragmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-0.8B), ajuste fino LoRA fusionado |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors en bf16) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Metodo de ajuste | LoRA (rank 32, lr 1e-4, 1 epoca, bf16), pesos fusionados |
| Pipeline | text-generation |
| Descargas | 223 |
| Fecha de creacion | 2026-11-20 |
| Ultima actualizacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer denso de la familia Qwen3.5, y fue adaptado mediante LoRA con rango 32, tasa de aprendizaje 1e-4, una sola epoca y precision bf16. Tras el entrenamiento, los pesos adaptadores se fusionaron en el modelo base, de modo que el checkpoint distribuido es un modelo completo en safetensors y no requiere cargar adaptadores por separado.

El entrenamiento continuo desde la revision r6 e incorporo 3.090 ejemplos de consultas encadenadas de dos pasos junto con 1.500 ejemplos de la revision anterior. Las consultas encadenadas se construyeron de forma mecanica (sin intervencion de un LLM) a partir de las preguntas de los conjuntos de entrenamiento auto-wiki-qa, JSQuAD y JaQuAD, unidas por nombre de articulo mediante reglas y plantillas. El contexto de entrenamiento combina los fragmentos de evidencia de primer y segundo paso distribuidos con el corpus, junto con fragmentos de articulos distintos seleccionados por similitud de embeddings con Ruri como material de distraccion. El conjunto de evaluacion propio (dev/test) no se incluyo en el entrenamiento, y tampoco se utilizo el fichero de preguntas del concurso. La entrada sigue el mismo formato `answer_prompt` del notebook de entrega, y la salida esperada es un JSON con `answer` y `chunk_id`.

## Capacidades

- Generacion de texto en japones orientada a tareas de lectura extractiva dentro de un pipeline RAG.
- Resolucion de consultas encadenadas de dos pasos (two-step serial questions), que requieren localizar evidencia en dos fragmentos sucesivos.
- Emision de salida estructurada en formato JSON con los campos `answer` y `chunk_id`, lo que facilita el parseo automatico en produccion.
- Discriminacion entre fragmentos de evidencia correctos y fragmentos de distraccion recuperados por similitud de embeddings.
- Manejo de contexto compuesto por multiples fragmentos de documentos (chunks) de Wikipedia en japones.
- Capacidad conversacional segun la etiqueta del pipeline, aunque el uso previsto es el de un componente de lectura, no un asistente general.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Question answering sobre Wikipedia japonesa: el modelo recibe la pregunta y los fragmentos recuperados y devuelve la respuesta junto con el identificador del fragmento que la sustenta, lo que permite construir sistemas RAG con trazabilidad de la evidencia.
- Resolucion de preguntas encadenadas: para consultas que exigen combinar informacion de dos articulos (por ejemplo, identificar una entidad a traves de una pista y luego consultar un dato sobre ella), el modelo fue entrenado especificamente con este tipo de ejemplos y puede resolverlas en una sola llamada.
- Verificacion de recuperacion (reranking de evidencia): dado que devuelve `chunk_id`, puede emplearse para validar si el fragmento recuperado por el retriever es realmente el que contiene la respuesta, actuando como filtro de calidad en el pipeline.
- Sistemas de busqueda documental interna en japones: integrado en un pipeline con un retriever de embeddings (por ejemplo, Ruri), el modelo puede responder consultas sobre corpus internos reformateados como chunks, siempre que se respete el formato de prompt de entrenamiento.
- Extraccion de respuestas estructuradas para APIs: la salida JSON con `answer` y `chunk_id` permite integrar el modelo en servicios backend que necesitan respuestas parseables sin postprocesado complejo.
- Evaluacion y prototipado de pipelines RAG: al ser un modelo de 0,87 mil millones de parametros, sirve como componente de referencia ligero para comparar estrategias de recuperacion y de construccion de contexto en experimentos academicos o de ingenieria.
- Despliegue en entornos con recursos limitados: su tamano reducido permite ejecutarlo en una unica GPU de gama media o incluso en CPU con cuantizacion, lo que facilita prototipos y entornos de desarrollo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (como Exact Match, F1 o accuracy sobre el conjunto dev/test propio) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,8 GB solo para los pesos, mas el overhead de activaciones y cache KV; en la practica, entre 2,5 y 4 GB para contextos moderados.
- VRAM estimada con cuantizacion de 8 bits: en torno a 1 GB para pesos; con 4 bits, alrededor de 0,5 GB, aunque no se distribuyen versiones cuantizadas oficiales y habria que generarlas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16 (por ejemplo, RTX 3050, RTX 4060, T4); para mayor throughput, A10, L4 o A100.
- Compatible con GPU de consumo: si, cabe holgadamente en RTX 3060, RTX 4060, RTX 4070 y superiores; tambien puede ejecutarse en CPU con llama.cpp u Ollama tras convertir los pesos a GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; al ser un modelo pequeno, tambien es viable servirlo con FastAPI y transformers en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r9 | 873 M | No disponible | ja | Apache-2.0 | Especializado en lectura RAG japonesa con salida JSON |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Multilingue | Apache-2.0 | Modelo generalista sin especializacion en RAG japones |
| Otros readers RAG japoneses de tamano similar | No disponible | No disponible | ja | Variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion cuantitativa con alternativas no es posible con los datos disponibles; la unica referencia solida es el modelo base, del que este checkpoint hereda arquitectura y tamano pero del que se diferencia por el ajuste fino especifico para consultas encadenadas y salida estructurada.

## Limitaciones y advertencias

- Dominio estrecho: el modelo esta entrenado exclusivamente para el formato de prompt `answer_prompt` y para el esquema de salida JSON con `answer` y `chunk_id`; usarlo fuera de ese contrato puede producir salidas malformadas.
- Idioma: solo se declara soporte de japones; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: al ser un modelo de lectura, puede generar respuestas no presentes en los fragmentos proporcionados, especialmente si el contexto no contiene la evidencia; no se documentan mecanismos de absteccion calibrados.
- Dependencia del retriever: la calidad de las respuestas depende de que los chunks recuperados contengan la evidencia; el modelo fue entrenado con fragmentos de distraccion, pero no se publican metricas de robustez.
- Longitud de contexto: no se especifica la ventana de contexto soportada, lo que impide garantizar el comportamiento con contextos largos o con muchos fragmentos concatenados.
- Datos de entrenamiento con licencias CC BY-SA: los conjuntos JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa tienen licencias CC BY-SA 3.0 o 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual sobre obras derivadas, a pesar de que el checkpoint se distribuya como Apache-2.0.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, por lo que la evaluacion en produccion requiere validacion propia.
- Modelo de comunidad: publicado por un autor individual, sin el respaldo de un laboratorio; conviene auditar el comportamiento antes de un uso comercial critico.
- No se documentan salvaguardas de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r9
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
