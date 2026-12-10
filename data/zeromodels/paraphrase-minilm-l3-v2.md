# zeromodels/paraphrase-MiniLM-L3-v2

## Resumen

zeromodels/paraphrase-MiniLM-L3-v2 es una conversion a Keras 3 puro del checkpoint sentence-transformers/paraphrase-MiniLM-L3-v2, publicada por el proyecto ZeroModels. No se trata de un modelo entrenado desde cero ni de un fine-tuning nuevo: es una reimplementacion de los pesos originales en el ecosistema Keras 3, con el objetivo de permitir la ejecucion de sentence embeddings sin depender de PyTorch ni de la libreria sentence-transformers. El modelo codifica texto en vectores densos de 384 dimensiones mediante un backbone BERT y pooling de media.

El modelo resuelve el problema de la similitud semantica entre frases y la generacion de embeddings para recuperacion de informacion, con una receta de inferencia identica a la del original: pooling de media, embeddings sin normalizar L2 y puntuacion por similitud coseno. Su tamano reducido (arquitectura MiniLM con 3 capas) y su ventana de 128 tokens lo situan en el segmento de embeddings ligeros para busqueda semantica y deduplicacion a escala.

La relevancia actual de esta ficha es acotada: se trata de un artefacto de conversion con 11 descargas y 0 likes, cuyo interes principal es la portabilidad a Keras 3 con backend Torch, no una mejora de capacidades respecto al modelo original. La verificacion de paridad reportada por el autor (diferencia absoluta maxima de embeddings de 2,98e-07 y coseno minimo de 0,99999994) confirma que la conversion reproduce fielmente el checkpoint fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MiniLM, 3 capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | model.weights.h5 (Keras 3), zm_config.json, tokenizer.json |

| Propiedad adicional | Valor |
|---|---|
| Backbone | bert |
| Pooling | mean |
| Proyeccion densa | ninguna |
| Dimension del embedding | 384 |
| Normalizacion L2 | no |
| Funcion de scoring | similitud coseno |
| Checkpoint original | sentence-transformers/paraphrase-MiniLM-L3-v2 |
| Revision original fijada | 4ca70771034acceecb2e72475f72050fcdde4ddc |
| Tamano del repo | 0,1 GB |
| Libreria | zeromodels |
| Backend verificado | Torch (paridad TensorFlow/JAX no declarada) |

## Arquitectura y entrenamiento

La arquitectura es un encoder BERT de tipo MiniLM con 3 capas, adaptado para sentence embeddings mediante pooling de media sobre las representaciones de los tokens. No incorpora capa densa de proyeccion ni normalizacion L2 en la salida, de modo que la receta de inferencia espera vectores de 384 dimensiones puntuados con similitud coseno. La longitud maxima de entrada es de 128 tokens, truncamiento que el tokenizer del repositorio preserva respecto al checkpoint fuente.

Esta publicacion no incluye entrenamiento propio: es una conversion de pesos a Keras 3 dentro del proyecto ZeroModels, que reimplementa la receta de sentence-transformers. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en esta ficha; esa informacion corresponde al modelo original y no se detalla en la model card consultada. La innovacion tecnica es la portabilidad: los pesos se cargan con `ZMSentenceTransformer.from_weights` y la verificacion de paridad frente a Sentence Transformers en la revision fijada arroja una diferencia absoluta maxima de embeddings de 2,98023e-07, un coseno minimo de 0,99999994 y una diferencia absoluta maxima de puntuaciones de similitud de 2,38419e-07.

## Capacidades

- Generacion de embeddings de frases y parrafos en vectores de 384 dimensiones.
- Calculo de similitud semantica entre textos mediante similitud coseno.
- Busqueda semantica y recuperacion de informacion por similitud vectorial.
- Deteccion de parafrasis y duplicados casi identicos.
- Clustering y agrupacion de textos por cercania en el espacio de embeddings.
- Codificacion por lotes de listas de textos con el tokenizer del mismo repositorio.
- Soporte de truncamiento a 128 tokens, coherente con el checkpoint fuente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un encoder, no un modelo generativo.
- No dispone de capacidades de vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 128 tokens y recuperar los mas cercanos a una consulta mediante similitud coseno; el tamano reducido del encoder permite indexar grandes volumenes con coste de computo bajo.
- Deduplicacion de registros en bases de datos: codificar titulos o descripciones y marcar como duplicados los pares con similitud coseno alta, aprovechando que el modelo esta pensado para detectar parafrasis.
- Clustering de tickets de soporte: agrupar incidencias por tematica a partir de sus embeddings y asignar colas de atencion segun el cluster dominante.
- Filtrado previo en pipelines RAG: usar este encoder como primera etapa de recuperacion barata y reservar modelos de embeddings mayores para el re-ranking de los candidatos mas prometedores.
- Moderacion de contenido por similitud: comparar mensajes entrantes con una lista de referencia de mensajes problematicos y escalar los que superen un umbral de coseno.
- Evaluacion de calidad de traducciones o resumenes: medir la similitud semantica entre la salida generada y una referencia mediante embeddings, como metrica auxiliar en pipelines de evaluacion automatica.
- Portabilidad de inferencia sin PyTorch: desplegar el encoder en entornos donde solo se dispone de Keras 3 con backend Torch, manteniendo la receta de embeddings del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de paridad de la conversion frente al checkpoint original:

