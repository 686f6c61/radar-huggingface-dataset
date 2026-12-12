# NetworkIsLife/eu-policy-embedder

## Resumen

eu-policy-embedder es un modelo de embeddings de frases (sentence-transformers) desarrollado por NetworkIsLife, un encoder BERT pequeno de 6 capas, 384 dimensiones y 23,18 millones de parametros, entrenado **desde cero** sobre texto legal y de politicas publicas de la Union Europea en ingles. Su proposito es generar embeddings de pasajes (no de documentos completos) orientados a modelado de topicos estilo BERTopic y a la similitud tematica entre fragmentos normativos.

El modelo resuelve un problema concreto: los embeddings genericos no capturan bien la terminologia juridica de la UE ni la relacion tematica entre propuestas de la Comision y actos adoptados. Para ello se entrena con un objetivo contrastivo que empareja pasajes del mismo documento y, en la mitad de los casos, pasajes de propuestas y actos legislativos vinculados por procedimiento parlamentario.

Es relevante ahora porque demuestra que un encoder diminuto (0,2 GB de repo, 23M de parametros) entrenado de forma especifica supera a una linea base TF-IDF + SVD en tareas de similitud tematica legal, con un coste computacional minimo. Su estado es de vista previa de investigacion y la licencia aun no esta decidida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (6 capas, 384 dimensiones) |
| Parametros totales | 23.182.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado; equivale a ~130 palabras) |
| Tipos de cuantizacion | no disponible (compatible con text-embeddings-inference y safetensors) |
| Idiomas soportados | en (ingles) |
| Licencia | other (no decidida; pendiente de verificar licencias de corpus del Parlamento Europeo) |
| Formato de pesos | safetensors |
| Pooling | mean pooling (incluye [CLS]/[SEP]) + normalizacion L2 |
| Tokenizer | BPE a nivel de byte, vocabulario de 32k |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo BERT con 6 capas, dimension oculta de 384 y 23M de parametros, entrenado integramente desde inicializacion aleatoria (sin pesos preentrenados). El tokenizer es BPE a nivel de byte con vocabulario de 32k, entrenado sobre el split de entrenamiento.

El entrenamiento se realizo en dos etapas. La etapa A consistio en modelado de lenguaje enmascarado (MLM) durante 3 epocas (111k pasos, batch 64). La etapa B aplico ajuste fino contrastivo con perdida InfoNCE, temperatura 0,05, batch 128 y 5k pasos. Como positivo para cada pasaje se uso otro pasaje del mismo documento o, con probabilidad 0,5, un pasaje de la propuesta de la Comision o acto adoptado vinculado, de modo que propuestas y actos sobre la misma materia quedan proximos en el espacio. Los pasajes de documentos relacionados no se usaron como negativos. El corpus comprende actos juridicos de EUR-Lex en vigor, actos adoptados y propuestas de la Comision vinculadas a procedimientos del Parlamento Europeo: aproximadamente 66.000 documentos y 2,4 millones de pasajes de entrenamiento. Los documentos que son copias o versiones entre si se mantuvieron en el mismo split train/dev/test para evitar fuga de datos.

## Capacidades

- Generacion de embeddings de pasajes de hasta ~130 palabras (256 tokens) para similitud semantica y clustering.
- Modelado de topicos (BERTopic) sobre corpus legales y de politicas publicas de la UE.
- Recuperacion tematica: encontrar pasajes de otros documentos que tratan la misma materia (evaluado con solapamiento de descriptores EuroVoc).
- Alineacion titulo → pasajes (MRR 0,716 en dev).
- Alineacion propuesta → acto adoptado (MRR 0,928 en dev, aunque con caveat de fuga de datos).
- Normalizacion L2 integrada y pooling estandar de sentence-transformers, lo que facilita su uso en pipelines existentes.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento; es exclusivamente un encoder de embeddings.

## Casos de uso

