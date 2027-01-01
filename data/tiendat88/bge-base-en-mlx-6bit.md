# Tiendat88/bge-base-en-mlx-6bit

## Resumen

`Tiendat88/bge-base-en-mlx-6bit` es una conversion comunitaria a cuantizacion de 6 bits en formato MLX del modelo de embeddings `BAAI/bge-base-en`, orientada a busqueda semantica en equipos con chip Apple. Lo publica el usuario Tiendat88 y no tiene vinculacion con los autores originales de BAAI. El modelo resuelve el problema de generar representaciones vectoriales densas para recuperacion de informacion y similitud de frases, reduciendo el peso de los pesos originales de 438 MB a 89 MB, lo que facilita su ejecucion en memoria unificada de Apple Silicon.

La arquitectura subyacente es la del BERT-base original: un transformer encoder de 12 capas con 109 millones de parametros, entrenado por BAAI con objetivos de recuperacion y usado habitualmente como bi-encoder. Esta version no modifica la arquitectura; solo aplica cuantizacion uniforme de 6 bits a los pesos para su uso con la libreria `mlx-embeddings`. La ficha es relevante ahora porque muestra que la cuantizacion agresiva en MLX mantiene practicamente intacta la calidad de recuperacion (variacion inferior a un punto de nDCG@10 en los benchmarks medidos por el autor) con una reduccion de almacenamiento de aproximadamente cinco veces.

