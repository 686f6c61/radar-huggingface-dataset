# zeromodels/all-MiniLM-L6-v2

## Resumen

zeromodels/all-MiniLM-L6-v2 es una conversion pura a Keras 3 del checkpoint sentence-transformers/all-MiniLM-L6-v2, publicada por el proyecto ZeroModels. No se trata de un modelo nuevo ni de un reentrenamiento: es una reimplementacion de los pesos originales en el formato nativo de ZeroModels (`model.weights.h5`, `zm_config.json`, `tokenizer.json`) para poder ejecutar sentence embeddings directamente sobre Keras 3, con backend Torch como referencia de paridad.

El modelo codifica texto en vectores densos de 384 dimensiones mediante un backbone BERT con pooling de media y normalizacion L2, y la funcion de similitud prevista es la similitud coseno. La longitud maxima de entrada es de 256 tokens. Su utilidad practica es la misma que la del original: busqueda semantica, deduplicacion, clustering y recuperacion de informacion en espanol y otros idiomas, pero con la ventaja de integrarse en un stack Keras sin depender de PyTorch o de la libreria sentence-transformers en tiempo de ejecucion.

La relevancia de esta ficha es acotada: el modelo base es un clasico consolidado y muy ligero, y esta variante aporta valor sobre todo a quien ya use ZeroModels o quiera un pipeline Keras homogeneo. La verificacion de paridad reportada por el autor es excelente (diferencia absoluta maxima de embeddings de 8,94e-08 y similitud coseno minima de 1,00000000), lo que indica que la conversion es fiel al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder), backbone `bert` |
| Parametros totales | no disponible (repo de 0,1 GB; el original MiniLM-L6 ronda los 22,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos en `model.weights.h5`; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible en la model card; el original esta entrenado principalmente en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras HDF5 (`model.weights.h5`), mas `zm_config.json` y `tokenizer.json` |
| Dimension del embedding | 384 |
| Pooling | media (mean) |
| Normalizacion | L2 (si) |
| Funcion de similitud | coseno |
| Proyeccion densa | ninguna |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT de tipo MiniLM con seis capas, tal como corresponde al checkpoint original all-MiniLM-L6-v2. El pipeline de inferencia aplica tokenizacion WordPiece, pasa la secuencia por el encoder y agrega los estados ocultos mediante pooling de media, seguido de normalizacion L2 para producir un vector de 384 dimensiones. No hay capa densa de proyeccion adicional. La similitud se calcula por producto escalar de vectores normalizados, equivalente a similitud coseno.

Esta publicacion no incluye entrenamiento propio: es una conversion de pesos. El autor fija la revision del checkpoint fuente (`1110a243fdf4706b3f48f1d95db1a4f5529b4d41`) y valida la paridad numerica frente a Sentence Transformers, con diferencia absoluta maxima de 8,94e-08 en embeddings y de 1,19e-07 en puntuaciones de similitud. La paridad se comprobo con backend Torch; no se reclama paridad completa con TensorFlow ni con JAX. El tokenizador incluido preserva la truncacion a 256 tokens del checkpoint original.

## Capacidades

- Generacion de embeddings de frases y parrafos de 384 dimensiones, normalizados L2.
- Calculo de similitud coseno entre textos, integrado en la API del modelo (`model.similarity`).
- Busqueda semantica y recuperacion densa sobre corpus de documentos.
- Deduplicacion y deteccion de parafrasis por umbral de similitud.
- Clustering y clasificacion no supervisada de textos a partir de sus vectores.
- Uso como encoder base para tareas posteriores (reranking, clasificacion con cabezas propias).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no declaradas en esta ficha; el modelo original esta orientado al ingles.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar fragmentos de hasta 256 tokens y recuperar por similitud coseno los pasajes mas cercanos a la consulta del usuario, sin depender de coincidencia lexica.
- Deduplicacion de tickets o incidencias: calcular embeddings de cada ticket y agrupar los que superen un umbral de similitud para fusionar duplicados antes de asignarlos a soporte.
- Clasificacion de correo y enrutamiento: usar los vectores como features de entrada a un clasificador ligero (regresion logistica, SVM) para dirigir mensajes al equipo adecuado.
- Deteccion de parafrasis y plagio: comparar pares de frases con similitud coseno y marcar como sospechosos los pares por encima de un umbral calibrado.
- Recomendacion de contenido: generar embeddings de articulos o productos y recomendar elementos cercanos al historial del usuario en el espacio vectorial.
- Filtrado previo en pipelines RAG: actuar como primera etapa de recuperacion barata antes de un reranker mas costoso, reduciendo el numero de candidatos que llegan al modelo grande.
- Agrupacion de resenas o encuestas: aplicar clustering sobre los embeddings para descubrir temas recurrentes sin etiquetas previas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de verificacion de la conversion frente al checkpoint original:

| Metrica de paridad | Valor |
|---|---|
| Diferencia absoluta maxima de embeddings | 8,9407e-08 |
| Similitud coseno minima entre embeddings | 1,00000000 |
| Diferencia absoluta maxima de puntuaciones de similitud | 1,19209e-07 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 0,1 GB en disco y el modelo original ronda los 22,7 M de parametros, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes y el cuello de botella sera el preprocesado, no el modelo.
- Cabe en GPU consumer: si, en practicamente todas las tarjetas modernas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: la via documentada es ZeroModels sobre Keras 3 con backend Torch (`KERAS_BACKEND=torch`); para el checkpoint original son habituales sentence-transformers, vLLM (soporte de embeddings), TGI y llama.cpp con variantes GGUF, aunque estas ultimas no se documentan para esta conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| zeromodels/all-MiniLM-L6-v2 | no disponible (~22,7 M en el original) | 256 tokens | 384 | Apache 2.0 | Conversion Keras 3; paridad verificada con el original |
| sentence-transformers/all-MiniLM-L6-v2 | ~22,7 M | 256 tokens | 384 | Apache 2.0 | Checkpoint original en PyTorch; ecosistema sentence-transformers |
| zeromodels/all-MiniLM-L12-v2 | no disponible | no disponible | 384 | Apache 2.0 | Misma familia, 12 capas; mas coste, calidad algo superior |
| zeromodels/all-mpnet-base-v2 | no disponible | no disponible | 768 | Apache 2.0 | Encoder MPNet, mayor dimension y coste |

## Limitaciones y advertencias

- Es un encoder, no un modelo generativo: no produce texto ni admite instrucciones.
- Ventana de 256 tokens: los documentos largos deben trocearse y agregarse despues, lo que puede perder contexto entre fragmentos.
- Idiomas: la model card no declara idiomas soportados; el original esta centrado en ingles, por lo que el rendimiento en espanol puede ser inferior al de modelos multilingues especificos.
- Paridad comprobada solo con backend Torch; con TensorFlow o JAX los resultados pueden diferir y no se garantiza equivalencia numerica.
- Usar el tokenizador del mismo repositorio: mezclar tokenizadores de otras variantes altera la truncacion y los embeddings.
- La opcion `normalize=True` en `model.encode` modifica la receta original y puede cambiar las puntuaciones de recuperacion; solo debe usarse si el checkpoint de destino no esta normalizado.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del checkpoint original y de las dependencias de Keras 3 y ZeroModels.
- Riesgo de falsos positivos en deduplicacion y parafrasis si el umbral de similitud no se calibra con datos propios.
- Proyecto con muy poca traccion (54 descargas, 0 likes): menor soporte comunitario y menor probabilidad de correcciones que el checkpoint original.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/zeromodels/all-MiniLM-L6-v2
- Checkpoint original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Revision fijada del original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Sentence Transformer en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
