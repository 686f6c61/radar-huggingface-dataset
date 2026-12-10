# zeromodels/all-mpnet-base-v2

## Resumen

zeromodels/all-mpnet-base-v2 es una conversion pura a Keras 3 del checkpoint sentence-transformers/all-mpnet-base-v2, publicada por el proyecto ZeroModels (IMvision12). No se trata de un modelo nuevo ni de un reentrenamiento: es una reimplementacion de los pesos originales en el ecosistema Keras 3, pensada para ejecutar sentence embeddings sin depender de PyTorch ni de la libreria sentence-transformers. El modelo codifica texto en vectores densos de 768 dimensiones mediante un backbone MPNet.

La relevancia de esta ficha es practica: permite a equipos que ya trabajan con Keras 3 (con backend Torch, TensorFlow o JAX) integrar un encoder de frases ampliamente utilizado en tareas de similitud semantica, busqueda y clustering sin cambiar de stack. La conversion preserva la receta de embedding del original (pooling mean, normalizacion L2 y similitud coseno) y fue verificada numericamente contra el checkpoint fuente con una diferencia absoluta maxima de 7,82e-08 en los embeddings.

El modelo tiene una longitud maxima de entrada de 384 tokens, un tamano de repositorio de 0,4 GB y licencia Apache 2.0. Su uso previsto es la generacion de embeddings para similitud semantica, no la generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MPNet (transformer encoder) |
| Parametros totales | no disponible (repo de 0,4 GB; el checkpoint original MPNet base ronda los 110 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en Keras HDF5; no se documentan variantes GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el checkpoint original esta orientado a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | model.weights.h5 (Keras), zm_config.json, tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura es un encoder MPNet, la variante de preentrenamiento enmascarado que combina ideas de MLM y PLM (permuted language modeling). Sobre el encoder se aplica pooling de tipo mean sobre las representaciones de tokens, sin proyeccion densa adicional, y se normalizan los vectores resultantes a norma L2. La funcion de scoring prevista es la similitud coseno. La dimension de embedding es 768 y la longitud maxima de entrada es 384 tokens.

Esta publicacion no incluye entrenamiento propio: es una conversion de pesos del checkpoint sentence-transformers/all-mpnet-base-v2, fijado a la revision e8c3b32edf5434bc2275fc9bab85f82640a19130. Por tanto, los datos de entrenamiento, el numero de tokens y el proceso de ajuste (si lo hubo) son los del modelo original, no documentados en la informacion disponible. La innovacion tecnica de esta variante es la portabilidad: reimplementacion en Keras 3 con verificacion de paridad numerica frente a Sentence Transformers (diferencia absoluta maxima de embeddings 7,82e-08, similitud coseno minima 1,0 y diferencia absoluta maxima en scores de similitud 1,79e-07).

## Capacidades

- Generacion de embeddings de frases y parrafos de 768 dimensiones.
- Similitud semantica entre textos mediante similitud coseno.
- Busqueda semantica y recuperacion de informacion (retrieval) sobre corpus indexados.
- Clustering y deduplicacion de textos por cercania vectorial.
- Clasificacion de textos mediante embeddings como features de entrada.
- Ejecucion en Keras 3 con backend Torch (paridad verificada); no se declara paridad completa con TensorFlow ni JAX.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar fragmentos de manuales y recuperar los mas cercanos a una consulta convirtiendo ambos a vectores de 768 dimensiones y ordenando por similitud coseno.
- Deduplicacion de registros: agrupar tickets, articulos o entradas de CRM con embeddings y detectar pares con similitud por encima de un umbral, reduciendo duplicados en bases de datos.
- Clasificacion de correo y tickets: usar los embeddings como entrada de un clasificador ligero (regresion logistica o MLP) para enrutar solicitudes por categoria.
- Recomendacion de contenido: calcular similitud entre descripciones de productos o articulos para sugerir elementos relacionados en un catalogo.
- Deteccion de parafrasis y control de calidad de traducciones: comparar pares de frases y marcar aquellas con alta similitud semantica para revision humana.
- Pipeline de RAG en stack Keras: generar embeddings de chunks de conocimiento dentro de una aplicacion ya construida sobre Keras 3, evitando introducir PyTorch o sentence-transformers como dependencia adicional.
- Moderacion y agrupacion de feedback: agrupar comentarios de usuarios por tematica para priorizar incidencias recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la verificacion de paridad numerica frente al checkpoint original: diferencia absoluta maxima de embeddings de 7,82311e-08, similitud coseno minima de 1,00000000 y diferencia absoluta maxima en scores de similitud de 1,78814e-07.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio ocupa 0,4 GB y el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o mas, e incluso puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100); el cuello de botella sera el throughput de encoding, no la memoria.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: Keras 3 con backend Torch mediante la libreria ZeroModels (ZMSentenceTransformer y ZMSentenceTransformerTokenizer); para el checkpoint original, sentence-transformers, vLLM, TGI, llama.cpp u Ollama segun el formato convertido.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeromodels/all-mpnet-base-v2 | no disponible (repo 0,4 GB) | 384 tokens | 768 | Apache 2.0 | Hugging Face (Keras 3) |
| sentence-transformers/all-mpnet-base-v2 | no disponible | 384 tokens | 768 | Apache 2.0 | Hugging Face (PyTorch) |
| zeromodels/all-MiniLM-L6-v2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (Keras 3) |
| zeromodels/multi-qa-mpnet-base-dot-v1 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (Keras 3) |

La comparativa se limita a variantes del mismo ecosistema ZeroModels y al checkpoint original. No se dispone de datos de rendimiento (MTEB u otros) en la informacion proporcionada para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es una conversion de pesos, no un modelo reentrenado: hereda sesgos y limitaciones del checkpoint original, no documentados en la informacion disponible.
- Ventana de contexto corta (384 tokens): textos mas largos se truncan, lo que puede degradar la calidad del embedding en documentos extensos.
- No se declara lista de idiomas; el checkpoint original esta orientado principalmente al ingles, por lo que el rendimiento en castellano no esta garantizado.
- La paridad numerica solo se verifico con backend Torch; no se reclama paridad completa con TensorFlow ni JAX.
- El tokenizador debe cargarse del mismo repositorio que el modelo para respetar la truncacion a 384 tokens.
- La normalizacion L2 ya forma parte de la receta; aplicar normalize=True de nuevo altera la receta original y puede cambiar los scores de retrieval.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint original y citar la atribucion correspondiente.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero los embeddings pueden producir falsos positivos en similitud con textos cortos o ambiguos.

## Enlaces

- Hugging Face: https://huggingface.co/zeromodels/all-mpnet-base-v2
- Checkpoint original: https://huggingface.co/sentence-transformers/all-mpnet-base-v2
- Revision original fijada: https://huggingface.co/sentence-transformers/all-mpnet-base-v2/tree/e8c3b32edf5434bc2275fc9bab85f82640a19130
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion ZeroModels (Sentence Transformers): https://imvision12.github.io/ZeroModels/sentence_transformer/
- Variante multi-qa-mpnet-base-dot-v1: https://huggingface.co/zeromodels/multi-qa-mpnet-base-dot-v1
- Variante all-MiniLM-L6-v2: https://huggingface.co/zeromodels/all-MiniLM-L6-v2
