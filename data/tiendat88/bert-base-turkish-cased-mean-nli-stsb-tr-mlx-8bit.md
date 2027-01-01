# Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-8bit

## Resumen

`Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-8bit` es una conversion comunitaria a 8 bits en formato MLX del modelo de embeddings de frases `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr`, desarrollado originalmente por emrecan. El modelo resuelve tareas de similitud semantica y recuperacion de informacion en turco: transforma frases y documentos en vectores densos normalizados que se comparan por similitud coseno. La relevancia de esta version radica en que reduce el repositorio de 442 MB a 118 MB (casi 4x) manteniendo practicamente intacta la calidad de recuperacion, lo que permite ejecutar busqueda semantica en local sobre chips Apple (M1/M2/M3/M4) mediante la libreria `mlx-embeddings`.

La arquitectura subyacente es BERT base en variante cased (sensible a mayusculas) preentrenada en turco y afinada con datos NLI y STSB para producir embeddings de frase por mean pooling. El autor identifica un limite de 75 tokens en el modelo original, por lo que la herramienta esta pensada para frases cortas o pasajes breves mas que para documentos largos. No obstante, el autor de la conversion reporta metricas medidas con textos truncados a 512 tokens.

Es una pieza util hoy para desarrolladores que quieran montar un indice vectorial turco sin GPU dedicada y con huella de almacenamiento reducida. No es un modelo generativo, no soporta tool calling ni agentes, y no esta afiliado a los autores originales: es una conversion de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base cased (transformer encoder) con mean pooling para embeddings |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (truncado en la evaluacion); el autor original indica un limite practico de 75 tokens |
| Tipos de cuantizacion | 8 bits en MLX; existe tambien version 6 bits del mismo autor |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 (la misma que el modelo original) |
| Formato de pesos | MLX safetensors (libreria `mlx` / `mlx-embeddings`) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base cased orientado a turco, afinado con datasets de inferencia de lenguaje natural (NLI) y STSB para producir representaciones de frase. La extraccion del vector se realiza con mean pooling sobre la ultima capa oculta, enmascarando los tokens de padding, y posterior normalizacion L2 para que la similitud coseno sea directly interpretable. Esta es la misma receta que la familia `bert-base-*` usada en sentence transformers.

La conversion a MLX 8 bits es obra de Tiendat88, no de los autores originales. El proceso cuantiza los pesos del checkpoint original a 8 bits para ejecucion en Apple silicon con `mlx-embeddings`, segun la model card del autor. La similitud coseno media con ese vector respecto al modelo original es 0.9999, y las metricas de recuperacion en turco se mantienen dentro del margen de ruido de evaluacion. No se publican en la informacion disponible detalles sobre los datos de entrenamiento concretos, numero de tokens, composicion del dataset ni si hubo tecnicas de RLHF/DPO; el autor invita a consultarlos en la ficha del modelo original.

## Capacidades

- Generacion de embeddings de frases y pasajes cortos en turco mediante mean pooling y normalizacion L2.
- Similitud semantica entre frases mediante producto punto o coseno.
- Recuperacion de informacion y busqueda semantica sobre un corpus turco.
- Agrupacion y deduplicacion semantica de frases.
- Deteccion de parafrasis y preguntas frecuentes por defecto.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No es un modelo multimodal ni tiene modo de pensamiento (thinking mode).
- Monolingue en turco: no se ha evaluado su rendimiento en otros idiomas.

## Casos de uso

- Busqueda semantica en corpus turcos en local sobre Mac: el modelo transforma consultas y documentos en vectores de menos de 512 tokens y se compara por coseno; al ser una conversion MLX 8 bits cabe en memoria unificada de Apple silicon sin GPU dedicada.
- Sistema de preguntas frecuentes y atencion al cliente automatizada: se indexan las respuestas oficiales y se recupera la mas cercana a la consulta del usuario, funcionando bien con frases cortas (terreno en el que el modelo rinde mejor segun la model card).
- Deduplicacion y agrupacion de registros en turco: embeddings de frases cortas permiten clusterizar tickets, incidencias o titulares repetidos y reducir ruido en una base de datos.
- Motor de recomendacion de articulos similares: se embebe cada titulo y resumen y se sirve como knn sobre un indice vectorial como FAISS o hnswlib.
- Filtrado previo en pipelines RAG con documentos turcos: aunque la ventana util sea corta, se puede usar como recuperador ligero de primer nivel sobre fragmentos rehechos en trozos de 75-100 tokens.
- Evaluacion de parafrasis en sistemas de moderacion o verificacion de titulares: los vectores permiten medir la distancia entre un texto candidato y un texto de referencia con umbrales calibrables.
- Prototipos de chatbots turcos que usan recuperacion semantica antes de un LLM generativo, ahorrando coste al resolver la fase de recuperacion en local.

