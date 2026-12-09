# nimunb/mpnet-scifact

## Resumen

nimunb/mpnet-scifact es un modelo de embeddings de frases (sentence embeddings) obtenido por fine-tuning de sentence-transformers/all-mpnet-base-v2 sobre el conjunto de datos BeIR/scifact. Su proposito concreto es la recuperacion de resumenes cientificos (abstracts) que apoyan o refutan una afirmacion cientifica, es decir, la fase de retrieval dentro de un pipeline de verificacion de afirmaciones cientificas basado en RAG. Lo desarrolla el usuario nimunb como parte de un proyecto de verificacion de claims cientificos que combina recuperacion aumentada y ajuste fino.

El modelo parte de la arquitectura MPNet en su variante base (109.486.464 parametros, encoder transformer de 12 capas y 768 dimensiones de representacion), un modelo preentrenado con enmascaramiento permutado que combina las ventajas de BERT y RoBERTa. Sobre esa base se aplico un ajuste fino supervisado de similitud con 919 pares de entrenamiento extraidos de las afirmaciones de entrenamiento de SciFact, durante 3 epocas con learning rate 2e-05 y batch size 16.

Es relevante para desarrolladores que construyen sistemas de fact-checking cientifico o busqueda semantica sobre literatura biomedica, porque ofrece un encoder ligero (0,4 GB en safetensors) especializado en el dominio cientifico y desplegable en CPU o GPU de consumo. Ahora bien, el autor no publica metricas de evaluacion (nDCG@10 antes y despues del fine-tuning figuran como no medidas), por lo que su rendimiento real frente al modelo base no esta cuantificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MPNet (encoder transformer, 12 capas, hidden size 768) |
| Parametros totales | 109.486.464 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (MPNet base admite tipicamente hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar a traves de herramientas como bitsandbytes u ONNX, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension del embedding | no disponible en la model card (el modelo base all-mpnet-base-v2 produce 768 dimensiones) |
| Funcion de similitud | no disponible (habitualmente coseno en la familia sentence-transformers) |
| Dataset de ajuste fino | BeIR/scifact |
| Modelo base | sentence-transformers/all-mpnet-base-v2 |

## Arquitectura y entrenamiento

El modelo es un encoder MPNet (Masked and Permuted Pre-training for Language Understanding), la arquitectura que combina el enmascaramiento de tokens de BERT con la permutacion de posiciones de XLNet. Se parte de los pesos de sentence-transformers/all-mpnet-base-v2, ya ajustado para similitud semantica general, y se realiza un segundo ajuste fino supervisado sobre pares (afirmacion, abstract) del split de entrenamiento de SciFact. El objetivo de entrenamiento es la similitud coseno entre embeddings de frases, con pooling sobre la salida del encoder.

Los hiperparametros declarados son: 3 epocas, learning rate 2e-05, batch size 16, warmup ratio 0,1, semilla 42 y uso de todo el conjunto de entrenamiento (use_all_train: True). El conjunto consta de 919 pares de entrenamiento. El autor indica explicitamente que solo se usaron las afirmaciones de entrenamiento de SciFact y que las afirmaciones de test nunca se emplearon para entrenamiento ni para seleccion de modelo. No se documenta el numero total de tokens de entrenamiento, ni si hubo etapas de contraste o hard negatives, ni si se aplico alguna tecnica de destilacion o decodificacion especulativa (no aplicable a un encoder de recuperacion). Tampoco se especifica la composicion exacta del dataset mas alla de su procedencia (BeIR/scifact).

## Capacidades

- Generacion de embeddings de frases para recuperacion semantica densa (dense retrieval) en ingles.
- Busqueda de abstracts cientificos relevantes para una afirmacion dada, orientada a tareas de soporte o refutacion de claims.
- Calculo de similitud semantica entre pares de textos (claim, abstract) mediante producto escalar o coseno.
- Integracion en pipelines RAG como componente de retrieval previo a un modelo generativo.
- Indexacion vectorial: los embeddings pueden almacenarse en bases vectoriales (FAISS, Qdrant, Chroma, etc.) para busqueda por vecino mas cercano.
- Capacidades multilingues: no, el modelo esta entrenado y etiquetado solo para ingles.
- Tool calling / function calling: no aplica, es un encoder de recuperacion, no un modelo generativo.
- Razonamiento multi-paso o modo thinking: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Verificacion de afirmaciones cientificas: dado un claim en ingles, el modelo genera su embedding y recupera los abstracts de SciFact (o de un corpus biomedico indexado) mas proximos; esos abstracts se pasan despues a un LLM que decide si apoyan o refutan la afirmacion. Es su proposito declarado y el escenario para el que fue ajustado.
- Busqueda semantica sobre literatura biomedica: indexar un corpus de abstracts (PubMed, SciFact) con los embeddings del modelo y ofrecer busqueda por significado en lugar de por palabras clave, util para revisiones rapidas de evidencia.
- Construccion de un sistema RAG cientifico: usar el modelo como retriever en la primera etapa de un pipeline RAG, reduciendo el numero de documentos que llegan al generador y mejorando la fundamentacion de las respuestas.
- Asistente de revision bibliografica: un investigador introduce una hipotesis y el sistema devuelve los estudios mas relacionados, permitiendo priorizar lecturas; el modelo aporta un encoder ligero que se ejecuta en CPU sin infraestructura GPU.
- Filtrado y deduplicacion de corpus cientificos: calcular embeddings de abstracts para agrupar documentos similares, detectar duplicados o construir clusters tematicos antes de un analisis manual.
- Prototipado rapido en entornos con recursos limitados: al ocupar 0,4 GB en safetensors y ser un encoder de 109 millones de parametros, puede desplegarse en una instancia pequena o incluso en local para validar la viabilidad de un producto de fact-checking antes de invertir en modelos mayores.
- Evaluacion comparativa de retrievers: servir como linea base especializada en dominio cientifico frente a encoders generalistas en experimentos de ablacion sobre pipelines de verificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el nDCG@10 en el conjunto held-out no se midio ni antes ni despues del fine-tuning, y que el entrenamiento uso todas las afirmaciones de entrenamiento (use_all_train: True), por lo que no existe una particion de validacion interna documentada. No se deben asumir mejoras de rendimiento frente al modelo base sin una evaluacion propia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (109,5 M de parametros x 4 bytes), mas activaciones y buffers; en la practica, menos de 2 GB en total.
- VRAM estimada en fp16: alrededor de 0,22 GB para pesos; en int8, aproximadamente 0,11 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, T4, A10 o A100 funcionan sin problema, aunque el modelo esta sobredimensionado para estas GPU y el cuello de botella sera el batch y el tamano del indice vectorial, no el modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue en CPU: viable; un encoder de 109 M de parametros procesa lotes pequenos en tiempos de decenas de milisegundos por frase en CPU moderna, aunque no se dispone de cifras oficiales de latencia o throughput.
- Opciones de despliegue: sentence-transformers (carga directa desde Hugging Face), Hugging Face Inference Endpoints, Text Embeddings Inference (TEI) de Hugging Face, FastAPI con sentence-transformers, exportacion a ONNX Runtime, y uso como retriever en frameworks como LangChain o LlamaIndex.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nimunb/mpnet-scifact | 109,5 M | no disponible | Cientifico (SciFact) | no disponible | Hugging Face (32 descargas) |
| sentence-transformers/all-mpnet-base-v2 | 109,5 M | 384 tokens (segun model card del base) | General | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| sentence-transformers/msmarco-distilbert-base-v4 | ~66 M | 512 tokens (segun model card) | General / busqueda web | Apache 2.0 (segun model card) | Hugging Face |
| allenai/specter2_base | ~110 M | 512 tokens (segun model card) | Cientifico (citation recommendation) | Apache 2.0 (segun model card) | Hugging Face |

Nota: los datos de los modelos comparativos proceden de sus model cards publicas y no de la informacion proporcionada para este modelo; la comparacion de rendimiento no puede establecerse porque nimunb/mpnet-scifact no publica metricas. La licencia del modelo objeto de esta ficha figura como no disponible, lo que impide confirmar si hereda la Apache 2.0 del modelo base.

## Limitaciones y advertencias

- Ausencia total de metricas: el autor no mide nDCG@10 antes ni despues del fine-tuning, por lo que no hay evidencia cuantitativa de que el ajuste mejore al modelo base; en el peor caso podria degradarlo por sobreajuste a 919 pares.
- Entrenamiento sobre todo el split de entrenamiento sin validacion: use_all_train: True implica que no hubo conjunto de validacion para seleccionar el checkpoint, lo que impide saber si 3 epocas son las adecuadas.
- Solo ingles: el modelo esta etiquetado para en y no se ha entrenado para otros idiomas; su uso en castellano producira embeddings de baja calidad.
- Dominio muy restringido: ajustado exclusivamente sobre SciFact (afirmaciones y abstracts cientificos); su comportamiento fuera de ese dominio (noticias, documentacion tecnica, conversacion) no esta caracterizado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base (Apache 2.0) y contactar con el autor antes de un despliegue en produccion.
- Riesgo de alucinacion: no aplica directamente al ser un encoder, pero el pipeline RAG que lo use puede recuperar abstracts irrelevantes si el modelo no discrimina bien, lo que a su vez puede inducir respuestas incorrectas en el generador.
- Sesgos: no documentados; el corpus SciFact y el modelo base MPNet pueden arrastrar sesgos de la literatura cientifica y de los datos de preentrenamiento, sin que el autor los analice.
- Sin garantias de mantenimiento: 32 descargas y 0 likes indican un modelo de proyecto personal, sin versionado ni soporte; conviene fijar el commit exacto al integrarlo.
- Longitud de contexto no confirmada: aunque MPNet base suele aceptar 512 tokens, la model card no lo especifica y no debe asumirse para abstracts largos sin probarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nimunb/mpnet-scifact
- Modelo base: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Dataset BeIR/scifact: https://huggingface.co/datasets/BeIR/scifact
- Paper de MPNet (Masked and Permuted Pre-training): https://arxiv.org/abs/2004.09297
- Paper de Sentence-BERT: https://arxiv.org/abs/1908.10084
- Paper de BEIR: https://arxiv.org/abs/2104.08663
- Repositorio de sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Text Embeddings Inference (TEI): https://github.com/huggingface/text-embeddings-inference
