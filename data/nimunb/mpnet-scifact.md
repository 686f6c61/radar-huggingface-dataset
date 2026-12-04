# nimunb/mpnet-scifact

## Resumen

nimunb/mpnet-scifact es un modelo de embeddings de frases (sentence embeddings) obtenido mediante fine-tuning de sentence-transformers/all-mpnet-base-v2 sobre el conjunto de datos BeIR/scifact. Su proposito es la recuperacion de resumenes cientificos (abstracts) que apoyan o refutan una afirmacion cientifica, una tarea de verificacion de hechos en el dominio biomedico y cientifico. El modelo deriva de MPNet, una arquitectura transformer encoder con 109.486.464 parametros, y hereda la ventana de contexto de 512 tokens propia de la familia MPNet, aunque este dato no se explicita en la model card.

El autor lo publica como un ajuste ligero: 3 epocas, learning rate de 2e-05, batch size de 16, warmup ratio de 0,1 y semilla 42, entrenado con todos los pares de entrenamiento disponibles (919 pares). No se reportan metricas de evaluacion en la model card, ni antes ni despues del ajuste, por lo que no es posible cuantificar la mejora obtenida.

Es relevante ahora por su caracter de experimento reproducible y de bajo coste sobre un benchmark consolidado como SciFact, util para quienes trabajan en recuperacion densa y verificacion de afirmaciones cientificas. No obstante, la ausencia de resultados, de pipeline declarado y de licencia explicita limita su uso directo en produccion sin una evaluacion previa por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MPNet (transformer encoder) |
| Parametros totales | 109.486.464 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de MPNet, tipicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | sentence-transformers/all-mpnet-base-v2 |
| Dataset de ajuste | BeIR/scifact |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder MPNet afinado para producir embeddings de frases comparables mediante similitud coseno o producto escalar. MPNet combina elementos de MLM (masked language modeling) y PLM (permuted language modeling) para capturar dependencias entre tokens, y en esta variante se parte de all-mpnet-base-v2, un modelo de sentence-transformers ya entrenado para similitud semantica general. El ajuste se realiza sobre pares (afirmacion, resumen) del split de entrenamiento de SciFact.

Los hiperparametros documentados son 3 epocas, learning rate 2e-05, batch size 16, warmup ratio 0,1 y semilla 42, con uso de todos los datos de entrenamiento (use_all_train: True), lo que suma 919 pares. El autor indica que entreno solo con las afirmaciones de entrenamiento de SciFact y que las afirmaciones de test nunca se usaron para entrenamiento ni para seleccion de modelo. No se documenta la funcion de perdida empleada, el tipo de negativos (in-batch, hard negatives) ni si hubo etapas de destilacion o re-ranking. Tampoco se reportan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal, que no aplican a un modelo de embeddings.

## Capacidades

- Generacion de embeddings de frases en ingles para recuperacion densa y similitud semantica.
- Recuperacion de resumenes cientificos relevantes para una afirmacion dada (claim retrieval) en el dominio de SciFact.
- Soporte de busqueda semantica sobre corpus cientificos pequenos o medianos.
- Alineacion con el formato de sentence-transformers, lo que permite su uso con la libreria del mismo nombre y con indices vectoriales (FAISS, etc.).
- Capacidad multilingue: limitada al ingles segun la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings, no generativo).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Verificacion de afirmaciones cientificas: dado un claim, recuperar los abstracts de SciFact que lo apoyan o refutan mediante similitud de embeddings, como primer paso de un pipeline de fact-checking.
- Busqueda semantica en literatura biomedica: indexar un corpus de resumenes y consultar por similitud para localizar evidencia relevante sobre una hipotesis.
- Re-ranking en pipelines de recuperacion: usar el modelo como segunda etapa tras un retriever lexical (BM25) para reordenar candidatos por relevancia semantica.
- Construccion de bases de conocimiento cientifico: agrupar abstracts por similitud para deduplicar o clusterizar tematicamente.
- Asistencia a revisiones sistematicas: ayudar a localizar estudios potencialmente relevantes para una pregunta de investigacion formulada como afirmacion.
- Prototipado de sistemas RAG en dominio cientifico: emplear el modelo como encoder del lado de documentos y consultas en un sistema de recuperacion aumentada.
- Evaluacion comparativa de tecnicas de fine-tuning: servir como referencia reproducible de un ajuste ligero sobre SciFact para experimentos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el nDCG@10 en el conjunto held-out no se midio ni antes ni despues del ajuste, y que el modelo se entreno con todas las afirmaciones de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos (109,5 M de parametros), mas activaciones y overhead del runtime; en la practica, menos de 2 GB para lotes pequenos.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos, con huella total por debajo de 1 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es lo bastante pequeno para ejecutarse en CPU con latencia aceptable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers (recomendado por compatibilidad con el formato), Hugging Face Transformers, FAISS para indexacion, y servidores de embeddings como TEI (Text Embeddings Inference). No se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y moderado en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nimunb/mpnet-scifact | 109,5 M | no disponible (MPNet, ~512) | no disponible | Hugging Face | Ajuste ligero sobre SciFact, sin metricas publicadas |
| sentence-transformers/all-mpnet-base-v2 | 109,5 M | ~512 | Apache 2.0 (segun el modelo base original) | Hugging Face | Modelo base general, sin ajuste especifico a SciFact |
| sentence-transformers/msmarco-distilbert-base-v4 | ~66 M | ~512 | Apache 2.0 | Hugging Face | Alternativa de recuperacion densa entrenada en MS MARCO, con metricas publicadas |
| BAAI/bge-base-en-v1.5 | ~109 M | 512 | MIT | Hugging Face | Encoder de recuperacion general con buen rendimiento en MTEB |

La comparativa se basa en caracteristicas publicas de los modelos alternativos; no se dispone de resultados de nimunb/mpnet-scifact para comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Ausencia total de metricas: no se reporta nDCG@10 ni ninguna otra medida, por lo que no se puede verificar que el ajuste mejore al modelo base.
- Entrenamiento con todos los datos de entrenamiento sin validacion: el autor declara que uso todas las afirmaciones de entrenamiento, lo que impide una seleccion de modelo basada en validacion y aumenta el riesgo de sobreajuste.
- Dominio restringido: ajustado exclusivamente a SciFact y en ingles; su comportamiento fuera del dominio cientifico o en otros idiomas no esta documentado.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de usarlo en produccion.
- Riesgo de sesgo y alucinacion: como modelo de embeddings no genera texto, pero puede recuperar evidencia irrelevante o sesgada si el corpus de indexacion lo esta; no hay evaluacion de sesgos.
- Sin pipeline declarado en Hugging Face: la ausencia de pipeline dificulta el uso directo con AutoModel; se recomienda cargarlo via sentence-transformers.
- Modelo de 0 descargas y 0 likes: sin validacion por parte de la comunidad, lo que refuerza la necesidad de evaluarlo antes de adoptarlo.
- Contexto limitado a ~512 tokens: los abstracts mas largos o documentos completos pueden truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nimunb/mpnet-scifact
- Modelo base: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Dataset BeIR/scifact: https://huggingface.co/datasets/BeIR/scifact
- Paper de MPNet: https://arxiv.org/abs/2004.09297
- Paper de SciFact: https://arxiv.org/abs/2004.14974
- Repositorio BEIR: https://github.com/BeIR-cellar/beir
- Libreria sentence-transformers: https://www.sbert.net/