| Metrica de paridad | Valor |
|---|---|
| Diferencia absoluta maxima de embeddings | 2,98023e-07 |
| Coseno minimo entre embeddings | 0,99999994 |
| Diferencia absoluta maxima de puntuaciones de similitud | 2,38419e-07 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio ocupa 0,1 GB y el encoder MiniLM de 3 capas es de pequeno tamano, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no requiere A100 ni H100 para inferencia individual, aunque estas aceleran el procesamiento por lotes a gran escala.
- Cabe en GPU consumer: si, en tarjetas de gama baja y media (por ejemplo, series GTX 16xx, RTX 20xx, RTX 30xx y RTX 40xx) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: la libreria zeromodels con Keras 3 y backend Torch; para el checkpoint original, sentence-transformers, Hugging Face Transformers y ONNX Runtime. El formato de pesos de esta conversion (model.weights.h5) no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension del embedding | Normalizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zeromodels/paraphrase-MiniLM-L3-v2 | no disponible (MiniLM, 3 capas) | 128 tokens | 384 | no | Apache 2.0 | Hugging Face, Keras 3 |
| sentence-transformers/paraphrase-MiniLM-L3-v2 | no disponible (MiniLM, 3 capas) | 128 tokens | 384 | no | Apache 2.0 | Hugging Face, sentence-transformers |
| zeromodels/all-MiniLM-L6-v2 | no disponible (MiniLM, 6 capas) | no disponible | no disponible | si | Apache 2.0 | Hugging Face, Keras 3 |
| zeromodels/paraphrase-multilingual-MiniLM-L12-v2 | no disponible (MiniLM, 12 capas) | no disponible | no disponible | si | Apache 2.0 | Hugging Face, Keras 3 |

La comparativa se limita a variantes del mismo proyecto de conversion y al checkpoint fuente, ya que no se dispone de datos de rendimiento de benchmarks para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- Ventana de contexto muy corta: 128 tokens, insuficiente para parrafos largos o documentos completos sin troceado previo.
- Embeddings sin normalizar L2: si se activa `normalize=True` en `model.encode`, se modifica la receta original y pueden cambiar las puntuaciones de recuperacion.
- Paridad verificada unicamente en el backend Torch de Keras 3; no se declara paridad completa con TensorFlow ni JAX.
- Es un encoder de similitud, no un modelo generativo: no puede responder preguntas, razonar ni ejecutar herramientas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en textos con solapamiento lexico sin equivalencia semantica.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar los pesos del checkpoint original, arrastra los sesgos de sus datos de entrenamiento, no detallados aqui.
- Idiomas soportados no declarados: no se garantiza cobertura multilingue; para ese fin el proyecto ofrece variantes especificas como paraphrase-multilingual-MiniLM-L12-v2.
- Licencia Apache 2.0, que permite uso comercial con atribucion y sin garantias; conviene conservar el aviso de licencia y la atribucion al equipo de Sentence Transformers.
- Artefacto de conversion con adopcion muy baja (11 descargas, 0 likes): no hay evidencia de uso en produccion ni mantenimiento a largo plazo.
- El tokenizer debe cargarse del mismo repositorio que el modelo para preservar el truncamiento a 128 tokens.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/zeromodels/paraphrase-MiniLM-L3-v2
- Modelo original: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2
- Revision original fijada: https://huggingface.co/sentence-transformers/paraphrase-MiniLM-L3-v2/tree/4ca70771034acceecb2e72475f72050fcdde4ddc
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
- Variante all-mpnet-base-v2: https://huggingface.co/zeromodels/all-mpnet-base-v2
- Variante multi-qa-mpnet-base-dot-v1: https://huggingface.co/zeromodels/multi-qa-mpnet-base-dot-v1
- Variante all-distilroberta-v1: https://huggingface.co/zeromodels/all-distilroberta-v1
- Variante all-MiniLM-L12-v2: https://huggingface.co/zeromodels/all-MiniLM-L12-v2
- Variante multi-qa-distilbert-cos-v1: https://huggingface.co/zeromodels/multi-qa-distilbert-cos-v1
- Variante all-MiniLM-L6-v2: https://huggingface.co/zeromodels/all-MiniLM-L6-v2
- Variante multi-qa-MiniLM-L6-cos-v1: https://huggingface.co/zeromodels/multi-qa-MiniLM-L6-cos-v1
- Variante paraphrase-multilingual-mpnet-base-v2: https://huggingface.co/zeromodels/paraphrase-multilingual-mpnet-base-v2
- Variante paraphrase-albert-small-v2: https://huggingface.co/zeromodels/paraphrase-albert-small-v2
- Variante paraphrase-multilingual-MiniLM-L12-v2: https://huggingface.co/zeromodels/paraphrase-multilingual-MiniLM-L12-v2
- Variante distiluse-base-multilingual-cased-v1: https://huggingface.co/zeromodels/distiluse-base-multilingual-cased-v1
- Variante distiluse-base-multilingual-cased-v2: https://huggingface.co/zeromodels/distiluse-base-multilingual-cased-v2