El modelo solo procesa ingles y se distribuye con licencia MIT, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, hidden size 768 (segun modelo base `BAAI/bge-base-en`) |
| Parametros totales | No disponible en la informacion proporcionada; el modelo base BGE-base-en tiene 109 millones, dato no verificado para esta conversion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (segun la model card) |
| Tipos de cuantizacion | 6 bits (MLX), con variante de 8 bits del mismo autor |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`, tag `6-bit`) |

Tamano del repositorio: 0,1 GB (89 MB de pesos segun la model card).

## Arquitectura y entrenamiento

La arquitectura es la de `BAAI/bge-base-en`, es decir, un transformer encoder tipo BERT-base entrenado por BAAI para tareas de recuperacion semantica, con pooling del token CLS y normalizacion L2 de las representaciones. Esta version de Tiendat88 no incluye entrenamiento adicional: es una cuantizacion post-entrenamiento a 6 bits en formato MLX destinada a la libreria `mlx-embeddings`, pensada para ejecutarse en Apple Silicon mediante el framework MLX. El autor advierte que la extraccion de embeddings debe usar el token CLS (h y el primer token) y no `text_embeds` de la libreria, porque ese metodo aplica mean-pooling y no corresponde a la arquitectura del modelo.

No se dispone de detalles sobre los datos exactos de entrenamiento del modelo base en la informacion proporcionada (numero de tokens, composicion de datos, uso de RLHF o DPO). Se remite a la model card del original `BAAI/bge-base-en` para esos datos. La innovacion destacable de esta publicacion es la validacion de que la cuantizacion de 6 bits en MLX conserva alta fidelidad semantica: el autor reporta una similitud coseno media de 0,9994 frente al modelo original.

## Capacidades

- Generacion de embeddings de frase y pasaje para similitud semantica y recuperacion de informacion (pipeline `sentence-similarity`).
- Busqueda semantica y reranking mediante similitud coseno entre vectores normalizados.
- Recuperacion en modo query-documento, con el prefijo indicado en la model card para consultas ("Represent this sentence for searching relevant passages: ").
- Procesamiento de textos de hasta 512 tokens por fragmento.
- Ejecucion local en chips Apple (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- No dispone de tool calling, agentes, capacidades multimodales, vision, audio ni modo thinking: es exclusivamente un encoder de embeddings.
- Solo soporta ingles.

## Casos de uso

- Busqueda semantica local en una aplicacion de escritorio para macOS: el modelo puede indexar documentos del usuario y resolver consultas en lenguaje natural en el mismo equipo sin enviar datos a la nube, gracias a sus 89 MB de pesos y a la ejecucion sobre MLX en memoria unificada.
- Motor de recuperacion en un asistente de preguntas y respuestas locales (por ejemplo, chat sobre documentacion propia): se usa para recuperar los fragmentos mas relevantes de una coleccion de hasta 512 tokens y alimentar a un modelo generador local.
- Deduplicacion de documentos y deteccion de near-duplicates: se calculan embeddings de cada pagina o parrafo y se comparan por similitud coseno, con un umbral calibrado para detectar duplicados en corpus de ingles.
- Clasificacion de texto por vecino mas cercano (zero-shot): se generan prototipos de cada categoria con una descripcion breve y se asigna la categoria cuya similitud con el texto sea mayor, util para triaje de tickets o correos en ingles.
- Reranking en pipelines de busqueda hibrida (BM25 + semantica): se combina la recuperacion lexica con la semantica, en una segunda fase marcando la relevancia con los embeddings del modelo para ordenar los 10-50 mejores candidatos.
- Analisis de satisfaccion del cliente y agrupacion de feedback: se agrupan resenas o comentarios en ingles con clustering sobre los embeddings (KMeans, HNSW) para detectar tematicas recurrentes sin etiquetado previo.
- Busqueda de fragmentos en un IDE o herramienta de desarrollo local: indexar el codigo y la documentacion en ingles de un proyecto y ofrecer busqueda semantica offline con baja latencia en un MacBook.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (solo ingles, textos truncados a 512 tokens):

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Similitud coseno con el original |
|---|---|---|---|---|
| Original `BAAI/bge-base-en` | 438 MB | 96,5 | 82,0 | – |
| `Tiendat88/bge-base-en-mlx-8bit` | 116 MB | 96,3 | 82,0 | 1,0000 |
| `Tiendat88/bge-base-en-mlx-6bit` | 89 MB | 96,3 | 81,7 | 0,9994 |

Notas del autor: XQuAD en usa 600 consultas sobre 240 documentos; SciFact usa 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. En escritas esta muestra, el autor indica las puntuaciones son superiores a las de la evaluacion sobre el corpus completo, por lo que no son comparables con rankings publicos.

No se han publicado resultados adicionales de benchmarks en la informacion disponible (no hay datos de MMLU, HumanEval ni GSM8K, que no aplican a un encoder de embeddings).

## Requisitos de hardware

- Pesos totales: 89 MB en cuantizacion de 6 bits (frente a 438 MB del original en FP32).
- VRAM o memoria unificada estimada para inferencia: muy inferior a 1 GB en todos los casos; los 89 MB de pesos mas el estado del tokenizador y los tensores intermedios de un batch pequeno caben holgadamente en cualquier chip Apple.
- GPU recommendedas: no requiere GPU dedicada; esta disenado para Apple M1, M2, M3 o M4 (inalmente, cualquier variante Pro, Max o Ultra). No se proporcionan datos de compatibilidad con CUDA.
- Tambien cabe en GPU de consumo si se reexporta a GGUF, aunque esta publicacion concreta esta pensada para MLX.
- Opciones de despliegue: `mlx-embeddings` (libreria oficial para este formato, documentada en la model card) con `mlx`. No se mencionan compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI para estos pesos, dado que estan en formato MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | XQuAD en nDCG@10 | SciFact nDCG@10 | Licencia | Formato |
|---|---|---|---|---|---|---|
| `Tiendat88/bge-base-en-mlx-6bit` | No verificado; base BERT-base (~109 M) | 512 | 96,3 | 81,7 | MIT | MLX safetensors 6 bits |
| `Tiendat88/bge-base-en-mlx-8bit` | No verificado; base BERT-base (~109 M) | 512 | 96,3 | 82,0 | MIT | MLX safetensors 8 bits |
| `BAAI/bge-base-en` (original) | ~109 M | 512 | 96,5 | 82,0 | MIT | safetensors FP32 |

La comparativa con modelos de embedding de la misma categoria no basados en MLX (por ejemplo `BAAI/bge-small-en-v1.5` o `intfloat/e5-base`) no esta disponible en la informacion proporcionada. Los unicos datos comparativos son los tres modelos de la tabla, todos derivados del mismo BGE-base-en.

## Limitaciones y advertencias

- Solo ingles: el modelo fue entrenado y evaluado unicamente en ingles; su rendimiento en otros idiomas no esta medido y es previsiblemente bajo.
- Ventana limitada a 512 tokens: los textos mas largos deben fragmentarse y agreganse vectores por fragmento para recuperacion de pasajes.
- Riesgo de alucinacion no aplica en la forma usual de un generador, pero si hay riesgo de falsos positivos en la recuperacion: la similitud coseno no garantiza relevancia real y conviene validacion con umbrales calibrados.
- No utilice el metodo `text_embeds` de la libreria con este modelo: la model card indica que aplica mean-pooling y produce resultados incorrectos; hay que usar el token CLS.
- Conversion comunitaria: Tiendat88 no esta afiliado a los autores originales de BAAI; la model card remite a la del original para detalles de entrenamiento, limitaciones y citacion.
- El licenciamiento MIT viene heredado del modelo base; no se senalan restricciones comerciales adicionales en la informacion disponible.
- Los resultados de XQuAD y SciFact publicados por el autor no son comparables con rankings publicos, porque SciFact fue evaluado sobre un subconjunto muestreado y las puntuaciones quedan infladas por esa muestra.
- Solo disponible para MLX: no hay versiones documentadas en GGUF, ONNX u otros formatos en esta publicacion.
- Metadatos incompletos: no se indican dimension de embeddings, max sequence length configurado, ni parametros verificados; cualquier uso en produccion deberia validar la configuracion de la libreria y la normalizacion de vectores en el propio pipeline.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes, creado el 2027-01-01), por lo que no hay validacion de terceros ni issues reportados que permitan evaluar su estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/bge-base-en-mlx-6bit
- Variante 8 bits: https://huggingface.co/Tiendat88/bge-base-en-mlx-8bit
- Modelo base original: https://huggingface.co/BAAI/bge-base-en
- Libreria `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
