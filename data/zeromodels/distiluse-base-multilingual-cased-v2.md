# zeromodels/distiluse-base-multilingual-cased-v2

## Resumen

`zeromodels/distiluse-base-multilingual-cased-v2` es una conversion a Keras 3 puro del checkpoint `sentence-transformers/distiluse-base-multilingual-cased-v2`, publicada por el proyecto ZeroModels (IMvision12). No se trata de un modelo nuevo ni de un reentrenamiento: es una reimplementacion de los pesos originales en el ecosistema Keras 3, pensada para poder ejecutar sentence embeddings sin depender de PyTorch ni de la libreria `sentence-transformers`. El modelo codifica texto en vectores densos de 512 dimensiones mediante un backbone DistilBERT con pooling de media y una proyeccion densa con activacion tanh.

El modelo resuelve el problema de generar embeddings de frases para tareas de similitud semantica, recuperacion de informacion y clustering de textos, con soporte multilingue heredado del checkpoint original de Sentence Transformers. Su relevancia actual es de infraestructura: permite integrar embeddings en stacks basados en Keras 3 (con backend Torch, TensorFlow o JAX) manteniendo una paridad numerica muy alta con el original, verificado con una diferencia absoluta maxima de embedding de 0,000112148 y un coseno minimo de 0,99999982.

