# StatsGary/all-MiniLM-L6-v2-allnli-mnrl

## Resumen

StatsGary/all-MiniLM-L6-v2-allnli-mnrl es un modelo de embeddings de frases (sentence embeddings) obtenido mediante fine-tuning de sentence-transformers/all-MiniLM-L6-v2, un transformer MiniLM de 6 capas y 384 dimensiones ocultas. Lo desarrolla StatsGary como parte de un portafolio educativo de fine-tuning reproducible, y su proposito es mapear frases en ingles a un espacio vectorial de 384 dimensiones L2-normalizado para busqueda semantica, recuperacion de informacion y puntuacion de similitud.

El ajuste se realizo con aprendizaje contrastivo mediante Multiple Negatives Ranking Loss (MNRL) sobre 20.000 pares de entailment muestreados del split de entrenamiento del dataset all-nli (composicion de SNLI y MultiNLI). El modelo base aporta 22,7 millones de parametros y una longitud maxima de secuencia de 128 tokens, por lo que esta pensado para textos cortos y descriptivos en ingles.

Su relevancia es acotada pero clara: es un ejemplo completo y honesto de evaluacion de fine-tuning contrastivo, con auditoria de fuga de datos, comprobacion de regresion y resultados declarados tanto en recuperacion (AllNLI test) como en similitud semantica (STS-B test). No pretende competir con modelos de embeddings de mayor tamano, sino servir como referencia reproducible y ligera para prototipos de recuperacion semantica en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (MiniLM) → pooling → normalizacion L2 |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (max sequence length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos del modelo) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer MiniLM de 6 capas con tamano oculto de 384, seguido de mean pooling sobre las representaciones de tokens y de un modulo de normalizacion L2. El resultado es un embedding de 384 dimensiones que, al estar normalizado, permite usar producto escalar y similitud coseno de forma equivalente para el ranking.

El entrenamiento parte de sentence-transformers/all-MiniLM-L6-v2 y aplica fine-tuning con Multiple Negatives Ranking Loss usando negativos en el lote (in-batch negatives). Los datos son 20.000 pares (anchor, positive) de entailment extraidos del subset pair de sentence-transformers/all-nli, compuesto por SNLI y MultiNLI; el split completo de train tiene 314.315 pares y se tomo una muestra aleatoria con semilla 42. No hubo generacion, aumento ni filtrado adicional de datos. La model card documenta el protocolo de evaluacion, una auditoria de fuga de datos, pruebas de significacion y una comprobacion de regresion en STS-B. El fine-tuning se realizo con sentence-transformers 6.3.0, transformers 5.24.1, torch 2.14.1+cu130, datasets 5.2.0 y Python 3.13.18.

## Capacidades

- Generacion de embeddings de frases en ingles de 384 dimensiones, L2-normalizados.
- Similitud semantica entre frases mediante similitud coseno o producto escalar.
- Recuperacion de informacion y busqueda semantica sobre textos cortos.
- Extraccion de caracteristicas (feature extraction) para pipelines de NLP.
- Clasificacion y agrupamiento indirectos a partir de los embeddings generados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica corta: indexar fragmentos de menos de 128 tokens y recuperar los mas similares a una consulta en ingles; el modelo es ligero (22,7 M de parametros) y adecuado para prototipos rapidos.
- Deduplicacion de registros y catalogos: comparar embeddings de titulos o descripciones para detectar entradas duplicadas o casi duplicadas en bases de datos en ingles.
- Clasificacion de tickets de soporte por similitud: asignar una consulta entrante a la categoria cuya frase representativa tenga mayor similitud coseno, sin entrenar un clasificador adicional.
- Filtrado de candidatos en pipelines de QA extractivo: usar el modelo como recuperador inicial (retriever) de pasajes cortos antes de un re-ranker o de un modelo generativo.
- Agrupamiento de resenas o comentarios: generar embeddings de resenas cortas y aplicar clustering para descubrir temas recurrentes.
- Sistemas de recomendacion basados en contenido: calcular similitud entre descripciones de productos o articulos para sugerir items relacionados.
- Prototipado educativo y docencia: servir como ejemplo reproducible de fine-tuning contrastivo con evaluacion documentada para cursos y talleres.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Recuperacion de informacion | AllNLI (pair) test | Cosine NDCG@10 | 0.8301 |
| Recuperacion de informacion | AllNLI (pair) test | Cosine MRR@10 | 0.8086 |
| Recuperacion de informacion | AllNLI (pair) test | Cosine Accuracy@1 | 0.7532 |
| Similitud semantica | STS Benchmark test | Spearman (cosine) | 0.8278 |

Segun la model card, el fine-tuning mejoro NDCG@10 en AllNLI test de 0.8241 a 0.8301 (+0.0060) y Spearman en STS-B test de 0.8203 a 0.8278 (+0.0075) respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo completo en fp32 ocupa aproximadamente 91 MB (22,7 M de parametros × 4 bytes) y en fp16 unos 45 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en A100, H100, RTX 4090, RTX 3090, RTX 3060 e incluso en GPUs de gama de entrada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM; tambien funciona en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI, etiqueta text-embeddings-inference), integracion en pipelines de transformers; soporta endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y una latencia de milisegundos por lote pequeno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Resultado declarado |
|---|---|---|---|---|---|
| StatsGary/all-MiniLM-L6-v2-allnli-mnrl | 22,7 M | 128 tokens | 384 | Apache-2.0 | NDCG@10 0.8301 (AllNLI test); Spearman 0.8278 (STS-B test) |
| sentence-transformers/all-MiniLM-L6-v2 (base) | 22,7 M | 256 tokens | 384 | Apache-2.0 | NDCG@10 0.8241 (AllNLI test); Spearman 0.8203 (STS-B test), segun la model card |
| Otros modelos de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base.

## Limitaciones y advertencias

- No usar con datos clinicos, de pacientes ni personales o sensibles; el modelo no fue entrenado ni evaluado con ese tipo de datos.
- Los textos de mas de 128 tokens se truncan, lo que degrada la representacion de documentos largos.
- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- No debe emplearse para decisiones de alto impacto (contratacion, credito, legal, medico) sin validacion especifica de dominio.
- Riesgo de sesgos heredados de SNLI y MultiNLI, incluidos sesgos de genero, cultura y estilo de las descripciones.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la similitud coseno puede producir falsos positivos en recuperacion.
- Los resultados son de una unica semilla y una muestra pequena (20.000 pares); el autor no reclama rendimiento state-of-the-art.
- La licencia Apache-2.0 cubre los pesos, pero los datos de entrenamiento tienen licencias propias (SNLI CC BY-SA 4.0; MultiNLI mayoritariamente OANC con partes CC BY-SA 3.0 / CC BY 3.0); revisar las tarjetas originales antes de redistribuir datos.
- Las metricas declaradas no estan verificadas de forma independiente (verified: false en el model-index).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/all-MiniLM-L6-v2-allnli-mnrl
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/all-nli
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de MiniLM (arXiv:1705.00652): https://arxiv.org/abs/1705.00652
