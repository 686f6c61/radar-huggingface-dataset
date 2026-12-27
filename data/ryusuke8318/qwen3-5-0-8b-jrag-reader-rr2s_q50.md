# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2s_q50

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rr2s_q50 es un modelo de 873 millones de parametros derivado de Qwen/Qwen3.5-0.8B mediante ajuste fino supervisado para responder preguntas sobre fragmentos de Wikipedia en japones en un pipeline de generacion aumentada por recuperacion (RAG). Lo ha publicado el usuario ryusuke8318 como entrega del curso "LLM講座2 2026" (concurso de RAG con Qwen3.5-0.8B).

El modelo es el resultado de una media lineal de pesos entre dos variantes entrenadas previamente (rlq y rr2s, con ponderacion 0.5 cada una). La variante rr2s parte de s3r8 y se entreno con tasa de aprendizaje 1e-4 durante dos epocas sobre preguntas de auto-wiki-qa y JEMHopQA train pasadas por el retriever de produccion, filtrando solo aquellas cuyo top-8 de fragmentos contenia la respuesta, y manteniendo el orden original de los ocho fragmentos.

Su interes practico radica en que ejemplifica un ajuste fino pequeno y reproducible orientado a una tarea muy concreta (lector de RAG en japones) sobre un modelo base de licencia permisiva Apache-2.0, con trazabilidad completa de las fuentes de datos y sin incluir en entrenamiento las preguntas ni los fragmentos del conjunto de evaluacion propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de Qwen3.5-0.8B; pesos en safetensors) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se sabe que se trata de un ajuste fino de Qwen/Qwen3.5-0.8B, cuyos pesos se publican en formato safetensors. El proceso de entrenamiento consistio en una media lineal de pesos entre dos checkpoints: rlq y rr2s, a razon de 0,5 cada uno. La rama rr2s se obtuvo partiendo de s3r8 con learning rate 1e-4 durante dos epocas.

Los datos de entrenamiento proceden de fuentes publicas con licencia CC BY-SA: JSQuAD (JGLUE), JaQuAD (split train), JEMHopQA (split train), el dataset cl-nagoya/auto-wiki-qa y el conjunto de chunks distribuido en el concurso del curso, derivado de Wikipedia en japones. Las preguntas de auto-wiki-qa y JEMHopQA train se pasaron por el retriever de produccion y solo se conservaron las que tenian la respuesta en alguno de los ocho fragmentos recuperados, manteniendo ese orden de ocho documentos. Las preguntas de dos saltos se sintetizaron con reglas y plantillas que encadenaban preguntas por titulo de articulo, sin generacion por LLM ni correccion humana. Las preguntas y fragmentos del conjunto de evaluacion propio no se usaron en entrenamiento.

## Capacidades

- Respuesta extractiva y generativa sobre un conjunto de ocho fragmentos de Wikipedia en japones proporcionados en contexto.
- Integracion en pipelines RAG: el modelo asume la entrada como pregunta mas documentos recuperados.
- Manejo de preguntas de dos saltos sintetizadas mediante reglas.
- Solo japones como idioma declarado.
- Capacidades de tool calling, vision, audio, modo de razonamiento o agentes: no disponibles en la informacion facilitada.

## Casos de uso

- Atencion al cliente interna sobre base documental en japones: el modelo puede responder consultas usando los ocho fragmentos recuperados por un buscador vectorial, lo que encaja con el formato de entrenamiento (pregunta + top-8 en orden fijo).
- Preguntas frecuentes sobre normativa o manuales en japones: desplegado detras de un retriever sobre documentos internos, responde con citas de los fragmentos y reduce el coste frente a modelos de mayor tamano.
- Evaluacion academica y docencia en RAG: sirve como baseline reproducible para comparar estrategias de recuperacion, gracias a que la model card documenta fuentes, filtros y orden de los fragmentos.
- Sistemas de busqueda con respuesta en japones en entorno local: al tener 873 millones de parametros, es viable ejecutarlo en GPU de consumo o incluso CPU con cuantizacion, lo que permite despliegues sin nube.
- Prototipado de asistentes sobre Wikipedia en japones: su entrenamiento con auto-wiki-qa y JEMHopQA lo hace adecuado para preguntas factuales y encadenadas sobre articulos enciclopedicos.
- Generacion de conjuntos de respuestas para evaluar retrievers: las salidas del modelo permiten construir anotaciones sinteticas de calidad sobre fragmentos recuperados, siempre que la licencia CC BY-SA de los datos de origen se respete en la redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un conjunto de evaluacion propio, pero no publica metricas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 1,8 GB solo para pesos, mas memoria para el contexto y las ocho URLs de fragmentos, tipicamente 2 a 4 GB.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 0,9 GB; en 4 bits, aproximadamente 0,5 GB (estimaciones derivadas del numero de parametros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como RTX 3050, RTX 3060, RTX 4060, para inferencia sin cuantizacion; A100, H100 y RTX 4090 quedan sobredimensionadas para este modelo.
- Cabe en GPU de consumo sin problemas.
- Opciones de despliegue habituales para safetensors: Transformers, vLLM, TGI y llama.cpp una vez convertido a GGUF; el autor no publica si dispone de GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Certificado de tarea |
|---|---|---|---|---|---|
| ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2s_q50 | 873 M | no disponible | ja | Apache-2.0 | Ajuste especifico para RAG en japones |
| Qwen/Qwen3.5-0.8B | 0,8 B (aprox.) | no disponible | multilingue (no detallado) | Apache-2.0 | Modelo base sin ajuste RAG |
| cl-nagoya/auto-wiki-qa (dataset) | n/a | n/a | ja | CC BY-SA 4.0 | Fuente de preguntas, no modelo |
| Otros fine-tunes de Qwen3.5-0.8B para japones | no disponible | no disponible | ja | por confirmar | no disponible |

La comparativa se limita al modelo base y al dataset de origen, ya que en la informacion facilitada no constan otros modelos de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion: como cualquier modelo de 0,8 B, puede generar contenido plausibile pero incorrecto cuando los fragmentos recuperados no contienen la respuesta; el entrenamiento filtro a casos donde el top-8 si la contiene, por lo que su comportamiento fuera de ese supuesto no esta caracterizado.
- Dominio acotado: se entreno sobre preguntas factuales de Wikipedia en japones; el rendimiento en otros dominios o idiomas es desconocido y previsiblemente degradado.
- Solo japones declarado; no hay evaluacion multilingue.
- Sesgos: no documentados. Los datos de origen (Wikipedia en japones y datasets de QA) pueden contener sesgos propios que no se han analizado en la model card.
- Restricciones de licencia: los pesos se publican bajo Apache-2.0, pero los datos de entrenamiento son CC BY-SA 3.0 y 4.0, lo que obliga a mantener atribucion y share-alike en cualquier redistribucion derivada de esos contenidos; conviene revisar la cadena de datos antes de uso comercial.
- Longitud de contexto y cuantizaciones soportadas no disponibles; el autor no detalla si el formato de prompt incluye etiquetas dereasonamiento (no menciona etiquetas think).
- Modelo de uso educativo y experimental: 32 descargas y 0 likes en el momento de la consulta, sin validacion externa publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rr2s_q50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
