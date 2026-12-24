# wiiiktor/chopper-small-0.14B

## Resumen

Chopper 0.14B es un modelo cross-encoder de 0,14 mil millones de parametros desarrollado por wiiiktor, disenado para actuar simultaneamente como reranker y compresor de contexto en pipelines de RAG. Su entrada es una pregunta junto con un conjunto de pasajes recuperados, y su salida combina una puntuacion de relevancia por pasaje (al estilo de un reranker clasico) con la extraccion literal de las frases exactas que responden a la pregunta, denominadas "chops", que suelen ocupar entre el 2 % y el 5 % del texto original.

El modelo aborda el problema del "context rot", es decir, la degradacion del rendimiento de los LLM cuando se les entrega mucho contexto, incluso si ese contexto es irrelevante. Al comprimir la evidencia a unas pocas frases por pasaje, Chopper permite que el modelo generador trabaje con cientos de tokens en lugar de miles, lo que segun los datos del autor mejora la precision de respuesta. Esta construido sobre el modelo base jhu-clsp/mmBERT-small, con licencia MIT.

La relevancia actual radica en que el modelo resuelve dos tareas de RAG (reranking y seleccion de evidencia) en un unico forward pass, con una latencia reportada de aproximadamente 36 ms por consulta sobre una RTX 3090 con 20 pasajes (~2.400 tokens). Este repositorio empaqueta los mismos pesos que la carpeta `mmbert-small/` de wiiiktor/chopper_mmbert para que pueda listarse de forma independiente por tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en jhu-clsp/mmBERT-small (transformer) |
| Parametros totales | 0,14B (140 millones aproximados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | Multilingue (etiqueta `multilingual`); idiomas concretos no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Chopper 0.14B es un cross-encoder, es decir, un transformer que procesa conjuntamente la pregunta y cada pasaje para producir una representacion conjunta. Su base es jhu-clsp/mmBERT-small, un modelo multilingue del grupo JHU CLSP. El modelo realiza en un solo forward pass dos tareas: puntuacion de relevancia por pasaje (comportamiento de reranker) y extraccion de frases literales ("chops") que responden a la pregunta, sin reescritura alguna.

No se ha detallado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El dataset referenciado en las etiquetas es wiiiktor/chopper_demo, y el autor enlaza a github.com/wiiiktor/chopper_demo como contenedor de codigo, receta de entrenamiento y benchmarks. Entre las innovaciones destacables figura la compresion de contexto combinada con reranking en una sola pasada, y su variante multilingue multilingual. No se mencionan tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reranking de pasajes: asigna una puntuacion de relevancia a cada pasaje recuperado y los ordena de mejor a peor.
- Compresion de contexto: extrae frases literales ("chops") que responden a la pregunta, sin parafrasear la evidencia.
- Funcionamiento en una sola pasada: reranking y extraccion de evidencia en un unico forward pass.
- Soporte multilingue segun las etiquetas del modelo (idiomas concretos no especificados).
- Adecuado para escenarios multi-hop: el autor destaca la etiqueta `multi-hop` para preguntas que requieren combinar informacion de varios pasajes.
- Produccion de evidencia verificable: las chops son citas exactas, lo que facilita la trazabilidad de la respuesta.
- Integracion con RAG: interfaz de Python (`chopper-rag`) con metodos `run` y `rerank`.

## Casos de uso

- Reranking de pasajes en pipelines RAG: tras la recuperacion inicial, Chopper puntua los pasajes y devuelve los mas relevantes, reduciendo el ruido antes de pasar el contexto al LLM generador.
- Compresion de contexto antes de la generacion: en lugar de enviar todos los pasajes recuperados, se envian unicamente las chops (2-5 % del texto), mitigando el context rot y reduciendo el coste de tokens.
- Asistentes de atencion al cliente con base de conocimiento: el modelo selecciona las frases exactas de la documentacion que responden a la consulta del usuario, manteniendo evidencia verificable.
- Busqueda documental multi-hop: cuando la respuesta exige combinar evidencias de varios pasajes, Chopper puntua y extrae las frases relevantes de cada uno en una sola pasada.
- Plataformas multilingues: gracias a su base mmBERT-small y la etiqueta multilingue, puede desplegarse en entornos con documentacion en varios idiomas (siempre que los idiomas concretos se validen con el propio modelo).
- Sitemas de QA sobre normativa o documentacion tecnica: la extraccion literal de frases permite presentar citas exactas de la fuente, lo que es adecuado para dominios donde la fidelidad textual es critica.
- Optimizacion de coste en produccion: al reducir el contexto enviado al LLM generador a cientos de tokens, se disminuye el coste de inferencia y la latencia del sistema completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este modelo concreto. La model card incluye datos comparativos sobre una configuracion distinta (preguntas en polaco evaluadas con la variante `plmodernbert-base`, 0,15B, no con el modelo de esta ficha):

| Configuracion | Aciertos | Tokens enviados al LLM |
|---|---|---|
| Chops de 16 pasajes | 87,3 % | 240 |
| Chops de 32 pasajes | 86,4 % | 240-346 |
| Chops de 48 pasajes | 87,0 % | 346 |
| Mejor 8 de 48 pasajes (bge-reranker-v2-m3) | 86,9 % | 1.934 |
| Todos los pasajes | 83,3 % | 11.382 |

Respuestas generadas por Qwen3-14B y calificadas por gpt-5.6-luna, segun el autor. No constan resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar para este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,14B parametros en safetensors (~0,3 GB de repo) cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: la model card reporta aproximadamente 36 ms por consulta en una RTX 3090 con 20 pasajes (~2.400 tokens); con este tamano el modelo cabe en GPUs consumer como RTX 3060, RTX 4070, RTX 4090 o superiores.
- Cabe en GPU consumer: si, por su tamano de 0,14B.
- Opciones de despliegue: libreria `chopper-rag` (Python) segun la model card; el despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado para este modelo.
- Latencia y throughput: ~36 ms por consulta en RTX 3090 con 20 pasajes (~2.400 tokens) segun el autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chopper 0.14B | 0,14B | Reranker + compresion de contexto en una pasada | MIT | Hugging Face |
| bge-reranker-v2-m3 | No disponible en la informacion | Reranker | No disponible | Referenciado en la model card |
| jhu-clsp/mmBERT-small | No disponible (modelo base) | Encoder multilingue | No disponible | Hugging Face |

Nota: la comparativa de rendimiento disponible en la model card corresponde a la variante en polaco (`plmodernbert-base`) y a bge-reranker-v2-m3 como referencia en el estudio del autor, no a una evaluacion directa de este repositorio.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: las chops son citas literales, lo que reduce el riesgo de reescritura, pero no constan evaluaciones formales de fidelidad para este repositorio.
- Limitaciones de contexto o idioma: la longitud maxima de contexto no esta documentada; la etiqueta `multilingual` no especifica que idiomas han sido validados.
- Restricciones de licencia: MIT permite uso comercial; se recomienda conservar el aviso de licencia original.
- Caveats para produccion: los datos de rendimiento publicados corresponden a la variante en polaco y a otro tamano (0,15B), por lo que conviene validar el modelo en el idioma y dominio objetivo antes de desplegarlo; el proyecto tiene baja adopcion (50 descargas, 0 likes) y la actualizacion mas reciente es del 19 de diciembre de 2026.
- La latencia reportada (36 ms) se midio con 20 pasajes y ~2.400 tokens en una RTX 3090; el comportamiento con conjuntos mayores no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/wiiiktor/chopper-small-0.14B
- Repositorio principal (todas las variantes): https://huggingface.co/wiiiktor/chopper_mmbert
- Variante en polaco: https://huggingface.co/wiiiktor/chopper-pl
- Codigo, receta de entrenamiento y benchmarks: https://github.com/wiiiktor/chopper_demo
- Dataset de demo: referenciado como wiiiktor/chopper_demo en las etiquetas del modelo
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
