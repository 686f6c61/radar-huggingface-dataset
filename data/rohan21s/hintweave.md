# rohan21s/hintweave

## Resumen

HintWeave es un codificador de consultas (query encoder) especializado en recuperacion conversacional, desarrollado por el usuario rohan21s. Se trata de un fine-tuning de `sentence-transformers/all-MiniLM-L6-v2` (arquitectura BERT de 6 capas y 384 dimensiones ocultas, 22.713.216 parametros) que transforma una conversacion junto con su pregunta final en un unico vector de 384 dimensiones, pensado para buscar directamente sobre un indice de pasajes ya construido con el MiniLM original sin necesidad de reindexar.

El modelo resuelve el problema de las preguntas de seguimiento ambiguas en busqueda conversacional: por ejemplo, "How do I clear it?" solo cobra sentido si se conoce el turno previo ("The printer has a paper jam."). Con el codificador base, la pregunta aislada obtiene un Recall@10 del 8,55% en TopiOCQA; con HintWeave, el Recall@10 sube al 60,46% en FP32 y al 60,58% en INT8, sin ningun modelo generativo en el bucle.

Su relevancia actual reside en que ofrece rendimiento comparable a sistemas que emplean reescritores LLM de 7B parametros (como RETPO o LLM4CS) con un modelo de 22,7M de parametros que corre en CPU a unos 10 ms por turno, en formatos ONNX de 90 MB (FP32) o 23 MB (INT8), y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (6 capas, 384 dimensiones ocultas), fine-tuning de all-MiniLM-L6-v2 |
| Parametros totales | 22.713.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (ventana del tokenizador; se conserva el texto mas reciente en caso de desbordamiento) |
| Tipos de cuantizacion | FP32 (ONNX) e INT8 dinamico (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (FP32 e INT8), tokenizer.json |

## Arquitectura y entrenamiento

HintWeave es un transformer tipo BERT de 6 capas y 384 dimensiones ocultas derivado de `sentence-transformers/all-MiniLM-L6-v2`. La torre de consulta (query tower) parte de MiniLM-L6 y se entrena contra vectores de pasajes congelados generados por el encoder original, utilizando un cross-encoder como profesor sobre negativos duros (hard negatives). El entrenamiento dura cuatro epocas sobre los conjuntos TopiOCQA y MultiDoc2Dial.

Los pesos publicados promedian dos ejecuciones de entrenamiento, una con learning rate 2e-5 y otra con 2e-4: la tasa mayor gana mas en TopiOCQA y el promedio conserva la mayor parte de esa ganancia mientras se mantiene mas cerca del modelo base en datos no vistos. La parte de pasajes no se modifica, de modo que el indice existente construido con all-MiniLM-L6-v2 sigue siendo valido.

El uso previsto del modelo es codificar la conversacion y la pregunta final en un vector de consulta de 384 dimensiones: se unen los turnos de historial con el separador ` [SEP] `, se anade la pregunta, se hace pooling de los estados ocultos de los tokens de la pregunta y los tokens especiales, y se normaliza L2. La puntuacion frente a los pasajes se realiza por producto escalar contra los vectores del indice MiniLM.

## Capacidades

- Generacion de embeddings de consulta conversacional: codifica historial mas pregunta final en un vector de 384 dimensiones.
- Recuperacion de pasajes (retrieval) sobre indices construidos con all-MiniLM-L6-v2, sin reindexar.
- Manejo de preguntas de seguimiento ambiguas mediante la incorporacion del contexto conversacional.
- Busqueda conversacional multi-turno con resolucion de referencias implicitas (pronombres, elipsis) a traves del historial.
- Inferencia en CPU con latencia aproximada de 10 ms por turno.
- Ejecucion con ONNX Runtime en precision FP32 o INT8 dinamico.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es exclusivamente un encoder de similitud de frases.

## Casos de uso

- Busqueda conversacional en bases de conocimiento corporativas: el modelo permite que un asistente de ayuda interna resuelva preguntas de seguimiento ("y como lo reinicio?") recuperando pasajes relevantes sin reescribir la consulta con un LLM, gracias a que codifica el historial junto con la pregunta en un unico vector de 384 dimensiones.
- Atencion al cliente automatizada sobre documentacion tecnica: integrado en un pipeline de RAG existente con indice MiniLM, el encoder mejora la recuperacion en conversaciones multi-turno donde el usuario hace referencia a turnos anteriores, con un coste de 10 ms por turno en CPU.
- Asistentes de soporte en FAQ y help centers: para colecciones de pasajes ya indexadas con all-MiniLM-L6-v2, HintWeave sustituye la codificacion de la consulta aislada por una codificacion consciente del contexto, elevando el Recall@10 del 8,55% al 60,46% en el benchmark TopiOCQA.
- Sistemas de busqueda en documentacion de producto con recursos limitados: al correr en ONNX INT8 (23 MB) y en CPU, puede desplegarse en entornos sin GPU o en el borde, manteniendo una calidad de recuperacion comparable a reescritores LLM de 7B parametros.
- Chatbots de soporte tecnico con cambio de tema y retorno a temas anteriores: el modelo mantiene un Recall@10 del 61,16% en cambios de tema y del 60,32% en retornos a temas antiguos (segun los datos de evaluacion del autor), lo que lo hace adecuado para conversaciones largas con digresiones.
- Pipelines de RAG existentes que quieran mejorar la fase de recuperacion sin cambiar el indice de pasajes: al ser compatible con los vectores de all-MiniLM-L6-v2, solo requiere sustituir el codificador de consultas, sin migracion de datos ni reindexado.
- Evaluacion y prototipado de sistemas de recuperacion conversacional en investigacion: el modelo sirve como baseline ligero y reproducible (con informes de evaluacion versionados) para experimentos sobre TopiOCQA y MTRAG.

## Benchmarks y rendimiento

Evaluacion completa sobre TopiOCQA (2.514 turnos oficiales de desarrollo, busqueda sobre 25,7M pasajes de Wikipedia):

| Consulta codificada | Recall@10 FP32 | Recall@10 INT8 | Recall@100 FP32 |
|---|---:|---:|---:|
| Solo la pregunta final | 8,55% | 8,47% | 15,35% |
| Conversacion y pregunta final | 60,46% | 60,58% | 82,62% |

Comparativa con sistemas publicados en TopiOCQA (Recall@10):

| Sistema | Recall@10 |
|---|---:|
| HintWeave V27 | 60,5 |
| AdaQR | 61,3 |
| ADACQR | 58,4 |
| QRACDR | 57,1 |
| RETPO (reescritor 7B) | 49,6 |
| ConvDR | 43,5 |
| LLM4CS (reescritura con ChatGPT) | 43,3 |

Notas del autor: los sistemas publicados buscan sobre sus propios indices, por lo que la comparacion es de referencia y no homogenea. En MTRAG (777 tareas, nunca usado en entrenamiento), Recall@10 de 0,472 frente a 0,430 de una reescritura humana de cada pregunta. Respecto a la version v0.2.0 (V21), tres semillas de entrenamiento ganan 4,09 puntos de Recall@10 de media en TopiOCQA completo (+3,78, +4,22, +4,26) y pierden 0,58 puntos de media en MTRAG (-0,29, -1,10, -0,36). Desglose por tipo de turno con historial (FP32): 62,44% en primeros turnos (205), 61,16% en cambios de tema (672) y 60,32% en retornos a temas antiguos (126).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; ejecuta en CPU. En GPU, el modelo FP32 ocupa aproximadamente 91 MB de pesos, y la version ONNX INT8 unos 23 MB.
- GPU recomendadas: no disponible (el modelo esta disenado para CPU; cualquier GPU con ONNX Runtime o PyTorch es suficiente).
- Cabe en cualquier GPU consumer, e incluso en CPU, gracias a sus 22,7M de parametros y a los formatos ONNX de 90 MB (FP32) y 23 MB (INT8).
- Opciones de despliegue: ONNX Runtime (formatos FP32 e INT8 incluidos en el repositorio), PyTorch con safetensors, y cualquier libreria compatible con sentence-transformers/transformers para el modelo base.
- Latencia y throughput estimados: aproximadamente 10 ms por turno en CPU (dato del autor); throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Recall@10 TopiOCQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HintWeave V27 | 22,7M | Encoder de consulta conversacional (sin LLM) | 60,5 | Apache 2.0 | Hugging Face, ONNX |
| AdaQR | 7B (por turno) | Reescritura con LLM | 61,3 | no disponible | no disponible |
| ADACQR | no disponible | Reescritura de consulta | 58,4 | no disponible | no disponible |
| QRACDR | no disponible | Reescritura de consulta | 57,1 | no disponible | no disponible |
| RETPO | 7B | Reescritor entrenado con RL | 49,6 | no disponible | no disponible |
| ConvDR | no disponible | Destilacion de densa recuperacion | 43,5 | no disponible | no disponible |
| LLM4CS | ChatGPT (API) | Reescritura con LLM | 43,3 | no disponible | no disponible |

Los datos de parametros, licencia y disponibilidad de los sistemas comparados no estan disponibles en la informacion proporcionada; solo se dispone de sus resultados de Recall@10 en TopiOCQA. La comparacion no es homogenea segun el propio autor, ya que cada sistema busca sobre su propio indice.

## Limitaciones y advertencias

- Compatibilidad de indice: el indice de pasajes debe construirse con el encoder original all-MiniLM-L6-v2 con mean pooling y normalizacion L2; coincidir en la dimension del vector no garantiza compatibilidad.
- Ventana de contexto limitada: el tokenizador conserva el texto mas reciente dentro de una ventana de 256 tokens, por lo que un turno temprano que identifica el tema puede quedar fuera.
- Las puntuaciones de similitud coseno ordenan candidatos dentro de una busqueda, pero no son probabilidades de que el pasaje responda a la pregunta.
- Evaluacion solo en ingles: las conversaciones evaluadas son en ingles; otros idiomas y otros encoders de pasajes requieren su propia evaluacion.
- Riesgo de alucinacion: no aplica directamente al ser un encoder sin generacion, pero el sistema de recuperacion que lo use puede devolver pasajes irrelevantes si el historial no contiene la informacion de resolucion necesaria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que el caso de uso evaluado es la recuperacion conversacional en ingles y que otros escenarios necesitan evaluacion propia.
- Antes de usar el encoder con una coleccion nueva, debe medirse la calidad de recuperacion en preguntas de seguimiento y cambios de tema representativos.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohan21s/hintweave
- Demo (Space): https://huggingface.co/spaces/rohan21s/hintweave
- Explicador interactivo: https://rohan21s-hintweave.static.hf.space/explainer.html
- Repositorio GitHub: https://github.com/ron2111/hintweave
- Informe de evaluacion versionado (v0.3.0): https://github.com/ron2111/hintweave/blob/v0.3.0/reports/topiocqa-full-v27.json
- Ejemplo de uso en CPU: https://github.com/ron2111/hintweave/blob/v0.3.0/examples/query.py
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
