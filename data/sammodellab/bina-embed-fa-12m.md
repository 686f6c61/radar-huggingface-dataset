# SamModelLab/bina-embed-fa-12m

## Resumen

Bina-Embed-Fa-12M es un modelo de embeddings estaticos bilingue persa-ingles desarrollado por SamModelLab. A diferencia de los modelos basados en transformers, utiliza la tecnica model2vec: una tabla de embeddings de tokens que se promedia y normaliza para producir un vector de 256 dimensiones, sin atencion ni capas transformer. El modelo resuelve el problema de la busqueda semantica y el calculo de similitud en entornos con recursos muy limitados, ya que funciona en CPU de forma completamente offline tras la primera descarga.

Con solo 12,4 MB de pesos en int8 y un tokenizador WordPiece de 48.000 tokens (1,2 MB), el modelo ocupa una fraccion minima de lo que requiere cualquier modelo neuronal denso. Esta pensado para escenarios donde el coste computacional, la latencia y el almacenamiento son criticos: busqueda semantica en produccion, clustering de documentos, deduplicacion o sistemas de recomendacion sobre corpus en persa e ingles.

Su relevancia actual radica en que demuestra que es posible obtener resultados razonables en tareas MTEB (media de 54,27 en 30 tareas, 59,49 en 16 tareas persas) con un modelo de 12 MB que corre en cualquier CPU, lo que lo hace adecuado para despliegues edge, sistemas embebidos o pipelines de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Model2Vec (embeddings estaticos de tokens, sin transformer) |
| Parametros totales | No disponible (tabla de embeddings de 48.000 tokens x 256 dimensiones en int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (ventana practica de hasta 512 tokens por fragmento) |
| Tipos de cuantizacion | int8 (pesos de 12,4 MB) |
| Idiomas soportados | Persa (fa) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model_int8.safetensors) + tokenizer.json |

## Arquitectura y entrenamiento

Bina-Embed-Fa-12M sigue la arquitectura model2vec, que consiste en una tabla de embeddings de tokens estaticos derivada de un modelo transformer destilado. El modelo no ejecuta atencion ni ninguna capa neuronal en inferencia: simplemente tokeniza el texto con un WordPiece de 48.000 tokens, busca los vectores correspondientes en la tabla, los promedia y normaliza el resultado a norma unitaria. La dimension del embedding es 256.

Los pesos estan cuantizados a int8 (12,4 MB) y acompanados de un vector de escalas por token. El tokenizador ocupa 1,2 MB. El modelo incluye un script `normalizer.py` con una funcion `normalize_text` que debe aplicarse antes de la tokenizacion; la model card proporciona un checksum SHA-256 para verificar su integridad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La principal innovacion tecnica es la ausencia total de coste de atencion: el coste de inferencia es O(n) en numero de tokens, con una simple media de vectores. La contrapartida es que se pierde el orden de las palabras, por lo que frases con las mismas palabras en roles distintos pueden obtener puntuaciones de similitud altas.

## Capacidades

- Generacion de embeddings de texto de 256 dimensiones para busqueda semantica, similitud y clustering.
- Soporte bilingue persa-ingles en un mismo espacio vectorial, lo que permite recuperacion cruzada entre ambos idiomas.
- Ejecucion completamente offline en CPU tras la primera descarga.
- Inferencia con coste lineal en el numero de tokens, sin atencion cuadratica.
- Procesamiento por fragmentos de hasta 512 tokens.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes: es exclusivamente un modelo de extraccion de caracteristicas (feature-extraction).
- Devuelve un vector cero para entradas vacias o compuestas solo por tokens desconocidos; estos vectores deben excluirse al indexar.

## Casos de uso

