# thinktanck/spectrace-models

## Resumen

SpecTrace models es un conjunto de modelos auxiliares publicado por el usuario thinktanck para SpecTrace, una herramienta de escritorio que verifica especificaciones de acristalamiento arquitectonico contra datos de fabricantes. El repositorio no contiene un unico modelo, sino cuatro componentes con roles diferenciados: un retriever de doble codificador (DPR) con encoders separados para consulta y pasaje, un cross-encoder para reranking y clasificacion, y un generador basado en BART-large que redacta justificaciones en lenguaje natural. Los encoders derivan de google-bert/bert-base-cased y el generador de facebook/bart-large.

La relevancia de este conjunto es acotada y muy especifica: no es un modelo de proposito general, sino infraestructura de soporte para un pipeline RAG de un dominio vertical concreto. En SpecTrace, las decisiones finales las toman reglas deterministas; los modelos solo localizan pasajes relevantes y redactan explicaciones. Esta separacion entre recuperacion neuronal y logica de decision determinista es un patron interesante para aplicaciones donde la trazabilidad y la auditabilidad son requisitos.

El repositorio ocupa 2,9 GB e incluye un manifest.json con hashes SHA-256 de cada fichero, que el instalador setup.cmd verifica durante la descarga. La licencia es Apache 2.0. No se publican datos de entrenamiento, resultados de benchmarks ni informacion sobre el proceso de entrenamiento mas alla de la composicion del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base) para retriever y cross-encoder; encoder-decoder (BART-large) para el generador |
| Parametros totales | No disponible (BERT-base: ~110 M; BART-large: ~400 M, segun arquitecturas base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-base: 512 tokens; BART-large: 1024 tokens, segun arquitecturas base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El conjunto se compone de cuatro artefactos. El retriever sigue el esquema DPR (Dense Passage Retrieval) con dos torres independientes: dpr_query y dpr_passage, ambas inicializadas desde bert-base-cased. El cross_encoder, tambien basado en bert-base-cased, se emplea para reranking de candidatos y para grading (clasificacion de relevancia). El generador parte de facebook/bart-large y produce las justificaciones textuales.

Los datos de entrenamiento declarados son documentos publicos de fabricantes, datos de catalogo y especificaciones de prueba sinteticas. No se especifica el volumen de tokens, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado convencional. Tampoco se detalla la estrategia de negativos para el entrenamiento del retriever. Los datos de entrenamiento no se publican en el repositorio.

## Capacidades

- Recuperacion densa de pasajes: el par dpr_query/dpr_passage permite indexar documentos de fabricante y recuperar fragmentos relevantes ante una consulta de especificacion.
- Reranking y grading: el cross-encoder reordena los candidatos recuperados y asigna una puntuacion de relevancia mas precisa que la similitud vectorial.
- Generacion de justificaciones: el generador BART-large redacta explicaciones en lenguaje natural sobre por que un pasaje es relevante o que implica para la especificacion evaluada.
- Integracion en pipeline RAG: los cuatro componentes encajan en un flujo retrieval-rerank-generate.
- Verificacion de integridad: el manifest.json con SHA-256 permite validar cada descarga.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Verificacion de especificaciones de acristalamiento: el retriever localiza los pasajes relevantes en catalogos de fabricante ante una especificacion de proyecto, y el cross-encoder confirma la relevancia antes de que las reglas deterministas emitan el veredicto. Es el caso de uso disenado del conjunto.
- Asistencia documental en estudios de arquitectura: busqueda semantica sobre documentacion tecnica de fabricantes para localizar fichas de producto, certificaciones o tolerancias sin depender de coincidencia exacta de terminos.
- Generacion de informes de cumplimiento: el generador BART-large redacta la justificacion textual que acompana a cada resultado, reduciendo el trabajo manual de documentar por que una especificacion cumple o no.
- Auditoria trazable de decisiones: al separar recuperacion y generacion de la logica de decision determinista, el pipeline permite reconstruir que pasajes sustentaron cada veredicto, util en entornos con requisitos de auditoria.
- Despliegue local en escritorio: los modelos se ejecutan en el equipo del usuario, lo que resulta adecuado para despachos que manejan documentacion confidencial de proyectos y no pueden enviar datos a servicios en la nube.
- Base para un RAG vertical en otro dominio documental: la combinacion DPR + cross-encoder + BART-large es un esqueleto reutilizable para cualquier tarea de busqueda y justificacion sobre corpus tecnicos, aunque requeriria reentrenamiento con datos del nuevo dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Por los tamanos de las arquitecturas base, el conjunto completo en fp32 ocuparia del orden de 2,5 GB; en fp16, aproximadamente 1,2 GB. Estas cifras son estimaciones a partir de las arquitecturas base, no datos del autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia acomodar los cuatro modelos simultaneamente en fp16. Una RTX 3060, RTX 4060 o superior es suficiente; A100 o H100 no aportan ventaja significativa por el reducido tamano.
- CPU: al tratarse de modelos de menos de 500 M de parametros, la inferencia en CPU es viable, aunque con mayor latencia en el cross-encoder y el generador.
- Opciones de despliegue: los pesos estan en safetensors, por lo que encajan en Hugging Face Transformers, Text Embeddings Inference (para el retriever) y ONNX Runtime. No se distribuyen pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecTrace models (este conjunto) | BERT-base (~110 M) x3 + BART-large (~400 M) | No disponible | Retrieval + rerank + generacion en dominio de acristalamiento | Apache 2.0 | Hugging Face, 0 descargas |
| sentence-transformers/all-MiniLM-L6-v2 | ~22 M | 256 tokens | Embeddings de retrieval generico | Apache 2.0 | Ampliamente adoptado |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 tokens | Embeddings de retrieval generico | MIT | Ampliamente adoptado |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22 M | 512 tokens | Reranking generico | Apache 2.0 | Ampliamente adoptado |

La comparacion es aproximada: los modelos genericos citados cubren retrieval o reranking, pero no ofrecen un generador de justificaciones integrado ni estan especializados en el dominio de especificaciones de acristalamiento. SpecTrace no publica metricas que permitan comparar su calidad frente a estas alternativas.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con documentacion de fabricantes de acristalamiento y especificaciones sinteticas; su rendimiento fuera de ese dominio no esta caracterizado.
- Sin datos de evaluacion: no se publican benchmarks, metricas de retrieval (Recall@k, MRR) ni evaluaciones del generador, lo que impide estimar su calidad objetiva.
- Cero adopcion verificable: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- Datos de entrenamiento no publicados: no es posible auditar la composicion del corpus ni detectar sesgos derivados de la seleccion de fabricantes o catalogos.
- Riesgo de alucinacion en el generador: BART-large puede producir justificaciones plausibles pero no sustentadas en los pasajes recuperados; la model card indica que las decisiones las toman reglas deterministas, lo que mitiga el impacto pero no elimina el riesgo en el texto generado.
- Idiomas no declarados: aunque las arquitecturas base son predominantemente inglesas, no se especifica el soporte multilingue real.
- Fecha de creacion futura en los metadatos (2026-12-01): conviene verificar la procedencia del repositorio antes de integrarlo en un pipeline.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no cubre posibles derechos sobre los documentos de fabricante usados en el entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thinktanck/spectrace-models
- Modelo base del retriever y cross-encoder: https://huggingface.co/google-bert/bert-base-cased
- Modelo base del generador: https://huggingface.co/facebook/bart-large
- Paper de DPR (Dense Passage Retrieval): https://arxiv.org/abs/2004.04906
- Paper de BART: https://arxiv.org/abs/1910.13461