## Benchmarks y rendimiento

Resultados reportados por el autor de la conversion, medidos en turco con textos truncados a 512 tokens:

| Modelo | Tamano | XQuAD tr nDCG@10 | TurHistQuad nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (`emrecan/...`) | 442 MB | 84.4 | 37.4 | - |
| MLX 8-bit | 118 MB | 84.4 | 37.3 | 0.9999 |
| MLX 6-bit | 90 MB | 84.6 | 37.7 | 0.9979 |

Notas de evaluacion: XQuAD tr tiene 600 consultas sobre 240 documentos; TurHistQuad, 400 consultas sobre 1.213 documentos. Solo se mido rendimiento en turco. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- Memoria: el repositorio ocupa 0,1 GB (118 MB), por lo que el checkpoint completo cabe con holgura en cualquier Mac con chip Apple de gama base.
- GPU recomendadas: Apple silicon (serie M1 en adelante) mediante MLX. No esta pensado para GPUs NVIDIA/AMD ni para servidores tipo A100/H100, que no son el objetivo de esta conversion.
- Cabe en consumer: si, en cualquier ordenador con chip Apple (MacBook Air M1 o superior); tambien en Apple Silicon con 8 GB de memoria unificada.
- Despliegue: `mlx-embeddings` con `load(repo)` y tokenizer de `transformers`; el autor muestra un ejemplo explicito de extraccion con padding y mean pooling. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI con este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `emrecan/bert-base-turkish-cased-mean-nli-stsb-tr` (original) | 442 MB | 75 tokens (limite practico del autor); evaluacion a 512 | turco | apache-2.0 | Hugging Face |
| `Tiendat88/...-mlx-8bit` (este) | 118 MB | 512 tokens de evaluacion, 75 en uso tipico | turco | apache-2.0 | Hugging Face, MLX |
| `Tiendat88/...-mlx-6bit` (mismo autor) | 90 MB | idem | turco | apache-2.0 | Hugging Face, MLX |

En la misma categoria de embeddings turcos podrian considerarse otros modelos multilingues tipo `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` o `intfloat/multilingual-e5-small`, pero no se han publicado datos comparativos en la informacion disponible, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Limite practico de 75 tokens en el modelo original segun la propia model card: no es adecuado para recuperar sobre pasajes o documentos largos sin troceado previo.
- Ventana evaluada de 512 tokens; cualquier texto por encima de esta longitud se trunca y pierde informacion.
- Solo se ha evaluado y declarado soporte para turco; no hay datos de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si hay riesgo de falsos positivos en similitud cuando los umbrales no estan calibrados.
- Sesgos conocidos: no disponibles en la informacion proporcionada; provienen del corpus usado en el modelo original.
- La licencia es apache-2.0 y permite uso comercial, pero la conversion es de terceros y no esta afiliada a los autores originales; para garantia de procedencia conviene consultar la ficha del modelo base.
- Dependencia de `mlx-embeddings` y, por tanto, del ecosistema Apple; no se ofrece ruta de despliegue documentada para NVIDIA, AMD ni CPU.
- La cuantizacion a 8 bits introduce una diferencia de coseno de 0.0001 respecto al original (0.9999): es negligible para busqueda, pero conviene reindexar si se migra entre el original y las versiones cuantizadas.
- El recuento de parametros no esta verificado; no debe usarse el tamano del repo para inferir numero de parametros ni VRAM en otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-8bit
- Modelo original: https://huggingface.co/emrecan/bert-base-turkish-cased-mean-nli-stsb-tr
- Version 6 bits del mismo autor: https://huggingface.co/Tiendat88/bert-base-turkish-cased-mean-nli-stsb-tr-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Libreria MLX: no disponible