- Modelado de topicos de normativa europea: usar BERTopic con este encoder para agrupar miles de pasajes de EUR-Lex por materia, aplicando el vectorizador con stopwords juridicas que recomienda la model card para evitar que numeros de actos y referencias al Diario Oficial dominen los topicos.
- Busqueda tematica en repositorios legales: indexar pasajes de actos en vigor y recuperar fragmentos que tratan la misma materia que una consulta, gracias a que el modelo codifica el sujeto y no la formulacion literal.
- Seguimiento legislativo: vincular propuestas de la Comision con los actos finalmente adoptados sobre la misma materia, usando la similitud entre embeddings de ambos conjuntos.
- Deduplicacion y agrupacion de versiones: detectar pasajes casi identicos entre documentos copia o versiones de un mismo acto, ya que el entrenamiento mantuvo estos documentos en el mismo split y el modelo aprende su cercania tematica.
- Analisis exploratorio de corpus parlamentarios: agrupar intervenciones o enmiendas por materia para estudios cuantitativos, con un coste de inferencia minimo (23M de parametros).
- Enrutado de consultas en asistentes juridicos: clasificar una consulta hacia un area tematica concreta comparando su embedding con centroides de topicos previamente calculados.
- Construccion de indices de similitud a escala: al ser un modelo de 0,2 GB, permite indexar cientos de miles de pasajes en CPU con latencia baja, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Resultados en el split de dev (test no ejecutado aun), frente a la linea base TF-IDF + SVD:

| Tarea | Este modelo | TF-IDF + SVD | Diferencia [IC 95%] |
|---|---|---|---|
| Vecinos de materia, pasaje (EuroVoc Jaccard@10) | 0,378 | 0,330 | +0,048 [+0,045, +0,052] |
| Vecinos de materia, documento | 0,411 | 0,397 | +0,013 [+0,010, +0,016] |
| Titulo → pasajes (MRR) | 0,716 | 0,490 | +0,226 [+0,202, +0,249] |
| Propuesta → acto adoptado (MRR) | 0,928 | 0,898 | +0,030 [+0,009, +0,054] |

El azar en la tarea de vecinos de materia es aproximadamente 0,10. La tarea propuesta → acto no es una prueba justa para este modelo, ya que pares propuesta/acto del split de entrenamiento se usaron como positivos durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (23M de parametros), inferior a 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en cualquier GPU consumer y en la mayoria de entornos CPU con memoria modesta.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints de Hugging Face y servidores de embeddings compatibles con la API de TEI.
- Latencia y throughput: no disponible en la informacion proporcionada; por tamano, se espera procesamiento por lotes (batch 64 recomendado en la model card) con alta eficiencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| eu-policy-embedder | 23M | 256 tokens | en | other (no decidida) | Legal/politicas UE, entrenado desde cero |
| TF-IDF + SVD (linea base) | no aplica | no aplica | en | no aplica | Bolsa de palabras, sin semantica |
| all-MiniLM-L6-v2 | ~22M | 256 tokens | en | Apache 2.0 | Embeddings genericos |
| multilingual-e5-small | ~118M | 512 tokens | multilingue | MIT | Embeddings multilingues |

No se dispone de comparaciones directas publicadas con all-MiniLM-L6-v2 ni multilingual-e5-small en las tareas evaluadas; la unica comparacion documentada es contra TF-IDF + SVD.

## Limitaciones y advertencias

- Solo texto legal y de politicas de la UE en ingles; no probado en otros dominios ni idiomas.
- Codifica la materia mas que la formulacion literal: es mas debil que TF-IDF para localizar un documento especifico (por ejemplo, el acto propio de una propuesta).
- Algunos topicos agrupan pasajes por forma juridica (listas, tablas, disposiciones finales) en lugar de por materia.
- La evaluacion usa EuroVoc como proxy de materia; la evaluacion humana esta en curso y no hay cifras del split de test.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero la similitud puede inducir falsos positivos tematicos.
- Licencia no decidida: no puede considerarse apta para uso comercial hasta que el autor la defina y verifique las licencias de los corpus del Parlamento Europeo utilizados.
- Estado de vista previa de investigacion y repositorio privado en su origen; uso en produccion desaconsejado sin validacion adicional.
- La truncacion a 256 tokens implica perdida de informacion en documentos largos si no se fragmentan previamente.

## Enlaces

- Hugging Face: https://huggingface.co/NetworkIsLife/eu-policy-embedder
- EUR-Lex (corpus de actos juridicos): https://eur-lex.europa.eu
- BERTopic (libreria de modelado de topicos): https://maartengr.github.io/BERTopic/
- sentence-transformers: https://www.sbert.net
- Decision 2011/833/EU sobre reutilizacion de documentos de la Comision: https://eur-lex.europa.eu/eli/dec/2011/833/oj
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
