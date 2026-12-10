# zeromodels/all-MiniLM-L12-v2

## Resumen

`zeromodels/all-MiniLM-L12-v2` es una conversion pura a Keras 3 del checkpoint `sentence-transformers/all-MiniLM-L12-v2`, publicada por el proyecto ZeroModels. No se trata de un modelo entrenado desde cero ni de un fine-tuning nuevo: es una reimplementacion de los pesos originales en el ecosistema Keras 3 para permitir la ejecucion de sentence embeddings sin depender del stack de PyTorch/Hugging Face Transformers. El modelo base es un transformer BERT de 12 capas y aproximadamente 33 millones de parametros, disenado para generar representaciones vectoriales de frases.

El modelo resuelve el problema de la similitud semantica y la recuperacion de informacion: convierte texto en vectores densos de 384 dimensiones, normalizados en L2, que pueden compararse mediante similitud coseno. Es relevante para desarrolladores que trabajan con Keras 3 (backend Torch, TensorFlow o JAX) y quieren integrar embeddings de frases en pipelines nativos de Keras sin salir del ecosistema, manteniendo paridad numerica con el checkpoint original.

La ventana de entrada maxima es de 128 tokens, el pooling es de tipo mean y no hay proyeccion densa adicional. El repositorio ocupa 0,1 GB e incluye `model.weights.h5`, `zm_config.json` y `tokenizer.json`. La licencia declarada es Apache 2.0, heredada del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (12 capas), encoder de frases con pooling mean y normalizacion L2 |
| Parametros totales | no disponible (el modelo base MiniLM-L12-v2 tiene aproximadamente 33 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible (pesos en Keras HDF5, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible en la model card (el modelo base esta orientado principalmente a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras HDF5 (`model.weights.h5`), `zm_config.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT de 12 capas con pooling de media sobre las representaciones de tokens y normalizacion L2 de la salida. La proyeccion densa es inexistente, por lo que la dimension de embedding es directamente 384. La funcion de scoring prevista es la similitud coseno. La conversion preserva la receta de embedding del checkpoint original y no introduce un nuevo entrenamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en esta ficha, ya que la model card remite a la del modelo original y no detalla esos datos. La innovacion tecnica destacable es la reimplementacion en Keras 3 con paridad numerica verificada frente a Sentence Transformers en la revision fijada `a50ef00143b4d5391434df20ae11632588ac25be`: diferencia absoluta maxima de embeddings de `1.15484e-07`, coseno minimo de `1.00000000` y diferencia absoluta maxima en scores de similitud de `2.38419e-07`. La paridad se comprobo en el backend Torch; no se reclama paridad completa en TensorFlow ni JAX.

## Capacidades

- Generacion de sentence embeddings de 384 dimensiones a partir de texto.
- Calculo de similitud semantica entre frases mediante similitud coseno.
- Pooling mean con normalizacion L2 integrada en el pipeline de codificacion.
- Tokenizador propio empaquetado en el mismo repositorio, con truncacion a 128 tokens.
- Ejecucion sobre Keras 3 con backend configurable (Torch verificado; TensorFlow y JAX no garantizados).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 128 tokens y recuperar los mas similares a una consulta mediante similitud coseno, aprovechando la normalizacion L2 para comparaciones directas con producto escalar.
- Deduplicacion de registros y FAQs: comparar pares de preguntas o descripciones y fijar un umbral de coseno para detectar duplicados en bases de datos de soporte.
- Clasificacion de tickets por similitud: asignar categorias comparando el embedding del ticket con embeddings de prototipos por categoria, sin necesidad de un clasificador adicional.
- Clustering de feedback de usuarios: agrupar opiniones o resenas por cercania en el espacio de 384 dimensiones para descubrir temas recurrentes.
- Reranking ligero en pipelines RAG: usar el modelo como etapa de reordenacion de candidatos recuperados por un retriever lexical, con coste computacional bajo gracias a sus 12 capas y contexto de 128 tokens.
- Integracion en aplicaciones Keras nativas: desplegar el encoder dentro de un modelo Keras 3 mas amplio (por ejemplo, una cabeza de clasificacion sobre los embeddings) sin introducir dependencias de PyTorch.
- Filtrado de contenido duplicado en foros o comentarios: comparar cada nuevo mensaje con los existentes y marcar alta similitud antes de publicar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de paridad numerica frente al checkpoint original (diferencia maxima de embeddings de `1.15484e-07`, coseno minimo de `1.00000000`, diferencia maxima de score de `2.38419e-07`), no resultados en tareas como MTEB, STS o retrieval.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el checkpoint ocupa 0,1 GB en disco y el modelo base tiene aproximadamente 33 M de parametros, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso CPU son adecuadas para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el paquete `zeromodels` sobre Keras 3 (backend Torch verificado); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeromodels/all-MiniLM-L12-v2 | no disponible (base ~33 M) | 128 tokens | 384 | Apache 2.0 | Hugging Face (Keras 3) |
| sentence-transformers/all-MiniLM-L12-v2 | ~33 M | 128 tokens | 384 | Apache 2.0 | Hugging Face (PyTorch) |
| zeromodels/all-MiniLM-L6-v2 | no disponible (base ~22 M) | no disponible | no disponible | Apache 2.0 | Hugging Face (Keras 3) |
| zeromodels/all-mpnet-base-v2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (Keras 3) |

La comparativa se limita a variantes del mismo proyecto y al checkpoint original, ya que no se dispone de datos de rendimiento en benchmarks para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- Ventana de contexto muy corta (128 tokens): textos mas largos se truncan, lo que puede degradar la calidad del embedding en documentos extensos.
- Idiomas soportados no declarados: el modelo base esta orientado principalmente a ingles; el uso en castellano no esta validado en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo (no genera texto), pero si existe riesgo de similitudes espurias en dominios especializados.
- Sesgos: no se documentan sesgos especificos en la model card; al heredar el checkpoint original, puede reproducir sesgos presentes en los datos de entrenamiento de este.
- Paridad verificada solo en backend Torch: no se garantiza paridad numerica completa en TensorFlow ni JAX, lo que puede alterar scores de recuperacion.
- La normalizacion L2 esta integrada en la receta; pasar `normalize=True` en `encode` sobre un checkpoint ya normalizado cambia la receta original y puede alterar los scores de retrieval.
- Uso comercial permitido por la licencia Apache 2.0, sujeta a los terminos del checkpoint original.
- Para cargar los pesos originales sin la conversion Keras, la model card indica usar `ZMSentenceTransformer.from_weights("hf:sentence-transformers/all-MiniLM-L12-v2")`.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/zeromodels/all-MiniLM-L12-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2
- Revision original fijada: https://huggingface.co/sentence-transformers/all-MiniLM-L12-v2/tree/a50ef00143b4d5391434df20ae11632588ac25be
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