- Busqueda semantica en produccion sobre corpus persas: el modelo permite indexar documentos y consultas en el mismo espacio de 256 dimensiones con un coste de almacenamiento minimo (256 bytes por vector en float32, 64 bytes en int8), adecuado para motores de busqueda con millones de documentos.
- Recuperacion cruzada persa-ingles: al mapear ambos idiomas al mismo espacio, una consulta en ingles puede recuperar documentos en persa y viceversa, util para bases de conocimiento bilingues o sistemas de traduccion asistida.
- Deduplicacion y clustering de documentos: la similitud coseno entre embeddings permite agrupar noticias, articulos o registros duplicados en pipelines de limpieza de datos sin GPU.
- Sistemas de recomendacion basados en contenido: al codificar titulos o descripciones en vectores de 256 dimensiones, se pueden calcular vecinos mas cercanos para sugerir articulos o productos relacionados con latencia de milisegundos en CPU.
- Despliegue en edge y entornos embebidos: con 12,4 MB de pesos y sin dependencia de GPU, el modelo cabe en dispositivos con memoria limitada, Raspberry Pi o contenedores ligeros, y funciona sin conexion a internet.
- Clasificacion y enrutamiento de tickets o consultas: los embeddings pueden alimentar un clasificador ligero (por ejemplo, regresion logistica o kNN) para enrutar consultas de soporte en persa o ingles hacia el departamento adecuado.
- Filtrado previo en pipelines RAG: como primera etapa de recuperacion de bajo coste, el modelo puede reducir el corpus candidato antes de aplicar un re-ranker mas pesado, disminuyendo el coste total del sistema.

## Benchmarks y rendimiento

Los resultados publicados en la model card (puntuaciones sobre 100, modelo de 256 dimensiones en int8):

| Benchmark | Resultado |
|---|---|
| Media MTEB 2.28.4 (30 tareas, peso igual) | 54,27 |
| FaMTEB (16 tareas persas) | 59,49 |
| NanoBEIR (13 tareas de retrieval en ingles) | 47,24 |
| Tatoeba persa-ingles | 61,96 |
| MIRACL-fa dev (nDCG@10, pool reducido de 56.405 documentos, vectores float) | 58,49 |
| PersianWeb (nDCG@10, 166.819 documentos, vectores float) | 47,65 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (el modelo no requiere GPU; los pesos int8 ocupan 12,4 MB en RAM).
- GPU recomendadas: no aplica; el modelo esta disenado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos dispositivos embebidos.
- Opciones de despliegue: inferencia directa con numpy, tokenizers y safetensors (el snippet de la model card usa `snapshot_download`, `Tokenizer.from_file` y `safetensors.numpy.load_file`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo estatico.
- Latencia y throughput: no disponibles de forma explicita; al ser una media de vectores sobre una tabla int8, la latencia es del orden de microsegundos a milisegundos por lote en CPU, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bina-Embed-Fa-12M | 12,4 MB int8, 256 dim | 512 tokens por fragmento | Model2Vec estatico, bilingue fa-en | Apache 2.0 | Hugging Face |
| Modelos model2vec multilingues (p. ej. potion-base-8M) | ~8M parametros, ~30 MB | Sin atencion, fragmentos | Model2Vec estatico | MIT / Apache 2.0 segun variante | Hugging Face |
| Sentence-transformers densos (p. ej. paraphrase-multilingual-MiniLM-L12-v2) | ~118M parametros, ~470 MB | 128-512 tokens | Transformer con atencion | Apache 2.0 | Hugging Face |
| E5-small / multilingual-e5-small | ~118M parametros | 512 tokens | Transformer | MIT | Hugging Face |

La comparativa detallada con puntuaciones no esta disponible en la informacion proporcionada; los modelos citados son alternativas de la misma categoria (embeddings de texto) pero no se han contrastado sus resultados con los de Bina-Embed-Fa-12M.

## Limitaciones y advertencias

- Al promediar vectores de tokens se pierde el orden de las palabras; frases con las mismas palabras en roles distintos pueden puntuar alto en similitud.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni respuestas; solo embeddings.
- La ventana practica es de 512 tokens por fragmento; textos mas largos deben trocearse, lo que puede perder contexto entre fragmentos.
- Devuelve vectores cero para entradas vacias o con solo tokens desconocidos; hay que excluirlos al indexar para evitar falsos positivos.
- Es necesario fijar la misma revision del modelo para documentos y consultas, y reconstruir el indice si cambian tokenizador o pesos.
- El script `normalizer.py` debe verificarse con el checksum SHA-256 indicado en la model card antes de ejecutarlo.
- Solo cubre persa e ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos completos antes de produccion.
- El numero de descargas es 0 en el momento de la consulta y el modelo es reciente (creado en diciembre de 2026), por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SamModelLab/bina-embed-fa-12m
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.