La ventana de entrada esta limitada a 128 tokens, lo que lo situa en la gama de modelos de embeddings ligeros y rapidos, adecuados para indexacion masiva y busqueda semantica de frases o parrafos cortos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilado de BERT) con pooling de media y proyeccion densa 512-d (tanh) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrada) |
| Tipos de cuantizacion | no disponible (pesos en `model.weights.h5`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | multilingue (heredado del checkpoint original); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras HDF5 (`model.weights.h5`), `zm_config.json`, `tokenizer.json` |
| Dimension del embedding | 512 |
| Normalizacion L2 | no (el checkpoint original no normaliza) |
| Funcion de scoring | similitud coseno |
| Libreria | `zeromodels` (Keras 3) |
| Tamano del repo | 0,5 GB |
| Revision del checkpoint fuente | `bfe45d0732ca50787611c0fe107ba278c7f3f889` |

## Arquitectura y entrenamiento

La arquitectura es un encoder DistilBERT, es decir, un transformer de 6 capas destilado de BERT mediante knowledge distillation, sobre el que se aplica pooling de media de los estados ocultos y una capa densa de proyeccion a 512 dimensiones con activacion tanh. El modelo original de Sentence Transformers se entreno con objetivos de similitud semantica (tipicamente pares de frases y tripletas con perdida contrastiva o cosine embedding loss), pero esta ficha no dispone de los detalles exactos del dataset, numero de tokens ni composicion de los pares de entrenamiento.

La contribucion de esta version concreta no es el entrenamiento, sino la conversion. El autor verifico la paridad numerica frente a Sentence Transformers en la revision fijada del checkpoint fuente, con una diferencia absoluta maxima de embedding de 0,000112148, un coseno minimo de 0,99999982 y una diferencia absoluta maxima en la puntuacion de similitud de 5,72074e-05. La paridad se comprobo sobre el backend Torch de Keras; no se reclama paridad completa en TensorFlow ni JAX. El tokenizador incluido en el repo preserva la truncacion a 128 tokens del modelo original.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos en un espacio vectorial de 512 dimensiones.
- Calculo de similitud semantica mediante coseno, con funcion `model.similarity()` incluida.
- Codificacion multilingue heredada del checkpoint original de Sentence Transformers.
- Soporte de normalizacion opcional (`normalize=True` en `encode`) para obtener vectores de longitud unitaria, aunque altera la receta original.
- Ejecucion sobre Keras 3 con backend Torch (verificado), y potencialmente TensorFlow o JAX (sin paridad garantizada).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni vision: es exclusivamente un modelo de embeddings.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de menos de 128 tokens y recuperar por similitud coseno; el modelo es ligero y permite generar embeddings a gran escala en CPU o GPU modesta.
- Deduplicacion de tickets de soporte: comparar la similitud entre la descripcion de incidencias nuevas y las ya resueltas para sugerir respuestas previas, aprovechando el soporte multilingue para entornos con clientes en varios idiomas.
- Clustering de resenas o feedback de usuarios: agrupar opiniones por tematica calculando embeddings y aplicando KMeans o HDBSCAN sobre los vectores de 512 dimensiones.
- Deteccion de parafrasis y plagio a nivel de frase: usar la puntuacion de similitud coseno con un umbral calibrado para marcar pares sospechosos en corpus editoriales o academicos.
- Enrutamiento de intenciones en un chatbot: clasificar la consulta del usuario comparando su embedding con el de un conjunto de intenciones predefinidas, con latencia muy baja por la ventana de 128 tokens.
- Integracion en pipelines Keras 3 nativos: incorporar el encoder como capa de embeddings dentro de un modelo mayor entrenado en Keras, evitando la dependencia de PyTorch en el stack de produccion.
- Filtrado previo en sistemas RAG: como primera etapa de recuperacion rapida sobre chunks cortos, antes de un reranker mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de paridad con el checkpoint original (diferencia absoluta maxima de embedding de 0,000112148, coseno minimo de 0,99999982, diferencia maxima de similitud de 5,72074e-05), no resultados en tareas estandar como MTEB, STS o retrieval.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repo ocupa 0,5 GB en pesos HDF5, por lo que cabe holgadamente en GPUs con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para lotes pequenos; A100/H100 solo justificables para throughput masivo por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, y en CPU con rendimiento aceptable para indexacion por lotes.
- Opciones de despliegue: Keras 3 con backend Torch (verificado), TensorFlow o JAX (sin paridad garantizada); no hay variantes GGUF, ONNX ni soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Normalizacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| zeromodels/distiluse-base-multilingual-cased-v2 | no disponible (DistilBERT base) | 128 tokens | 512 | no | Apache 2.0 | Keras H5 |
| sentence-transformers/distiluse-base-multilingual-cased-v2 | no disponible (DistilBERT base) | 128 tokens | 512 | no | Apache 2.0 | PyTorch/safetensors |
| zeromodels/paraphrase-multilingual-MiniLM-L12-v2 | no disponible (BERT base) | no disponible | no disponible | si (mean) | Apache 2.0 | Keras H5 |
| zeromodels/paraphrase-multilingual-mpnet-base-v2 | no disponible (XLM-R) | no disponible | no disponible | no (mean) | Apache 2.0 | Keras H5 |

La diferencia principal frente al checkpoint original es el formato y el runtime (Keras 3 frente a PyTorch), con paridad numerica verificada. Frente a las variantes MiniLM y MPNet del mismo proyecto, este modelo usa un backbone DistilBERT mas ligero pero con ventana de 128 tokens, mientras que las alternativas multilingues basadas en XLM-R o BERT suelen ofrecer mejor calidad a costa de mayor tamano.

## Limitaciones y advertencias

- Ventana de 128 tokens: textos mas largos se truncan, lo que degrada la representacion de documentos extensos.
- Embeddings no normalizados por defecto: usar distancia euclidea o producto escalar sin normalizar puede dar resultados distintos a los esperados; la funcion prevista es similitud coseno.
- Paridad numerica verificada solo en backend Torch; en TensorFlow o JAX puede haber divergencias no documentadas.
- No es un modelo generativo: no produce texto, no razona, no ejecuta codigo ni soporta tool calling.
- Riesgo de sesgos heredado del checkpoint original de Sentence Transformers, no auditado en esta conversion.
- La lista concreta de idiomas soportados no esta disponible; el caracter multilingue se hereda del modelo base sin verificacion independiente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del checkpoint original por si el autor upstream anade restricciones adicionales.
- El proyecto ZeroModels es reciente y con pocas descargas (114) y ningun like; la madurez y el mantenimiento a largo plazo no estan garantizados.
- No hay variantes cuantizadas ni formatos de despliegue estandar (GGUF, ONNX), lo que limita su integracion en stacks de inferencia convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeromodels/distiluse-base-multilingual-cased-v2
- Checkpoint original: https://huggingface.co/sentence-transformers/distiluse-base-multilingual-cased-v2
- Revision fijada del checkpoint original: https://huggingface.co/sentence-transformers/distiluse-base-multilingual-cased-v2/tree/bfe45d0732ca50787611c0fe107ba278c7f3f889
- Repositorio ZeroModels en GitHub: https://github.com/IMvision12/ZeroModels
- Documentacion de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
